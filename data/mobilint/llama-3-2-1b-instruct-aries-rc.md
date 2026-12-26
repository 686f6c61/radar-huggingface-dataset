# mobilint/Llama-3.2-1B-Instruct-aries-rc

## Resumen

Llama-3.2-1B-Instruct-aries-rc es una compilación cuantizada del modelo meta-llama/Llama-3.2-1B-Instruct de Meta, publicada por Mobilint y empaquetada específicamente para ejecutarse en su NPU aries-rc. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue que incluye los pesos cuantizados (8 bits en pesos para todas las proyecciones) junto con los ficheros compilados y el runtime necesarios para la aceleradora de Mobilint.

El repositorio contiene el checkpoint cuantizado en `model.safetensors` (unos 1,05 GB) más un binario compilado `decoder.mxq` (unos 1,29 GB) que el runtime de Mobilint carga en la NPU. El modelo base cuenta con 1.200 millones de parámetros nominales y una ventana de contexto de 128.000 tokens en la versión original de Llama 3.2, aunque la compilación aries-rc limita `maxSequenceLength` a 1024 tokens por paso de compilación, con una caché máxima de 16.384 tokens.

Es relevante porque permite desplegar un LLM conversacional de 1B parámetros sobre un NPU de Mobilint sin需要使用 GPU, con soporte tanto desde `transformers-mblt` como desde `vllm-mblt`. La licencia es la `llama3.2` de Meta, que se mantiene intacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), compilado para NPU aries-rc |
| Parametros totales | 1.200 millones nominales (modelo base); 262.668.288 tensores de pesos en el repo hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base de Meta; 1024 en la compilación aries-rc (`maxSequenceLength`), caché máxima de 16.384 tokens |
| Tipos de cuantizacion | 8 bits en pesos, 8 o 16 bits en activaciones según proyección; formato propietario `.mxq` |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (heredada de Meta) |
| Formato de pesos | safetensors (`model.safetensors`) con runtime propietario (`decoder.mxq`, `HF_RUNTIME_MANIFEST.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 1B Instruct, un transformer decoder-only con atención causal, RMSNorm y capas MLP SwiGLU, entrenado por Meta. La instrucción se aplicó mediante las técnicas estándar de Llama 3.2 (SFT más alineamiento posterior), pero esta ficha no tiene información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset ni los métodos de preferencia utilizados en este repositorio, que es un derivado cuantizado y no un nuevo entrenamiento.

La aportación de Mobilint es la cuantización y compilación: todas las proyecciones (ffn.down, ffn.gate, ffn.up, head, key, output, query, router, value) usan 8 bits en pesos; las activaciones son de 8 bits para head, key, query, value y router, y de 16 bits para ffn.down, ffn.gate, ffn.up y output. No hay sobreescritura de bits por capa. Se ofrecen tres modos de núcleo (single, global4, global8) con tamaños de chunk de prefill de 128, 256 y 512 respectivamente; el valor por defecto es `global8`. La configuración del runtime usa batch size 1 y `maxCoreDataLength` de 256. La decodificación especulativa no está documentada.

## Capacidades

- Generación de texto conversacional en un único turno o múltiples turnos, típico de Llama 3.2 Instruct.
- Razonamiento básico y respuesta a instrucciones del usuario (modelo ajustado con RLHF/SFT en su versión original).
- Generación y completado de código (capacidad de la familia Llama 3.2 Instruct).
- Matemáticas a nivel básico y resolución de problemas cerrados.
- Soporte de tool calling heredado de Llama 3.2 Instruct (documentado en la model card original de Meta, no en esta ficha).
- Multilingüe según la familia Llama 3.2, aunque el repositorio no detalla idiomas concretos.
- Modo "think" / razonamiento extendido: no disponible en este modelo.
- Capacidades de visión: no, el modelo de entrada es text-only.

## Casos de uso

- Despliegue en borde con NPU Mobilint aries-rc: el modelo está compilado para ejecutarse sin GPU sobre silicio específico de Mobilint; es adecuado para dispositivos con restricciones de consumo y espacio.
- Asistentes conversacionales embebidos: contexto de hasta 1024 tokens por paso de compilación y caché de hasta 16.384 tokens permiten conversaciones de varias vueltas en un dispositivo local.
- Generación de código en herramientas locales: el modelo base responde a instrucciones de programación, integrándose en IDE o CLI siempre que la NPU tenga el runtime `transformers-mblt`.
- Prototipado rápido con vLLM en hardware Mobilint: mediante `vllm-mblt` se puede servir un endpoint compatible con la API de vLLM sobre una o varias NPU aries-rc.
- Automatización de tareas textuales en entornos industriales o de laboratorio: clasificación, resumen y extracción de información a partir de prompts, ejecutando en local sin conexión.
- Investigación en cuantización y compilación: al documentar bit widths por proyección y modos de núcleo, sirve como referencia para reproducir pipelines de cuantización en NPU.
- Evaluación de calidad post-cuantización: comparar salidas frente al modelo original permite medir la degradación introducida por la cuantización de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: NPU Mobilint aries-rc; no está soportado en GPU ni CPU.
- VRAM: no aplica; se dimensiona en memoria del NPU (pesos `.mxq` de ~1,29 GB más `model.safetensors` de ~1,05 GB; en total 2,3 GB de repo).
- GPU recomendadas: no disponible; el modelo no se ejecuta en GPU.
- ¿Cabe en consumer GPU? No, no está diseñado para GPU.
- Opciones de despliegue: `transformers-mblt` (con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`) y `vllm-mblt` (servidor compatible con la API vLLM).
- Runtime necesario: qb Runtime y driver que soporten aries-rc; `transformers-mblt==0.8.0`.
- Batch size del runtime: 1.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Llama-3.2-1B-Instruct-aries-rc (este) | 1,2 B (8 bits cuantizado) | 1024 (base 128.000) | llama3.2 | NPU Mobilint aries-rc |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B (16 bits) | 128.000 | llama3.2 | GPU/CPU genérica |
| Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | GPU/CPU genérica |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.000 | Apache 2.0 | GPU/CPU genérica |

La diferencia clave frente a las alternativas es el hardware: este es un artefacto cerrado para una NPU concreta, mientras que los modelos base y sus pares se ejecutan en GPU o CPU con cuantización GGUF/AWQ. La licencia llama3.2 restringe el uso comercial de la familia (ver limitaciones).

## Limitaciones y advertencias

- El modelo solo se ejecuta en NPU aries-rc; no es portable a GPU ni CPU. Intentar usarlo con `transformers` estándar o `llama.cpp` fallará.
- Requiere `trust_remote_code=True` en `transformers-mblt`, lo que implica ejecutar código del autor; revisar el consentimiento en entornos de producción.
- La licencia `llama3.2` de Meta impone restricciones al uso comercial (cláusula de 700 millones de usuarios activos mensuales, obligación de atribución y política de uso aceptable).
- La cuantización de 8 bits introduce degradación de calidad frente al modelo original; no hay benchmarks publicados en esta ficha que cuantifiquen dicha pérdida.
- Contexto efectivo limitado a 1024 tokens por paso de compilación (`maxSequenceLength`), aunque la caché soporte hasta 16.384 tokens; consultas más largas pueden truncarse o requerir recompilación.
- Batch size 1 en runtime: no es adecuado para alto throughput sin apilar instancias mencionadas en el repositorio.
- El modelo base Llama 3.2 1B tiene riesgo conocido de alucinación y sesgos heredados del corpus de entrenamiento; no hay documentación específica de mitigación en este repositorio.
- Antes de desplegar, verificar compatibilidad de versión de firmware/driver con aries-rc; el repo fija `transformers-mblt==0.8.0`.
- No se documentan idiomas soportados explícitamente; el modelo base de Meta es multilingüe, pero el rendimiento real en lenguas no inglesas no está verificado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Llama-3.2-1B-Instruct-aries-rc
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Checkpoint upstream referenciado: `meta-llama/Llama-3.2-1B-Instruct@9213176726f574b556790deb65791e0c5aa438b6`
- Runtime pip: `transformers-mblt==0.8.0`, `vllm-mblt`
