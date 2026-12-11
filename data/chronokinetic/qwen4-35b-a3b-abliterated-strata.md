# CHRONOKINETIC/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario CHRONOKINETIC bajo el formato nativo `strata_v1.2`. Se trata de un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, al que se le anaden componentes de vision, prediccion multi-token (MTP) y una capa de embeddings n-gram por capa (PLE) de 20.5 mil millones de parametros. El modelo base es multimodal (image-text-to-text) y esta disenado para contexto largo y razonamiento.

La "abliteracion" consiste en la eliminacion selectiva de la direccion de rechazo en los pesos, lo que produce un modelo sin los filtros de seguridad habituales. En esta version concreta, el proceso se aplica mediante un transplante de tensores in-place sobre el checkpoint oficial `strata-engine/Qwen4-35B-A3B-Strata`: solo se modifican 52 tensores densos de escritura y 6.656 bloques `down_proj` de expertos enrutados (capas L8-L33), mientras que los 842 tensores restantes del tronco y los 3.584 expertos no objetivo permanecen byte a byte identicos al original.

El resultado es relevante para investigadores en red-teaming, evaluacion de sesgos y estudios de alineacion, ya que permite comparar el comportamiento del modelo con y sin la capa de rechazo manteniendo casi intacta la estructura del checkpoint. La licencia Apache 2.0 facilita su uso, aunque el propio autor advierte de que el formato nativo `.strata` presenta un prefill notablemente mas lento que GGUF en algunas plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, MTP y PLE (n-gram por capa) |
| Parametros totales | 20.480.395.008 (safetensors reportados); 35B nominales segun el autor |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | no disponible (el autor menciona soporte de 1M en la release GGUF) |
| Tipos de cuantizacion | Nativo FWHT-128: S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5; tiers GGUF UD-IQ2_XS a UD-Q8_K_XL |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (strata_v1.2); GGUF en releases complementarias |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos con enrutamiento disperso (aproximadamente 3B parametros activos sobre 35B totales), complementado con un modulo de vision para entrada image-text-to-text, un cabezal de prediccion multi-token (MTP) para decodificacion especulativa y una capa PLE de embeddings n-gram por capa de 20.5B parametros. El checkpoint del que parte esta publicado por `strata-engine` y reempaquetado en formato nativo `.strata`.

El proceso de abliteracion aplicado por CHRONOKINETIC es un transplante de tensores in-place bajo una receta bloqueada denominada `P3`. Solo se intervienen los 52 tensores densos de escritura y los 6.656 bloques `down_proj` de expertos enrutados de las capas L8 a L33. La modificacion se realiza desde BF16 sin perdida y se re-codifica en bloques FWHT-128 nativos, preservando byte a byte las escalas de suavizado WSP por experto. El resto del tronco (842 de 894 tensores) y los 3.584 expertos no objetivo quedan intactos. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento (etiquetas think) heredado del modelo base.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) gracias al modulo de vision.
- Capacidades de codigo y matematicas propias de la familia Qwen4.
- Prediccion multi-token (MTP) para acelerar la decodificacion especulativa.
- Soporte de contexto largo (el autor referencia 1M tokens en la release GGUF).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin censura: el modelo no aplica los filtros de rechazo del modelo original, lo que lo hace util para red-teaming y evaluacion de alineacion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar como responde un LLM sin capa de rechazo ante prompts adversarios, comparando directamente con el checkpoint oficial para aislar el efecto de la abliteracion.
- Investigacion en alineacion: al mantener 842 tensores y 3.584 expertos identicos al original, se puede analizar que circuitos concretos (escritores densos y `down_proj` de expertos en L8-L33) estan implicados en el comportamiento de rechazo.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que el modelo base rechazaria por sus filtros, en entornos controlados y con supervision humana.
- Analisis de documentos largos en ingles o chino: el contexto extendido y el modulo de vision permiten procesar informes con imagenes intercaladas en flujos de investigacion.
- Pruebas de robustez de pipelines de moderacion: usar el modelo como generador adversarial para validar clasificadores de contenido y sistemas de filtrado en produccion.
- Experimentacion con cuantizacion: los tiers GGUF (UD-IQ2_XS a UD-Q8_K_XL) permiten ejecutar el modelo en GPUs de consumo para prototipado e investigacion local.
- Evaluacion comparativa de formatos: util para medir el impacto del formato `.strata` frente a GGUF en latencia de prefill y throughput en distintas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 97.3 GB en formato nativo; en GGUF los tiers van desde IQ2_XS (adecuado para ~12-16 GB de VRAM segun el autor para codigo/razonamiento) hasta Q8_K_XL (proximo al tamano BF16).
- GPUs recomendadas: A100 80GB o H100 para el checkpoint completo en BF16; RTX 4090 (24 GB) viable con cuantizaciones IQ3/IQ4; GPUs de 12-16 GB con IQ2_S o IQ3_XXS.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF bajas (UD-IQ2_XS, UD-IQ3_XXS) en tarjetas de 12-24 GB.
- Opciones de despliegue: llama.cpp y modo GGUF de Strata (recomendado por el autor por el prefill mas rapido); el formato nativo `.strata` presenta prefill notablemente mas lento en algunas plataformas. vLLM, TGI u Ollama: no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo indica que el prefill nativo `.strata` es mas lento que GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 20.5B safetensors / 35B nominales | ~3B | no disponible (1M en GGUF) | Apache 2.0 | Abliterado, formato `.strata` nativo |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | Modelo original con filtros de seguridad |
| strata-engine/Qwen4-35B-A3B-Strata | 35B | ~3B | no disponible | Apache 2.0 | Reempaquetado oficial en `.strata`, sin abliterar |

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido ofensivo, ilegal o peligroso; no apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion, comun en modelos abliterados y en cuantizaciones agresivas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- El formato nativo `.strata` presenta prefill mas lento y limitaciones de motor en algunas plataformas; el autor recomienda GGUF para produccion.
- Solo 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia empirica de calidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede incumplir politicas de plataformas y acarrear responsabilidad legal segun jurisdiccion.
- La discrepancia entre los 35B nominales y los 20.5B reportados en safetensors sugiere que el conteo incluye componentes adicionales (PLE); conviene verificar el desglose antes de dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/CHRONOKINETIC/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release GGUF (UD-GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Release GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Release Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
