# Mitzeee/Gemma-4-26B-A4B-Heretic-DynamicMoE

## Resumen

Gemma-4-26B-A4B-Heretic-DynamicMoE es una cuantizacion GGUF de precision mixta del modelo `gemma-4-26B-A4B-it-ultra-uncensored-heretic`, una variante "heretic" (sin censura) del Gemma 4 26B con arquitectura Mixture of Experts (MoE) y aproximadamente 4B parametros activos por token. La publica el usuario Mitzeee y esta pensada para ejecutarse en portatiles con 6 GB de VRAM y 16 GB de RAM, un perfil de hardware muy restringido para un modelo de este tamano. Combina un backbone denso siempre activo en GPU a alta precision (Q6_K/Q8_0) con expertos enrutados esparcidos comprimidos a IQ2_S/IQ4_NL y residiendo en RAM.

La relevancia de esta build radica en el equilibrio calidad/huella: frente a la version anterior de 12,901 GiB, reduce el archivo un 19% (hasta 10,449 GiB), baja la perplejidad de codigo de 117,30 a 99,13 (-15,5%), amplia el contexto de 16K a 24K y practicamente duplica el throughput de prefill. Segun el autor, con el motor Mantissa v2.2.1 y MTP Q8_0 alcanza 65-68 tok/s en decodificacion corta y 1.120-1.403 pp/s en prefill a 20K-23,6K de contexto sobre una RTX 4050 Laptop de 6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer: 30 capas de atencion, 128 expertos enrutados (8 activos por token) y expertos compartidos |
| Parametros totales | ~25,23 mil millones (25.233.142.046 segun metadatos del Hub) |
| Parametros activos | ~4 mil millones ("A4B", 8 expertos enrutados de 128 + expertos compartidos) |
| Longitud de contexto | 24.576 tokens (24K) en esta build |
| Tipos de cuantizacion | Backbone GPU: 176 tensores Q6_K, 30 Q8_0, 392 F32; expertos esparcidos: IQ2_S (gate_up) e IQ4_NL (down); KV cache q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (pesos subyacentes); receta de mezcla y documentacion adicionales bajo MITNC-1.0 (MIT + No Claude License) |
| Formato de pesos | GGUF (archivo `Gemma-4-26B-Heretic-Dyn-IQ2M-Q6Backbone.gguf`, 10.449 GiB) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B en su variante instruct `ultra-uncensored-heretic`, con arquitectura MoE de 30 capas de atencion, 128 expertos enrutados de los que se activan 8 por token y expertos compartidos densos. En el modelo original, mas del 85% del peso total reside en los expertos enrutados (`ffn_gate_up_exps` y `ffn_down_exps`), mientras que el backbone siempre activo corresponde a las 30 capas de atencion y los expertos compartidos.

Esta build aplica una cuantizacion dinamica de precision mixta: el backbone siempre activo se mantiene a Q6_K (atencion y `ffn_gate`/`ffn_up` compartidos) y Q8_0 (`ffn_down` compartido) tomado del checkpoint Q6_K de llmfan46, mientras que los 60 tensores de expertos esparcidos se injertan desde la cuantizacion `i1-IQ2_M` de mradermacher (60 tensores a IQ2_S e IQ4_NL). Sobre el entrenamiento original de Gemma 4 y del ajuste "uncensored" no se detalla informacion en la ficha; si se documenta que el uso del MTP sidecar oficial Q8_0 (`mtp-gemma-4-26B-A4B-it.gguf`) permite decodificacion especulativa, y que el proyector multimodal `gemma-4-26B-A4B-it-mmproj-BF16.gguf` se ejecuta en CPU.

## Capacidades

- Generacion de texto conversacional multi-turno (`pipeline_tag: image-text-to-text`, tags `conversational`).
- Modalidad imagen-texto: admite entrada de imagenes mediante `mmproj` (el autor lo ejecuta en CPU a ~52,2 tok/s).
- Razonamiento extendido con etiquetas think (el propio autor advierte de no activar DRY para evitar corrupcion de entidades).
- Codigo: evaluado con perplejidad de codigo (99,13) y pruebas de instrucciones (`IF-30` 29/30, `DIALOG-10` 10/10).
- Recuperacion en contexto largo: 5/5 pruebas needle y verificacion exacta a 23,6K.
- Ajuste "uncensored" que reduce rechazos y filtros en dominios sensibles (asumido por la designacion heretic/uncensored).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local en portatiles de 6 GB de VRAM: al caber en 10,45 GiB con cache KV q4_0 y expertos en RAM, permite mantener un chatbot multi-turno con 24K de contexto en hardware modesto, aprovechando el cacheo en RAM y velocidades de 60+ tok/s con MTP.
- Generacion de codigo asistida en entornos con GPU consumer: la perplejidad de codigo reducida y las pruebas IF-30 sugieren un ajuste aceptable para autocompletado y pequeño asistente de programacion local sin depender de la nube.
- Analisis documental con imagenes: la ruta `image-text-to-text` con mmproj en CPU permite procesar capturas o PDF renderizado en una GPU de portatil, extrayendo texto o respondiendo preguntas sobre imagenes.
- Procesamiento de contexto largo en 24K: analisis de informes, transcriptciones o ficheros de codigo extensos mediante needle 5/5 y verificacion exacta a 23,6K, util en pipelines de resumen o extraccion.
- Escenarios con requisitos flexibles de moderacion: el ajuste "uncensored" lo hace adecuado para investigacion en seguridad, red teaming y evaluacion de sesgos sin capas de rechazo intrusivas.
- Investigacion en inferencia eficiente: la receta de cuantizacion mixta (backbone denso en Q6_K + expertos esparcidos IQ2_S/IQ4_NL) sirve como referencia para comprimir MoE de 26B a proposito de hardware con 6 GB de VRAM.
- Despliegue con tool calling/agentes: el tag `endpoints_compatible` y la compatibilidad con `--jinja` en `llama-server` permiten usar plantillas de chat con herramientas, aunque la ficha no confirma soporte nativo de function calling.

## Benchmarks y rendimiento

El autor reporta mediciones en una RTX 4050 Laptop de 6 GB con 16 GB de DDR5 a un canal, comparando v1 y v2, y v2 con Mantissa v2.2.1:

| Motor y configuracion | Contexto | Decodificacion corta | Prefill / decodificacion a 20-23,6K | VRAM libre | Puertas de calidad |
|---|---:|---:|---:|---:|---:|
| llama.cpp b13678 (v1 12,90 GiB Q3KM-Q6) | 16K | 31,6 tok/s | 420-436 pp / 28,8 tg | 352 MiB | PPL codigo 117,30 |
| llama.cpp b13678 (v2 10,45 GiB Dyn-IQ2M, KV q4_0) | 24K | 36,4-40,7 tok/s | 921,6 pp / 30,5 tg | 182-214 MiB | PPL codigo 99,13 (-15,5%), needle 5/5, DIALOG-10 10/10, IF-30 29/30 |
| Mantissa v2.2.1 (v2 + MTP Q8_0 + vision en CPU) | 24K | 65,0-68,3 tok/s | 1.120-1.403 pp / 50,1-56,6 tg | 599-625 MiB | needle exacto a 23,6K, follow-up cacheado 72-77 tok/s, vision 52,2 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo GGUF pesa 10,449 GiB, pero solo el backbone denso se ejecuta en GPU; los expertos esparcidos viven en RAM. El autor reporta 182-214 MiB de VRAM libre en llama.cpp con KV q4_0 y 599-625 MiB con Mantissa v2.2.1 sobre una GPU de 6 GB.
- RAM: 16 GB recomendados para portatiles; se recomienda `--moe-cache-mib 2900 --moe-cache-cpu-share 0.75` y `--cache-ram 2048`.
- GPU: validada en RTX 4050 Laptop de 6 GB; no hay datos sobre A100, H100 o RTX 4090, pero el modelo cabria sobradamente con `-ngl 99`. No cabe en consumer GPU de <4-6 GB sin offloading adicional.
- Despliegue: `llama.cpp b13678+` (`llama-server` con `--jinja`, `--load-mode none`, `-fa on`, KV q4_0) o Mantissa v2.2.1 con MTP Q8_0 y mmproj BF16 en CPU. No hay referencias a vLLM, Ollama o TGI.
- Latencia y throughput: segun tabla anterior (36,4-68,3 tok/s en decodificacion corta; 921,6-1.403 pp/s en prefill largo).
- Advertencias de despliegue del autor: desactivar DRY (`--dry-multiplier 0`), usar `--load-mode none` en Windows para evitar problemas con mmap, y `MANTISSA_PIN_LIMIT_GB=4` en sistemas de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Rendimiento | Disponibilidad |
|---|---|---:|---|---|---|
| Gemma-4-26B-A4B-Heretic-DynamicMoE (este) | ~25,23B (A4B) | 24K | GGUF, Gemma Terms + MITNC-1.0 | 36,4-68,3 tok/s en RTX 4050 Laptop 6 GB; PPL codigo 99,13 | 1.562 descargas, 0 likes (30/12/2026) |
| llmfan46/Gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF (base Q6_K/Q8_0) | ~26B (A4B) | No disponible | GGUF, Gemma Terms | No disponible | Disponible en HF |
| mradermacher/Gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-GGUF (IQ2_M) | ~26B (A4B) | No disponible | GGUF, Gemma Terms | No disponible | Disponible en HF |
| Build previa v1 Q3KM-Q6Backbone (12,901 GiB) | ~25,23B (A4B) | 16K | GGUF, Gemma Terms + MITNC-1.0 | 31,6 tok/s, PPL codigo 117,30 | Reemplazada por v2 |

## Limitaciones y advertencias

- Alucinacion: la cuantizacion agresiva de expertos a IQ2_S puede aumentar errores en dominios poco representados; la PPL de codigo (99,13) sigue siendo alta frente a modelos densos no comprimidos.
- Sesgos: al derivar de un ajuste "uncensored", reduce filtros y puede emitir contenido sensible; no se documentan evaluaciones de sesgo.
- Idioma: no se especifican idiomas soportados; Gemma 4 base es principalmente multilingue pero la cuantizacion puede degradar idiomas no ingleses.
- Licencia: los pesos subyacentes siguen los Gemma Terms of Use, con restricciones de uso comercial y redistribucion; la receta de mezcla y documentacion adicionales se licencian bajo MITNC-1.0 (MIT + clausula "No Claude"), lo que puede suponer una restriccion no estandar.
- Etiquetas think: el autor advierte de que activar DRY penaliza nombres y numeros repetidos dentro del bloque think y corrompe entidades.
- Contexto: 24K es menor que el de modelos comparables que alcanzan 32K-128K; no se documenta el contexto maximo del modelo base.
- Soporte multimodal solo en CPU sobre este hardware; el proyector mmproj BF16 consume RAM adicional.
- Muy pocas senales de adopcion (0 likes) y build reciente (24/12/2026): no hay validacion independiente de los benchmarks reportados.
- Caveats de despliegue en Windows: es necesario desactivar mmap (`--load-mode none`) y ajustar limites de memoria de Mantissa en equipos de 16 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mitzeee/Gemma-4-26B-A4B-Heretic-DynamicMoE
- Modelo base (backbone Q6_K/Q8_0): https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF
- Cuantizacion de expertos (i1-IQ2_M): https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-GGUF
- Licencia del repositorio: `LICENSE` en el propio repositorio
- Sidecars y proyector mencionados en la ficha del autor: `mtp-gemma-4-26B-A4B-it.gguf`, `gemma-4-26B-A4B-it-mmproj-BF16.gguf`
