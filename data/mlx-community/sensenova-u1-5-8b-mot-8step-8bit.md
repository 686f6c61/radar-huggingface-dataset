# mlx-community/SenseNova-U1.5-8B-MoT-8step-8bit

## Resumen

SenseNova-U1.5-8B-MoT-8step-8bit es un artefacto para Apple Silicon (MLX) del modelo multimodal unificado SenseNova-U1.5-8B-MoT, desarrollado por SenseTime / SenseNova. El modelo original combina generacion de imagen a partir de texto (T2I), edicion de imagen por instrucciones y respuesta visual a preguntas (VQA) en una sola arquitectura NEO-unify Mixture-of-Transformers con flujo rectificado en espacio de pixeles y sin VAE. Este artefacto concreto anade la LoRA oficial de destilacion a 8 pasos (fusionada con α/rank en el flujo de generacion) y cuantizacion de 8 bits con grupo de 64.

La relevancia de esta variante es practica: reduce la generacion a 8 pasos sin classifier-free guidance (una sola pasada por paso) manteniendo, segun el autor, la imagen del modelo bf16 fusionado con semilla fija. En un Apple M5 Max reporta 1024x1024 en 3,8 s y 2048x2048 en 19,5 s con un pico de 22,4 GB de memoria. La edicion y el VQA siguen funcionando en este nivel porque el adaptador de destilacion solo afecta a 294 proyecciones del flujo de generacion.

El checkpoint almacena 17.532.854.464 parametros en safetensors con un repositorio de 19,9 GB, y se distribuye bajo licencia Apache-2.0. Esta pensado para el runtime MLX-Swift `sensenova-u1-swift`, con pesos en el layout de claves nativo del runtime (convoluciones NHWC, lineales cuantizadas como `weight`/`scales`/`biases`) para evitar transitorios de conversion al cargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEO-unify Mixture-of-Transformers (flujo de generacion y flujo de comprension), flujo rectificado en espacio de pixeles sin VAE |
| Parametros totales | 17.532.854.464 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con grupo de 64 (bloque `quantization` en config.json); el modelo base upstream se distribuye en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, layout del runtime `sensenova-u1-swift`, convoluciones NHWC) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Transformers con dos flujos diferenciados: uno de generacion de imagen y otro de comprension (VQA). La generacion usa flujo rectificado directamente en espacio de pixeles, sin VAE intermedio, lo que elimina el coste y las perdidas de reconstruccion asociadas a un decodificador latente. El artefacto incorpora la LoRA de destilacion a 8 pasos del autor original, fusionada con α/rank en el flujo de generacion, de modo que solo se ven afectadas 294 proyecciones de ese flujo; el flujo de comprension queda intacto.

Sobre el entrenamiento no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica documentada es la destilacion a 8 pasos con inferencia libre de classifier-free guidance (una unica pasada por paso), junto con la cuantizacion de 8 bits grupo 64 y el almacenamiento de pesos en el layout nativo del runtime MLX-Swift, que permite carga sin transitorio de conversion (memoria pico de carga aproximadamente igual a la residente). El autor reporta paridad de componentes inferior a 1e-4 y coseno end-to-end por pasada de 0,999 o superior frente a la implementacion de referencia en PyTorch.

## Capacidades

- Generacion de imagen a partir de texto (T2I) en resoluciones de 1024x1024 y 2048x2048.
- Edicion de imagen por instrucciones en lenguaje natural (`--edit-image`), con resultados equivalentes al modelo base de 50 pasos segun el autor.
- Respuesta visual a preguntas (VQA) sobre imagenes (`--vqa`), ejecutada con el flujo de comprension del modelo base sin modificar.
- Modalidad any-to-any: entrada y salida combinando texto e imagen.
- Modo de razonamiento con etiquetas think (`--think`), disponible unicamente en los niveles base, no en este artefacto destilado.
- Inferencia sin classifier-free guidance (cfg 1.0), lo que reduce a la mitad el coste por paso frente a esquemas con doble pasada.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Generacion rapida de imagenes en estaciones de trabajo Apple Silicon: con 8 pasos y cfg 1.0 se obtiene una imagen 1024x1024 en 3,8 s en un M5 Max, lo que permite iterar sobre prompts en tiempo casi interactivo sin GPU dedicada.
- Edicion de imagen en produccion editorial: el flujo `--edit-image` resuelve una edicion a 2048x2048 en 15 s frente a los 169 s del base de 50 pasos, adecuado para retoques guiados por instrucciones en lotes de imagenes.
- Prototipado de interfaces creativas: al caber en memoria unificada de un portatil de gama alta (pico de 22,4 GB), se puede integrar en aplicaciones de escritorio o herramientas internas de diseno sin infraestructura cloud.
- Catalogos de producto y variaciones visuales: generacion de variantes de un articulo (por ejemplo, una prenda) manteniendo coherencia mediante edicion por instrucciones sobre una imagen de referencia.
- Asistentes de accesibilidad y descripcion de imagenes: el flujo de VQA responde preguntas sobre el contenido visual sin coste adicional de un segundo modelo, ya que comparte el mismo checkpoint.
- Evaluacion comparativa de pipelines de difusion: al ser un artefacto reproducible con semilla fija y paridad documentada frente a PyTorch, sirve para validar implementaciones MLX o medir el impacto de la cuantizacion de 8 bits.
- Demos locales sin conexion: el runtime MLX-Swift y los pesos descargados permiten ejecutar generacion y edicion en un equipo aislado, util en entornos con requisitos de privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son mediciones del autor en hardware Apple M5 Max:

| Metrica | Valor |
|---|---|
| Memoria pico en carga e inferencia | 22,4 GB |
| Generacion 1024x1024, 8 pasos | 3,8 s |
| Generacion 2048x2048, 8 pasos | 19,5 s |
| Edicion 2048x2048, 8 pasos | 15 s (frente a 169 s del base de 50 pasos) |
| Distancia entre edicion destilada y base | 28,7 dB |
| Paridad de componentes frente a PyTorch | inferior a 1e-4 |
| Coseno end-to-end por pasada frente a PyTorch | 0,999 o superior |

## Requisitos de hardware

- Memoria: aproximadamente 22,4 GB de pico en un M5 Max con cuantizacion de 8 bits; el repositorio ocupa 19,9 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (serie M con 32 GB o mas recomendable para margen operativo). No aplica a GPU NVIDIA o AMD en este formato.
- GPU dedicadas tipo A100, H100 o RTX 4090: no soportadas por este artefacto MLX; para esos entornos habria que usar el checkpoint upstream en PyTorch o convertirlo a otro formato.
- Despliegue: runtime `sensenova-u1-swift` (MLX-Swift) con CLI `sensenova-cli`; tambien etiquetado para `mlx-swift`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,8 s por imagen 1024x1024 y 19,5 s por imagen 2048x2048 en M5 Max, segun el autor; no se proporcionan cifras de lote ni de concurrencia.
- Carga: los pesos estan en el layout nativo del runtime, por lo que la memoria pico de carga es aproximadamente igual a la residente, sin transitorio de conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.5-8B-MoT-8step-8bit (este) | 17.532.854.464 | no disponible | T2I + edicion + VQA unificados, 8 pasos, 8 bits, MLX | Apache-2.0 | Hugging Face, runtime MLX-Swift |
| SenseNova-U1.5-8B-MoT (base) | no disponible | no disponible | T2I + edicion + VQA unificados, bf16, 50 pasos en edicion | Apache-2.0 | Hugging Face, implementacion PyTorch |
| SenseNova-U1.5-8B-MoT-LoRA-8step | no disponible | no disponible | Adaptador LoRA de destilacion a 8 pasos sobre el base | Apache-2.0 | Hugging Face (repositorio de LoRAs) |

No se dispone en la informacion proporcionada de comparaciones con modelos de otras familias (por ejemplo, difusion pura o modelos multimodales de comprension) en parametros, contexto o benchmarks, por lo que esa comparacion se indica como no disponible.

## Limitaciones y advertencias

- El modo de razonamiento con etiquetas think no esta disponible en este nivel destilado; solo existe en los niveles base.
- La destilacion a 8 pasos se valida con semilla fija frente al bf16 fusionado; no se documenta el comportamiento fuera de esa condicion ni la variabilidad entre semillas.
- La cuantizacion de 8 bits grupo 64 puede introducir degradaciones no medidas en dominios alejados de los datos de validacion del autor.
- No se especifican sesgos conocidos, tasas de alucinacion en VQA ni cobertura idiomatica; el modelo upstream no detalla composicion del dataset.
- El artefacto esta atado al runtime MLX-Swift y al layout de claves de ese runtime; no es portable directamente a otras librerias sin conversion.
- Requiere hardware Apple Silicon con memoria unificada elevada (pico de 22,4 GB), lo que excluye equipos de gama baja.
- Aunque la licencia es Apache-2.0, el artefacto es una conversion con modificaciones (fusion de LoRA, cast a bf16 y cuantizacion) redistribuida por `mlx-community`; conviene conservar los avisos de atribucion al equipo de SenseNova.
- El numero de descargas (66) y de likes (1) es bajo, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- [Hugging Face: mlx-community/SenseNova-U1.5-8B-MoT-8step-8bit](https://huggingface.co/mlx-community/SenseNova-U1.5-8B-MoT-8step-8bit)
- [Modelo base: sensenova/SenseNova-U1.5-8B-MoT](https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT)
- [Commit del checkpoint upstream](https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT/commit/07d76f61474b9c6e6999e22c559314d3439b8c81)
- [LoRAs de destilacion a 8 pasos](https://huggingface.co/xocialize/SenseNova-U1.5-8B-MoT-LoRAs)
- [Paper (arXiv 2605.12500)](https://arxiv.org/abs/2605.12500)
- [Implementacion de referencia PyTorch](https://github.com/OpenSenseNova/SenseNova-U1)
- [Runtime MLX-Swift sensenova-u1-swift](https://github.com/xocialize/sensenova-u1-swift)
