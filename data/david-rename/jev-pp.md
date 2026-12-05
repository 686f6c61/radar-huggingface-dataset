# david-rename/jev-pp

## Resumen

jev-pp 1.7B es un adaptador LoRA de bajo rango sobre el modelo base Qwen3-1.7B, desarrollado por el autor independiente david-rename. No es un modelo generativo al uso: se trata de un modelo de decisión que recibe un estado textual y una batería de preguntas tipadas, y devuelve una distribución de probabilidad sobre las opciones de cada pregunta en una sola pasada. No escribe texto libre; la respuesta se lee directamente de las probabilidades del siguiente token en la posición de respuesta de cada pregunta.

El modelo forma parte de una familia de tres tamanos construidos con la misma metodologia: jev-pico (0,6 mil millones de parametros), jev-pp 1.7B y jev-pp 14B. Este ejemplar concreto se entreno sobre 160.318 casos generados a partir de 51 conjuntos de datos publicos, en aproximadamente una hora y media sobre una unica GPU NVIDIA L40S. Los adaptadores tienen rango 16 sobre las 7 capas lineales de cada uno de los 28 bloques del transformer base, lo que suma 17,4 millones de pesos entrenados (unos 70 MB).

Su relevancia radica en que aborda una tarea distinta de la generacion abierta: la evaluacion calibrada de afirmaciones y preguntas cerradas sobre un estado, con independencia del orden de las preguntas y con separacion explicita entre lo que un lector "veria" y lo que "se sostiene". El contexto de estado se trunca a 448 tokens, tal como se entreno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptadores LoRA de rango 16 sobre las 7 capas lineales de cada uno de los 28 bloques |
| Parametros totales | 1,7 mil millones (base) + 17,4 millones (adaptadores entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 448 tokens de estado (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | 8 bits (ONNX Runtime, pesos en 8 bits restaurados a 32 bits en carga); adaptadores en safetensors de precision completa |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT), ONNX (modelo completo en 8 bits), GGUF no disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, sobre el que se aplican adaptadores LoRA de rango 16 en las siete capas lineales de cada uno de los 28 bloques. Los adaptadores entrenados suman 17,4 millones de pesos y ocupan unos 70 MB en formato PEFT. La innovacion principal no esta en la arquitectura sino en el paradigma de inferencia: el modelo no genera texto, sino que lee las probabilidades del siguiente token en la posicion de respuesta de cada pregunta. Cada pregunta se evalua de forma aislada respecto a las demas (solo lee el estado y a si misma), de modo que el orden de las preguntas no altera el resultado.

El entrenamiento se realizo sobre 160.318 casos construidos a partir de 51 conjuntos de datos publicos, cubriendo 61 tipos de pregunta, en una hora y media sobre una NVIDIA L40S. La familia incluye un modelo menor (jev-pico, 0,6B) entrenado con solo 3 tipos de caso durante 3 minutos, y un modelo mayor (jev-pp 14B). La model card menciona que el modelo distingue entre preguntas formuladas como "lo que un lector veria" (que devuelve las proporciones de multiples anotadores, segun los conjuntos que las contienen) y preguntas sobre "lo que se sostiene" (que devuelve la unica respuesta que los creadores del conjunto conservaron). No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Evaluacion de afirmaciones con respuesta binaria si/no (tipo `noul`).
- Preguntas de eleccion multiple con entre 2 y 5 opciones (tipo `choice`), etiquetadas en el orden dado.
- Preguntas de puntuacion con niveles de un token cada uno (tipo `score`), por ejemplo escalas de 1 a 5.
- Soporte de criterios (`criteria`) que definen el significado de cada respuesta, tanto para si/no como para niveles de puntuacion.
- Respuesta en una sola pasada con distribucion de probabilidad completa por opcion.
- Independencia del orden de las preguntas: cada pregunta lee solo el estado y a si misma.
- Distincion entre perspectivas de "lector" (proporciones de anotadores) y de "verdad" (respuesta unica conservada).
- Capacidades multilingues: limitadas a ingles segun la model card.
- No soporta tool calling, function calling, agentes ni generacion de texto libre.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de contenido semantica: dado un texto de estado, formular preguntas binarias sobre si contiene discurso de odio, spam o contenido sensible, y usar las probabilidades como puntuaciones calibradas en lugar de umbrales sobre texto generado.
- Evaluacion automatizada de respuestas en entornos educativos: plantear preguntas de tipo `score` con niveles de 1 a 5 sobre la calidad de una respuesta de estudiante, aprovechando la calibracion y la independencia del orden de preguntas.
- Clasificacion multi-etiqueta en pipelines de datos: procesar lotes de textos con preguntas `noul` independientes (por ejemplo, si el texto es una queja, una felicitacion o una consulta) sin que unas preguntas contaminen a otras.
- Anotacion asistida con perspectiva de anotador: usar la formulacion "lo que un lector veria" para obtener distribuciones que reflejen el desacuerdo entre anotadores humanos, util en tareas de NLP con etiquetas ambiguas (NLI, analisis de sentimiento).
- Filtrado y enrutamiento en atencion al cliente: dado un mensaje de cliente como estado, formular preguntas `choice` para determinar la categoria de la incidencia y `score` para estimar la urgencia, con latencias de 1 a 3 segundos en CPU.
- Verificacion de coherencia en bases de conocimiento: comprobar si una afirmacion se sostiene dado un contexto corto (hasta 448 tokens), usando la formulacion de "lo que se sostiene" para obtener la respuesta unica.
- Despliegue en entornos sin GPU: el servidor ONNX funciona en CPU con 1,9 GB de ficheros y 12 GB de memoria al cargar, adecuado para servicios ligeros o entornos edge con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la fidelidad de la version ONNX cuantizada a 8 bits respecto al modelo completo: sobre 52 peticiones de casos reservados, las probabilidades difieren en 0,002 de media, 0,008 en el percentil 95 y 0,011 en el maximo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1,7B en precision completa requiere aproximadamente 3,4 GB en FP16, mas el overhead de los adaptadores (70 MB).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia con PyTorch se puede usar cualquier GPU con suficiente memoria (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, el modelo base de 1,7B es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque la informacion no especifica requisitos minimos exactos.
- Opciones de despliegue: ONNX Runtime en CPU (sin PyTorch, 1,9 GB de ficheros, 12 GB de memoria al cargar); PyTorch con transformers y PEFT en GPU o CPU (`--cpu`); servidor propio incluido en `serve.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una peticion de 1 estado y varias preguntas (unos 100 tokens) tarda entre 1 y 3 segundos en los 2 nucleos de CPU del Space. No se reportan cifras de throughput en GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision calibrada con preguntas tipadas). Como referencia del modelo base, se puede comparar con Qwen3-1.7B, pero no se dispone de datos de rendimiento del adaptador frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jev-pp 1.7B | 1,7B + 17,4M adaptadores | 448 tokens de estado | no disponible | Hugging Face, Space, GitHub |
| Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| jev-pico | 0,6B | no disponible | no disponible | Hugging Face |
| jev-pp 14B | 14B | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo responde en ingles; no soporta otros idiomas.
- El estado de entrada se trunca a 448 tokens, lo que limita el contexto disponible para cada decision.
- No genera texto libre: solo devuelve probabilidades sobre opciones predefinidas, por lo que no sirve para tareas generativas.
- La formulacion de la pregunta altera deliberadamente el resultado (perspectiva de "lector" frente a "verdad"), lo que exige disenar con cuidado las preguntas y los criterios.
- Riesgo de alucinacion: al leer probabilidades del siguiente token, el modelo puede asignar alta confianza a opciones incorrectas si el estado o la pregunta se salen de la distribucion de entrenamiento.
- Sesgos conocidos: no se documentan en la informacion disponible, pero al entrenarse sobre 51 conjuntos de datos publicos puede heredar los sesgos de estos.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite el uso comercial.
- El servidor incluido no tiene autenticacion y escribe nada de las peticiones, pero limita a 64 kilobytes y 16 preguntas por peticion.
- El Space publico duerme cuando no se usa y tarda unos dos minutos en despertar.
- La version ONNX en 8 bits introduce una desviacion media de 0,002 en las probabilidades respecto al modelo completo, con maximo de 0,011 en el percentil 95.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/david-rename/jev-pp
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo menor de la familia: https://huggingface.co/david-rename/jev-pico
- Modelo mayor de la familia: https://huggingface.co/david-rename/jev-pp-14B
- Space de demostracion: https://huggingface.co/spaces/david-rename/jev-pp
- Blog sobre el diseno y la medicion: https://dwood.ai/tuning-the-piano
- Pagina de consulta del modelo: https://dwood.ai/jev-pp
- Repositorio con entrenamiento y resultados: https://github.com/d-/jev-pp
