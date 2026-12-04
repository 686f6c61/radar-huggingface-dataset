# ebowwa/ardy

## Resumen

ARDY (Autoregressive Diffusion with Hybrid Representation for Interactive Human Motion Generation) es un modelo de generacion de movimiento humano desarrollado por NVIDIA Labs (grupo SIL), redistribuido en este repositorio por el usuario ebowwa. Resuelve el problema de generar secuencias de movimiento humano coherentes y controlables a partir de condicionamiento textual, con capacidad de interaccion en tiempo real. La arquitectura combina difusion autorregresiva con una representacion hibrida del movimiento, e incorpora un tokenizador de movimiento propio junto con un denoiser que puede exportarse a formatos ligeros.

Este repositorio concreto no contiene un modelo de lenguaje, sino una coleccion de artefactos de despliegue: los checkpoints de movimiento originales en safetensors (ARDY-G1-RP y ARDY-Core-RP), exportaciones a ncnn del denoiser para experimentos en edge y GPU, evidencia de un estudio de cuantizacion int8 y el encoder de texto LLM2Vec construido localmente sobre Meta-Llama-3-8B-Instruct. Es relevante para investigadores que quieran evaluar el coste de cuantizacion del denoiser o desplegar generacion de movimiento en hardware limitado.

Los dos checkpoints cubren esqueletos distintos: ARDY-G1-RP usa el esqueleto del robot humanoide Unitree G1 de 34 articulaciones a 25 fps con horizonte de generacion de 52, mientras que ARDY-Core-RP opera a 20 fps con horizonte de 40. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es la NVIDIA Open Model License Agreement, con la salvedad de que el encoder de texto queda bajo la Meta Llama 3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion autorregresiva con representacion hibrida (ARDY); denoiser exportable a ncnn |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (horizonte de generacion de 52 frames en G1-RP y 40 en Core-RP) |
| Tipos de cuantizacion | int8, int8 weight-only, int4 weight-only (encoder); estudio int8 del denoiser con primeros K=2 pasos en fp32 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License Agreement (modelos de movimiento); Meta Llama 3 Community License (encoder LLM2Vec) |
| Formato de pesos | safetensors (checkpoints originales), ncnn (.ncnn.bin, .ncnn.param), ONNX Runtime (evidencia de calibracion) |

## Arquitectura y entrenamiento

ARDY emplea difusion autorregresiva sobre una representacion hibrida del movimiento humano. El pipeline se compone de un tokenizador de movimiento especifico, un denoiser condicionado por texto y estadisticas de normalizacion incluidas en cada checkpoint. El condicionamiento textual se realiza mediante un encoder LLM2Vec construido sobre Meta-Llama-3-8B-Instruct, con un adaptador supervisado y un build MNTP fusionado; las embeddings de referencia en bf16 se usan como puerta de fidelidad en la cuantizacion.

El repositorio incluye exportaciones del denoiser interno via pnnx a ncnn, en variantes batch-1 y batch-3. El conjunto G1 incorpora ademas variantes con soporte de restricciones junto a las puramente textuales. El estudio de cuantizacion documenta que la cuantizacion int8 ingenua degrada la calidad del denoiser (no solo un desfase de fase), mientras que mantener los primeros K=2 pasos de denoising en fp32 supera todas las puertas estrictas de calidad en el barrido realizado. Tambien se probo y descarto un ajuste de calibracion DC por semilla como resultado negativo. No se dispone de datos sobre numero de tokens de entrenamiento ni composicion del dataset.

## Capacidades

- Generacion de movimiento humano condicionado por texto mediante difusion autorregresiva.
- Soporte de dos esqueletos: Unitree G1 de 34 articulaciones (25 fps, horizonte 52) y esqueleto Core (20 fps, horizonte 40).
- Generacion interactiva con horizonte corto, adecuada para bucles de control en tiempo real.
- Variantes del denoiser con soporte de restricciones (con constraint-capable) en el conjunto G1.
- Exportacion a ncnn para despliegue en edge y GPU, con variantes batch-1 y batch-3.
- Cuantizacion del encoder de texto en int8, int8 weight-only e int4 weight-only aplicada en tiempo de carga.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Animacion de personajes en videojuegos: el checkpoint G1-RP a 25 fps con horizonte 52 permite generar secuencias de movimiento condicionadas por texto para esqueletos de 34 articulaciones, integrándose en motores que consuman clips cortos.
- Control de robots humanoides: el esqueleto Unitree G1 de 34 articulaciones hace que el checkpoint sea directamente aplicable a politicas de movimiento para dicho robot, con las variantes constraint-capable para imponer restricciones fisicas.
- Investigacion en cuantizacion de modelos generativos: la evidencia incluida (calibracion ONNX Runtime, barrido hibrido fp32/int8, estudio de semilla 99) sirve como referencia reproducible para estudiar el impacto de int8 en denoisers de difusion.
- Despliegue en hardware de bajo consumo: las exportaciones ncnn con variantes batch-1 permiten ejecutar el denoiser en dispositivos edge o GPUs integradas, incluido el objetivo BC-250 Vulkan mencionado.
- Generacion de datos sinteticos de movimiento: el modelo puede producir trayectorias de movimiento para aumentar datasets de entrenamiento en robotica o animacion, con estadisticas de normalizacion incluidas para mantener la coherencia.
- Prototipado de interfaces texto-a-movimiento: el encoder LLM2Vec sobre Llama-3-8B permite condicionar por lenguaje natural en ingles (idioma del encoder), util para demos interactivas de generacion de movimiento.
- Evaluacion de pipelines de exportacion pnnx a ncnn: los metadatos de exportacion y las variantes batch permiten comparar latencia y fidelidad entre el checkpoint original en safetensors y la version ncnn.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye evidencia cualitativa de cuantizacion (puertas de calidad estrictas superadas con K=2 pasos en fp32, degradacion con int8 ingenuo), pero sin cifras de MMLU, HumanEval, GSM8K ni metricas de fidelidad de movimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del denoiser no se especifica en la informacion.
- GPU recomendadas: no disponible; el repositorio menciona un objetivo BC-250 Vulkan para las exportaciones ncnn, lo que sugiere despliegue en GPUs integradas o de gama baja.
- Cabe en consumer GPU: no confirmado; las variantes ncnn batch-1 estan pensadas para edge/GPU, pero no se aportan cifras de memoria.
- Opciones de despliegue: ncnn (via exportacion pnnx), ONNX Runtime (evidencia de calibracion), safetensors para el checkpoint original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion de movimiento humano con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio es una redistribucion de artefactos de NVIDIA con 0 descargas y 0 likes; no hay validacion de la comunidad ni garantia de mantenimiento.
- La licencia NVIDIA Open Model License Agreement impone condiciones para uso comercial que deben revisarse antes de produccion; el encoder LLM2Vec queda bajo la Meta Llama 3 Community License, con obligaciones adicionales.
- El estudio de cuantizacion indica que int8 ingenuo degrada la calidad del denoiser; solo la estrategia hibrida con K=2 pasos en fp32 supero las puertas de calidad, lo que limita el ahorro real de la cuantizacion.
- El ajuste de calibracion DC por semilla se cerro como resultado negativo, por lo que no debe esperarse que compense la degradacion.
- No se documentan idiomas soportados; el encoder subyacente es Llama-3-8B-Instruct, orientado principalmente al ingles.
- No hay datos de sesgos, tasas de alucinacion ni limitaciones de contexto mas alla del horizonte de generacion (52 o 40 frames).
- Al ser un modelo de movimiento y no de lenguaje, no aplican metricas de razonamiento o codigo; su evaluacion debe hacerse con metricas de fidelidad de movimiento no incluidas aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ebowwa/ardy
- Pagina del proyecto ARDY (NVIDIA): https://research.nvidia.com/labs/sil/projects/ardy/
- Codigo upstream: https://github.com/nv-tlabs/ardy
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
