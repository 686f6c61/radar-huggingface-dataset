# Ganesh-Nadkarni/hatemirage-mistral-7b-qlora

## Resumen

HateMirage Mistral-7B QLoRA es un adaptador LoRA entrenado con QLoRA sobre el modelo base `mistralai/Mistral-7B-Instruct-v0.3`. Lo desarrolla Ganesh-Nadkarni como sistema principal presentado a la tarea compartida HateMirage en ICON 2026, centrada en el analisis de comentarios de odio impulsados por narrativas falsas o desmentidas (faux hate) en ingles y en texto code-mixed hindi-ingles. El adaptador resuelve una tarea de anotacion estructurada en tres campos: Target (a quien se dirige el comentario), Intent (el motivo detras del comentario) e Implication (la consecuencia social probable).

El modelo no es un generador de proposito general, sino un adaptador especializado de aproximadamente 173 MB que se carga sobre el modelo base Mistral-7B-Instruct-v0.3. Un unico adaptador sirve para los tres campos, seleccionando la tarea mediante la instruccion del prompt. El repositorio contiene solo los pesos del adaptador, no el modelo base, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que aborda el fenomeno del faux hate, un subtipo de discurso de odio que se apoya en narrativas falsas y resulta mas dificil de detectar que el odio explicito. El modelo esta disenado para un formato de prompt muy concreto y fue evaluado con la metrica oficial de la tarea compartida (media de similitud Sentence-BERT y ROUGE-L F1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.289.966.592 en el modelo base; 41.943.040 entrenables en el adaptador (0,58%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; longitud maxima de entrenamiento de 768 tokens |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con doble cuantizacion (QLoRA); adaptador en safetensors |
| Idiomas soportados | Ingles (en) e hindi-ingles code-mixed (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en sus formatos habituales |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7.000 millones de parametros. La adaptacion se realizo mediante QLoRA: el modelo base permanece congelado en 4 bits NF4 con doble cuantizacion, y se entrenan modulos LoRA con r = 16, alpha = 32 y dropout de 0,05 sobre las proyecciones `down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj` y `v_proj`. En total se entrenaron 41.943.040 parametros, un 0,58% del total.

El entrenamiento utilizo el split etiquetado de HateMirage. Se reservo un 10% de las filas (316 comentarios, semilla 42) y los 2.846 comentarios restantes generaron 8.538 ejemplos de entrenamiento (hasta uno por campo y comentario). La perdida se calculo solo sobre los tokens de respuesta, con los tokens del prompt enmascarados y una longitud maxima de 768 tokens. Se realizo una epoca (534 pasos), batch efectivo de 16, tasa de aprendizaje de 2e-4 con decaimiento lineal, AdamW 8-bit paginado, fp16 y gradient checkpointing. El entrenamiento completo se ejecuto en una unica GPU de Google Colab en aproximadamente 1 hora y 42 minutos.

Una innovacion practica destacable es el diseno de un unico adaptador que cubre las tres tareas mediante instrucciones especificas en el prompt. Ademas, el autor documenta un post-procesado de las generaciones: Intent e Implication se recortan a sus dos primeras frases y cada token de Target se ajusta a la cadena mas cercana entre las 712 cadenas de destino vistas en entrenamiento, con un umbral de similitud de 0,72.

## Capacidades

- Generacion de texto especializada en anotacion de comentarios de odio: produce los campos Target, Intent e Implication a partir de un comentario.
- Analisis de faux hate: identifica objetivos, motivos y consecuencias sociales en comentarios sustentados en narrativas falsas o desmentidas.
- Procesamiento de texto code-mixed hindi-ingles, ademas de ingles.
- Seleccion de tarea mediante instruccion en el prompt con un unico adaptador.
- Generacion determinista configurable (`do_sample=False` en el ejemplo de uso).
- No dispone de soporte documentado de tool calling, function calling, agentes, vision ni audio.
- No se documenta un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede analizar comentarios sospechosos y devolver el objetivo, el motivo y la consecuencia social, ayudando a los equipos de moderacion a priorizar revisiones de faux hate que las herramientas de odio explicito no detectan.
- Investigacion en ciencias sociales y comunicacion: permite anotar grandes volumenes de comentarios con las tres dimensiones (Target, Intent, Implication) para estudiar la difusion de narrativas falsas y su impacto social.
- Construccion de datasets anotados: sirve como anotador automatico de apoyo para preetiquetar corpus en ingles e hindi-ingles antes de la revision humana, reduciendo el coste de anotacion manual.
- Sistemas de alerta temprana: integrado en un pipeline de monitorizacion, puede generar anotaciones estructuradas que alimenten paneles de seguimiento de discurso de odio vinculado a desinformacion.
- Analisis de comunidades code-mixed: su soporte de hindi-ingles lo hace adecuado para plataformas y foros del sur de Asia donde el odio se expresa mezclando idiomas.
- Evaluacion comparativa de modelos: al existir un adaptador companero sobre Qwen2.5-7B-Instruct, permite comparar el comportamiento de dos bases sobre la misma tarea y metrica en experimentos de investigacion.
- Filtrado previo en pipelines de moderacion a gran escala: puede ejecutarse sobre el modelo base cuantizado en 4 bits para clasificar y enriquecer comentarios antes de aplicar modelos mas costosos.

## Benchmarks y rendimiento

Resultados en el conjunto de test oficial (ejecucion principal presentada a la tarea compartida), metrica media de SBERT y ROUGE-L F1:

| Tarea | SBERT | ROUGE-L F1 | Global |
|---|---|---|---|
| Task A (Target) | 0,8257 | 0,7460 | 0,7859 |
| Task B (Intent + Implication) | 0,7485 | 0,4118 | 0,5801 |

Resultados en el conjunto de validacion etiquetado (452 comentarios, puntuado localmente):

| Tarea | SBERT | ROUGE-L F1 | Global |
|---|---|---|---|
| Target (Task A) | 0,8292 | 0,7345 | 0,7819 |
| Intent | 0,7636 | 0,4875 | 0,6255 |
| Implication | 0,6691 | 0,3330 | 0,5011 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo base en 4-bit NF4, el conjunto base mas adaptador ocupa aproximadamente 4-5 GB de VRAM; en fp16 el modelo base requiere alrededor de 14-15 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion; una RTX 4090 o RTX 3090 (24 GB) permite cargar el modelo en fp16 o en 4 bits con holgura.
- Cabe en GPU de consumo: si, en 4 bits cabe en GPUs con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060); en fp16 requiere 16 GB o mas.
- Opciones de despliegue: transformers con PEFT y bitsandbytes (metodo documentado por el autor), vLLM o TGI tras fusionar el adaptador con el modelo base, y llama.cpp u Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El entrenamiento se completo en una unica GPU de Google Colab en aproximadamente 1 hora y 42 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HateMirage Mistral-7B QLoRA | 7B base + adaptador de 41,9M entrenables | No disponible (entrenamiento a 768 tokens) | Anotacion Target/Intent/Implication de faux hate en en/hi | Apache 2.0 | Hugging Face (adaptador) |
| HateMirage Qwen2.5-7B | 7B base + adaptador | No disponible | Misma tarea, modelo de comparacion | No disponible | Hugging Face (adaptador companero) |
| Mistral-7B-Instruct-v0.3 | 7B | No disponible en la informacion | Generacion de texto general | Apache 2.0 | Hugging Face |

El autor indica que el adaptador sobre Mistral fue el mas fuerte de los modelos base comparados, frente al adaptador companero sobre Qwen2.5-7B-Instruct. No se dispone de datos de benchmarks de terceros para una comparacion mas amplia.

## Limitaciones y advertencias

- El adaptador debe cargarse sobre `mistralai/Mistral-7B-Instruct-v0.3`; cargarlo sobre otra base no produce error pero genera texto degenerado.
- El formato de prompt debe respetarse exactamente; anadir ejemplos recuperados o few-shot redujo las puntuaciones en los experimentos del autor.
- El rendimiento en Intent e Implication es notablemente inferior al de Target (ROUGE-L F1 de 0,3330 en Implication en validacion), lo que limita su uso sin revision humana.
- El post-procesado (recorte a dos frases y ajuste de Target a las 712 cadenas de entrenamiento con umbral 0,72) forma parte del pipeline de la presentacion; omitirlo puede degradar los resultados.
- Riesgo de alucinacion en la generacion de motivos y consecuencias sociales, especialmente en comentarios ambiguos o fuera de la distribucion de entrenamiento.
- Cobertura limitada a ingles e hindi-ingles; no hay evidencia de buen rendimiento en otros idiomas.
- Entrenado con un volumen reducido de datos (2.846 comentarios, 8.538 ejemplos) y una sola epoca, lo que puede limitar la generalizacion.
- Es un modelo de analisis de discurso de odio; sus salidas pueden reproducir o amplificar sesgos presentes en los datos de entrenamiento y deben tratarse con cautela en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Mistral-7B-Instruct-v0.3 tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Ganesh-Nadkarni/hatemirage-mistral-7b-qlora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Adaptador companero (Qwen2.5-7B): https://huggingface.co/Ganesh-Nadkarni/hatemirage-Qwen2.5-7B
- Repositorio de codigo (entrenamiento, inferencia y evaluacion): https://github.com/GANESH-NADKARNI/HATEMIRAGE-ICON-2026
- Referencia arXiv citada en las etiquetas: arxiv:2603.02684
