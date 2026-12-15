# AJ-Gonzalez/watchdog-1.7b-v1-GGUF

## Resumen

watchdog-1.7b-v1-GGUF es la version cuantizada en formato GGUF de watchdog-1.7b-v1, un modelo de razonamiento especializado en seguridad defensiva (blue team) y analisis de espectro radioelectrico, desarrollado por Observer Labs sobre el modelo base LiquidAI/LFM3-1.7B. El adaptador LoRA se fusiono con los pesos base antes de la conversion a GGUF, de modo que el repositorio distribuye el modelo ya integrado, listo para inferencia con llama.cpp.

El modelo recibe un unico registro diagnostico (una ventana de sondeo pasivo Wi-Fi/BLE, o una situacion sintetica de diagnostico de red) y produce un informe estructurado en Markdown con veredicto (benign, suspicious o hostile), nivel de confianza, evidencia citada, explicaciones alternativas, clase de actor, acciones recomendadas y un parrafo de traspaso en lenguaje llano. Su relevancia radica en que convierte una tarea de triaje de seguridad en un formato de salida estrictamente estructurado y verificable, algo que el modelo base no consigue de forma fiable (0,021 de informes parseables frente a 1,000 tras el ajuste).

Con 1.728.801.600 parametros y una ventana de contexto de 128.000 tokens en el modelo base, esta pensado para despliegues ligeros en CPU o GPU de gama media, con una cuantizacion Q4_K_M de aproximadamente 1,05 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (transformer con proyecciones lineales de convolucion corta; arquitectura LFM3 de LiquidAI) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenamiento del adaptador con max_seq 4096 |
| Tipos de cuantizacion | Q4_K_M (5,0503 BPW, 1.040,82 MiB) y F16 (2,64 GiB) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 4,6 GB |
| Vocabulario | 128.000 tokens (tokenizer completo embebido) |
| Tensores | 287 en ambos ficheros |
| Plantilla de chat | embebida en el GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM3-1.7B, congelado en cuantizacion NF4 de 4 bits, al que se aplica un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones de atencion, MLP y convolucion corta. El adaptador tiene 16,5 millones de parametros entrenables, el 0,94% del total. Tras el entrenamiento, el adaptador se fusiona con los pesos base y el resultado se convierte a GGUF con una version de llama.cpp que incluye LLM_ARCH_LFM3.

El corpus de entrenamiento es el corpus unificado v3 de Observer Labs: 661 filas de entrenamiento y 96 de validacion, con 2.437.243 tokens de entrenamiento y una longitud maxima de secuencia de 4096. Se compone de 720 prompts de sondeo inalambrico (construidos a partir de una exportacion real de WiGLE en Seattle, con geometria de recorrido y datos de radio reales pero artefactos de hallazgo sinteticos) y 60 prompts de diagnostico y CCTV (50 casos generales de blue team y 10 de videovigilancia en red). Las etiquetas v3 provienen de trazas de un modelo profesor. El entrenamiento se realizo durante 3 epocas, 249 pasos de optimizador, learning rate 1e-4, warmup de 10 pasos, batch 1 con acumulacion de gradiente de 8, fp16, AdamW paginado de 8 bits y checkpointing de gradientes, en una unica Kaggle T4 durante 199,5 minutos con un pico de 9,0 GiB de memoria. La perdida final fue de 0,8859 en entrenamiento y 0,5797 en evaluacion en la epoca 3.

## Capacidades

- Generacion de informes estructurados en Markdown con seis secciones fijas: Assessment, What the record shows, Reading it, Who or what this is, What to do y Handoff.
- Razonamiento en modo thinking: el canal de etiquetas think contiene las notas de trabajo (que se comprobo, lecturas en competencia, discriminador y por que la banda no es una mas alta o mas baja).
- Clasificacion de veredicto en tres bandas (benign, suspicious, hostile) con nivel de confianza (firm o provisional).
- Clasificacion de clase de actor dentro de un enum de seis valores.
- Analisis de seguridad inalambrica: evil twins, puntos de acceso rogue, rastreadores BLE, drones, sondas decoy, MITM y suplantacion.
- Analisis de seguridad de red: sniffing de paquetes, ataques de credenciales, web/C2, movimiento lateral, exfiltracion de datos y casos de falso positivo o mala configuracion.
- Casos de defensa de videovigilancia en red: exposicion RTSP, VLAN de camaras, secuestro de MAC o stream, captura en claro de RTSP/RTP, botnet de camaras, exportacion web de NVR, ONVIF/PTZ desde Wi-Fi de invitados, movimiento de credenciales de NVR, relé P2P en la nube y archivado rutinario de VMS.
- Citas con anclaje: el modelo cita direcciones MAC presentes en el registro de entrada (tasa de grounding de 0,992).
- No es un clasificador ni un modelo de contrato JSON o tool calling; su salida es texto estructurado, no JSON estricto.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Triaje de sondeos inalambricos pasivos: el modelo recibe una tabla de sondeo Wi-Fi/BLE con SSID, BSSID, canal, seguridad, prefijo de fabricante y RSSI, y devuelve un veredicto con la evidencia numerica que lo justifica, lo que permite filtrar alertas antes de escalar a un analista humano.
- Deteccion de evil twins y puntos de acceso rogue: con el registro de radios declaradas y la tabla de hallazgos, el modelo compara BSSID y prefijos de fabricante para proponer explicaciones en competencia y la medicion que las separa.
- Analisis de rastreadores BLE y drones: el modelo identifica clases de actor a partir de patrones de presencia y geometria de recorrido, y sugiere acciones para la proxima hora y la proxima jornada.
- Diagnostico de seguridad de red (MITM, sniffing, ataques de credenciales): recibe lineas de registro de entorno y pregunta, y produce un informe con radio de impacto, reversibilidad y una accion que no debe ejecutarse.
- Defensa de videovigilancia en red: casos como exposicion de RTSP, camaras en VLAN incorrecta o movimiento de credenciales de NVR se analizan con el mismo formato de informe, incluida la seccion de traspaso en lenguaje llano.
- Generacion de informes de traspaso para propietarios no tecnicos: la seccion Handoff produce un parrafo en lenguaje llano que puede enviarse directamente a un responsable de negocio sin formacion en seguridad.
- Filtrado previo en pipelines de SOC: aunque no emite JSON estricto, el formato de encabezados fijos permite parsear el veredicto y la confianza con expresiones regulares, de modo que el modelo puede actuar como primera etapa de triaje en un flujo automatizado.
- Analisis offline en equipos sin GPU: la cuantizacion Q4_K_M de 1,05 GiB permite ejecutar el modelo en CPU con llama.cpp, adecuado para estaciones de analisis aisladas o entornos de campo.

## Benchmarks y rendimiento

Evaluacion del adaptador sobre 96 filas de holdout v3 no vistas (37,3 minutos en una Kaggle T4, decodificacion greedy, ambos modelos con la misma base de 4 bits; mezcla esperada: 44 benign, 36 suspicious, 16 hostile).

| Metrica | Base (LFM3-1.7B) | watchdog-1.7b-v1 |
|---|---:|---:|
| Informe parseable (veredicto + confianza presentes) | 0,021 | 1,000 |
| Seis encabezados presentes | 0,000 | 0,833 |
| Alcanza ## Handoff | 0,000 | 0,833 |
| Precision de veredicto frente al profesor | no disponible (solo 2 parseados) | 0,604 |
| Precision de confianza frente al profesor | no disponible | 0,625 |
| Precision de clase de actor frente al profesor | no disponible | 0,729 |
| MAE de veredicto (benign=0 ... hostile=2) | no disponible | 0,458 |
| Discriminacion (media hostile menos benign) | 0,000 | 0,670 |
| Sobrellamada (benign esperado a suspicious/hostile) | no disponible | 0,409 |
| Infrallamada (hostile esperado a benign/suspicious) | no disponible | 0,625 |
| Grounding (MACs citadas presentes en el registro) | 0,999 | 0,992 |
| NLL en holdout, 114.549 tokens (30 filas) | 3,4536 | 0,5424 |

Mezcla de predicciones del adaptador en las 96 filas de holdout: benign 37, suspicious 48, hostile 11.

Rendimiento de inferencia medido en la compilacion CPU de Kaggle con llama-cli: 54,7 tokens/s de prompt y 18,2 tokens/s de generacion. La conversion a GGUF en si no se ha evaluado por separado; las metricas de la tabla corresponden a la evaluacion del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GiB para el fichero Q4_K_M (1.040,82 MiB) y unos 2,7 GiB para el F16 (2,64 GiB), mas la memoria de la ventana de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; el entrenamiento del adaptador se realizo en una unica Kaggle T4 con un pico de 9,0 GiB.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 y superiores) con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte de LLM_ARCH_LFM3, y cualquier runtime compatible con GGUF que reconozca la arquitectura lfm3. El repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: 54,7 tokens/s de prompt y 18,2 tokens/s de generacion en CPU (Kaggle), con decodificacion greedy.
- El limite de evaluacion fue de 1.200 tokens de generacion; el 16,7% de las generaciones no alcanzo la seccion ## Handoff dentro de ese limite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watchdog-1.7b-v1-GGUF | 1,73 B | 128.000 (base); adaptador a 4096 | Razonamiento de seguridad blue team e inalambrica | lfm-open-license-v1.0 | Hugging Face, GGUF |
| LiquidAI/LFM3-1.7B | 1,73 B | 128.000 | Modelo base generalista | lfm-open-license-v1.0 | Hugging Face |
| Modelos de seguridad especializados de 1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos disponibles es el modelo base LiquidAI/LFM3-1.7B, que sin el adaptador obtiene 0,021 de informes parseables frente a 1,000 del modelo ajustado, y una NLL en holdout de 3,4536 frente a 0,5424. No se dispone de datos de otros modelos especializados en seguridad de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de calibracion conocido: infrallama los casos hostile (tasa de infrallamada de 0,625; solo 11 de 96 predicciones son hostile) y sobrellama algunos falsos positivos benignos (tasa de sobrellamada de 0,409).
- El 16,7% de las generaciones no alcanzo la seccion ## Handoff dentro del limite de evaluacion de 1.200 tokens; la estructura completa y el traspaso comparten esa tasa de fallo.
- Precision de veredicto frente al profesor de 0,604 y de confianza de 0,625: las bandas deben tratarse como una opinion a verificar, no como un veredicto autoritativo.
- El modelo es un modelo de razonamiento, no un clasificador ni un modelo de contrato JSON o tool calling; la salida es Markdown estructurado, no JSON estricto.
- Solo soporta ingles.
- El corpus de sondeo inalambrico se construyo a partir de una exportacion real de WiGLE pero con artefactos de hallazgo sinteticos; el sensor es pasivo y los prompts nunca afirman captura de paquetes, tramas de deauth, datos de clientes ni intentos de asociacion.
- Los 60 prompts de diagnostico y CCTV son registros simulados sinteticos.
- La licencia lfm-open-license-v1.0 impone restricciones de uso comercial que deben revisarse antes de un despliegue en produccion.
- La conversion a GGUF no se ha evaluado por separado; las metricas publicadas corresponden al adaptador antes de la conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AJ-Gonzalez/watchdog-1.7b-v1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Organizacion editora en Hugging Face: https://huggingface.co/observer-labs
- Sitio del desarrollador: https://observer.to
- Kernel de evaluacion: aliciajgonzalez/watchdog-1-7b-v1-eval (mencionado en la model card, sin URL directa disponible)
