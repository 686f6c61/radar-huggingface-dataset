# kingjones777/Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF

## Resumen

Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF es una cuantizacion en formato GGUF con precision ROCm-FP4 del modelo base open-zzrl/Zenotron-Mini-0.5-Multilingual, publicada por el usuario kingjones777. El paquete esta orientado a la ejecucion local sobre hardware AMD Strix Halo (concretamente el Ryzen AI Max+ 395, arquitectura gfx1151) mediante el motor de inferencia Super Roc, un fork de llama.cpp/ggml optimizado para esa plataforma. El pipeline declarado es image-text-to-text, por lo que el modelo base combina procesamiento de texto e imagen.

El artefacto principal pesa aproximadamente 19,7 GB (formato Q4_0-ROCmFP4 con calibracion imatrix) y se acompana de un proyector multimodal BF16 de unos 903 MB. La model card reporta metricas de rendimiento especificas para Strix Halo: 1760,7 tok/s de procesamiento de prompt y 158,13 tok/s de generacion en el caso p1k, con una perplejidad de 7,32 sobre un documento tecnico en ingles de 11K tokens con contexto 4096. La relevancia actual del paquete radica en que habilita inferencia multimodal con contexto de hasta 131.072 tokens en un SoC AMD con memoria unificada, un nicho historicamente mal cubierto por el ecosistema CUDA.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. No obstante, la informacion publicada es escasa en lo relativo a arquitectura interna, datos de entrenamiento y evaluacion estandarizada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el GGUF es una cuantizacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | Q4_0 con ROCm-FP4 (calibracion imatrix); proyector multimodal en BF16 |
| Idiomas soportados | no disponible (el nombre indica "Multilingual", sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Zenotron-Mini-0.5-Multilingual-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf, 19.696.603.296 bytes; mmproj-Zenotron-Mini-0.5-Multilingual-BF16.gguf, 902.821.920 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones). El nombre del archivo incluye el sufijo "MTP", que en el contexto de llama.cpp y decodificacion especulativa suele referirse a multi-token prediction; la model card confirma el uso de un "drafter mtp" para decodificacion especulativa con `--speculative mtp -d 2 --min-draft-tokens 1`, lo que sugiere que el modelo base incorpora cabeceras o pesos auxiliares para prediccion multi-token.

El paquete es una cuantizacion, no un entrenamiento nuevo. La calibracion se realizo con imatrix (importance matrix) para minimizar la perdida de calidad en Q4_0, y el formato ROCm-FP4 proviene del trabajo del equipo ROCmFPX y de Donato Capitella (@kyuz0). La model card menciona un control "STRIX_LEAN" no protegido con perplejidad 7,39 frente a 7,32 del build publicado, lo que indica que el ajuste de cuantizacion reduce ligeramente la perplejidad. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es image-text-to-text y la model card reporta "Vision: pass" en las pruebas realizadas.
- Razonamiento con modo thinking: el comando de ejemplo usa `--think off`, y la model card indica que el modo thinking se activa por peticion mediante `chat_template_kwargs.enable_thinking`, lo que implica soporte de etiquetas think.
- Tool calling / function calling: la model card reporta 7/8 en tool calls requeridos y 7/8 en automaticos.
- Decodificacion especulativa con borrador MTP, con profundidad 2 y minimo 1 token de borrador.
- Prompt lookup y cache de prompt: la model card reporta 6961 tokens cacheados de 6985 en el segundo turno.
- Capacidades multilingues: el nombre del modelo indica "Multilingual", pero no se detalla la lista de idiomas ni evaluaciones por idioma.
- Contexto largo: hasta 131.072 tokens segun la configuracion de ejemplo.
- Generacion de codigo: la model card reporta 128,8 tok/s en generacion de codigo (media de 1 prompt).

## Casos de uso

- Inferencia local multimodal en Strix Halo: el paquete esta optimizado para Ryzen AI Max+ 395 con 128 GB de memoria unificada, permitiendo ejecutar un modelo image-text-to-text con contexto de 131K tokens sin GPU discreta, a 158 tok/s de generacion en p1k.
- Asistente de codigo en estacion de trabajo AMD: con 128,8 tok/s en generacion de codigo y soporte de tool calling (7/8), puede integrarse en flujos de autocompletado o revision de codigo en entornos de desarrollo sobre Linux con ROCm.
- Analisis de documentos tecnicos largos: la perplejidad de 7,32 sobre un documento tecnico en ingles de 11K tokens con contexto 4096 y el soporte de 131K tokens lo hacen adecuado para resumen y preguntas sobre documentacion extensa.
- Procesamiento de imagenes y texto combinados: al ser image-text-to-text con proyector BF16, puede usarse para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en pipelines locales.
- Agentes multi-paso con tool calling: el soporte de function calling y el modo thinking por peticion permiten construir agentes que decidan cuando invocar herramientas y razonen antes de responder.
- Despliegue via Lemonade: la model card documenta integracion con Lemonade (`lemonade pull` y `lemonade chat`), lo que facilita su uso en escritorios Linux con ROCm sin configurar llama.cpp manualmente.
- Servidor local compatible con API OpenAI: el comando `superroc serve --host 127.0.0.1 --port 8080` expone un endpoint local con nombre de modelo servido, util para prototipos que consumen APIs estilo OpenAI.

## Benchmarks y rendimiento

Metricas reportadas por el autor en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2, una peticion a la vez, medidas el 2026-11-24:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 1760,7 |
| Prompt tok/s (p8k) | 1862,6 |
| Generacion tok/s (p1k) | 158,13 |
| Generacion tok/s (p8k) | 188,72 |
| Generacion de codigo tok/s | 128,8 (media de 1 prompt) |
| Tool calls (requeridos / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt) | 6961 / 6985 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |
| Perplejidad (documento tecnico ingles 11K tokens, contexto 4096) | 7,32 (control STRIX_LEAN no protegido: 7,39) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo principal ocupa 19,7 GB y el proyector multimodal 903 MB, por lo que se necesita al menos ~21 GB de memoria disponible para cargar ambos pesos. El contexto de 131.072 tokens anade memoria KV adicional no cuantificada en la informacion disponible.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB es la plataforma objetivo y la unica con metricas publicadas.
- Otras GPU AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build "AMD Preview 1" de Super Roc. No hay velocidades publicadas para estos chips.
- GPU consumer: no disponible; no se reportan pruebas en RTX 4090 ni en GPU NVIDIA. El formato ROCm-FP4 es especifico de AMD.
- Opciones de despliegue: Super Roc (fork de llama.cpp/ggml para Strix Halo), Lemonade (integracion documentada), y potencialmente llama.cpp estandar si soporta ROCm-FP4 (no confirmado en la informacion disponible).
- Latencia y throughput: 158,13 tok/s de generacion en p1k y 188,72 tok/s en p8k; 1760,7 tok/s de prompt en p1k y 1862,6 tok/s en p8k; carga en 2 segundos.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria del sistema a menor velocidad, segun la model card.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria, ya que no se conocen parametros totales, benchmarks estandarizados ni arquitectura del modelo base. La comparativa se limita a los builds de Super Roc mencionados en la propia model card:

| Build | Perplejidad (11K tokens, contexto 4096) | Notas |
|---|---|---|
| Zenotron-Mini-0.5-Multilingual Q4_0-ROCmFP4-FAST-imatrix (este repo) | 7,32 | Build publicado con calibracion imatrix |
| STRIX_LEAN no protegido (control) | 7,39 | Control de la misma cuantizacion sin proteccion |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modo thinking esta desactivado por defecto en el comando de ejemplo y debe activarse por peticion.
- Limitaciones de contexto o idioma: el contexto maximo configurado es de 131.072 tokens, pero las metricas de perplejidad se midieron con contexto 4096; no hay evaluaciones por idioma pese al nombre "Multilingual".
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat de hardware: las metricas publicadas son exclusivas de Ryzen AI Max+ 395 (gfx1151) con Super Roc 0.20.2; el soporte en otras GPU AMD es preview sin velocidades publicadas y no hay soporte documentado para NVIDIA.
- Caveat de cuantizacion: Q4_0 con ROCm-FP4 es una cuantizacion agresiva; la perplejidad de 7,32 sobre un documento tecnico no equivale a una evaluacion exhaustiva de calidad en todas las tareas.
- Caveat de tool calling: la tasa reportada es 7/8, es decir, existe una tasa de fallo del 12,5% en la invocacion de herramientas, relevante para pipelines en produccion.
- Caveat de generacion de codigo: la metrica de 128,8 tok/s se obtuvo con la media de un unico prompt, por lo que su representatividad es limitada.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF
- Modelo base: https://huggingface.co/open-zzrl/Zenotron-Mini-0.5-Multilingual
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de compatibilidad en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
- Perfil de Donato Capitella (@kyuz0): https://github.com/kyuz0
