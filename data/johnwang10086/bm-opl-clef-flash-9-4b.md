# JohnWang10086/BM-OPL-Clef-Flash-9.4B

## Resumen

BM-OPL-Clef-Flash-9.4B es un adaptador PEFT (LoRA) sobre el modelo base Cloudflare/clef-flash, un transformer de 9.400 millones de parametros con licencia Apache-2.0. Lo desarrolla JohnWang10086 y esta orientado a una tarea muy concreta: la clasificacion clinica de conversaciones de salud mental y lineas de ayuda, devolviendo probabilidades calibradas para etiquetas diagnosticas sin generar texto libre. El repositorio pesa 0,3 GB, lo que confirma que se distribuyen unicamente los pesos del adaptador, no el modelo completo.

El modelo resuelve un problema practico de la NLP clinica: convertir el juicio de un profesional (riesgo de suicidio, distorsiones cognitivas, tipo de pregunta del consejero, gravedad de sintomas) en probabilidades reproducibles y calibradas. Para ello define tres tipos de salida: etiquetas de eleccion (Yes/No/Not enough info), probabilidades continuas de 0 a 100 por ciento y escalas ordinales de gravedad. La model card menciona 48 etiquetas supervisadas y la posibilidad de consultar etiquetas personalizadas descritas en lenguaje natural en tiempo de inferencia.

Es relevante ahora porque aplica el paradigma "system-one" (respuesta directa en una sola pasada, sin cadena de razonamiento) a un dominio sensible donde la latencia y la trazabilidad importan. Soporta ingles, chino, coreano, japones y espanol, y el autor lo publica bajo Apache-2.0. La ficha se basa unicamente en la informacion disponible en Hugging Face y en la model card; no hay datos publicos de benchmarks ni de evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Cloudflare/clef-flash) con adaptador PEFT/LoRA |
| Parametros totales | 9.400 millones (modelo base); el adaptador distribuido ocupa 0,3 GB |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la model card indica ejecucion en BF16 (~22 GB) |
| Idiomas soportados | en, zh, ko, ja, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Cloudflare/clef-flash, un transformer de 9.400 millones de parametros. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, tipo de atencion) ni el numero de tokens de entrenamiento del adaptador. El enfoque de entrenamiento es de clasificacion supervisada sobre corpus anotados de consejeria y lineas de ayuda: la model card cita CBT-BENCH (subconjunto CBT-CD), Psy-Insight, daicwoz, CrisisTextLine (CTL), el marco de cuatro familias de indicadores de suicidio de UMD, care_bench, convcounsel, CPsDD y la simulacion PE-Therapy (Thousand Voices of Trauma).

La innovacion tecnica declarada es el paradigma "system-one": el modelo produce probabilidades calibradas en una sola pasada, sin generar texto intermedio ni cadena de razonamiento. El codigo de entrenamiento e inferencia esta en el repositorio github.com/ZeqiangWangAI/BM-OPL. No se especifican en la informacion disponible detalles sobre RLHF, DPO, composicion exacta del dataset ni proceso de calibracion (temperatura, Platt scaling u otros).

## Capacidades

- Clasificacion clinica multi-etiqueta de conversaciones de salud mental con probabilidades calibradas.
- Tres formatos de salida: eleccion (Yes/No/Not enough info), probabilidad continua (0-100 por ciento) y escala ordinal de gravedad.
- 48 etiquetas supervisadas agrupadas en areas como estado y emociones del cliente, entorno familiar y social, y comportamiento del consejero.
- Etiquetas personalizadas: permite consultar etiquetas clinicas nuevas descritas en lenguaje natural en tiempo de inferencia.
- Deteccion de riesgo de suicidio: indicadores, gravedad en escala 0-3 y cribado por parte del consejero.
- Analisis de la conducta del terapeuta: pregunta abierta frente a cerrada, consejo directo, senal de seguridad no detectada.
- Identificacion de distorsiones cognitivas segun la tradicion de Beck (10 tipos).
- Etiquetado de emociones finas (11 clases, incluidas culpa y verguenza).
- Capacidades multilingues en ingles, chino, coreano, japones y espanol.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Triaje de lineas de ayuda: el modelo procesa la conversacion completa y devuelve la probabilidad de suicidalidad y la gravedad en escala 0-3, lo que permite priorizar casos severos en la cola de atencion sin que un humano lea cada transcript primero.
- Control de calidad de consejeros: clasifica cada turno del terapeuta como pregunta abierta o cerrada y detecta senales de seguridad no atendidas, util para auditorias y formacion de personal.
- Investigacion clinica a escala: aplica las 48 etiquetas supervisadas sobre grandes volumenes de transcripts para construir cohortes y estudiar prevalencia de distorsiones cognitivas o temas vitales.
- Sistemas de alerta en produccion: al devolver probabilidades calibradas en una sola pasada, encaja en pipelines de monitorizacion con umbrales configurables (por ejemplo, alertar si la probabilidad de riesgo severo supera el 60 por ciento).
- Anotacion asistida: preanota corpus de consejeria con las etiquetas del modelo para que anotadores humanos revisen y corrijan, reduciendo el coste de etiquetado.
- Analisis multilingue de foros y chats de apoyo: cubre conversaciones en espanol, ingles, chino, coreano y japones, util para plataformas internacionales de bienestar emocional.
- Etiquetado personalizado por dominio: un servicio de salud laboral puede definir etiquetas propias (por ejemplo, "menciona carga laboral como causa") y consultarlas sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB en BF16 segun la model card; en cuantizacion de 8 bits cabria en torno a 10-11 GB y en 4 bits en torno a 5-6 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: A100 (40/80 GB) o H100 para BF16 sin restricciones; L40S o RTX 6000 Ada con 48 GB tambien son suficientes.
- GPU de consumo: una RTX 4090 (24 GB) puede ejecutar el modelo en BF16 al limite; con cuantizacion de 8 o 4 bits cabria en RTX 3090, 4080 o 4090 con holgura.
- Opciones de despliegue: el adaptador es PEFT, por lo que requiere cargar el modelo base con la libreria transformers y peft; para servicio de alta concurrencia se puede usar vLLM o TGI con soporte LoRA, y llama.cpp u Ollama solo si se fusionan y convierten los pesos a GGUF (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-Clef-Flash-9.4B | 9,4B (base) + adaptador PEFT | no disponible | Clasificacion clinica de salud mental | Apache-2.0 | Hugging Face |
| Cloudflare/clef-flash | 9,4B | no disponible | Modelo base de proposito general | Apache-2.0 | Hugging Face |
| Modelos de clasificacion clinica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos especificos de clasificacion clinica calibrada con los que comparar parametros, contexto o rendimiento. La unica comparacion fiable es con su propio modelo base, del que hereda arquitectura y tamano pero no la especializacion en etiquetas clinicas.

## Limitaciones y advertencias

- No es un dispositivo medico ni sustituye el juicio clinico; sus salidas son probabilidades estadisticas y no diagnosticos.
- Riesgo de alucinacion en etiquetas personalizadas descritas en lenguaje natural: al no estar supervisadas, su calibracion no esta garantizada.
- Sesgos potenciales derivados de los corpus de anotacion (CrisisTextLine, daicwoz, CBT-BENCH y otros), cuya composicion demografica y cultural no se detalla.
- Cobertura linguistica declarada pero no evaluada: no hay datos publicos de rendimiento por idioma, y el espanol podria estar infrarrepresentado frente al ingles.
- Longitud de contexto no documentada, lo que impide garantizar el rendimiento en conversaciones muy largas.
- El adaptador requiere cargar el modelo base de 9,4B, por lo que el coste real de despliegue es el del modelo completo, no el del repositorio de 0,3 GB.
- Sin benchmarks publicados ni evaluacion independiente: no se puede verificar la calibracion declarada en produccion.
- Uso comercial permitido por Apache-2.0, pero conviene revisar las condiciones del modelo base y las implicaciones regulatorias del tratamiento de datos de salud.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-Clef-Flash-9.4B
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de codigo BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
