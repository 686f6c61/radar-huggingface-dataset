# csah2k/qwen4-35b-a3b-abliterated-strata-ud-iq2-xs

## Resumen

`csah2k/qwen4-35b-a3b-abliterated-strata-ud-iq2-xs` es un repack en formato GGUF para el motor Strata de inferencia de Qwen4, derivado de la cuantizacion UD-IQ2_XS publicada por SC117 sobre el modelo abliterated Qwen4-35B-A3B. No es un fine-tune nuevo ni una nueva abliteracion: es una conversion de formato de inferencia que reorganiza los tensores del trunk de 40 capas, omite el bloque MTP embebido y separa la tabla PLE para adaptarse al layout nativo del motor Strata.

El modelo subyacente es un MoE de Qwen con 35B de parametros nominales y 3B activos (de ahi el sufijo A3B), en una variante "abliterated" que modifica intencionadamente el comportamiento de rechazo del modelo original. El contexto maximo configurado en el perfil de servidor incluido es de 262.144 tokens, con KV cache en int8 y decodificacion especulativa de factor 2. La relevancia actual es practica: permite ejecutar un MoE grande en GPUs de consumo o de gama profesional antigua (la medicion local se hizo en una Tesla P40 de 24 GB) gracias a la cuantizacion IQ2_XS y a las optimizaciones del motor Strata.

El repo pesa 24,8 GB y los metadatos del Hub reportan 20.480.458.752 parametros de pesos completos. La licencia es Apache-2.0, heredada de las fuentes originales, y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con trunk de 40 capas y 256 expertos; bloque MTP embebido omitido en este repack |
| Parametros totales | 35B nominales; 20.480.458.752 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | 262.144 tokens (capacidad del motor; el prompt util depende de la plantilla de chat y de los tokens de salida solicitados) |
| Tipos de cuantizacion | GGUF UD-IQ2_XS (heredado del origen); 382 conversiones de tensor registradas: 80 exactas y 302 proyecciones pequenas redondeadas a BF16 por compatibilidad; pesos de expertos enrutados y tabla PLE no se recuantizan en este paso |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (trunk40.gguf, shard PLE, strata-pack/, expert-profile-40x256.bin) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas de trunk y 256 expertos por capa, con 35B de parametros totales y 3B activos por token. La variante original de Qwen4-35B-A3B fue modificada mediante abliteracion, una tecnica que elimina o atenua las direcciones de activacion asociadas al comportamiento de rechazo, dando lugar a una release de investigacion y red team cuyo comportamiento de negativa cambia de forma intencionada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

Este repack concreto aplica tres transformaciones de formato: `trunk40.gguf` se produce desde el shard 1 upstream con `qwen4_split_gguf.py`, que conserva las 40 capas del trunk, divide los tensores fusionados al layout del motor y omite el bloque MTP embebido; el shard 2 original se mantiene como tabla PLE; y `strata-pack/` se genera con `iq_pack.py --compat-bf16`, que registra 382 conversiones de tensor (80 exactas y 302 proyecciones pequenas redondeadas a BF16). Ademas se incluye `expert-profile-40x256.bin`, un ranking uniforme de cache de expertos para el modelo de 40 capas y 256 expertos. El paquete no incluye runtime MTP exportado por separado ni proyector de vision: es solo para inferencia de texto.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan en la informacion disponible).
- Soporte de contexto largo: hasta 262.144 tokens de capacidad del motor.
- Decodificacion especulativa configurada con factor 2 (`--spec 2`) en el perfil de servidor incluido.
- Prefill por chunks de 4096 tokens (`--prefill 4096`) y KV cache en int8 (`--kv int8`).
- Comportamiento de rechazo modificado intencionadamente (variante abliterated), orientado a investigacion y red team.
- Sin soporte de vision en este paquete (no incluye proyector de vision).
- No se dispone de informacion sobre tool calling, function calling ni capacidades de agentes en la informacion proporcionada.

## Casos de uso

- Red team y evaluacion de seguridad: el modelo sirve para estudiar como se comporta un MoE abliterated ante prompts adversarios y para medir el impacto de la eliminacion de rechazos en un modelo de 35B, con moderacion y controles de acceso en despliegues finales.
- Inferencia de texto de contexto largo en hardware modesto: con 262.144 tokens de capacidad y cuantizacion IQ2_XS, permite procesar documentos extensos (por ejemplo, prompts sinteticos de 74.027 tokens medidos en una Tesla P40 de 24 GB a unos 660 tokens/s de prefill) en GPUs que no podrian alojar el modelo en BF16.
- Servicio de generacion de texto en ingles y chino: el modelo declara soporte para ambos idiomas, por lo que es adecuado para tareas de generacion y resumen en esos dos idiomas.
- Experimentacion con motores de inferencia alternativos: el repack esta disenado para el motor Strata (build Q4-lite con soporte Qwen4 en CUDA 12), lo que permite evaluar el rendimiento de un MoE de 35B con decodificacion especulativa y KV int8 frente a otras rutas de despliegue.
- Investigacion sobre cuantizacion y compatibilidad: los ficheros `conversions.json` y `compat-bf16.json` permiten auditar las 382 conversiones de tensor y estudiar el efecto del redondeo a BF16 de 302 proyecciones pequenas en la calidad de salida.
- Base para pipelines de evaluacion comparativa: al mantener los shards UD-IQ2_XS originales disponibles en el repo fuente, se puede comparar el comportamiento del repack Strata frente a la cuantizacion upstream en las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion reportada es de prefill local:

| Medicion | Valor |
|---|---|
| Hardware | Tesla P40 24 GB, CUDA 12, Strata Q4-lite engine 0.1.79 |
| Configuracion | KV int8, chunk de prefill de 4096 tokens |
| Prompt sintetico | 74.027 tokens frescos, 0 tokens cacheados |
| Tiempo de prefill | 112,22 s (aproximadamente 660 tokens/s) |
| Referencia previa | Build `.strata` Compact: 74.059 tokens en 627 s (aproximadamente 118 tokens/s) |

Estas cifras son mediciones locales de una sola ejecucion, no un benchmark independiente, y las cuantizaciones de origen difieren, por lo que el comportamiento y la calidad de salida no estan garantizados.

## Requisitos de hardware

- VRAM estimada: el repo completo pesa 24,8 GB; la cuantizacion IQ2_XS esta pensada para caber en GPUs de 24 GB, como demuestra la medicion en Tesla P40 24 GB.
- GPU recomendadas: Tesla P40 24 GB (medicion reportada); no se especifican otras GPU recomendadas en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas de VRAM, siempre que el motor Strata soporte la arquitectura; no se detallan modelos concretos de consumo.
- Opciones de despliegue: motor Strata con build Q4-lite para CUDA 12 y soporte Qwen4, arrancado con `strata serve --profile ./strata-server.json` desde el directorio del repo descargado. El perfil incluido fija `--spec 2`, `--prefill 4096`, `--max-context 262144` y `--kv int8`; puede requerir ajustar el nombre del componente de motor para otros empaquetados de Strata. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill de aproximadamente 660 tokens/s en Tesla P40 con el build Q4-lite (medicion local unica); no se reporta throughput de decodificacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repo fuente `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` contiene los shards UD-IQ2_XS originales sobre los que se construye este repack, y la build `.strata` Compact se cita como referencia de rendimiento previo (118 tokens/s frente a 660 tokens/s en prefill). No hay comparativa con otros modelos de la misma categoria disponible.

## Limitaciones y advertencias

- La abliteracion modifica intencionadamente el comportamiento de rechazo del modelo; es una release de investigacion y red team. En despliegues de usuario final deben revisarse las respuestas importantes y aplicarse moderacion y controles de acceso adecuados.
- Riesgo de alucinacion: no se dispone de evaluaciones de fidelidad en la informacion proporcionada; la cuantizacion IQ2_XS y el redondeo a BF16 de 302 proyecciones pequenas pueden degradar la calidad frente al modelo original.
- Solo se declaran los idiomas ingles y chino; no hay soporte documentado para castellano ni otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de atribucion y licencia de Qwen/Qwen4, Unsloth y SC117.
- El paquete no incluye runtime MTP exportado ni proyector de vision: solo sirve para inferencia de texto.
- El perfil de servidor puede necesitar ajustes del nombre del componente de motor segun el empaquetado de Strata, y la capacidad de 262K tokens es del motor, no del prompt util efectivo.
- Las mediciones de rendimiento son de una sola ejecucion local y no constituyen un benchmark independiente; las cuantizaciones de origen difieren, por lo que la calidad de salida no esta garantizada.

## Enlaces

- Repo Hugging Face: https://huggingface.co/csah2k/qwen4-35b-a3b-abliterated-strata-ud-iq2-xs
- Modelo base (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Metodo de conversion Qwen4 de Strata: https://github.com/Niko1221/Strata/blob/main/docs/QWEN4_35B.md
