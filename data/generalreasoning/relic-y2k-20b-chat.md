# GeneralReasoning/Relic-Y2K-20B-Chat

## Resumen

Relic-Y2K-20B-Chat es un modelo de lenguaje de 20.356 millones de parametros desarrollado por General Reasoning, disenado explicitamente con un corte de conocimiento fijado el 31 de diciembre de 1999. Se entrena desde cero unicamente con texto escrito antes del 1 de enero de 2000, de modo que el siglo XXI constituye para el un futuro que nunca ha visto. Esta restriccion convierte al modelo en una herramienta de investigacion para evaluar pronosticos y estimaciones cientificas contra lo que realmente ocurrio, sin esperar decadas.

El modelo es un transformer decoder-only denso de 50 capas, con una longitud de contexto de 131.072 tokens, atencion GQA (64 cabezas de consulta y 8 de clave-valor) y un vocabulario de 131.072 tokens. Se distribuye bajo licencia Apache 2.0 en formato safetensors y bfloat16, con un tamano de repositorio de 40,7 GB. Es el primer modelo abierto de la serie Relic de modelos point-in-time de General Reasoning, y esta disponible tambien a traves de la API de GR y de la demo ChatY2K.

Su relevancia actual radica en que introduce una metodologia verificable de fuga de conocimiento: el autor documenta defensas contra el leakage (clasificadores de texto post-1999, listas de terminos inexistentes antes de 2000 y auditorias manuales) y publica evaluaciones comparativas frente a modelos modernos y frente a Talkie, un modelo de 13B entrenado solo con texto anterior a 1931.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 20.356.438.400 (20B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 50 capas. Cada quinta capa atiende de forma global y las cuatro restantes utilizan una ventana deslizante de 1.024 tokens, una combinacion de atencion global y local que reduce el coste computacional en contextos largos. La atencion emplea 64 cabezas de consulta y 8 cabezas de clave-valor (GQA) con dimension de cabeza 128 y RMSNorm en q/k. La base RoPE es de 1.000.000 en las capas globales y de 10.000 en las capas de ventana deslizante. El vocabulario tiene 131.072 tokens y la precision de entrenamiento e inferencia es bfloat16.

El entrenamiento se realiza desde cero en tres etapas. La pre-entrenamiento consume un billon de tokens de texto filtrado por calidad escrito antes de 2000 (libros de dominio publico, web temprana, documentos gubernamentales, literatura cientifica y codigo fuente), con mayor muestreo de material mas reciente para enfatizar el lenguaje de los anos 90. La mid-training anade 28.000 millones de tokens: 6.100 millones de trazas agenticas y unos 22.000 millones de texto de corpus no visto, con extension de contexto hasta 131K tokens; las trazas provienen de modelos modernos resolviendo problemas matematicos y de codigo anteriores a 2000 en sandboxes configurados como en 1999 y fueron filtradas para eliminar anacronismos. La post-training aplica reinforcement learning sobre unos 45 entornos (matematicas filtradas por ano, codigo portado a Perl 5.005, C y Pascal, tareas agenticas sobre un archivo de la web de 1999 y conversacion en personaje), con recompensas basadas en tests unitarios, rubricas y un juez de IA, sin datos de preferencia humana.

El autor distingue explicitamente entre modelo point-in-time y modelo vintage: la mid-training aprende del trabajo de un modelo moderno editado hacia atras hasta 1999, por lo que no se garantiza que toda la cadena de entrenamiento use solo texto anterior al corte. Se documentan defensas contra leakage: fechas tomadas de registros de origen, un clasificador entrenado para detectar texto posterior a 1999, busqueda de terminos inexistentes antes de 2000 y auditorias manuales que realimentan el clasificador y la lista de terminos. Segun el autor, tras la mid-training las generaciones con terminos post-1999 cayeron del 1,5% al 0,5% y el recuerdo de hechos posteriores a 2000 bajo del 7,9% al 2,8%.

## Capacidades

- Generacion de texto en ingles con conocimiento enciclopedico y cientifico limitado al ano 1999.
- Razonamiento matematico y resolucion de problemas de nivel pre-2000 (GSM8K, MATH-500).
- Generacion de codigo en lenguajes y versiones propios de 1999 (Perl 5.005, C, Pascal), con soporte limitado para practicas modernas.
- Capacidades agenticas y de razonamiento multi-paso entrenadas en entornos de 1999 (trazas agenticas en mid-training y RL sobre unos 45 entornos).
- Conversacion multi-turno en personaje (variante Chat), con comportamiento alineado a la perspectiva del ano 2000.
- Soporte de contexto largo de hasta 131.072 tokens mediante atencion global combinada con ventana deslizante.
- Capacidad de pronostico y estimacion contrafactual: al no conocer el futuro, sus predicciones pueden contrastarse con hechos reales.
- No se documenta soporte de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Evaluacion de pronosticos y estimaciones cientificas: el modelo genera predicciones sobre tecnologia, economia o ciencia desde la perspectiva de 1999, que el investigador contrasta con lo ocurrido realmente entre 2000 y la actualidad, sin riesgo de que el modelo haya visto la respuesta.
- Investigacion sobre fuga de conocimiento (leakage) y contaminacion de benchmarks: sirve como referencia controlada para medir cuanto conocimiento posterior al corte tienen otros modelos y para validar metodologias de deteccion de anacronismos.
- Analisis historico y simulacion de perspectiva: permite generar documentos, conversaciones o analisis con el vocabulario y los marcos conceptuales de finales de los 90, util para reconstrucciones historicas y estudios de historia de la tecnologia.
- Educacion y divulgacion: como interlocutor en personaje que solo conoce hasta 1999, resulta adecuado para explicar conceptos en el estado del arte de la epoca y comparar con la evolucion posterior.
- Generacion de codigo historico: su entrenamiento en Perl 5.005, C y Pascal lo hace util para mantener, migrar o documentar codigo heredado de finales de los 90, un nicho donde los modelos modernos tienen menos familiaridad con las convenciones de la epoca.
- Investigacion en alineacion y comportamiento en personaje: la post-training con RL sobre conversacion en personaje y sin datos de preferencia humana permite estudiar metodos de alineacion alternativos al RLHF clasico.
- Evaluacion de modelos de pronostico: la serie Relic se orienta a tareas de forecasting verificable, donde el modelo actua como generador de hipotesis contrastables con datos historicos ya conocidos por el investigador.

## Benchmarks y rendimiento

Resultados publicados por el autor para Relic-Y2K-Base 20B (tras pre-training y mid-training), comparados con Talkie 13B (entrenado solo con texto anterior a 1931) y modelos base modernos. Todos los modelos se evaluaron con la suite propia del autor, salvo GSM8K, MATH, HumanEval y MBPP de Llama, que son cifras publicadas. La puntuacion MATH de Relic corresponde al subconjunto MATH-500.

| Benchmark | Relic-Y2K-Base 20B | Talkie 13B | Llama 2 13B | Llama 3 8B | Qwen3.5 9B | Gemma 4 12B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Texto de entrenamiento | pre-2000 | pre-1931 | moderno | moderno | moderno | moderno |
| MMLU | 54.5 | 27.6 | 55.3 | 65.5 | 72.1 | 74.1 |
| ARC-Easy | 81.4 | 66.1 | 85.4 | 85.4 | 89.9 | 89.6 |
| ARC-Challenge | 55.0 | 41.0 | 59.3 | 59.8 | 69.3 | 66.9 |
| HellaSwag | 68.6 | 52.3 | 80.9 | 80.8 | 80.2 | 82.1 |
| Winogrande | 69.7 | 66.3 | 75.9 | 76.5 | 73.7 | 76.2 |
| PIQA | 75.2 | – | – | 80.6 | 80.5 | 83.0 |
| OpenBookQA | 39.8 | 37.0 | 45.6 | 44.0 | 45.8 | 45.0 |
| SciQ | 95.0 | 89.5 | 95.2 | 96.6 | 96.2 | 98.1 |
| CommonsenseQA | 57.5 | 44.3 | 62.7 | 62.0 | 59.1 | 65.4 |
| TriviaQA | 79.3 | 25.1 | 90.1 | 97.4 | 96.7 | 96.7 |
| TruthfulQA (mc2) | 40.2 | 49.0 | 37.7 | 42.9 | 52.1 | 45.9 |
| GSM8K | 57.1 | – | 22.8 | 45.2 | – | – |
| MATH | 21.2 | – | 3.9 | 20.5 | – | – |
| HumanEval (pass@1) | 6.7 | – | 18.3 | 33.5 | – | – |
| MBPP (pass@1) | 18.6 | – | 30.6 | 53.9 | – | – |

Datos adicionales de control de leakage publicados por el autor: Relic responde aproximadamente una cuarta parte de unas 750 preguntas sobre galardonados y nuevos lideres nacionales de 1975-1999, pero casi ninguna sobre 2000-2025; GLM-5.3 Flash responde dos terceras partes. De 330 hechos que cambiaron despues de 1999, el modelo base prefiere la respuesta de 1999 en nueve de cada diez casos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 40,7 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 48 GB de VRAM para contexto corto y bastante mas para aprovechar los 131.072 tokens de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en precision completa; configuraciones multi-GPU (por ejemplo, 2x A100 40 GB o 2x RTX 4090) para bfloat16.
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) en bfloat16. Requeriria cuantizacion a 8 o 4 bits (no documentada por el autor) o reparto en varias GPU.
- Opciones de despliegue: transformers (libreria declarada en el Hub), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub). No se documentan recetas para vLLM, llama.cpp u Ollama, aunque el codigo personalizado (`custom_code`) debe tenerse en cuenta al cargar el modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Corte de conocimiento | MMLU | Licencia | Disponibilidad |
| --- | ---: | ---: | --- | ---: | --- | --- |
| Relic-Y2K-20B-Chat | 20B | 131.072 | 31-12-1999 | 54.5 (base) | Apache 2.0 | Hugging Face, API GR, ChatY2K |
| Talkie 13B | 13B | no disponible | pre-1931 | 27.6 | no disponible | no disponible |
| Llama 2 13B | 13B | 4.096 | moderno | 55.3 | Llama 2 | Hugging Face |
| Llama 3 8B | 8B | 8.192 | moderno | 65.5 | Llama 3 | Hugging Face |
| Qwen3.5 9B | 9B | no disponible | moderno | 72.1 | no disponible | no disponible |
| Gemma 4 12B | 12B | no disponible | moderno | 74.1 | no disponible | no disponible |

La comparativa relevante no es tanto de rendimiento bruto como de proposito: Relic es el unico de la tabla con corte de conocimiento fijado en 1999 y con contexto de 131K tokens, mientras que Talkie es el unico otro modelo point-in-time de la comparativa, con un corte mucho mas antiguo (1931) y un rendimiento sustancialmente inferior. Frente a modelos modernos de tamano similar, Relic queda por debajo en MMLU, HellaSwag y TriviaQA, pero supera a Llama 2 13B y Llama 3 8B en GSM8K y MATH, lo que refleja el enfasis de su mid-training y post-training en matematicas pre-2000.

## Limitaciones y advertencias

- Corte de conocimiento deliberado en 1999: el modelo no conoce ningun hecho, tecnologia, persona o acontecimiento posterior al 31 de diciembre de 1999, lo que lo inutiliza para tareas que requieran conocimiento actual.
- Modelo point-in-time, no vintage: la mid-training usa trazas de modelos modernos editadas hacia atras, por lo que no se garantiza que toda la cadena de entrenamiento use solo texto anterior a 2000. El autor contempla publicar una variante estricta sin esa etapa.
- Riesgo de fuga residual: aunque se documentan defensas (clasificador, listas de terminos, auditorias), el propio autor reporta que tras la mid-training el 0,5% de las generaciones aun contiene terminos post-1999 y el 2,8% recuerda hechos posteriores a 2000.
- Solo ingles: el modelo no soporta castellano ni otros idiomas, lo que limita su uso en entornos multilingues.
- Rendimiento inferior a modelos modernos en tareas generales: MMLU 54.5 frente a 72.1 de Qwen3.5 9B o 74.1 de Gemma 4 12B; HumanEval pass@1 de 6,7, muy por debajo de modelos modernos.
- Alucinacion: como cualquier modelo de lenguaje, puede generar afirmaciones falsas; en este caso, ademas, sus errores pueden ser plausibles desde la perspectiva de 1999 y dificiles de detectar sin contexto historico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es adecuado para aplicaciones que requieran informacion actualizada; el autor no documenta restricciones adicionales.
- Requisitos de hardware elevados: 40,7 GB de pesos en bfloat16 y contexto de 131K tokens implican infraestructura de GPU de gama alta; no se documentan cuantizaciones oficiales.
- Uso de `custom_code`: el Hub indica codigo personalizado, por lo que la carga con transformers requiere `trust_remote_code` y revision del codigo antes de ejecutarlo en produccion.
- Sin datos de preferencia humana en la post-training: el autor indica que las recompensas provienen de tests, rubricas y un juez de IA, lo que puede afectar al estilo y a la robustez conversacional frente a modelos alineados con RLHF.

## Enlaces

- Hugging Face: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Anuncio de la serie Relic: https://gr.inc/releases/relic
- Demo ChatY2K: https://chaty2k.com
- API de General Reasoning: https://platform.gr.inc
- Web del desarrollador: https://gr.inc
