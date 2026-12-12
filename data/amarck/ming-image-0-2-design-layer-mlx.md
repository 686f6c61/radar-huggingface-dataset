# amarck/Ming-Image-0.2-Design-Layer-MLX

## Resumen

Ming-Image-0.2-Design-Layer-MLX es un port no oficial a MLX del modelo inclusionAI/Ming-Image-0.2-Design-Layer, desarrollado por el usuario amarck para ejecutar inferencia nativa en Apple Silicon. El modelo resuelve una tarea muy concreta: descomponer un diseno aplanado (un poster, una tarjeta, un mock-up de interfaz) en capas RGBA transparentes editables de forma independiente, lo que permite reconstruir el diseno por capas en herramientas de edicion grafica.

El port reimplementa toda la ruta de inferencia en MLX puro, sin depender de PyTorch, transformers ni diffusers, y convierte los pesos del modelo original a un formato optimizado para Apple Silicon. Incluye el codificador de texto BailingMoeV2 (MoE de 16B totales con 0,8B activos) cuantizado a 8 bits, una torre de vision Qwen2.5-ViT de 0,7B, un conector Qwen2 de 1,5B, un transformer de difusion de 6B y el VAE Qwen-Image con soporte RGBA.

Es relevante porque demuestra que modelos de difusion complejos con multiples componentes (encoder MoE, torre de vision, DiT y VAE) pueden ejecutarse de forma eficiente en hardware de consumo Apple, con un consumo de memoria de aproximadamente 24 GiB a resolucion 512 y una velocidad de 7,6 segundos por paso, frente a los 10,8 segundos por paso de la implementacion PyTorch sobre MPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: encoder de texto MoE (BailingMoeV2) + torre de vision (Qwen2.5-ViT) + conector Qwen2 + transformer de difusion (DiT) + VAE Qwen-Image RGBA |
| Parametros totales | Aproximadamente 24,2B (16B encoder + 0,7B vision + 1,5B conector + 6B DiT) |
| Parametros activos | 0,8B en el encoder MoE (256 expertos enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afines con grupo 64 para el encoder de texto; BF16 para el resto de componentes |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors en MLX (no GGUF) |

## Arquitectura y entrenamiento

El modelo original de inclusionAI combina cuatro componentes principales. El encoder de texto BailingMoeV2 es un modelo de mezcla de expertos con 16B parametros totales y 0,8B activos, con 256 expertos enrutados; en este port se cuantiza a 8 bits (afin, grupo 64) manteniendo routers, normas y embeddings en BF16. La torre de vision Qwen2.5-ViT de 0,7B se almacena en BF16 pero se ejecuta en FP32 porque su salida es muy sensible al redondeo BF16, con un coste de aproximadamente 5 GB que se libera junto con el encoder. El conector Qwen2 de 1,5B y las proyecciones se mantienen en BF16.

El transformer de difusion de 6B procesa multiples fotogramas con padding de alineacion aprendido. El VAE Qwen-Image codifica y decodifica en RGBA, y las convoluciones causales 3D se colapsan exactamente a 2D para fotogramas individuales. No se incluye el LM head del encoder de texto porque no es necesario para la tarea. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Descomposicion de disenos aplanados en capas RGBA transparentes editables de forma independiente.
- Generacion de un fotograma compuesto de lienzo completo como primera salida, que se descarta en el flujo de capas.
- Control explicito del numero de capas mediante especificacion en el prompt o el flag `--num-layers`.
- Soporte de resoluciones de trabajo de 512 y 1024, manteniendo la relacion de aspecto de la imagen de entrada.
- Inferencia pura en MLX sin dependencias de PyTorch, transformers ni diffusers.
- Compatibilidad con `mx.compile` para aceleracion, desactivable con `--no-compile`.
- Reproducibilidad mediante semillas con semantica de `torch.manual_seed`.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de imagen a imagen especializado.

## Casos de uso

- Descomposicion de posters para edicion: un disenador introduce un poster aplanado y el modelo genera capas separadas para fondo, texto, formas e imagenes, permitiendo modificar cada elemento sin rehacer el diseno completo.
- Preparacion de tarjetas graficas para produccion: a partir de una tarjeta de presentacion aplanada se obtienen capas RGBA que se pueden reutilizar en plantillas de marca con distintos colores y tipografias.
- Reconstruccion de mock-ups de interfaz: un mock-up de UI aplanado se descompone en capas para que el equipo de desarrollo pueda inspeccionar y ajustar elementos individuales por separado.
- Automatizacion de flujos de trabajo en estudio de diseno: integrado en un pipeline local en macOS, el modelo procesa lotes de disenos y entrega capas listas para importar en herramientas como Figma o Photoshop.
- Prototipado rapido en Apple Silicon: investigadores y desarrolladores pueden probar la descomposicion por capas en un MacBook sin necesidad de GPU dedicada, gracias a los aproximadamente 24 GiB de memoria a resolucion 512.
- Educacion y experimentacion: el codigo MLX abierto y la licencia MIT permiten estudiar la implementacion de un pipeline de difusion multimodal completo en hardware de consumo.
- Archivado y versionado de activos graficos: convertir disenos historicos aplanados en capas editables para su reutilizacion en nuevos materiales de marketing.

## Benchmarks y rendimiento

| Metrica | PyTorch en MPS (BF16) | Este repo (MLX) |
|---|---|---|
| Segundos por paso a 512 | 10,8 | 7,6 |
| Tiempo por ejecucion a 512 (incluye carga, codificacion, decodificacion) | Aproximadamente 190 s (55 s carga + 138 s generacion) | Aproximadamente 94 s |
| Memoria a 512 | 64 GiB | Aproximadamente 24 GiB |
| Segundos por paso a 1024 | No medido | 67 (aproximadamente 13,5 min por ejecucion) |
| Memoria pico a 1024 | No disponible | Aproximadamente 37 GiB |

Las mediciones se realizaron en un MacBook Pro M5 Max con 128 GB de memoria unificada, con 6 capas, 12 pasos y CFG 2.0. La fidelidad frente a la implementacion PyTorch se valido componente a componente: los ids de token, los ids de posicion RoPE 3D, el scheduler y el ruido con semilla coinciden con una diferencia absoluta menor que 3e-6; la velocidad del DiT en el paso 0 tiene un coseno mayor o igual que 0,9999 en ambas ramas CFG; el decodificador RGBA por lotes alcanza un coseno de 0,99998; y el bucle completo de 12 pasos con VAE presenta una diferencia media de pixel inferior a 1/255 en los 7 fotogramas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- Memoria unificada minima de 32 GB para la resolucion de trabajo de 512.
- Memoria pico de aproximadamente 24 GiB a 512 y aproximadamente 37 GiB a 1024.
- Hardware validado en MacBook Pro M5 Max con 128 GB; no se han publicado pruebas en otros chips Apple Silicon.
- No cabe en GPUs de consumo tipo RTX 4090 por tratarse de un port MLX exclusivo para Apple Silicon.
- Despliegue mediante el paquete `ming_mlx` incluido en el repositorio, con Python 3.10 o superior y `mx.compile` activado por defecto.
- Latencia de aproximadamente 94 segundos por ejecucion a 512 y aproximadamente 13,5 minutos a 1024 para 6 capas y 12 pasos.
- Descarga total de aproximadamente 32 GB de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-MLX | Aproximadamente 24,2B totales (0,8B activos en MoE) | No disponible | Descomposicion de disenos en capas RGBA | MIT | MLX para Apple Silicon |
| inclusionAI/Ming-Image-0.2-Design-Layer | Aproximadamente 24,2B totales (0,8B activos en MoE) | No disponible | Descomposicion de disenos en capas RGBA | No disponible en la informacion | PyTorch, pesos originales |
| amarck/Ming-Image-0.2-Design-MLX | No disponible | No disponible | Texto a imagen | MIT | MLX para Apple Silicon |

No se dispone de informacion sobre otros modelos comparables de descomposicion por capas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un port no oficial no afiliado ni respaldado por inclusionAI; la responsabilidad de la implementacion MLX recae en el autor del port.
- La descomposicion por capas es mas sensible que la generacion texto a imagen, porque el modelo decide que elementos van en cada capa; pequenas diferencias numericas pueden cambiar la asignacion de elementos entre capas.
- En el ejemplo publicado, cinco de seis capas coinciden estrechamente con la salida BF16 de PyTorch, pero el lazo y el moño permanecen en la capa de fondo en lugar de obtener su propia capa.
- A resolucion 1024, con peticiones de texto poco especificadas, los backends MLX y PyTorch pueden interpretar de forma distinta la capa de "todo lo demas".
- No se incluye el paso de reescritura de prompt del modelo original, que usaba un VLM separado para convertir un plan aproximado en una especificacion por capas; el modelo requiere una especificacion explicita por capa.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones de idioma en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero al derivar de un modelo base cuyos terminos no se detallan, conviene verificar la licencia del modelo original antes de un despliegue comercial.
- Requiere hardware Apple Silicon con al menos 32 GB de memoria unificada; no es ejecutable en GPUs NVIDIA ni en CPU convencional.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amarck/Ming-Image-0.2-Design-Layer-MLX
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Port complementario texto a imagen: https://huggingface.co/amarck/Ming-Image-0.2-Design-MLX
- Repositorio MLX: https://github.com/ml-explore/mlx
