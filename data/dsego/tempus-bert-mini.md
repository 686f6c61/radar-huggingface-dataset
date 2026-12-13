# dsego/tempus-bert-mini

## Resumen

tempus-bert-mini es un clasificador de etiquetado de tokens (token classification) construido sobre google/bert_uncased_L-4_H-256_A-4, un BERT mini de 11 millones de parametros. Lo desarrolla el usuario dsego y su funcion es muy concreta: decidir, para cada numero de un mensaje de chat en ingles que podria ser una hora, si no es una hora, si es una hora de manana o si es una hora de tarde/noche. No es un modelo autonomo: el codigo del repositorio asociado localiza los numeros candidatos y lee sus digitos, y este modelo solo etiqueta cada candidato con una de las tres clases (none, am, pm).

El modelo se distribuye en formato ONNX en dos variantes, int8 (11 MB) y fp16 (21 MB), y esta pensado para inferencia muy ligera en CPU. Segun la model card, responde en torno a 1 ms en una CPU de servidor y 9 ms en una Raspberry Pi 4, lo que lo hace adecuado para extraccion de horas en tiempo real dentro de pipelines de procesamiento de mensajes.

Su relevancia es acotada pero clara: resolver la ambiguedad de las horas en texto conversacional (por ejemplo, distinguir "7" como hora de la manana o de la tarde segun el contexto) sin recurrir a un modelo generativo grande. El punto debil declarado por el autor es la inferencia de la hora del dia implicita por la situacion ("dinner at 7"), donde baja al 79,5 % de acierto en la evaluacion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (google/bert_uncased_L-4_H-256_A-4), 4 capas, 256 de dimension oculta, 4 cabezas |
| Parametros totales | 11 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (11 MB) y fp16 (21 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8.onnx, fp16.onnx) y vocab.txt (WordPiece en minusculas) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens sobre el encoder BERT mini de Google, con 4 capas, 256 dimensiones ocultas y 4 cabezas de atencion (11 millones de parametros). La entrada son input_ids y attention_mask, y la salida son logits por token sobre tres clases: none, am y pm. La clase de un candidato se lee en su primer token. El modelo se exporto a ONNX en dos precisiones, int8 y fp16.

El entrenamiento se realizo con 11.299 mensajes sinteticos generados y revisados por modelos de lenguaje, con una pequena comprobacion humana por muestreo. No se menciona el uso de RLHF ni DPO, ni el numero de tokens de entrenamiento mas alla del conjunto de mensajes. El modelo no incluye la logica de deteccion de candidatos: esa parte vive en el repositorio de codigo (src/tempus/candidates.py y src/tempus/classifier.py).

## Capacidades

- Etiquetado de numeros candidatos a hora en mensajes de chat en ingles con tres clases: no es hora, hora de manana (am) y hora de tarde/noche (pm).
- Reconocimiento de horas escritas con digitos, ademas de "noon" y "midnight".
- Clasificacion por token con lectura de la clase en el primer token del candidato.
- Integracion con codigo externo de busqueda de candidatos y ensamblado de la respuesta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de horas en mensajes de chat: el modelo etiqueta cada numero candidato como am o pm, y el codigo del repositorio ensambla la hora final; es adecuado por su latencia de milisegundos y su tamano de 11 MB.
- Normalizacion de agendas y recordatorios: al procesar mensajes como "meet at 7", el clasificador decide si la cita es de manana o de tarde y permite crear eventos correctos en un calendario.
- Preprocesado en pipelines de asistentes conversacionales: se ejecuta como paso previo ligero en CPU antes de un modelo mayor, reduciendo el coste de inferencia en la deteccion de horas.
- Despliegue en dispositivos de borde: con 9 ms en una Raspberry Pi 4 y 18 ms en un solo hilo, es viable en gateways domesticos o dispositivos empotrados que procesen mensajes localmente.
- Ejecucion en navegador: con unos 4 ms en una pestana de navegador en un Mac con Apple Silicon, sirve para aplicaciones web que necesiten interpretar horas sin enviar datos al servidor.
- Filtrado y enriquecimiento de registros: permite anotar automaticamente bases de datos de mensajes con la hora del dia inferida, util para analitica de conversaciones.
- Moderacion o verificacion de contenido temporal: detecta si un mensaje contiene una hora y de que franja, como paso auxiliar en sistemas de clasificacion de mensajes.

## Benchmarks y rendimiento

Resultados publicados en la model card (exact match por mensaje tras el ensamblado del codigo circundante; la columna de tres ejecuciones corresponde a precision completa):

| Evaluacion | int8.onnx | Media de tres ejecuciones (precision completa) |
|---|---|---|
| Principal (530 mensajes) | 92,8 % | 92,3 % |
| Fresca (378 mensajes de situaciones no vistas en entrenamiento) | 92,6 % | 91,6 % |
| Falsas alarmas en 1.021 mensajes sin hora | 1,8 % | 1,6 % |
| Hora implicita por la situacion, evaluacion principal | no disponible | 79,5 % |
| Hora implicita por la situacion, evaluacion fresca | no disponible | 76,6 % |

Latencia por mensaje, incluyendo busqueda de candidatos y tokenizacion: unos 1,4 ms de mediana en 4 nucleos de un Ryzen 3600 compartido, 9 ms en Raspberry Pi 4 (4 hilos), 18 ms en un solo hilo y unos 4 ms en una pestana de navegador en un Mac con Apple Silicon.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU y pesa 11 MB (int8) o 21 MB (fp16).
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo y en dispositivos de borde; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1,4 ms de mediana por mensaje en 4 nucleos de Ryzen 3600, 9 ms en Raspberry Pi 4 y 4 ms en navegador sobre Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tempus-bert-mini | 11 M | no disponible | 92,8 % exact match (eval principal, int8) | Apache 2.0 | Hugging Face (ONNX) |
| tempus-lfm2.5-230m | 230 M | no disponible | unos 92 % en horas implicitas por la situacion | no disponible | Hugging Face |
| BERT mini base (google/bert_uncased_L-4_H-256_A-4) | 11 M | no disponible | no aplica (modelo base sin fine-tuning para esta tarea) | Apache 2.0 | Hugging Face |

El autor compara explicitamente con tempus-lfm2.5-230m, un modelo generativo de 230 millones de parametros que obtiene alrededor del 92 % en los casos de hora implicita por la situacion, frente al 79,5 % de tempus-bert-mini en esa misma categoria. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles; reconoce horas escritas con digitos, ademas de "noon" y "midnight".
- Debil en situaciones no familiares: cuando la hora del dia solo se deduce del contexto ("dinner at 7"), el acierto cae al 79,5 % en la evaluacion principal y al 76,6 % en la fresca.
- Los datos de entrenamiento y evaluacion son sinteticos, generados y revisados por modelos de lenguaje con una pequena comprobacion humana, lo que puede introducir sesgos de distribucion.
- Tasa de falsas alarmas del 1,8 % en mensajes sin hora, segun la evaluacion del autor.
- No es un modelo autonomo: requiere el codigo del repositorio para localizar candidatos y ensamblar la respuesta; usarlo aislado no produce el resultado esperado.
- Licencia Apache 2.0, igual que el modelo base, lo que permite uso comercial con las condiciones de dicha licencia.
- No se han publicado datos sobre sesgos demograficos ni sobre robustez ante dominios distintos del chat en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsego/tempus-bert-mini
- Repositorio de codigo: https://github.com/dsegovia90/tempus_finetune
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Modelo generativo comparable: https://huggingface.co/dsego/tempus-lfm2.5-230m
