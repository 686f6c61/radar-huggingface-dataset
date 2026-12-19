# nastyashopska/MamayLM-4B-uk-math-pot-lora

## Resumen

MamayLM-4B-uk-math-pot-lora es un adaptador LoRA (en realidad, pesos fusionados en 16 bits en el repositorio `MamayLM-4B-uk-math-pot`) que especializa el modelo MamayLM-Gemma-3-4B-IT-v1.0 de INSAIT-Institute para resolver problemas de matematicas de quinto curso del sistema educativo ucraniano mediante program-of-thought: el modelo escribe un programa corto en Python cuyo resultado se asigna a la variable `answer`, que posteriormente se ejecuta para obtener la prediccion.

El modelo ha sido desarrollado por nastyashopska en el contexto del curso UCU Artificial Intelligence 2026 y de la competicion de Kaggle "Ukrainian School Math with Small LLMs". Se entrena mediante destilacion sintetica desde Qwen3-4B como profesor, con rejection sampling para verificar la exactitud de los programas generados, y se ajusta con Unsloth y TRL SFTTrainer sobre una unica NVIDIA T4.

Su relevancia radica en que demuestra que un modelo de 4B parametros con un adaptador LoRA ligero (0,2 GB) puede alcanzar un 99,7% de exactitud en validacion en una tarea matematica acotada, superando al modelo base con prompting program-of-thought (90,2%) y acercandose al profesor Qwen3-4B (97,1%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 4B) con adaptador LoRA fusionado; vision tower congelado |
| Parametros totales | Aproximadamente 4B (heredados del modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso 1.024 tokens de longitud de secuencia) |
| Tipos de cuantizacion | No disponible (pesos en 16 bits; el autor recomienda bfloat16 en GPUs modernas y float32 en T4) |
| Idiomas soportados | Ucraniano (uk) en la model card; el tag de la ficha de Hugging Face indica "en" |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Framework de entrenamiento | Unsloth + TRL SFTTrainer |
| Hardware de entrenamiento | 1 x NVIDIA T4 (Kaggle), float16 |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre el se aplica un adaptador LoRA con rango r=16, alpha=16 y dropout=0 sobre las capas de atencion y MLP del modelo de lenguaje, manteniendo congelado el vision tower. Los pesos del adaptador se fusionan en 16 bits para su distribucion.

El entrenamiento se realizo por destilacion sintetica desde Qwen3-4B en modo no-thinking: para cada uno de los 1.220 problemas de entrenamiento de la competicion se generaron 4 soluciones con temperatura 0,7 y top-p 0,95 en formato "plan de una frase + codigo Python que asigna `answer`". Cada programa se ejecuto en un proceso aislado y solo se conservaron las soluciones cuya respuesta coincidia con la respuesta dorada (96,1% de aceptacion; 1.207 de 1.220 problemas resueltos, y los 13 restantes resueltos con hints). Tras eliminar duplicados exactos y limitar a 2 soluciones por problema, el conjunto final fue de 1.715 ejemplos. El ajuste se hizo durante 2 epocas con learning rate 2e-4, AdamW de 8 bits, weight decay 0,01, batch efectivo 16 y perdida solo en la respuesta del asistente, alcanzando una loss final de 0,173 en 9,9 minutos.

## Capacidades

- Generacion de texto en ucraniano orientada a problemas matematicos de quinto curso (29 habilidades del curriculo ucraniano).
- Razonamiento program-of-thought: genera un plan de una frase seguido de codigo Python ejecutable que asigna el resultado a `answer`.
- Generacion de codigo Python para calculos aritmeticos y de resolucion de problemas.
- Conversacional: usa el chat template del modelo base con roles user/assistant.
- Capacidades multilingues muy limitadas: la especializacion es en ucraniano; el tag oficial de la ficha indica "en".
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision (el vision tower esta congelado y no se entrena) ni modo thinking.

## Casos de uso

- Evaluacion academica automatizada de problemas de matematicas de quinto curso en ucraniano: el modelo recibe el enunciado y devuelve un programa Python; el sistema ejecuta el codigo en un sandbox y extrae `answer` para calificar automaticamente.
- Tutoria educativa paso a paso: al generar un plan de una frase y codigo, el estudiante puede ver la logica de resolucion y ejecutar el programa para comprobar el resultado.
- Competiciones de Kaggle o benchmarks de matematicas escolares: el modelo alcanzo 0,98689 en el leaderboard publico de la competicion, lo que lo hace adecuado como baseline o solucion en tareas similares.
- Generacion de datasets sinteticos verificados: el pipeline de rejection sampling usado en el entrenamiento (generar varios programas, ejecutarlos y filtrar por exactitud) puede reutilizarse para crear nuevos datos etiquetados de matematicas escolares.
- Integracion en pipelines de evaluacion automatica de deberes: con 4B parametros y pesos de 0,2 GB, puede desplegarse en una GPU consumer para corregir lotes de ejercicios.
- Prototipado rapido de asistentes matematicos especializados: al ser un LoRA fusionado sobre Gemma 3, se puede cargar con transformers y ejecutar en una T4 o GPU similar para experimentos de investigacion.
- Investigacion sobre destilacion y program-of-thought: el repositorio documenta el pipeline completo (profesor Qwen3-4B, verificacion por ejecucion, conjunto final de 1.715 ejemplos) como referencia reproducible.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de validacion (20% de `train.csv` de la competicion, 306 problemas, estratificado por habilidad, seed=42):

| Modelo | Prompting | Exactitud en validacion |
|---|---|---|
| MamayLM (base) | chain-of-thought | 82,7% |
| MamayLM (base) | program-of-thought, few-shot (2 ejemplos) | 90,2% |
| MamayLM (base) | program-of-thought + self-consistency (5 muestras) | 93,5% |
| Qwen3-4B (profesor, referencia) | program-of-thought | 97,1% |
| Este adaptador | program-of-thought, zero-shot, greedy | 99,7% |

Leaderboard publico de Kaggle (30% del conjunto de test): 0,98689.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en bfloat16 para un modelo de 4B parametros; el autor indica que en T4 (sin bfloat16) debe usarse float32 porque Gemma 3 desborda en float16, lo que eleva el requisito a unos 16 GB.
- GPU recomendadas: NVIDIA T4 (con float32), GPUs con soporte bfloat16 como A100, H100, RTX 4090, RTX 3090 o L4.
- Cabe en GPU consumer: si, en tarjetas con al menos 16 GB (RTX 4090, RTX 4080, RTX 3090) usando bfloat16; en T4 de 16 GB funciona en float32.
- Opciones de despliegue: transformers (documentado en la model card); no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo Gemma 3 fusionado en safetensors deberia ser compatible con las herramientas habituales de ese formato.
- Latencia y throughput: no disponibles. El entrenamiento completo duro 9,9 minutos en una T4, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B-uk-math-pot-lora) | ~4B | No disponible | 99,7% val / 0,98689 Kaggle | Gemma | Hugging Face (0,2 GB) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4B | No disponible | 82,7% CoT / 90,2% PoT few-shot | Gemma | Hugging Face |
| Qwen3-4B (profesor) | ~4B | No disponible | 97,1% PoT | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa se limita a los modelos mencionados en la documentacion del autor; no se dispone de datos de otros modelos de matematicas escolares en ucraniano.

## Limitaciones y advertencias

- Especializacion estrecha: cubre los 29 tipos de habilidad de quinto curso de la competicion; no es un modelo matematico general.
- El codigo generado debe ejecutarse en un proceso aislado con timeout por seguridad; el modelo no produce la respuesta directamente.
- El codigo elimina errores aritmeticos pero no errores de logica: el unico error de validacion fue redondear 468.742 a millares por truncamiento (468.000 en lugar de 469.000).
- Sesgos conocidos: no se documentan, pero al estar entrenado con datos sinteticos destilados de Qwen3-4B puede heredar sesgos del profesor.
- Riesgo de alucinacion: no se cuantifica; el rejection sampling reduce errores en el entrenamiento pero no los elimina en inferencia.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso de Google para modelos Gemma; es necesario revisar los terminos antes de uso comercial.
- Limitaciones de idioma: el modelo esta especializado en ucraniano aunque el tag de la ficha indique "en"; no se garantiza un rendimiento equivalente en otros idiomas.
- Caveat de produccion: el autor advierte que Gemma 3 desborda en float16 en T4 y recomienda bfloat16 en GPUs modernas o float32 en T4.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un proyecto academico sin validacion externa amplia.

## Enlaces

- Repositorio Hugging Face (adaptador): https://huggingface.co/nastyashopska/MamayLM-4B-uk-math-pot-lora
- Pesos fusionados en 16 bits: https://huggingface.co/nastyashopska/MamayLM-4B-uk-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del proyecto: https://github.com/Shopska/HW_4_Shopska
