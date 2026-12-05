# dsego/tempus-lfm2.5-230m

## Resumen

Tempus es un ajuste fino del modelo LiquidAI/LFM2.5-230M especializado en una tarea muy concreta: extraer horas de reloj a partir de mensajes de chat en ingles y normalizarlas a formato de 24 horas, infiriendo por contexto si una hora suelta como "7" corresponde a manana o a tarde. Lo desarrolla dsego (dsegovia90) como proyecto de investigacion aplicada sobre el modelo base de Liquid AI, y resuelve el problema clasico de parsing temporal en asistentes conversacionales, donde expresiones ambiguas y ruido contextual complican la extraccion fiable.

El modelo tiene 229.693.184 parametros (unos 230M), se distribuye unicamente en formato GGUF para llama.cpp y esta entrenado solo en ingles. Su propuesta de valor es la eficiencia: responde en torno a 99 ms de mediana en 4 nucleos de CPU sin GPU, con un tamano de fichero de 247 MB en Q8_0, lo que lo hace desplegable en navegador o en entornos sin acelerador.

Es relevante ahora porque demuestra que un modelo pequeno, con un ajuste fino LoRA dirigido y un dataset sintetico de 11.299 mensajes, puede alcanzar un 97,0% de exactitud en su tarea especifica con cero falsos positivos sobre 1.021 mensajes sin hora. No obstante, su licencia LFM Open License v1.0 restringe el uso comercial a organizaciones con menos de 10 millones de dolares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-230M; ajuste fino LoRA rank 16) |
| Parametros totales | 229.693.184 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la configuracion recomendada usa --ctx-size 1024) |
| Tipos de cuantizacion | Q8_0 (247 MB) y Q4_K_M (153 MB) |
| Idiomas soportados | ingles |
| Licencia | LFM Open License v1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base LiquidAI/LFM2.5-230M; lo unico documentado es que Tempus se obtiene mediante un ajuste fino LoRA de rango 16 sobre dicho modelo base, realizado con Unsloth durante 3 epocas sobre 11.299 mensajes sinteticos. Posteriormente los pesos se fusionan (merge) y se convierten a GGUF. La configuracion de entrenamiento concreta esta en `configs/lfm2.5-230m-v2-s1-compact.yaml` del repositorio del autor.

El entrenamiento sigue un formato de prompt conversacional de un solo turno de usuario sin system prompt, con la plantilla `im_start`/`im_end` propia de modelos tipo ChatML. La tarea aprendida es estructural: dada una frase, emitir una linea `texto=HH:MM` por cada hora encontrada (copiando el texto original) o la palabra `none`. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre datos sinteticos generados y verificados por modelos de lenguaje con una revision humana puntual. La innovacion destacable no es arquitectonica sino de producto: un modelo de 230M que resuelve una tarea de extraccion con latencia de decenas de milisegundos en CPU.

## Capacidades

- Extraccion de horas de reloj en mensajes de chat en ingles, normalizadas a 24 horas.
- Desambiguacion de manana/tarde a partir del contexto situacional del mensaje.
- Deteccion de expresiones "noon" y "midnight" ademas de horas escritas con digitos.
- Respuesta controlada: emite `none` cuando no hay hora, evitando falsos positivos en mensajes con numeros no temporales (habitaciones, minutos de video, etc.).
- Generacion de texto conversacional heredada del modelo base, aunque el ajuste esta orientado a la tarea de extraccion.
- Soporte de tool calling / function calling: no disponible como capacidad documentada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: salida estructurada `texto=HH:MM` por linea, pensada para parseo programatico (cliente Python `tempus.client.extract` en el repositorio).

## Casos de uso

- Asistentes de calendario por chat: el modelo procesa mensajes como "meeting at 3" y devuelve `3=15:00`, permitiendo crear eventos sin que el usuario escriba la hora en formato estandar. Es adecuado por su latencia de ~100 ms en CPU y su salida parseable linea a linea.
- Preprocesado en pipelines de NLP conversacional: se puede insertar como etapa de normalizacion temporal antes de un modelo mayor, reduciendo coste y latencia frente a delegar la extraccion en un LLM grande.
- Aplicaciones en navegador: al ejecutarse con llama.cpp en un tab y ocupar 247 MB en Q8_0, encaja en demos web o extensiones que necesitan inferencia local sin servidor.
- Sistemas de recordatorios y notificaciones: la salida `texto=HH:MM` permite mapear directamente a un scheduler; el cero de falsos positivos en 1.021 mensajes sin hora reduce notificaciones erroneas.
- Moderacion y analisis de registros de chat: extraer horas mencionadas en historiales para reconstruir lineas temporales de conversaciones, con la ventaja de que ignora duraciones y periodos vagos por diseno.
- Despliegue en dispositivos de bajos recursos: con Q4_K_M (153 MB) y 72 ms de mediana en 4 nucleos, es viable en Raspberry Pi o contenedores sin GPU para tareas de extraccion a gran escala.
- Filtrado previo en motores de busqueda conversacional: identificar si un mensaje contiene una hora antes de invocar herramientas mas costosas.

## Benchmarks y rendimiento

Los datos publicados por el autor miden exact match por mensaje (todas las horas encontradas, con el span correcto y la lectura en 24 horas correcta). Son resultados del mejor de tres entrenamientos, seleccionado con las mismas evaluaciones; la media de las tres ejecuciones se incluye en la ultima columna.

| Eval | Q8_0 | Q4_K_M | Media de tres ejecuciones (Q8_0) |
|---|---|---|---|
| Principal (530 mensajes) | 97,0% | 95,7% | 96,5% |
| Principal, hora del dia implicita solo por la situacion | 92,1% | 89,3% | 91,0% |
| Fresh (378 mensajes de situaciones no vistas en entrenamiento) | 97,4% | 97,4% | 96,8% |
| Falsos positivos en 1.021 mensajes sin hora | 0 | 0 | 0,2% |
| Latencia CPU, mediana, 4 nucleos de Ryzen 3600 compartido | 99 ms | 72 ms | 98 ms (dos ejecuciones) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; la configuracion recomendada usa `--n-gpu-layers 0 --device none`.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. Cualquier GPU moderna podria ejecutarlo, pero no se documenta.
- Cabe en cualquier CPU consumer: probado en 4 nucleos de un Ryzen 3600 compartido; el fichero Q8_0 ocupa 247 MB y el Q4_K_M 153 MB.
- Opciones de despliegue: llama.cpp (probado en el tag b12292) mediante `llama-server`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: mediana de 99 ms (Q8_0) y 72 ms (Q4_K_M) por mensaje en 4 nucleos; el throughput no se documenta.
- Parametros de ejecucion recomendados: `--threads 4 --threads-batch 4 --parallel 1 --ctx-size 1024 --cache-ram 0 --no-webui`, decodificacion greedy (temperatura 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tempus-lfm2.5-230m (este) | 230M | no disponible (ctx recomendado 1024) | 97,0% exact match (Q8_0); 0 falsos positivos | LFM Open License v1.0 (comercial solo <10M USD ingresos) | GGUF en Hugging Face |
| tempus-qwen3.5-0.8b | 0,8B | no disponible | Mejor en casos dificiles (conserva ambas horas en "dinner at 7? or lunch at noon") | no disponible | Hugging Face (dsego/tempus-qwen3.5-0.8b) |
| LiquidAI/LFM2.5-230M (base) | 230M | no disponible | No especializado en extraccion de horas | LFM Open License v1.0 | Hugging Face |

El autor solo documenta como alternativa el modelo tempus-qwen3.5-0.8b, de mayor tamano y mejor en los casos donde el de 230M pierde una hora. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en ingles.
- Solo reconoce horas escritas con digitos, mas "noon" y "midnight"; las horas escritas con letras ("dinner at seven") no estan soportadas.
- Ignora por diseno duraciones, horas relativas ("in 2 hours") y periodos vagos ("this afternoon").
- La inferencia de manana/tarde en situaciones no familiares es el punto mas debil (~92,1% en Q8_0).
- Puede omitir horas que un modelo mayor conserva: en "dinner at 7? or lunch at noon" devuelve solo el 7, y en "skip to 2:30 in the video, dinner at 7?" no devuelve nada.
- Los datos de entrenamiento y evaluacion son sinteticos, generados y verificados por modelos de lenguaje con revision humana puntual, lo que puede introducir sesgos o huecos de cobertura.
- Licencia LFM Open License v1.0: permite uso comercial solo a organizaciones con menos de 10 millones de dolares de ingresos anuales, y la restriccion se aplica a cualquier uso de este ajuste fino. Leer la licencia antes de un uso comercial.
- Riesgo de alucinacion: aunque el diseno prioriza devolver `none`, no se documenta un analisis de alucinaciones fuera de la tarea de extraccion.
- Requiere decodificacion greedy y un formato de prompt exacto sin system prompt; desviarse de esta configuracion puede degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsego/tempus-lfm2.5-230m
- Repositorio del proyecto (codigo, datos y resultados): https://github.com/dsegovia90/tempus_finetune
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Alternativa de mayor tamano: https://huggingface.co/dsego/tempus-qwen3.5-0.8b
- llama.cpp: https://github.com/ggml-org/llama.cpp
