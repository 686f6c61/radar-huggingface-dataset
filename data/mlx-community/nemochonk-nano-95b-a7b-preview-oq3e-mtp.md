# mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantizacion mixta en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicado por la comunidad mlx-community. Se trata de un modelo de mezcla de expertos (MoE) con 95,2B de parametros totales y 6,7B activos por token, disenado para inferencia en hardware Apple Silicon mediante el framework MLX.

El checkpoint combina capas de atencion lineal con compuerta (gated linear attention) y atencion multi-query dispersa, enruta 512 expertos por capa MoE y acepta entradas de texto e imagen (pipeline image-text-to-text). Incluye el modelo de lenguaje, el codificador de vision y una cabeza de prediccion multi-token (MTP), lo que permite decodificacion especulativa.

La cuantizacion oQ3e reduce el peso efectivo a 3,992 bits por parametro (46,548 GiB de almacenamiento para 100,162B de pesos logicos), lo que hace viable ejecutar un modelo de ~95B en equipos con memoria unificada de gama alta. Requiere oMLX v0.8.6 o superior, la primera version con soporte para Mistral 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: capas de atencion lineal con compuerta + atencion multi-query dispersa; 512 expertos por capa MoE; cabeza MTP |
| Parametros totales | 95,2B (modelo base); 100,162B de pesos logicos en el checkpoint cuantizado (incluye vision y MTP) |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e (mixta): affine 3-bit grupo 64, MXFP4 grupo 32, affine 8-bit grupo 64, BF16, FP32; media efectiva de 3,992 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95,2B de parametros totales y 6,7B activos. Combina capas de atencion lineal con compuerta y atencion multi-query dispersa, y enruta 512 expertos por cada capa MoE. El checkpoint incluye tres componentes: modelo de lenguaje (95,192B logicos, 41,748 GiB), codificador de vision (1,670B, 3,110 GiB) y cabeza MTP (3,300B, 1,690 GiB), lo que habilita decodificacion especulativa multi-token.

La cuantizacion oQ3e, realizada con oQ (oMLX), asigna 3 bits a los expertos enrutados y precision variable al resto de proyecciones segun su sensibilidad medida por capa. Cada grupo se redondea con una matriz de importancia (128 muestras) y los codigos de los expertos enrutados se refinan frente a activaciones de calibracion. La distribucion resultante es: 90,194B en affine 3-bit (3,50 bits/peso), 3,221B en MXFP4 (4,25), 4,997B en affine 8-bit (8,50) y 1,750B en BF16 (16,00). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Comprension de imagenes: entrada image-text-to-text mediante el codificador de vision incluido.
- Razonamiento y generacion de codigo: capacidades esperadas de un LLM de Mistral, aunque no se detallan en la informacion disponible.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo acepta texto e imagen y cabe en memoria unificada de equipos de gama alta (46,548 GiB de pesos), lo que permite desplegar un asistente conversacional con vision sin depender de la nube.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de capturas, diagramas o formularios combinando el codificador de vision con el modelo de lenguaje en una sola pasada.
- Generacion de codigo asistida en el editor: con 6,7B de parametros activos por token, la inferencia es mas rapida que la de un modelo denso de 95B, adecuada para autocompletado y explicacion de codigo en local.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP incluida permite acelerar la generacion en flujos multi-turno donde la latencia es critica.
- Evaluacion de modelos Mistral 5 en entornos de investigacion: el checkpoint cuantizado permite probar el comportamiento del modelo base con una huella de memoria reducida antes de invertir en el checkpoint original en BF16.
- Chat conversacional con contexto de imagen en aplicaciones de escritorio: integrable mediante oMLX v0.8.6 o superior en aplicaciones macOS que necesiten inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 46,548 GiB solo para los pesos del checkpoint (49,980 GB); hay que anadir la memoria del KV cache y de las activaciones, por lo que se recomienda al menos 64 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio, MacBook Pro de gama alta). No aplica a GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 64 GB o mas de memoria unificada; no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: oMLX v0.8.6 o superior (unica via documentada; versiones anteriores no pueden cargarlo). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp (este) | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | MLX safetensors, 3,992 bits/peso | Cuantizacion oQ3e, incluye vision y MTP |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (BF16 presumible) | Modelo base sin cuantizar; mayor huella de memoria |
| Otros modelos MoE de ~100B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere obligatoriamente oMLX v0.8.6 o superior; versiones anteriores fallan al cargar el checkpoint.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay versiones GGUF ni compatibilidad documentada con vLLM, llama.cpp u Ollama.
- La cuantizacion a 3 bits en los expertos enrutados puede degradar la precision frente al modelo base en BF16; no se han publicado benchmarks que cuantifiquen la perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md antes de uso comercial, ya que impone condiciones especificas del ecosistema Mistral 5.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM; los datos de almacenamiento del checkpoint (46,548 GiB) son la referencia fiable.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- oMLX (repositorio): https://github.com/jundot/omlx
- oMLX v0.8.6 (release): https://github.com/jundot/omlx/releases/latest
- PR de soporte Mistral 5 en oMLX: https://github.com/jundot/omlx/pull/6567
- Commit de oMLX usado para la cuantizacion: https://github.com/jundot/omlx/commit/89611ae6
