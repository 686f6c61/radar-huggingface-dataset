# BigFamTLLM/ml-cpt10-anneal

## Resumen

NORKI-ml es un modelo de lenguaje base de 2.115 millones de parametros (2,12B) especializado en noruego (bokmal y nynorsk), desarrollado por el equipo BigFamTLLM en el marco del proyecto IN5640 de la Universidad de Oslo (otono de 2026). Su particularidad es la ruta de entrenamiento: parte de un modelo multilingue preentrenado predominantemente en ingles (80 %, mas danes, aleman y sueco) que nunca habia visto noruego, al que se le sustituyo el tokenizador por uno noruego propio y se le aplico un preentrenamiento continuado sobre el presupuesto completo de datos noruegos, seguido de una fase de annealing.

El modelo es uno de los tres liberados junto al informe del proyecto, uno por ruta de entrenamiento: NORKI-no (desde cero), NORKI-ml (este, adaptado desde un multilingue) y NORKI-da (adaptado desde un modelo danes). Los tres comparten arquitectura, tokenizador noruego, datos y esquema de annealing, por lo que son intercambiables en cualquier script. Es relevante porque demuestra que la adaptacion de un modelo multilingue existente puede igualar o superar a un entrenamiento desde cero con el mismo presupuesto de tokens noruegos, abaratando el coste de crear modelos de calidad para idiomas de bajos recursos.

Se trata de un modelo base puro: no ha recibido ajuste supervisado, ni RLHF, ni DPO. No es un chatbot y su uso previsto es la completacion de texto, el few-shot prompting, la puntuacion de probabilidad de texto noruego y como punto de partida para fine-tuning propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3, 36 capas, hidden size 2.176, 34 cabezas de atencion (17 KV heads), embeddings atados |
| Parametros totales | 2.115.305.088 (2,12B; 2,05B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | noruego (bokmal y nynorsk); entrenado con datos en ingles, danes, aleman y sueco antes de la adaptacion |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3: transformer decoder-only con 36 capas, dimension oculta de 2.176, 34 cabezas de atencion con 17 cabezas KV (GQA) y embeddings atados. El tokenizador es un BPE noruego de 32.000 tokens, sustituido sobre el modelo multilingue original. La precision de los pesos es bfloat16.

El entrenamiento consta de dos fases. Primero, el modelo multilingue de partida habia visto 26.000 millones de tokens en ingles, danes, aleman y sueco antes de la adaptacion. Despues se realizo un preentrenamiento continuado con 26.480 millones de tokens noruegos (el presupuesto completo del proyecto), seguido de una fase corta de annealing. No hubo ajuste supervisado, ni RLHF, ni DPO, ni GRPO. La innovacion principal es metodologica: demuestra que reemplazar el tokenizador y continuar el preentrenamiento sobre un modelo multilingue existente es una ruta viable y competitiva frente a entrenar desde cero para un idioma de bajos recursos.

## Capacidades

- Completacion de texto en noruego (bokmal y nynorsk): continua documentos, frases y parrafos de forma coherente.
- Few-shot prompting: aprende la tarea a partir de ejemplos en el contexto, tal como se evaluo en NorEval.
- Puntuacion de verosimilitud: util para calcular la probabilidad de una secuencia de texto noruego (filtrado, scoring, deteccion de anomalias).
- Comprension lectora basica: responde preguntas extractivas sobre un texto (NorQuAD).
- Conocimiento de idiomas: distingue y completa correctamente en bokmal y nynorsk, con buen rendimiento en ortografia (NCB).
- Completacion de modismos: mejor modelo de los tres en tareas de NorIdiom (0,271 en bokmal y 0,537 en nynorsk a 0 shots).
- No soporta tool calling ni function calling (es un modelo base sin ajuste).
- No soporta modo agente ni razonamiento multi-paso (sin instruction tuning).
- No dispone de capacidades de vision ni audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Completacion de texto editorial: generar continuaciones de articulos, parrafos o frases en noruego a partir de un prefijo, usando `max_new_tokens` para controlar la longitud y evitando instrucciones directas.
- Puntuacion de calidad de corpus noruegos: calcular la log-verosimilitud de cada documento para filtrar texto de baja calidad o detectar contenido anomalo en pipelines de datos.
- Generacion aumentada por recuperacion (RAG) como modelo de completacion: dado un contexto recuperado, completar la respuesta con el formato de few-shot documentado en la model card.
- Fine-tuning para instrucciones: punto de partida para ajuste supervisado y RL, el siguiente paso natural que el equipo no abordo; util para crear un asistente noruego especifico de dominio.
- Evaluacion de modelos noruegos: servir como referencia base en NorEval y en suites de robustez para comparar futuros modelos del idioma.
- Generacion de variantes ortograficas y normalizacion: aprovechar su buen rendimiento en NCB (0,843 a 0 shots) para tareas de correccion o normalizacion de bokmal y nynorsk.
- Investigacion linguistica: analisis de modismos y expresiones idiomaticas noruegas mediante completacion y scoring, dado su mejor resultado en NorIdiom.
- Educacion y practica de idiomas: generar ejercicios de completacion de texto en noruego con contexto controlado.

## Benchmarks y rendimiento

Resultados de NorEval 1.1 con LM Evaluation Harness, promediados sobre todas las variantes de prompt. Eleccion multiple por log-verosimilitud; modismos por decodificacion greedy. En negrita, el mejor de los tres modelos.

| Grupo de tarea | Metrica | Shots | NORKI-no | NORKI-ml | NORKI-da |
|---|---|---|---|---|---|
| Ortografia (NCB) | acc | 0 | 0,844 | 0,843 | **0,858** |
| Comprension lectora (NorQuAD) | F1 | 0 | **0,241** | 0,240 | 0,224 |
| Conocimiento del mundo, bokmal | acc | 0 | 0,298 | **0,304** | **0,304** |
| Conocimiento del mundo, nynorsk | acc | 0 | 0,311 | **0,323** | 0,319 |
| Modismos, bokmal (NorIdiom) | em | 0 | 0,232 | **0,271** | 0,254 |
| Modismos, nynorsk (NorIdiom) | em | 0 | 0,452 | **0,537** | 0,488 |
| Ortografia (NCB) | acc | 1 | 0,875 | 0,861 | **0,879** |
| Comprension lectora (NorQuAD) | F1 | 1 | 0,236 | 0,268 | **0,284** |
| Conocimiento del mundo, bokmal | acc | 1 | 0,300 | 0,301 | **0,304** |
| Conocimiento del mundo, nynorsk | acc | 1 | 0,323 | **0,326** | 0,323 |
| Modismos, bokmal (NorIdiom) | em | 1 | 0,276 | **0,305** | 0,286 |
| Modismos, nynorsk (NorIdiom) | em | 1 | 0,539 | **0,598** | 0,551 |
| Suite de robustez, limpia | acc_norm | - | 0,376 | **0,407** | 0,399 |

En las 12 celdas de NorEval, los dos modelos adaptados nunca son significativamente peores que el entrenado desde cero, y el multilingue es significativamente mejor en 5 (diferencia superior al doble del error estandar combinado). Las ganancias se concentran en comprension lectora y modismos; la ortografia esta saturada y el conocimiento del mundo se mantiene cerca del azar en los tres modelos. En robustez, el modelo pierde 0,042 de media bajo perturbacion, casi todo por la pista enganosa (-0,308); los errores tipograficos y las palabras de idiomas vecinos apenas afectan.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,3 GB solo para pesos; en la practica, 6-8 GB contando cache KV y overhead.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,2 GB; en 4 bits, alrededor de 1,2 GB (cuantizaciones no documentadas oficialmente, pero viables con herramientas estandar).
- GPU recomendadas: A100, H100 o L40S para throughput alto; RTX 4090 y RTX 3090 para desarrollo e inferencia individual.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares con al menos 8 GB de VRAM en bfloat16.
- Opciones de despliegue: transformers (referencia), vLLM, TGI (etiqueta text-generation-inference), llama.cpp y Ollama si se generan pesos GGUF a partir de safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NORKI-ml (este) | 2,12B | 4.096 | Noruego adaptado desde multilingue | no disponible | Hugging Face |
| NORKI-no | no disponible (misma arquitectura) | 4.096 | Noruego desde cero | no disponible | Hugging Face |
| NORKI-da | no disponible (misma arquitectura) | 4.096 | Noruego adaptado desde danes | no disponible | Hugging Face |

Los tres modelos comparten arquitectura, tokenizador, datos y annealing, por lo que la comparacion relevante es de ruta de entrenamiento. En NorEval, NORKI-ml obtiene el mejor resultado en 7 de las 13 filas de la tabla y nunca es significativamente peor que NORKI-no. No se dispone de comparacion con modelos noruegos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un chatbot: no sigue instrucciones ni mantiene conversaciones; usarlo como asistente da resultados pobres.
- No tiene plantilla de chat y a menudo no se detiene solo; es obligatorio fijar `max_new_tokens`.
- Sin ajuste de seguridad: entrenado con texto web, puede producir salidas falsas, sesgadas u ofensivas.
- Conocimiento del mundo muy debil: en NorEval esta solo unos puntos por encima del azar; cualquier dato factico debe tratarse como no verificado.
- Riesgo alto de alucinacion en tareas facticas y de conocimiento general.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas limitados al noruego (bokmal y nynorsk) en la practica; el ingles y las lenguas vecinas solo estuvieron presentes en el preentrenamiento inicial y no se evaluan como salida.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Sensible a pistas enganosas en el prompt: pierde 0,308 en la suite de robustez cuando se introduce una sugerencia erronea.
- Modelo pequeno (2,1B) frente a los modelos abiertos actuales; su rendimiento esta acotado por el presupuesto de 26,48B tokens noruegos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BigFamTLLM/ml-cpt10-anneal
- Modelo base: https://huggingface.co/BigFamTLLM/ml-cpt10
- NORKI-no: https://huggingface.co/BigFamTLLM/NORKI-no
- NORKI-da: https://huggingface.co/BigFamTLLM/NORKI-da
