# ahrazzle/silimistral-24b-v2

## Resumen

SiliMistral Devstral-24B v2 es una copia cuantizada del modelo Mistral Devstral-Small-2-24B-Instruct-2512, publicado por el usuario ahrazzle en Hugging Face. Se trata de un modelo de generacion de texto de 24.000 millones de parametros de tipo denso, empaquetado en un unico archivo binario propietario con formato `.slqw v5` de 6,9560 GiB, disenado para ejecutarse en un entorno de 8 GiB de VRAM y 31 GiB de RAM de sistema. La motivacion principal es permitir el uso de un modelo de clase 24B en GPUs de gama consumer con poca memoria.

El modelo deriva del checkpoint `mistralai/Devstral-Small-2-24B-Instruct-2512` (commit `d9ff3a2e073c5593f4d4fef4513eb067e862839f`) y conserva la licencia Apache 2.0 del original. La cuantizacion emplea codecs especificos por tipo de capa: atencion a 4,125 bits por peso con `E8_H64`, capas MLP a 2,125 bits por peso con `D4_SHIFT256_H64`, embeddings en `MXFP8_G32` y 361 tensores pequenos en `FP32_RAW` sin comprimir. Se han eliminado los 222 tensores de vision y proyector multimodal, por lo que el modelo es exclusivamente de texto.

Es relevante porque propone una via alternativa a las cuantizaciones habituales (GGUF, AWQ, GPTQ) para reducir un modelo de 24B a menos de 7 GiB, aunque con un coste de precision medido en un SQNR minimo de 9,5871 dB. El rendimiento real, la perplejidad y el comportamiento en GPU de 8 GiB no estan verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 40 capas, GQA y SwiGLU (heredada de Devstral-Small-2-24B) |
| Parametros totales | 24B (clase del modelo base; no se indica cifra exacta en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16384 tokens (no verificado) |
| Tipos de cuantizacion | `.slqw v5`: `E8_H64` (4,125 bpw), `D4_SHIFT256_H64` (2,125 bpw), `MXFP8_G32` (8,25 bpw), `FP32_RAW` (sin comprimir), `D4_4D4STAR_H64` (1,5625 bpw, referenciado) |
| Idiomas soportados | No disponible (no se especifica en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo binario unico `.slqw` v5 (`silimistral_24b_v2.slqw`, 7.468.934.848 bytes) |
| Tamano del archivo | 6,9560 GiB |
| Geometria del header | 40 capas / 5120 hidden / 131072 vocab |
| Tensores empaquetados / eliminados | 643 empaquetados / 222 eliminados (vision, multimodal_projector) |
| Libreria | custom-cuda |
| SHA-256 del archivo | `375b70de84575539143c5a628be92010ff007b725e19d5ee76bfe9898bf7688f` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Devstral-Small-2-24B-Instruct-2512: un transformer denso de 40 capas con atencion GQA (Grouped Query Attention) y bloques SwiGLU, con un vocabulario de 131.072 tokens y dimension oculta de 5120. No se trata de un modelo MoE. El proceso de este repositorio no es un entrenamiento nuevo, sino un reempaquetado y cuantizacion de los pesos originales.

La cuantizacion usa codecs distintos segun la sensibilidad de la capa. Las proyecciones de atencion se almacenan con `E8_H64` a 4,125 bits por peso (33 bytes por cada 64 pesos), las proyecciones MLP con `D4_SHIFT256_H64` a 2,125 bits por peso (17 bytes por cada 64 pesos), la tabla de embeddings con `MXFP8_G32` (punto flotante de 8 bits con una escala compartida cada 32 valores) y 361 tensores pequenos, como layer norms, se conservan en `FP32_RAW` sin compresion. Los codecs `E8` y `D4` redondean grupos de valores a reticulos E8 y D4 respectivamente, almacenando el indice del punto de reticula elegido mas un byte de escala. El empaquetado se realizo en una GPU en la nube y las comprobaciones de SQNR se hicieron en CPU.

No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. El modelo base, Devstral-Small-2-24B, esta orientado por Mistral a tareas de codigo y agentes, pero la model card de esta cuantizacion no detalla esos datos.

## Capacidades

- Generacion de texto en modo instruccion, heredada del modelo base Devstral-Small-2-24B-Instruct.
- Razonamiento y generacion de codigo, dado el origen del checkpoint base (Devstral esta disenado para tareas de ingenieria de software y agentes).
- Capacidades de agente y razonamiento multi-paso presumiblemente heredadas del modelo base, aunque no verificadas en la cuantizacion.
- Soporte de tool calling / function calling presumiblemente heredado del modelo base, no verificado.
- Capacidades multilingues: no disponible; la model card no especifica idiomas.
- Vision: eliminada explicitamente (222 tensores de vision y proyector multimodal descartados). El modelo es solo texto.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local con GPU de 8 GiB: el modelo cabe en una GPU consumer con 8 GiB de VRAM, permitiendo autocompletado, generacion de funciones y refactorizacion sin depender de servicios en la nube, siempre que se disponga del runtime CUDA que entienda `.slqw`.
- Agentes de programacion en entornos con memoria limitada: si las capacidades de agente del modelo base se conservan, podria usarse para tareas multi-paso de edicion de codigo en portatiles o estaciones con GPU modesta, manteniendo 31 GiB de RAM de sistema como requisito adicional.
- Prototipado de pipelines de generacion de texto: util para desarrolladores que quieran probar un modelo de clase 24B en hardware restrictivo antes de decidir si invertir en GPUs mayores o en cuantizaciones mas estandar.
- Educacion e investigacion: permite estudiar el efecto de cuantizaciones alternativas (reticulos E8/D4) frente a formatos convencionales, comparando el SQNR reportado con la calidad percibida en tareas reales.
- Despliegue en entornos air-gapped: al ser un unico archivo binario con SHA-256 verificable y `SHA256SUMS`, encaja en escenarios con requisitos de integridad y sin acceso a red, siempre que se copie el repositorio completo junto al binario.
- Evaluacion comparativa de codecs de cuantizacion: investigadores pueden usar el archivo para medir perplejidad, latencia y calidad frente a GGUF Q4 o similares del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el SQNR de dequantizacion zero-shot:

| Metrica | Valor |
|---|---|
| SQNR minimo (todos los codecs activos) | 9,5871 dB (suelo calibrado >= 8,0 dB) |
| SQNR medio solo cuantizados | 19,7176 dB (suelo >= 14,00 dB) |
| SQNR minimo de `FP32_RAW` | 99,0000 dB (>= 60,0 dB) |
| SQNR medio global | 39,5382 dB |
| Valores no finitos | 0 |

No hay datos de MMLU, HumanEval, GSM8K ni de velocidad, energia o comportamiento real en GPU de 8 GiB. La model card indica explicitamente que la perplejidad, la precision, la velocidad y el comportamiento real en 8 GiB de VRAM estan sin verificar.

## Requisitos de hardware

- VRAM estimada: 8 GiB de VRAM como objetivo de diseno (el archivo pesa 6,9560 GiB).
- RAM de sistema: 31 GiB requeridos segun la model card.
- GPU recomendadas: no se especifica un modelo concreto; el autor menciona hardware Ampere de 8 GiB como objetivo pendiente de evaluacion en Stage-3. Por tanto, GPUs como RTX 3060 Ti, RTX 3070, RTX 4060 o RTX 4060 Ti de 8 GiB serian las candidatas naturales, aunque no estan verificadas.
- Cabe en GPU consumer: si, segun el diseno, en GPUs de 8 GiB, pero sin verificacion empirica.
- Opciones de despliegue: requiere un runtime CUDA que entienda el formato `.slqw` (libreria `custom-cuda`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Es necesario descargar el repositorio completo con `hf download` y verificar `SHA256SUMS`.
- Latencia y throughput: no registrados. La model card indica que la telemetria de energia y velocidad no se capturo (NVML ausente) y que el estado es `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliMistral Devstral-24B v2 | 24B (denso) | 16384 (no verificado) | `.slqw` v5 (6,9560 GiB) | Apache 2.0 | Hugging Face, runtime custom |
| Devstral-Small-2-24B-Instruct-2512 (base) | 24B (denso) | No disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face oficial de Mistral |
| Cuantizaciones GGUF Q4 del modelo base | 24B | Depende del runtime | GGUF | Apache 2.0 | Comunidad, llama.cpp/Ollama |
| Cuantizaciones AWQ/GPTQ del modelo base | 24B | Depende del runtime | safetensors cuantizados | Apache 2.0 | Comunidad, vLLM/TGI |

La comparativa se limita al mismo modelo base en distintos formatos, ya que no se dispone de datos de rendimiento de esta cuantizacion frente a alternativas. El principal diferencial de SiliMistral es el tamano reducido (6,9560 GiB) y el objetivo de 8 GiB de VRAM, a cambio de un runtime propietario y de precision no verificada.

## Limitaciones y advertencias

- Precision degradada: el SQNR minimo de dequantizacion es de 9,5871 dB, lo que indica perdida de precision significativa en algunas capas; no hay evaluacion de perplejidad ni de precision en tareas.
- Rendimiento no verificado: velocidad, latencia, comportamiento de la KV-cache y ajuste real en 8 GiB de VRAM no han sido medidos.
- Contexto no verificado: los 16384 tokens de contexto son un objetivo de diseno, no una capacidad confirmada.
- Vision eliminada: no soporta imagenes, video ni audio; los 222 tensores multimodales fueron descartados.
- Runtime propietario: requiere un runtime CUDA especifico para `.slqw`; no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita su portabilidad.
- Idiomas no documentados: no se especifica que idiomas soporta ni su calidad en castellano.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; agravado por la cuantizacion agresiva de las capas MLP a 2,125 bpw.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base conserva su propia licencia y avisos (`NOTICE_UPSTREAM_LICENSE.txt`), que deben respetarse.
- Telemetria de energia no capturada: no hay datos de consumo ni de tokens por julio.
- Repositorio de bajo uso: 87 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/silimistral-24b-v2
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Commit upstream fijado: `d9ff3a2e073c5593f4d4fef4513eb067e862839f`
- Recibo de SQNR Stage-2: `stage2_sqnr_receipt.json` (SHA-256 `bf96aa4288b8935d374d87307a56d6a9feb95c02f225b657575f952849d4a208`)
