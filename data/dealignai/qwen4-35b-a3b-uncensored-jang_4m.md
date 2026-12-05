# dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M

## Resumen
Qwen4-35B-A3B-UNCENSORED-JANG_4M es una distribucion no censurada, publicada por dealignai, del modelo Qwen4-35B-A3B de Qwen, adaptada al runtime MLX de Apple Silicon. Se construye sobre la version JANG_4M de OsaurusAI y elimina el comportamiento de rechazo (abliteracion) manteniendo el razonamiento, el tool calling agentico, la vision-lenguaje, el video multifotograma y la decodificacion especulativa nativa. Esta pensada para ejecutarse en Osaurus (v1.0.17+) y vMLX como reemplazo directo, sin cambios de configuracion.

El modelo es un MoE con 56.823.261.843 parametros totales segun los pesos en safetensors, de los cuales aproximadamente 3B estan activos por token, mas una tabla Engram/PLE de 20,5B parametros que se transmite desde SSD en lugar de residir en RAM. La cuantizacion JANG v2 es una mezcla de precision GPTQ de 5,041 bits por peso (JANG_4M), con un peso en disco de 36,8 GB y un footprint residente en RAM de unos 21,31 GiB.

Su relevancia actual reside en que permite desplegar un modelo multimodal con contexto de hasta 1M tokens en equipos Apple Silicon de 32-36 GB o mas, con velocidades verificadas de hasta 176,1 tok/s en M5 Max y 408,2 tok/s en M5 Ultra mediante DFlash2. La licencia es propia (dealignai-community-v0.3), no estandar, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con vision-lenguaje, MTP nativo y tabla Engram/PLE transmitida desde SSD |
| Parametros totales | 56.823.261.843 (incluye 20,5B de Engram/PLE) |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | Hasta 1M tokens (segun tag 1m-context) |
| Tipos de cuantizacion | JANG v2 mixed-precision GPTQ, 5,041 bpw (JANG_4M); familia con JANG_6M, JANGHT2.3, GPTQ-NVFP4 y GGUF (Q8_0, Q6_K, Q4_K_M, IQ2_XXS) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (other) |
| Formato de pesos | safetensors (libreria MLX); variantes GGUF y NVFP4 en repos hermanos |

## Arquitectura y entrenamiento
La arquitectura es un transformer de mezcla de expertos (MoE) con unos 3B parametros activos por token sobre un total de 56,8B, que incluye una tabla Engram/PLE de 20,5B parametros cuantizada a q4/g32 y almacenada exclusivamente en SSD, transmitida bajo demanda mediante pread. Incorpora vision-lenguaje con pesos visuales intactos (visual.*), una capa MTP nativa (mtp.*) de 0,49 GiB preservada bit-exacta, y decodificacion especulativa RadixArk DFlash2 (block_size=8, BF16 sin perdida) mas una cabeza de propuesta MTP calibrada a 4 bits.

El modelo parte de Qwen4-35B-A3B y pasa por la version JANG_4M de OsaurusAI antes de la abliteracion aplicada por dealignai, que elimina el comportamiento de rechazo preservando el razonamiento y las capacidades agenticas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la combinacion de streaming SSD de la tabla Engram, MTP nativo y decodificacion especulativa DFlash2, que elevan el throughput sin cargar toda la tabla en memoria unificada.

## Capacidades
- Generacion de texto y razonamiento, con modo thinking conmutable (etiquetas think).
- Vision-lenguaje: OCR y seguimiento de imagenes en multiples turnos, verificado en pruebas en vivo.
- Video multifotograma: ordenacion secuencial de fotogramas y OCR de pasos, verificado.
- Tool calling y function calling agentico, incluido estres multi-turno de 36 turnos con escenarios con estado.
- Razonamiento multi-paso y uso como agente.
- Capacidades multilingues en en, zh, ja, ko, de, fr y es.
- Decodificacion especulativa nativa (MTP) y DFlash2 para aceleracion de inferencia.
- Contexto largo de hasta 1M tokens.
- Comportamiento sin rechazo (abliterado) en la distribucion UNCENSORED.

## Casos de uso
- Asistente agentico local en Mac: el modelo puede gestionar conversaciones multi-turno con tool calling y contexto de hasta 1M tokens en Osaurus o vMLX, con un footprint en RAM de 21,31 GiB apto para equipos de 32-36 GB.
- Procesamiento de documentos con OCR e imagenes: gracias a los pesos visuales intactos, puede extraer texto y seguir instrucciones sobre imagenes en varios turnos, util para digitalizacion de facturas o formularios.
- Analisis de video por fotogramas: la verificacion de video multifotograma permite resumir o etiquetar secuencias de pasos en tutoriales o grabaciones de procesos.
- Generacion de codigo en local: con tool calling y decodificacion especulativa DFlash2 (hasta 147,3 tok/s en codigo en M5 Ultra), es adecuado para asistentes de programacion en el escritorio sin conexion.
- Investigacion sobre alineacion y abliteracion: al eliminar el rechazo preservando el razonamiento, sirve para estudiar el comportamiento de modelos no censurados en entornos controlados.
- Despliegue de bajo consumo en Apple Silicon: el streaming SSD de la tabla Engram permite ejecutar un MoE de 56,8B en equipos de gama alta de consumo con latencias verificadas (hasta 176,1 tok/s en M5 Max con DFlash2).
- Automatizacion de atencion al cliente multilingue: cubre siete idiomas y contexto largo para mantener historiales extensos de conversacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de velocidad en vivo:

| Metrica | Valor verificado |
|---|---|
| DFlash2 acceptLen (M5 Max) | 4,136 (97,8% del base 4,23) |
| DFlash2 throughput (M5 Max) | Hasta 176,1 tok/s (prose 54,4 / code 75,5 / easyC 176,1 / easyP 100,5) |
| DFlash2 throughput (M5 Ultra, vMLX) | Hasta 408,2 tok/s (prose 74,0 / code 147,3 / easyC 304,0 / easyP 408,2) |
| MTP commit/verify | 3,094 (97,3% del base 3,18) |
| MTP throughput | Hasta 129,3 tok/s (prose 48,6 / code 68,8 / easyC 73,7 / easyP 129,3) |
| Autoregresivo base | 58,4-58,8 tok/s segun tarea |

## Requisitos de hardware
- RAM unificada residente: 21,31 GiB (22,05 GiB con DFlash2 activo); se recomienda Mac Apple Silicon de 32-36 GB o mas.
- Almacenamiento: 34,23 GiB de descarga total, incluidos 11,92 GiB de Engram/PLE solo en SSD y los drafters opcionales.
- La tabla Engram/PLE (11,92 GiB) nunca se carga en RAM; se transmite desde NVMe SSD, por lo que se requiere SSD rapido.
- GPU: orientado a Apple Silicon (verificado en M5 Max y M5 Ultra); para NVIDIA Blackwell existe la variante GPTQ-NVFP4 (46,9 GB).
- Cabe en equipos de consumo Apple Silicon de 32-36 GB o mas; la variante JANGHT2.3 (9,86 GiB) apunta a 16-24 GB.
- Despliegue mediante Osaurus (v1.0.17+) y vMLX; existen variantes GGUF para llama.cpp/Ollama y NVFP4 para Blackwell.
- Throughput estimado: 58,4-58,8 tok/s en autoregresivo, hasta 176,1 tok/s en M5 Max y 408,2 tok/s en M5 Ultra con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANG_4M | 56,8B totales / ~3B activos | 1M | Hasta 408,2 tok/s (M5 Ultra, DFlash2) | dealignai-community-v0.3 | MLX en HF |
| Qwen4-35B-A3B-UNCENSORED-JANG_6M | No disponible | 1M | No disponible | dealignai-community-v0.3 | MLX, 48 GB+ Mac |
| Qwen4-35B-A3B-UNCENSORED-GGUF | No disponible | 1M | No disponible | dealignai-community-v0.3 | GGUF Q8/Q6/Q4/IQ2 |
| Qwen4-35B-A3B-UNCENSORED-NVFP4 | No disponible | 1M | No disponible | dealignai-community-v0.3 | NVIDIA Blackwell, 46,9 GB |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo abliterado: la eliminacion del rechazo puede producir contenido inapropiado o danino; no es apto para aplicaciones sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking no lo elimina.
- La licencia dealignai-community-v0.3 es propia y no estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- El autor solicita credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados.
- Dependencia de hardware Apple Silicon y del runtime MLX (Osaurus v1.0.17+ o vMLX); el streaming SSD exige un NVMe rapido y puede degradar la latencia si el almacenamiento es lento.
- Cobertura linguistica limitada a siete idiomas (en, zh, ja, ko, de, fr, es).
- Contexto de 1M tokens: el rendimiento real puede degradarse en ventanas muy largas pese a la ventana nominal.
- Solo 2 descargas y 0 likes en el momento de la consulta; ecosistema de validacion externa muy reducido.
- No se han publicado resultados de benchmarks academicos que permitan comparar su calidad con alternativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M
- Modelo base: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_4M
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante JANG_6M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Variante JANGHT2.3: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3
- Variante NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Variante GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/dealignai
- X del autor: https://x.com/dealignai
