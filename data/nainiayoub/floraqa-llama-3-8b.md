# nainiayoub/FLoRaQA-Llama-3-8B

## Resumen

FLoRaQA-Llama-3-8B es un adaptador LoRA sobre Meta-Llama-3-8B entrenado para responder preguntas sobre descripciones botanicas en frances. Forma parte del sistema F-LoRA-QA, una arquitectura de dos etapas que primero genera preguntas a partir de una descripcion y despues las responde, reformulando la extraccion de relaciones caracter-especie como un problema de question generation seguido de question answering. Lo desarrolla Ayoub Nainia y colaboradores (Vignes-Lebbe, Mousannif, Zahir) en el marco de un trabajo presentado en RANLP 2025.

El adaptador resuelve un problema muy concreto: extraer de texto botanico descriptivo el estado de un caracter morfologico (numero de foliolos, textura de la lamina, dimensiones de la inflorescencia) tal y como aparece en la descripcion original. El modelo base permanece congelado y solo se entrenan las proyecciones de atencion y feed-forward mediante LoRA con rango 64 y alpha 16, lo que da un repositorio de apenas 0,7 GB sobre los pesos originales de 8B parametros.

Es relevante para equipos que trabajan en biodiversidad, taxonomia asistida o extraccion de informacion en dominios cientificos especializados y de bajos recursos, donde los modelos generalistas rinden mal por falta de terminologia y de estructura discursiva. El adaptador demuestra que un ajuste LoRA pequeno sobre un modelo de 8B puede multiplicar por veinte la calidad de las respuestas en un dominio estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LLaMA 3-8B) con adaptador LoRA |
| Parametros totales | 8B (modelo base) + adaptador LoRA (rango 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (heredada de LLaMA 3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | frances (entrenamiento y evaluacion) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaMA 3-8B, un transformer decoder-only con atencion causal y RoPE. La adaptacion LoRA usa rango r = 64, alpha = 16 y dropout 0,1, con modulos objetivo en las proyecciones de atencion (q, k, v, o) y en las proyecciones feed-forward (gate, up, down). Los pesos del modelo base estan congelados durante el entrenamiento, que se realizo con AdamW con gradientes fusionados y gradient checkpointing en una unica NVIDIA A100 (Google Colab).

Los datos provienen del dataset de instrucciones F-LoRA-QA: 16.962 pares pregunta-respuesta extraidos de 2.913 descripciones de cuatro floras francesas, redactados inicialmente por un modelo general y verificados manualmente. Se reservan 1.697 pares adicionales de una flora no vista para evaluacion. El formato de entrada sigue la plantilla de instrucciones con secciones `Context`, `Question` y `Response` en frances. El adaptador acompanante para la etapa de generacion de preguntas es `nainiayoub/FLoRaQA-Q-Generation-Llama-3-8B`.

## Capacidades

- Respuesta a preguntas sobre descripciones botanicas en frances, devolviendo el estado de un caracter tal y como aparece en el texto fuente.
- Extraccion de informacion morfologica: numero de foliolos, textura de la lamina, dimensiones de inflorescencias y otros caracteres descriptivos.
- Generacion de texto en frances dentro del dominio botanico, con terminologia tecnica precisa.
- Funciona como segunda etapa de un pipeline de dos pasos (generacion de pregunta + respuesta).
- No dispone de tool calling ni function calling entrenados especificamente.
- No soporta vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al frances en la practica; el modelo base soporta mas idiomas, pero el adaptador esta especializado.

## Casos de uso

- Digitalizacion de floras historicas: procesar descripciones escaneadas y extraer automaticamente caracteres morfologicos para alimentar bases de datos de biodiversidad, usando el adaptador como etapa de respuesta sobre preguntas generadas por el adaptador companero.
- Construccion de claves dicotomicas asistidas: dado un caracter y una descripcion, obtener el estado del caracter para poblar matrices de datos taxonomicos.
- Enriquecimiento de catalogos botanicos: completar campos estructurados (filotaxia, indumento, dimensiones) a partir de texto libre en frances.
- Asistencia a taxonomos: herramienta de consulta que responde preguntas concretas sobre una descripcion concreta, reduciendo el tiempo de lectura manual.
- Control de calidad de descripciones: comparar la respuesta del modelo con el campo estructurado esperado para detectar inconsistencias o descripciones incompletas.
- Investigacion en NLP de dominio cientifico: el adaptador sirve como baseline reproducible para experimentos de extraccion de informacion en frances botanico y para comparar metricas de solapamiento frente a metricas semanticas.
- Educacion botanica: demo interactiva (disponible en Hugging Face Spaces) que permite a estudiantes practicar la lectura de descripciones y contrastar respuestas.

## Benchmarks y rendimiento

Evaluacion automatica sobre el conjunto reservado de F-LoRA-QA (1.697 pares de una flora no vista), en porcentaje, modelo base frente al adaptador:

| Metrica | Base | Fine-tuned |
|---|---|---|
| BLEU | 2,18 | 46,94 |
| ROUGE-1 F1 | 5,78 | 78,23 |
| ROUGE-L F1 | 5,60 | 76,08 |
| BERTScore F1 | 63,18 | 92,54 |
| Exact match | 0,24 | 25,04 |

Evaluacion humana por un experto en biodiversidad sobre 100 salidas aleatorias (escala de 5 puntos): precision 4,74, terminologia 4,78, con completitud, relevancia y fluidez tambien por encima de 4. El exact match bajo en terminos absolutos se explica porque un mismo estado de caracter admite varias parafrasis correctas en frances; BERTScore refleja mejor la cercania semantica.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 16 GB para el modelo base de 8B mas el adaptador (0,7 GB adicionales).
- En cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones estandar para LLaMA 3-8B, no publicadas por los autores).
- GPU recomendadas: NVIDIA A100 o H100 para produccion con throughput alto; RTX 4090 (24 GB) suficiente para fp16; RTX 3090 o 4080 validas en 8 bits.
- Cabe en GPUs de consumo con cuantizacion: RTX 3060 de 12 GB en 4 bits, RTX 4070 Ti en 8 bits.
- Opciones de despliegue: transformers + PEFT (referencia oficial), vLLM con soporte LoRA, llama.cpp y Ollama tras fusionar o convertir el adaptador, TGI con adaptadores PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLoRaQA-Llama-3-8B | 8B + LoRA | 8192 | QA botanico en frances | llama3 | Hugging Face |
| FLoRaQA-Q-Generation-Llama-3-8B | 8B + LoRA | 8192 | Generacion de preguntas botanicas | llama3 | Hugging Face |
| Meta-Llama-3-8B (base) | 8B | 8192 | Proposito general | llama3 | Hugging Face |
| Modelos genericos multilingues tipo Mistral-7B-Instruct | 7B | 32k | Proposito general | Apache 2.0 | Hugging Face |

La comparacion cuantitativa con alternativas especializadas no esta disponible: no se han identificado adaptadores publicos equivalentes para QA botanico en frances en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre botanica descriptiva en frances; su uso fuera de ese dominio producira respuestas poco fiables.
- Las respuestas son texto generado, no consultas a una base de datos: deben verificarse contra la descripcion fuente, como hicieron los autores con revision experta.
- Riesgo de alucinacion en caracteres no presentes en el contexto o en descripciones ambiguas.
- Las metricas de solapamiento (BLEU, ROUGE, exact match) subestiman la correccion en este dominio por la variabilidad parafrastica; conviene complementarlas con evaluacion semantica o humana.
- La licencia Llama 3 impone restricciones de uso comercial y requiere aceptar los terminos de Meta; el adaptador hereda esas condiciones.
- El acceso al modelo base esta gobernado por la licencia de Meta y puede requerir solicitud previa.
- No dispone de entrenamiento especifico para tool calling, agentes ni razonamiento multi-paso.
- El pipeline completo requiere ambos adaptadores (generacion y respuesta); usar solo este limita la funcionalidad al escenario de pregunta ya formulada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nainiayoub/FLoRaQA-Llama-3-8B
- Adaptador de generacion de preguntas: https://huggingface.co/nainiayoub/FLoRaQA-Q-Generation-Llama-3-8B
- Demo en vivo: https://huggingface.co/spaces/nainiayoub/flora-qa
- Paper en ACL Anthology: https://aclanthology.org/2025.ranlp-1.91/
- PDF del paper: https://aclanthology.org/2025.ranlp-1.91.pdf
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
