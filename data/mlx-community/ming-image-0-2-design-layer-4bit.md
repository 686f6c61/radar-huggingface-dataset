# mlx-community/Ming-Image-0.2-Design-Layer-4bit

## Resumen

Ming-Image-0.2-Design-Layer es un modelo de difusion para descomposicion de disenos graficos en capas editables, desarrollado por inclusionAI y distribuido en este repositorio por mlx-community en una version cuantizada para Apple Silicon. El modelo recibe una imagen plana (un cartel, una ilustracion de personaje, un diseno grafico) y la separa en capas RGBA con canal alfa recto, ordenadas de frente a fondo, generando ademas su propio composite. Esta version 4-bit es una conversion MLX del modelo original, pensada para ejecutarse en Macs mediante el port Swift ming-image-swift.

La arquitectura combina un MLLM con torre de vision que interpreta el plan de descomposicion en lenguaje natural, un conector y cabezas de proyeccion, y un DiT (S3-DiT) que genera las capas. La version 0.2 mantiene identicos el MLLM, el VAE y la configuracion respecto a 0.1, pero reentrena el conector, los query tokens, las cabezas de proyeccion y el DiT, anadiendo descomposicion guiada por bounding box y rigging de personajes.

Es relevante porque convierte una tarea tradicionalmente manual (separar un diseno en capas editables en Photoshop o Figma) en un proceso automatizado y controlable mediante texto, con soporte de hasta 12 capas y planes expresados en lenguaje natural o coordenadas normalizadas. El repositorio ocupa 20,5 GB, frente a los 49,8 GB de la version bf16, lo que permite usarlo en Macs de 36 GB sin cargar nunca los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM con torre de vision + conector + DiT S3-DiT (bailingmm_moe_v2_lite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el MLLM es MoE, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLLM), 8-bit (conector y atencion/feed-forward del DiT), bf16 disponible en repo aparte |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 20,5 GB (bf16: 49,8 GB) |
| Pipeline | image-to-image |
| Resoluciones | buckets de 512 y 1024 |
| Capas maximas | 12 |
| Salida | PNG RGBA con alfa recto, orden de frente a fondo, mas composite |

## Arquitectura y entrenamiento

El modelo sigue un esquema en dos etapas. Un MLLM multimodal con torre de vision procesa la imagen de entrada junto con el plan de descomposicion en texto y produce representaciones que, a traves de un conector y cabezas de proyeccion, condicionan un DiT de tipo S3-DiT que genera cada capa RGBA. El plan se expresa como texto plano, con la capa mas frontal primero, y cada capa se describe en palabras o mediante una caja en coordenadas normalizadas 0-999 en formato xyxy sobre una escala de 1000x1000.

Respecto a la version 0.1, la arquitectura y todas las configuraciones son identicas: el MLLM con su torre de vision y el VAE son byte a byte iguales, mientras que el conector, los query tokens, las cabezas de proyeccion y el DiT estan reentrenados. Las novedades de 0.2 son la descomposicion guiada por bounding box y el rigging de personajes, ambas solicitadas en el texto del plan. La conversion se hizo desde la revision upstream `8cee63bf`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

La cuantizacion de este repositorio es weight-only afin con tamano de grupo 64: el MLLM a 4 bits y el conector y la atencion y feed-forward del DiT a 8 bits. Se mantienen en precision completa los routers MoE, embeddings, normas, la torre de vision, las cabezas de proyeccion, el VAE y las capas de condicionamiento del DiT. El DiT nunca baja de 8 bits. Cargar este repositorio produce parametros bit a bit identicos a cuantizar el snapshot bf16 en tiempo de carga, verificado para cada parametro.

## Capacidades

- Descomposicion de imagenes planas en capas RGBA editables con canal alfa recto, hasta 12 capas, ordenadas de frente a fondo.
- Generacion de un composite propio a partir de las capas generadas.
- Planes de descomposicion en lenguaje natural, con descripcion textual de cada capa.
- Descomposicion guiada por bounding box en coordenadas normalizadas 0-999 xyxy (novedad de 0.2).
- Rigging de personajes: separacion de partes como pelo, ojos, cejas, boca, cabeza, torso, brazos, falda, piernas, pelo trasero y fondo, una por capa.
- Segmentacion de objetos multiples con relleno del fondo detras de cada objeto.
- Soporte de resoluciones de 512 y 1024 mediante buckets.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling ni de razonamiento multi-paso agentico; el modelo es de image-to-image.

## Casos de uso

- Descomposicion de carteles y material de marketing: el modelo separa un cartel plano en capas de titular, logotipo, texto secundario y fondo, permitiendo editar cada elemento por separado en herramientas de diseno sin rehacer la composicion.
- Preparacion de assets para animacion de personajes: con el modo de rigging de 0.2, una ilustracion de personaje se divide en partes anatomicas y de vestuario, listas para animarse por separado en un pipeline de motion graphics.
- Segmentacion guiada por objetos en fotografia de producto: indicando bounding boxes en el plan, cada objeto se aisla en su propia capa con el fondo rellenado detras, util para catalogos y fichas de e-commerce.
- Automatizacion de flujos de diseno grafico: integrado en el paquete Swift ming-image-swift, permite procesar lotes de imagenes en una app de escritorio para Mac y entregar capas editables a un editor.
- Reconstruccion de material grafico existente: a partir de una captura de carteleria real, el modelo genera capas que se recomponen con alta fidelidad (PSNR entre 25,8 y 34,3 dB en las pruebas publicadas), lo que sirve para recuperar disenos editables de originales planos.
- Prototipado rapido en equipos de diseno: el plan en texto permite iterar sobre la estructura de capas deseadas antes de comprometerse a una separacion manual, reduciendo el trabajo de recorte.
- Investigacion en generacion condicionada por layout: la combinacion de planes textuales y bounding boxes ofrece un banco de pruebas para estudiar control espacial en modelos de difusion.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de recomposicion PSNR (capas recompuestas frente a la entrada) sobre seis descomposiciones de carteleria real, comparando 0.1 con 0.2 en bf16, 8 bits y 4 bits, renderizadas por el port Swift:

| Trabajo | 0.1 | 0.2 bf16 | 0.2 8-bit | 0.2 4-bit |
|---|---|---|---|---|
| Customer spotlight, 512 | 28,1 dB | 29,3 | 29,3 | 29,4 |
| Keynote, 512 | 30,0 | 30,8 | 30,8 | 30,8 |
| Keynote, 1024 | 33,7 | 34,3 | 34,3 | 34,3 |
| Public sector, 512 | 29,8 | 30,9 | 30,8 | 30,9 |
| RBC photo, 512 (5 capas) | 24,4 | 25,8 | 26,7 | 26,4 |
| SNS, 512 | 31,3 | 32,2 | 32,0 | 32,0 |

0.2 recompone mejor en todos los trabajos y en todos los niveles de cuantizacion. En un trabajo (RBC) el modelo no sigue su plan a bf16 y 8 bits: el titular cae en la capa del logotipo y el texto pequeno ocupa la capa del titular; el nivel 4-bit y 0.1 si siguen el plan. Los otros cinco se dividen exactamente como estaba previsto, con la misma cobertura por capa que 0.1. En las tres muestras de 0.2 publicadas por upstream, a 8 bits y bucket 512, el modo de bounding boxes aisla cada objeto en su capa con el fondo rellenado detras (0.1 ponia dos objetos en una capa y dejaba tres vacias), el rigging de 11 partes coloca cada una en su capa en el orden del plan (0.1 repetia la figura completa entre capas) y el poster de 6 capas alcanza 25,1 dB frente a 24,2 de 0.1.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es de image-to-image y no de texto.

## Requisitos de hardware

- VRAM/residencia medida en el nivel 0.1, con formas de tensor identicas: 7,6 GB residentes tras la carga y pico de 20,6 GB con 12 capas en el bucket 1024, medido en un M5 Max con cache MLX limitada a 2 GB.
- MLXEngine declara 7,9 GB residentes mas 15,6 GB de activacion, lo que se admite en un Mac de 36 GB.
- El repositorio 4-bit (20,5 GB) esta pensado para Macs de 36 GB; el 8-bit (28,3 GB) para Macs de 48 GB; el bf16 (49,8 GB) requiere maquinas mayores y nunca es necesario cargarlo para usar el tier 4-bit.
- Despliegue exclusivamente via MLX en Apple Silicon, a traves del paquete Swift ming-image-swift (version 0.5.0 o posterior usa esta release por defecto).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo es de difusion y depende del runtime MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capas de salida | Resoluciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer (este, 4-bit MLX) | Difusion image-to-image con MLLM + DiT | Hasta 12 RGBA, frente a fondo | 512, 1024 | MIT | MLX, Apple Silicon |
| Ming-Image-0.2-Design-Layer bf16 | Mismo modelo sin cuantizar | Hasta 12 RGBA | 512, 1024 | MIT | MLX, Apple Silicon (49,8 GB) |
| Ming-Image-0.1-Design-Layer | Version anterior | Hasta 12 RGBA | 512, 1024 | MIT | MLX |
| Ming-Image-0.2-Design | Text-to-image (no descompone) | No aplica | 512, 1024 | MIT | MLX |

No se dispone de informacion sobre otros modelos de descomposicion en capas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; los planes de descomposicion deben redactarse en uno de estos idiomas.
- La fidelidad de la descomposicion no es perfecta: en uno de los seis trabajos de prueba el modelo no respeta el plan a bf16 y 8 bits, colocando elementos en capas equivocadas.
- El limite de 12 capas restringe disenos muy complejos.
- El modo de bounding box requiere coordenadas normalizadas 0-999 en formato xyxy sobre escala 1000x1000; errores en las cajas degradan el resultado.
- La cuantizacion 4-bit del MLLM puede afectar a la interpretacion de planes complejos, aunque en las pruebas publicadas el PSNR de recomposicion no se degrada.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon: no hay ruta de despliegue en GPU NVIDIA documentada en este repositorio.
- Riesgo de alucinacion en la interpretacion del plan: el modelo puede fusionar o duplicar elementos si la descripcion es ambigua.
- Licencia MIT, que permite uso comercial sin restricciones adicionales mas alla de la atribucion; se incluye la licencia upstream.
- No hay datos publicados sobre sesgos del modelo ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Licencia upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer/blob/main/LICENSE
- Version bf16: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-bf16
- Version text-to-image: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Port Swift: https://github.com/xocialize/ming-image-swift
