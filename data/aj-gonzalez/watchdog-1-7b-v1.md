# AJ-Gonzalez/watchdog-1.7b-v1

## Resumen

watchdog-1.7b-v1 es un adaptador LoRA publicado por AJ-Gonzalez sobre el modelo base LiquidAI/LFM3-1.7B, orientado a analisis defensivo (blue team) de registros de diagnostico de red y de seguridad inalambrica. El adaptador transforma la salida del modelo base en un informe estructurado bajo un contrato denominado v3, con un veredicto (benign, suspicious, hostile), un nivel de confianza (firm, provisional), una clase de actor y seis secciones fijas de analisis. El modelo se presenta explicitamente como un modelo de razonamiento, no como un clasificador ni como un generador de JSON o de llamadas a herramientas.

El adaptador se entreno sobre el corpus unificado v3 de Observer Labs (661 filas de entrenamiento y 96 de validacion, 2.437.243 tokens de entrenamiento con longitud maxima de 4096), combinando 720 prompts de encuestas inalambricas pasivas derivadas de una exportacion real de WiGLE en Seattle y 60 prompts sinteticos de diagnostico de red y videovigilancia. La relevancia practica del modelo reside en que convierte registros tecnicos densos (tablas de radios Wi-Fi/BLE, hallazgos, logs de red) en un informe legible para un propietario no tecnico, con notas de trabajo previas en el canal de razonamiento.

El modelo base es un transformer de 1.7B parametros de LiquidAI, congelado en cuantizacion NF4 durante el entrenamiento, y el adaptador anade 16.5M parametros entrenables (0.94% del total). La licencia heredada es lfm-open-license-v1.0, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B) con adaptador LoRA r16, alpha 32, dropout 0.05; proyecciones de atencion, MLP y short-conv lineales |
| Parametros totales | 1.7B en el modelo base; 16.5M entrenables en el adaptador (0.94%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_seq de entrenamiento) |
| Tipos de cuantizacion | Base congelado en NF4 4-bit durante el entrenamiento; el adaptador se distribuye en safetensors PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors (PEFT/LoRA); tamano del repo 0.1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-1.7B congelado en cuantizacion NF4 de 4 bits. La configuracion LoRA usa r=16, alpha=32, dropout=0.05 y se aplica a las proyecciones lineales de atencion, MLP y short-conv, con 16.5M parametros entrenables. La receta de entrenamiento consistio en 3 epocas, 249 pasos de optimizador (83 por epoca), learning rate 1e-4, warmup de 10 pasos, batch 1 con acumulacion de gradiente 8, precision fp16, paged AdamW de 8 bits, gradient checkpointing y contexto de 4096 tokens. Todo el entrenamiento se ejecuto en una unica GPU Kaggle T4 en 199.5 minutos (205.4 minutos de tiempo total) con un pico de 9.0 GiB de memoria. La perdida final fue de 0.8859 en entrenamiento y 0.5797 en evaluacion en la epoca 3.

El corpus v3 de Observer Labs contiene 661 filas de entrenamiento y 96 de validacion, con 2.437.243 tokens de entrenamiento. Se partio de 720 prompts de encuesta inalambrica mas 60 prompts de diagnostico y CCTV; tras 18 descartes por falta de grounding de MAC y 5 descartes por superar los 4096 tokens, quedaron 757 filas. Los 720 prompts inalambricos se construyeron a partir de una exportacion real de WiGLE en Seattle: el conjunto de radios, SSID/BSSID, canal, seguridad, prefijo de fabricante, mejor RSSI y geometria del recorrido son reales, mientras que la presencia por tick, el jitter de ±1.4 dB, el espaciado de barrido de 3 s y los artefactos de hallazgo son sinteticos. El sensor es pasivo: los prompts nunca afirman captura de paquetes, tramas de deauth, datos de cliente ni intentos de asociacion. Los 60 prompts de diagnostico y CCTV son registros simulados de red, host y video: 50 casos generales de blue team (reconocimiento, MITM, sniffing, credenciales, web, C2, movimiento lateral y nube, datos y exfiltracion, falsos positivos benignos y de mala configuracion) y 10 casos de videovigilancia en red (exposicion RTSP, VLAN de camaras, secuestro de MAC o stream, captura RTSP/RTP en claro, botnet de camaras, exportacion web de NVR, ONVIF/PTZ desde Wi-Fi de invitados, movimiento de credenciales de NVR, relay P2P en la nube y archivado rutinario de VMS). Las etiquetas v3 provienen de trazas de profesor: las 720 trazas inalambricas se generaron con deepseek-v4.1-flash via OpenCode Go y las 60 de diagnostico y CCTV con deepseek/deepseek-v4.1-flash-1214 via OpenRouter.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento: las notas de trabajo (WORK) se emiten en el canal de razonamiento antes del informe final.
- Produccion de informes estructurados bajo el contrato v3: veredicto (benign, suspicious, hostile), confianza (firm, provisional), clase de actor (opportunistic, commodity-tooling, motivated-local, insider, misconfig, interference) y seis secciones fijas: Assessment, What the record shows, Reading it, Who or what this is, What to do y Handoff.
- Analisis de registros de diagnostico: ventanas de encuesta inalambrica pasiva (radios declaradas, tabla de encuesta Wi-Fi/BLE, hallazgos, log opcional de red senuelo y pregunta del propietario) y situaciones sinteticas de diagnostico de red y blue team.
- Cobertura de escenarios: evil twins, APs rogue, rastreadores BLE, drones, sondas senuelo, MITM y suplantacion, sniffing de paquetes, ataques de credenciales, web/C2/movimiento lateral, exfiltracion de datos, falsos positivos benignos o de mala configuracion y 10 casos de defensa de videovigilancia en red.
- Grounding de evidencia: cita direcciones MAC presentes en el registro de entrada (tasa de grounding de 0.992 en el conjunto de validacion).
- Redaccion de un parrafo de traspaso en lenguaje llano para un propietario no tecnico (seccion Handoff).
- No es un clasificador ni un modelo de contrato JSON o de tool calling; no se documenta soporte de function calling, agentes multi-paso ni capacidades multimodales.

## Casos de uso

- Triage de encuestas inalambricas pasivas: el modelo recibe una ventana de encuesta con radios declaradas, tabla Wi-Fi/BLE, hallazgos y pregunta del propietario, y devuelve un veredicto con nivel de confianza y una clase de actor. Es adecuado porque el adaptador se entreno especificamente sobre prompts derivados de exportaciones reales de WiGLE con geometria y RSSI realistas.
- Deteccion de evil twins y APs rogue en entornos corporativos: a partir de la tabla de encuesta, el modelo explica que lecturas del registro deciden el diagnostico y que medicion separadora falta, lo que permite al equipo de red priorizar una nueva captura en lugar de actuar a ciegas.
- Analisis de rastreadores BLE y drones: el modelo identifica patrones de presencia y clases de actor (por ejemplo motivated-local o opportunistic) y propone acciones para la proxima hora y el proximo dia, con un disparador de escalado.
- Investigacion de incidentes MITM, suplantacion y sniffing: ante registros sinteticos de red, el modelo enumera explicaciones competidoras ordenadas de mejor a peor, lo que ayuda a descartar hipotesis antes de abrir un incidente formal.
- Revision de exposiciones en videovigilancia: los 10 casos de CCTV del corpus (RTSP expuesto, VLAN de camaras, captura RTP en claro, botnet de camaras, ONVIF/PTZ desde Wi-Fi de invitados) permiten usar el modelo para auditar configuraciones de NVR y camaras y redactar recomendaciones de segmentacion.
- Generacion de informes de traspaso para propietarios no tecnicos: la seccion Handoff produce un parrafo en lenguaje llano que un gestor de instalacion o un responsable de negocio puede leer sin conocimientos de redes, reduciendo el coste de comunicacion del equipo de seguridad.
- Formacion y simulacion blue team: al trabajar sobre registros sinteticos de diagnostico, el modelo puede emplearse en ejercicios de entrenamiento para que analistas junior comparen su propio razonamiento con las notas WORK del modelo.

## Benchmarks y rendimiento

Evaluacion sobre 96 filas de holdout v3 no vistas, con kernel de evaluacion `aliciajgonzalez/watchdog-1-7b-v1-eval`, 37.3 minutos en una Kaggle T4, decodificacion greedy y base compartido en 4 bits. Mezcla esperada del holdout: 44 benign, 36 suspicious, 16 hostile.

| Metrica | Base (LFM3-1.7B) | watchdog-1.7b-v1 |
|---|---:|---:|
| Informe parseable (veredicto + confianza presentes) | 0.021 | 1.000 |
| Las seis secciones presentes | 0.000 | 0.833 |
| Alcanza `## Handoff` | 0.000 | 0.833 |
| Precision de veredicto frente al profesor | no disponible (solo 2 parseados) | 0.604 |
| Precision de confianza frente al profesor | no disponible | 0.625 |
| Precision de clase de actor frente al profesor | no disponible | 0.729 |
| MAE de veredicto (benign=0 ... hostile=2) | no disponible | 0.458 |
| Discriminacion (media hostile menos benign) | 0.000 | 0.670 |
| Sobre-llamada (benign esperado a suspicious/hostile) | no disponible | 0.409 |
| Sub-llamada (hostile esperado a benign/suspicious) | no disponible | 0.625 |
| Grounding (MACs citadas presentes en el registro) | 0.999 | 0.992 |
| NLL en holdout, 114.549 tokens (30 filas) | 3.4536 | 0.5424 |

Mezcla de predicciones del adaptador en las 96 filas de holdout: benign 37, suspicious 48, hostile 11.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0.1 GB; el modelo base de 1.7B en 4 bits ocupa aproximadamente 1-1.5 GB de pesos, por lo que la inferencia completa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4 con un pico de 9.0 GiB (incluyendo gradient checkpointing y precision fp16); para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y tambien T4 o L4 en entornos cloud.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit o 8-bit del modelo base; en fp16 el base de 1.7B requiere del orden de 3.5-4 GB de VRAM mas la cache KV para 4096 tokens.
- Opciones de despliegue: al ser un adaptador PEFT sobre LFM3-1.7B, se puede cargar con la libreria `peft` de Hugging Face sobre el base; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible; la evaluacion de 96 filas con decodificacion greedy y tope de 1200 tokens por generacion tardo 37.3 minutos en una Kaggle T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watchdog-1.7b-v1 | 1.7B base + 16.5M LoRA | 4096 | Analisis blue team con contrato v3 | lfm-open-license-v1.0 | Hugging Face (AJ-Gonzalez) |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible en la informacion | Modelo base generalista | lfm-open-license-v1.0 | Hugging Face (LiquidAI) |
| Clasificadores de trafico o seguridad supervisados | variable | variable | Clasificacion de etiquetas | variable | no disponible |

La comparativa con alternativas especificas de analisis blue team no esta disponible en la informacion proporcionada. El modelo base LFM3-1.7B es el punto de referencia directo: sin el adaptador, la tasa de informes parseables cae a 0.021 y ninguna generacion alcanza la seccion Handoff, segun la tabla de evaluacion del autor.

## Limitaciones y advertencias

- Sesgo de calibracion conocido: el modelo sub-llama a hostile (tasa de sub-llamada de 0.625; solo 11 de 96 predicciones son hostile) y sobre-llama a algunos falsos positivos benignos (tasa de sobre-llamada de 0.409).
- El 16.7% de las generaciones no alcanzo la seccion `## Handoff` dentro del tope de evaluacion de 1200 tokens; la estructura completa y el traspaso comparten esa tasa de 0.833.
- El grounding es alto (0.992), pero el autor recomienda tratar las bandas de veredicto como una opinion a verificar y no como un veredicto autoritativo.
- Riesgo de alucinacion: el modelo puede citar elementos del registro de forma incorrecta en el 0.8% de los casos medidos; en produccion conviene validar las MAC y los numeros citados contra el registro original.
- Limitacion de idioma: solo ingles; no se documenta soporte multilingue.
- Limitacion de contexto: 4096 tokens; los registros mas largos se descartaron durante la curacion del corpus (5 filas) y no hay evidencia de generalizacion por encima de esa longitud.
- Restricciones de licencia: lfm-open-license-v1.0, etiquetada como "other" en Hugging Face; deben revisarse los terminos del modelo base antes de cualquier uso comercial o redistribucion.
- El modelo no es un clasificador ni un generador de JSON o de llamadas a herramientas; no debe integrarse en pipelines que esperen una salida maquina-legible sin un postprocesado del texto estructurado.
- El corpus de entrenamiento combina datos reales de WiGLE con artefactos sinteticos y etiquetas generadas por modelos profesor (deepseek-v4.1-flash), lo que introduce dependencia de la calidad y los sesgos de esas trazas.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AJ-Gonzalez/watchdog-1.7b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Organizacion Observer.to: https://observer.to
- Organizacion Observer Labs en Hugging Face: https://huggingface.co/observer-labs
- Kernel de evaluacion: aliciajgonzalez/watchdog-1-7b-v1-eval (no se proporciona URL directa)
