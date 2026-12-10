# fastforks/stablenormal

## Resumen

StableNormal turbo es un modelo de estimación de normales de superficie y profundidad monocular desarrollado originalmente por el grupo Stable-X (Ye et al., presentado en SIGGRAPH Asia 2024). Este repositorio concreto, publicado por el usuario fastforks, no contiene pesos: es una tarjeta de modelo que actúa como manifiesto de descarga, verificando los ficheros del autor original mediante SHA-256 y ofreciendo una implementación alternativa del pipeline de inferencia.

El modelo resuelve la predicción de mapas de normales y profundidad a partir de una única imagen RGB. Su innovación principal es el enfoque de un solo paso (one-step): un UNet derivado de Stable Diffusion 2 actúa como denoiser sobre un latente de normales, mientras que el latente de la imagen se inyecta mediante un encoder ControlNet. Esto elimina la necesidad de muestreo iterativo típico de los modelos de difusión, reduciendo la latencia de forma drástica.

Es relevante para desarrolladores que necesitan estimación geométrica densa en pipelines de visión por computador, reconstrucción 3D o aumentación de datos, con la particularidad de que el repositorio de fastforks añade backends optimizados (`portable` y `kernels`) con mejoras medibles de velocidad y memoria respecto al código original. El modelo está etiquetado como "experimental" y su salida principal son normales de superficie, aunque el pipeline se declara como `depth-estimation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (base Stable Diffusion 2) con encoder ControlNet; prediccion en un solo paso |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (pesos publicados en fp16); fp32 en ejecucion original |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | openrail++ (codigo Apache-2.0; pesos sujetos a CreativeML OpenRAIL++-M) |
| Formato de pesos | safetensors (fp16) para unet, vae, text_encoder y controlnet |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de difusion basado en Stable Diffusion 2. El componente central es un UNet que opera sobre un latente de normales de superficie, mientras que un encoder ControlNet procesa el latente de la imagen de entrada y condiciona al UNet. El modelo genera la prediccion de normales en un unico paso de denoising (enfoque YOSO v0.3), lo que lo diferencia de los modelos de difusion convencionales que requieren decenas de pasos. El pipeline incluye tambien un VAE y un text encoder heredados de Stable Diffusion 2, aunque la tarea no depende de condicionamiento textual.

El entrenamiento parte de Stable Diffusion 2 (subconjuntos de LAION-5B) y se afina sobre conjuntos de datos de normales sinteticas y reales, entre ellos Hypersim, Replica y ScanNet, segun el paper de StableNormal (arXiv 2406.16864). No se especifica en la informacion disponible el numero exacto de tokens o imagenes de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a esta tarea). La innovacion tecnica destacable es la prediccion de normales en un solo paso, que reduce la latencia frente a los esquemas de difusion iterativos, junto con los backends optimizados del repositorio fastforks (`kernels` frente a `portable`).

## Capacidades

- Prediccion de normales de superficie a partir de una imagen RGB, con salida en forma de vectores unitarios en el sistema de coordenadas de la camara (x derecha, y abajo, z adelante).
- Estimacion de profundidad monocular: el pipeline se declara como `depth-estimation` y produce mapas de profundidad o profundidad inversa.
- Soporte de distintos tipos de profundidad segun el campo `kind`: metrica (en metros), invariante de escala, invariante afine, logaritmica afine e inversa afine.
- Entrada de cualquier resolucion H x W mayor o igual a 1, redimensionada o rellenada internamente por el modelo.
- Ejecucion en dos backends: `portable` (portable, compatible con PyTorch estandar) y `kernels` (kernels optimizados).
- Compatibilidad con `torch.compile` y TensorRT para aceleracion adicional.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje natural, al ser un modelo puramente visual.

## Casos de uso

- Reconstruccion 3D y fotogrametria: las normales de superficie predichas por el modelo alimentan pipelines de reconstruccion densa (por ejemplo, integracion de normales en mallas) donde se necesita geometria por pixel a partir de una sola vista.
- Aumentacion de datos sinteticos: generar mapas de normales y profundidad para escenas renderizadas o capturadas, enriqueciendo datasets de entrenamiento de otros modelos de vision con informacion geometrica densa.
- Segmentacion y comprension de escenas: usar las normales como caracteristica auxiliar en tareas de segmentacion semantica o deteccion de planos (suelo, paredes, mesas) en robotica e interiorismo.
- Edicion y composicion de imagenes: la profundidad y las normales permiten aplicar efectos de desenfoque selectivo, reiluminacion o insercion de objetos virtuales con coherencia geometrica.
- Inspeccion industrial y robotica: estimacion de orientacion de superficies para tareas de manipulacion, donde la normal por pixel ayuda a planificar agarres o detectar irregularidades.
- Digitalizacion de patrimonio y modelado: captura de normales de alta resolucion (hasta 3000x4000 probado) a partir de fotografias, util para documentacion y reproduccion de objetos.
- Preprocesado en pipelines de vision: generar mapas de profundidad relativos como entrada intermedia para modelos de mayor nivel (por ejemplo, deteccion de obstaculos o navegacion) que se beneficien de una senal geometrica barata de calcular.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria, no de precision frente a otros modelos. Se presentan a continuacion las metricas de rendimiento publicadas en la model card.

| Metrica | Original fp32 | Original (fp16) | Portable | Kernels |
|---|---|---|---|---|
| Tiempo de inferencia (994x1482, ms) | no disponible | 299 | 291 | 180 |
| Memoria pico asignada (MiB) | no disponible | 4156 | 3316 | 3037 |
| Memoria pico reservada (MiB) | no disponible | 4374 | 3626 | 3172 |
| Carga del modelo (s) | no disponible | 6.36 | 2.94 | 3.25 |
| Primera llamada (s) | no disponible | 1.13 | 0.54 | 0.35 |

| Configuracion adicional | Tiempo (ms) | Memoria pico asignada (MiB) |
|---|---|---|
| torch.compile | 238 | 3019 |
| TensorRT (fp16) | 118 | 5587 (motor + torch) |

Aceleracion de `kernels` frente al original: 1.7x; frente a `portable`: 1.6x. El modelo probado en `portable` con fp16 sobre una RTX 5060 Ti de 16 GB alcanzo entradas de 3000x4000 con 3.6 GiB de memoria pico asignada y 4.8 GiB reservada. No se han publicado resultados de benchmarks de precision (como errores angulares medios) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.0-4.2 GiB de memoria pico asignada para entradas de 994x1482 en fp16, segun el backend; hasta 4.8 GiB reservados para entradas de 3000x4000.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks), asi como cualquier GPU consumer con al menos 8 GB de VRAM para resoluciones moderadas; A100 o H100 para lotes grandes o alta resolucion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM para resoluciones tipicas; resoluciones muy altas pueden requerir 16 GB.
- Opciones de despliegue: el repositorio fastforks (libreria `fastforks`), PyTorch nativo, `torch.compile`, TensorRT y ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: 180 ms por imagen de 994x1482 con backend `kernels`, 118 ms con TensorRT fp16, 291 ms con backend `portable`; la primera llamada tarda entre 0.35 y 1.13 s segun backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StableNormal turbo (este repo) | no disponible | cualquier H x W, probado hasta 3000x4000 | normales y profundidad | openrail++ | pesos en Stable-X/yoso-normal-v0-3 |
| Metric3D ViT-Large | no disponible | imagen RGB con intrinsics | profundidad metrica | no disponible en esta ficha | mencionado en la model card |
| Depth Pro | no disponible | imagen RGB | profundidad metrica | no disponible en esta ficha | mencionado en la model card |
| UniDepth v2 ViT-L/14 | no disponible | imagen RGB | profundidad metrica | no disponible en esta ficha | mencionado en la model card |

La model card menciona varios modelos de profundidad comparables (`metric3d-vit-large`, `da3metric-large`, `unidepth-v2-vitl14`, `unik3d-vitl`, `depth-pro`, `zoedepth-nk`, `da3mono-large`, MoGe), pero no proporciona sus especificaciones ni resultados comparativos de precision. No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo etiquetado como "experimental" por el propio autor del repositorio; no se recomienda para produccion sin validacion previa.
- Este repositorio no contiene pesos: la inferencia depende de la descarga de ficheros externos desde Stable-X/yoso-normal-v0-3, verificados por SHA-256.
- La salida principal son normales de superficie; el pipeline se declara como `depth-estimation`, pero el campo `kind` determina si la profundidad es metrica o relativa (invariante de escala o afine). No debe interpretarse como metros salvo en modelos metricos.
- Los pesos estan sujetos a las restricciones de uso de CreativeML OpenRAIL++-M (Attachment A) ademas de la licencia del repositorio; es necesario revisarlas antes de cualquier uso comercial.
- El codigo original se distribuye como paquete de uso de investigacion; conviene verificar las condiciones antes de otros usos.
- No se dispone de informacion sobre sesgos del modelo, tasas de alucinacion geometrica ni evaluacion de precision en la informacion proporcionada.
- No soporta entrada de texto ni tareas de lenguaje; su ambito es exclusivamente la vision geometrica.
- El rendimiento medido corresponde a una unica GPU (RTX 5060 Ti 16 GB, sm_120); en otros hardware los tiempos y la memoria pueden variar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/stablenormal
- Pesos del autor original: https://huggingface.co/Stable-X/yoso-normal-v0-3
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de StableNormal: https://github.com/Stable-X/StableNormal (commit 594b934630ab)
- Paper de StableNormal: https://arxiv.org/abs/2406.16864
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de licencia original: https://github.com/Stable-X/StableNormal/blob/594b934630ab3bc71f35c77d14ec7feb98480cd0/LICENSE.txt
- Licencia de Stable Diffusion 2 (OpenRAIL++-M): https://huggingface.co/stabilityai/stable-diffusion-2/blob/main/LICENSE-MODEL
