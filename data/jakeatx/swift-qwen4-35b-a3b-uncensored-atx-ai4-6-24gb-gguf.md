# jakeatx/Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB-GGUF es una cuantizacion GGUF de 4,6 bits por peso (formato propietario AmpInt+ o AI+) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un fine-tune "Heretic" sin censura del Swift-Qwen4-35B-A3B de UkisAI, a su vez un fine-tune de razonamiento conciso de Qwen4-35B-A3B. El paquete lo publica el usuario jakeatx y esta disenado especificamente para GPUs Ampere de consumo (RTX 3090 / 3090 Ti de 24 GB).

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35.896.231.808 parametros totales (unos 35,9 B) y aproximadamente 3 B activos por token (denominacion A3B), e incluye una cabeza de decodificacion especulativa MTP (multi-token prediction) integrada en los propios pesos. La cuantizacion AI4.6 reduce el fichero principal a 20,44 GB (19,04 GiB), de modo que tronco y cabeza MTP caben en una unica RTX 3090 con margen para contexto profundo usando cache KV de 4 bits SJ-KVaRN.

Su relevancia radica en que permite ejecutar localmente un MoE de ~36 B con capacidad multimodal (image-text-to-text) en hardware de consumo, sin censura en el modo de razonamiento (0/50 rechazos de thinking segun la model card del autor base) y manteniendo 91,87 % en HumanEval. La contrapartida principal es que requiere llamAmpere v0.8.2.2 o superior: no carga en llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida (attention + linear-attention), hiper-conexiones residuales y cabeza MTP integrada; torre de vision compatible con Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 (~35,9 B) |
| Parametros activos | ~3 B (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | AI4.6 (AmpInt+, 4,6 bpw) en proyecciones sensibles (AI6.5NL y 4-bit AmpInt+), expertos MoE en 4-bit y 5-bit AmpInt+, shared experts/embeddings/routers en Q8_0, norms en F32; tabla N-gram externa en q8_0, q5_1 o iq4_nl |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion hibrida: combina mecanismos de atencion clasica y linear-attention, e incorpora hiper-conexiones residuales y una cabeza MTP (multi-token prediction) que actua como borrador para decodificacion especulativa. Dispone ademas de una tabla de embeddings N-gram por capa de ~20 B de parametros (PLE, per-layer embeddings) que se mantiene externa al GGUF principal y se comparte entre todos los niveles de Qwen4-35B-A3B; su verificacion byte a byte confirma identidad con la del modelo original.

Sobre esa base, UkisAI aplico un fine-tune de "concise thinking" (Swift) y OS-Software una edicion "Heretic" sin censura que, segun su model card, elimina los rechazos en modo thinking (0/50) sin degradar HumanEval (91,87 %). La cuantizacion de jakeatx conserva intactas las 40 capas de expertos MoE enrutados y los 31 tensores MTP, y cuantiza fielmente las 44 ediciones de proyecciones densas introducidas por Heretic. Los expertos enrutados se calibraron con cuantizacion Hessiana por experto en 4 y 5 bits, sin tensores de 3 bits. Para vision se reutiliza la torre de Qwen4-35B-A3B (mmproj BF16) sin cambios.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Razonamiento en modo "thinking" conciso (fine-tune Swift) con etiquetas think.
- Generacion de codigo: 91,87 % en HumanEval segun la model card del autor base.
- Capacidad multimodal image-text-to-text mediante la torre de vision Qwen4-35B-A3B (mmproj BF16), con soporte de imagenes y video segun la model card.
- Decodificacion especulativa nativa con cabeza MTP integrada en el GGUF.
- Modo sin censura ("Heretic") orientado a reducir rechazos en razonamiento.
- Compatibilidad con API OpenAI del servidor llama-server (endpoints_compatible).
- Soporte de cache KV cuantizada de 4 bits (SJ-KVaRN) en llamAmpere.
- Soporte de streaming de la tabla N-gram externa desde NVMe sin consumir VRAM.
- No se documenta explicitamente tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente local en estacion de trabajo con una RTX 3090: el modelo cabe integro en 24 GB (20,44 GB de pesos) con contexto amplio gracias a cache KV de 4 bits, lo que permite uso conversacional privado sin dependencia de la nube.
- Generacion de codigo en pipelines de desarrollo: el 91,87 % en HumanEval y la decodificacion especulativa MTP reducen latencia en tareas de autocompletado y refactorizacion sobre llama-server con API compatible con OpenAI.
- Analisis de imagenes y video en local: con el mmproj BF16 de Qwen4-35B-A3B se pueden describir capturas, diagramas o fotogramas sin enviar datos a terceros.
- Servicio multi-usuario en 2x RTX 3090 en modo Replica: la model card indica que el modelo puede replicarse para atender varias sesiones concurrentes, aprovechando que los expertos activos son solo ~3 B por token.
- Investigacion sobre alineacion y censura: la variante Heretic permite estudiar el comportamiento de un MoE grande sin rechazos en thinking, comparandolo con el modelo base sin modificar.
- Evaluacion de cuantizaciones de bajo bit: la combinacion AI6.5NL/AmpInt+ con cuantizacion Hessiana por experto sirve para medir perdida de calidad frente a BF16 en tareas de codigo y prosa.
- Despliegue en entornos sin GPU de datacenter: al requerir solo Ampere consumer, encaja en laboratorios o estudios pequenos con presupuesto de hardware limitado.

## Benchmarks y rendimiento

| Metrica | Valor | Fuente |
|---|---|---|
| HumanEval | 91,87 % | Model card de OS-Software (autor base Heretic) |
| Rechazos en thinking | 0/50 | Model card de OS-Software (autor base Heretic) |
| Perdida de perplejidad en prosa (vector de decensoring runtime) | 76 % menor que edicion de pesos | Model card de jakeatx (variante no uncensored) |

La model card menciona un benchmark ABBA de 6 semillas en una RTX 3090 a 300 W con cache KV SJ-KVaRN de 4 bits y borrador MTP, pero el texto aparece truncado en la informacion proporcionada y no se incluyen cifras de velocidad. No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,44 GB (19,04 GiB) de pesos principales; el modelo esta disenado para caber en 24 GB con cache KV de 4 bits SJ-KVaRN.
- GPU recomendadas: 1x RTX 3090 o 3090 Ti (24 GB) para uso individual; 2x RTX 3090 en modo Replica para servicio multi-usuario. El formato AmpInt+ esta optimizado para Ampere (RTX 30-series).
- Cabe en GPU de consumo: si, especificamente en RTX 3090 y 3090 Ti; no se garantiza en GPUs con menos VRAM.
- Tabla N-gram externa: 21,76 GB (q8_0, por defecto), 15,36 GB (q5_1) o 11,52 GB (iq4_nl); por defecto se transmite bajo demanda desde NVMe sin consumir VRAM.
- Torre de vision opcional: mmproj-Qwen4-35B-A3B-BF16.gguf (tamano no disponible en la informacion).
- Opciones de despliegue: llama-server de llamAmpere v0.8.2.2 o superior, en Linux y Windows, con API compatible con OpenAI en http://127.0.0.1:8080. No es compatible con llama.cpp estandar, ni se documenta soporte en vLLM, Ollama o TGI.
- Muestreo recomendado: temperature=1.0, top_p=0.95, top_k=20.
- Latencia y throughput: no disponibles (benchmark ABBA mencionado pero truncado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB (este) | ~35,9 B totales, ~3 B activos | No disponible | HumanEval 91,87 %; 0/50 rechazos thinking | Apache-2.0 | GGUF en HF, requiere llamAmpere |
| Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF | ~35,9 B totales, ~3 B activos | No disponible | No disponible | Apache-2.0 | GGUF en HF, version sin uncensoring |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | ~35,9 B totales, ~3 B activos | No disponible | HumanEval 91,87 %; 0/50 rechazos thinking | Apache-2.0 | Pesos originales en HF (formato no especificado) |
| Qwen/Qwen4-35B-A3B | ~35,9 B totales, ~3 B activos | No disponible | No disponible | No disponible | Modelo base en HF |

No se dispone de datos de contexto ni de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere llamAmpere v0.8.2.2 o superior; no carga en llama.cpp estandar ni, presumiblemente, en otros runtimes GGUF no adaptados al formato AmpInt+.
- La variante Heretic elimina deliberadamente la censura: puede producir contenido sensible, ofensivo o no apto para entornos de produccion sin moderacion adicional.
- El modelo base es un fine-tune de terceros (UkisAI y OS-Software) sobre Qwen4-35B-A3B; el autor de este repo solo aporta la conversion y cuantizacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados se limitan a HumanEval y rechazos en thinking.
- Idiomas soportados no documentados.
- La tabla N-gram externa es obligatoria y anade entre 11,5 y 21,8 GB de almacenamiento; sin ella el modelo no funciona correctamente.
- El benchmark de velocidad en RTX 3090 aparece truncado en la informacion proporcionada, por lo que no se pueden dar cifras de throughput.
- Licencia Apache-2.0 declarada en el repo y en la model card, pero el enlace de licencia apunta al repositorio de ukisai/Swift-Qwen4-35B-A3B; conviene verificar la cadena de licencias de los modelos base antes de uso comercial.
- La cuantizacion a 4,6 bits puede introducir degradaciones no medidas frente al modelo original en tareas distintas de codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB-GGUF
- Modelo base (Heretic): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo Swift original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Sitio de UkisAI: https://ukisai.com
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin uncensoring: https://huggingface.co/jakeatx/Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Tabla N-gram y mmproj (companions): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
