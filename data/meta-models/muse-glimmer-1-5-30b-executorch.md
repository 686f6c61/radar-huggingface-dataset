# meta-models/Muse-Glimmer-1.5-30B-ExecuTorch

## Resumen

Muse Glimmer 1.5 30B ExecuTorch es la variante empaquetada en ExecuTorch de Muse Glimmer 1.5 30B, un modelo multimodal de 30.000 millones de parametros desarrollado por meta-models. El repositorio no contiene los pesos originales en precision completa, sino checkpoints cuantizados y compilados especificamente para ejecucion en dispositivo mediante el runtime ExecuTorch y el paquete `muse-inference`.

El modelo resuelve el problema de desplegar un modelo multimodal (entrada de imagen y texto, salida de texto) en hardware local, desde equipos Apple silicon y GPUs NVIDIA o AMD hasta portatiles y CPUs x86-64 Linux. Para ello ofrece variantes separadas por backend (Metal, CUDA, ROCm) y por modalidad de entrada (solo texto o texto mas vision), con cuantizacion INT4 o NVFP4 segun el hardware.

Es relevante ahora porque la cuantizacion a 4 bits de un modelo de 30B lleva el peso a un rango (~15 GB en INT4) que cabe en GPUs de consumo de gama alta y en memorias unificadas de Apple silicon, y porque el repo的一份 197,9 GB se corresponde con la suma de todas las variantes de checkpoint, no con una sola. La versión se publicó el 10 de diciembre de 2026 y se actualizó el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso multimodal (no disponible la arquitectura exacta del backbone; pipeline `image-text-to-text`) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no aplica (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ExecuTorch (.pte), con variantes por backend: `metal-int4-text-vision`, `metal-int4-text`, `cuda-int4-text-vision`, `cuda-int4-text`, `cuda-nvfp4-text-vision`, `cuda-nvfp4-text`, `native-int4` |

### Checkpoints disponibles

| Hardware | Cuantizacion | Entrada | Directorio |
|---|---|---|---|
| Apple silicon | INT4 | Texto + vision | `metal-int4-text-vision/` |
| Apple silicon | INT4 | Solo texto | `metal-int4-text/` |
| NVIDIA GPU (x86-64) | INT4 | Texto + vision | `cuda-int4-text-vision/` |
| NVIDIA GPU (x86-64) | INT4 | Solo texto | `cuda-int4-text/` |
| NVIDIA Blackwell (RTX 5090, DGX Spark) | NVFP4 | Texto + vision | `cuda-nvfp4-text-vision/` |
| NVIDIA Blackwell (RTX 5090, DGX Spark) | NVFP4 | Solo texto | `cuda-nvfp4-text/` |
| AMD GPU | INT4 | Texto + vision o solo texto | `native-int4/` |
| Linux x86-64 CPU (sin GPU, wheel ROCm de muse-inference) | INT4 | Texto + vision o solo texto | `native-int4/` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del backbone ni el proceso de entrenamiento del modelo base. Lo que se documenta es la cadena de transformacion: Muse Glimmer 1.5 30B se cuantiza a INT4 o NVFP4 y se exporta a checkpoints ExecuTorch optimizados por backend de ejecucion (Metal para Apple silicon, CUDA para NVIDIA, ROCm para AMD y CPU Linux vía `native-int4`).

El repositorio diferencia dos vinculos de modelo en sus etiquetas, `base_model:meta-models/Muse-Glimmer-1.5-30B` y `base_model:quantized:meta-models/Muse-Glimmer-1.5-30B`, lo que confirma que esta publicacion es una derivacion cuantizada del modelo original y no un entrenamiento nuevo. No se mencionan datos de entrenamiento, si hubo RLHF o DPO, ni innovaciones tecnicas especificas mas alla de la cuantizacion y del empaquetado para inferencia local con ExecuTorch.

## Capacidades

- Generacion de texto e inferencia multimodal de imagen a texto (`image-text-to-text`).
- Soporte de vision opcional: los checkpoints se ofrecen en dos modalidades, texto mas vision o solo texto, para reducir el consumo de memoria cuando la imagen no es necesaria.
- Conversacion multi-turno (`conversational`).
- Ejecucion local en dispositivo mediante ExecuTorch, sin dependencia de un framework de servidor pesado.
- Seleccion automatica de checkpoint por hardware a traves del paquete `muse-inference`.
- Tool calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo de pensamiento: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible (el campo de idiomas figura como no disponible).
- Audio: no disponible.

## Casos de uso

- Inferencia local en portatil con Apple silicon: cargar `metal-int4-text-vision/` con `muse-inference` para disponer de un modelo multimodal de 30B en INT4 sobre Metal, sin depender de la nube ni de una GPU dedicada.
- Aplicaciones de escritorio con entrada de imagen: el checkpoint `cuda-int4-text-vision/` permite capturar una pantalla o una foto, enviarla al modelo y obtener una descripcion o extraccion de texto dentro de una aplicacion nativa.
- Despliegue en estaciones de trabajo NVIDIA Blackwell: `cuda-nvfp4-text-vision/` usa NVFP4 para aprovechar las unidades de precision de hardware de RTX 5090 o DGX Spark, reduciendo el peso de memoria frente a INT4.
- Servicios en equipos AMD o Linux sin GPU: `native-int4/` funciona tanto con GPU AMD mediante ROCm como sobre CPU x86-64 Linux, lo que permite desplegar el modelo en servidores sin acelerador dedicado.
- Asistentes conversacionales de baja latencia con texto exclusivamente: `cuda-int4-text/` y `metal-int4-text/` omiten la torre de vision y liberan memoria para aumentar el espacio disponible en el backend de ejecucion.
- Pipelines de procesamiento documental en lote en el borde: ejecutando `native-int4/text-vision` sobre CPU o GPU integrada, se pueden clasificar y transcribir imagenes de documentos antes de enviar los datos a sistemas aguas abajo.
- Prototipado de agentes multimodales embebidos: el formato ExecuTorch esta pensado para runtimes ligeros, lo que facilita integrar el modelo en aplicaciones moviles o de escritorio sin instalar un servidor de inferencia completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. Con 30B parametros en INT4, el peso bruto ronda los 15 GB, a los que hay que sumar el espacio de contexto y activaciones; el aviso es una estimacion derivada del tamano y la cuantizacion, no un dato publicado.
- GPU recomendadas segun la documentacion del repo: NVIDIA GPU x86-64 (checkpoints CUDA INT4), NVIDIA Blackwell como RTX 5090 o DGX Spark (NVFP4, mayor eficiencia de precision), AMD GPU (checkpoint `native-int4`), Apple silicon (checkpoints Metal INT4).
- Cabida en GPU de consumo: si, segun el repo hay checkpoints destinados a RTX 5090 y a Apple silicon; no se detalla el requisito minimo exacto.
- CPU: `native-int4/` puede ejecutarse en CPU Linux x86-64 con la wheel ROCm de `muse-inference`, sin GPU.
- Opciones de despliegue: ExecuTorch con el paquete `muse-inference`, que descarga y selecciona automaticamente el checkpoint adecuado al hardware. Tambien hay checkpoints alternativos publicados del mismo modelo en INT4, NVFP4, GGUF y formato original, utiles para motores como llama.cpp, vLLM o TGI, aunque esta ficha cubre la variante ExecuTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B ExecuTorch (este) | 30B | no disponible | ExecuTorch (.pte), INT4 y NVFP4, por backend Metal/CUDA/ROCm/CPU | apache-2.0 | Orientado a inferencia local en dispositivo |
| Muse Glimmer 1.5 30B (original) | 30B | no disponible | Pesos sin cuantizar | apache-2.0 | Referencia de calidad maxima; requiere mucho mas memoria |
| Muse Glimmer 1.5 30B INT4 | 30B | no disponible | INT4 | apache-2.0 | Misma cuantizacion sin empaquetado ExecuTorch |
| Muse Glimmer 1.5 30B NVFP4 | 30B | no disponible | NVFP4 | apache-2.0 | Pensado para NVIDIA Blackwell en el ecosistema de motores habituales |
| Muse Glimmer 1.5 30B GGUF | 30B | no disponible | GGUF | apache-2.0 | Despliegue con llama.cpp y similares |

No se dispone de modelos externos comparables con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta analisis de sesgo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo y multimodal, la verificacion de salidas es responsabilidad del integrador.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se indican.
- Licencia: Apache 2.0, que permite uso comercial con las obligaciones de atribucion y aviso de licencia habituales.
- Cuantizacion: INT4 y NVFP4 pueden introducir perdida de calidad respecto al modelo base; el repo ofrece variantes de vision y solo texto, por lo que conviene validar metricas propias antes de produccion.
- Compatibilidad: la model card avisa de que, hasta que el soporte nativo de Muse Glimmer 1.5 llegue a los motores upstream, es necesario seguir la guia temporal de inicio del modelo base.
- Tamano del repo: 197,9 GB, correspondiente a la suma de todos los checkpoints; descargar el repositorio completo requiere almacenamiento considerable.
- Formato ExecuTorch: los checkpoints estan vinculados al runtime `muse-inference` y a un backend concreto; no son intercambiables entre Metal, CUDA, ROCm y CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Guia temporal de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paquete muse-inference: https://github.com/meta-models/muse-inference#readme
