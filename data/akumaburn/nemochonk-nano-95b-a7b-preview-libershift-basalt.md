# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt es un paquete de pesos cuantizados publicado por el usuario akumaburn para el motor de inferencia Basalt, orientado a GPU NVIDIA Blackwell (sm_120 / sm_121: RTX serie 50 y DGX Spark). Deriva de `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`, una version "refusal-edited" (alineamiento de seguridad eliminado deliberadamente, etiquetada como abliterated/uncensored) del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral. Se trata por tanto de un artefacto de investigacion, no de un modelo listo para produccion.

El modelo es un Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos, segun indica el nombre del checkpoint (95B-A7B). El paquete Basalt contiene en un unico fichero de 59,2 GB los pesos, el tokenizador, la plantilla de chat, una torre de vision (pipeline image-text-to-text) y un drafter MTP para decodificacion especulativa. La cuantizacion conserva los 512 expertos enrutados por capa en MXFP4 (formato nativo del modelo fuente, con entrenamiento quantization-aware) y convierte el resto a MXFP8, con una perdida de perplejidad declarada de +0,7% frente a la release sin perdida.

Su relevancia es doble: por un lado ilustra una tecnica de cuantizacion que evita recuantizar pesos ya en 4 bits; por otro, el modelo eliminado de refusals permite investigar el comportamiento de modelos sin filtros de seguridad, con metricas propias (Hard Refusal Index) publicadas por el autor. La licencia es `mistral-5-ecosystem-open-weight` (no comercial sin condiciones), etiquetada como research-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Mistral; incluye torre de vision y capa MTP para decodificacion especulativa |
| Parametros totales | 95.000 millones (segun nombre del checkpoint) |
| Parametros activos | ~7.000 millones (A7B, segun nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, 512 por capa) + MXFP8 (resto); fichero unico `.basalt` |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight` (etiqueta `other`, `research-only`) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); existe tambien una release GGUF MACaQ-R del mismo autor |
| Tamano del repositorio | 118,4 GB |
| Tamano del pack MXFP4 | 59,2 GB |
| Motor de inferencia | Basalt v0.9.0-27-g314e7dc0f |
| Modalidades | Texto e imagen (pipeline image-text-to-text) |
| Fecha de creacion | 2026-12-20 |
| Descargas / likes | 1.258 / 1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de Mistral, con 512 expertos enrutados por capa. El modelo fuente `NemoChonk-Nano-95B-A7B-Preview` fue entrenado con quantization-aware training en MXFP4 para los expertos, de modo que el paquete Basalt copia esos bloques sin cambios y solo convierte a MXFP8 el resto de pesos que originalmente estaban en BF16. Esta decision evita la perdida de precision que supondria recuantizar a NVFP4 pesos que ya estan en 4 bits. El paquete incluye ademas una torre de vision que se activa con `--vision dynamic` y una capa MTP (multi-token prediction) que actua como drafter especulativo: el modelo principal verifica cada token propuesto, por lo que la decodificacion especulativa afecta a la velocidad pero no a la salida.

El modelo deriva de una edicion "LiberShift" que elimina deliberadamente el alineamiento de seguridad (abliterated). No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni los datos del procedimiento de ablacion de refusals. El autor mide la fidelidad de la cuantizacion con `tools/ppl_gate.py` sobre WikiText-2 (20 chunks de 512 tokens, 5.100 posiciones puntuadas): KL de 0,0239 frente a la release sin perdida, perplejidad +0,7% y coincidencia top-1 del 93,9%.

## Capacidades

- Generacion de texto, razonamiento y codigo; el autor reporta respuestas correctas al puzzle del bat y la pelota ($0,05).
- Entrada de imagenes (image-text-to-text) mediante la torre de vision integrada, activable con `--vision dynamic`; el autor verifico la descripcion correcta de un cuadrado rojo y un circulo azul.
- Modo de razonamiento obligatorio: el modelo siempre razona antes de responder, con `reasoning_effort` en `low`, `high` o `max`; no existe opcion de desactivarlo.
- Decodificacion especulativa con drafter MTP (321 de 440 tokens redactados aceptados en la prueba del autor); desactivable con `--spec 0`.
- API compatible con OpenAI y Anthropic en el servidor Basalt (por defecto en `127.0.0.1:8080`).
- Capacidades multilingues: no hay informacion disponible sobre idiomas soportados.
- Tool calling, function calling y uso en agentes: no hay informacion disponible en la model card.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve para estudiar como cambia el comportamiento de un MoE de 95B cuando se eliminan los refusals, comparando los resultados del Hard Refusal Index con la release original.
- Evaluacion de tecnicas de cuantizacion: permite analizar la fidelidad de MXFP4/MXFP8 frente a BF16 sobre un modelo con expertos entrenados en quantization-aware, usando la metrica KL y la perplejidad sobre WikiText-2 publicadas por el autor.
- Despliegue en hardware de consumo con memoria de sistema: con `--vision dynamic` o sin el, el motor mantiene en RAM los expertos que no caben en VRAM, lo que permite ejecutar el pack en una RTX 5080 Laptop de 16 GB con unos 125 GB de RAM.
- Generacion de codigo en local: el autor mide 99,9 tok/s en listas de codigo con un usuario y 199,6 tok/s con 16 usuarios en su configuracion de prueba, lo que lo hace viable para asistencia de codigo en estaciones de trabajo Blackwell.
- Procesamiento de documentos largos con vision: la combinacion de prefill rapido (5.602 tok/s con prompts de 9.903 tokens) y torre de vision permite analizar imagenes junto a prompts extensos antes del primer token.
- Servicios multi-usuario autoalojados: el paquete se integra como servidor compatible con OpenAI/Anthropic, lo que facilita conectar clientes existentes en un entorno de laboratorio.
- Estudio de decodificacion especulativa MTP: el modelo expone un drafter que puede activarse o desactivarse (`--spec 0`) para medir el impacto en throughput sin cambios en la salida.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son de calidad de cuantizacion y de rendimiento de inferencia, medidos por el autor en una RTX 5080 Laptop (16 GB, sm_120) con 125 GB de RAM.

| Metrica | Valor |
|---|---|
| KL vs release sin perdida | 0,0239 |
| Perplejidad vs release sin perdida | +0,7% |
| Coincidencia top-1 | 93,9% |
| Tokens redactados aceptados (MTP) | 321 de 440 |
| Decode, usuario unico | 134 tok/s |

| Throughput de salida (tok/s) | 1 usuario | 4 usuarios | 16 usuarios |
|---|---|---|---|
| Listas | 184,5 | 325,4 | 538,7 |
| Codigo | 99,9 | 147,2 | 199,6 |
| Prosa | 88,5 | 127,8 | 181,2 |

| Prefill (tok/s) | Prompt de 2.732 tokens | Prompt de 9.903 tokens |
|---|---|---|
| Prompt unico | 2.963 | 5.602 |
| 4 prompts a la vez | 2.889 | 5.042 |

No se han publicado resultados de benchmarks en la informacion disponible en cuanto a tareas de razonamiento o codigo estandarizadas.

## Requisitos de hardware

- VRAM: el pack MXFP4 ocupa 59,2 GB; el autor indica que una tarjeta de 16 GB puede ejecutarlo si se dispone de unos 48 GB de RAM de sistema para los expertos que no caben en VRAM.
- GPU probada: NVIDIA RTX 5080 Laptop (16 GB, sm_120). El motor Basalt es especifico de NVIDIA Blackwell (sm_120 / sm_121: RTX serie 50 y DGX Spark), por lo que no funciona en Ampere, Ada ni H100/A100.
- En consumer GPU: cabe en RTX serie 50 con memoria del sistema suficiente; una tarjeta de escritorio Blackwell con mas VRAM sera mas rapida, segun el autor.
- Despliegue: unicamente con el motor Basalt (compilado desde su repositorio). No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI; el autor menciona una release GGUF MACaQ-R separada, pero el pack `.basalt` no es un GGUF.
- Latencia y throughput: 134 tok/s de decode con un usuario; prefill de 2.963 tok/s (2.732 tokens) y 5.602 tok/s (9.903 tokens), medidos en el hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt (este modelo) | 95B totales / ~7B activos | no disponible | MXFP4 + MXFP8 en `.basalt` (59,2 GB) | `mistral-5-ecosystem-open-weight`, research-only | Requiere motor Basalt y GPU Blackwell |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF | 95B / ~7B activos | no disponible | GGUF | no disponible en la informacion proporcionada | Release GGUF del mismo autor y modelo base |
| NemoChonk-Nano-95B-A7B-Preview (Mistral, original) | 95B / ~7B activos | no disponible | no disponible | no disponible en la informacion proporcionada | Modelo fuente con alineamiento de seguridad intacto |

No hay informacion disponible sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad se ha eliminado de forma deliberada: el modelo intentara cumplir con peticiones daninas, ilegales o poco eticas que el modelo fuente rechaza, sin moderacion de contenido. El autor lo etiqueta como artefacto de investigacion, sin garantia ni responsabilidad.
- Riesgo de alucinacion: no hay datos especificos, pero el modo de razonamiento obligatorio y el comportamiento de un modelo sin refusals agravan la necesidad de supervision humana en cualquier uso.
- La licencia `mistral-5-ecosystem-open-weight` es de tipo "other" y la etiqueta `research-only` indica restricciones para uso comercial; debe revisarse `LICENSE.md` antes de cualquier despliegue.
- El modelo solo se ejecuta en el motor Basalt y en GPU NVIDIA Blackwell; no hay ruta de despliegue estandar (vLLM, llama.cpp, Ollama, TGI) para este pack `.basalt`.
- Longitud de contexto e idiomas soportados no estan documentados; el rendimiento en espanol no puede inferirse de la informacion disponible.
- Las metricas de rendimiento se midieron en una RTX 5080 Laptop con 125 GB de RAM y con parte de los expertos en memoria del sistema; no son extrapolables a otro hardware.
- Las metricas de refusals publicadas (Hard Refusal Index) solo son comparables entre versiones con la misma metodologia; las versiones anteriores basadas en clasificador no lo son.
- El prefill se midio sobre el paquete de la primera release, con el mismo layout, pero los valores de los pesos difieren.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Release GGUF MACaQ-R: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Infografia del modelo: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt/resolve/main/infographic.png
