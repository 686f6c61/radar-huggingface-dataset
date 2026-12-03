# ashishpatel26/angad-hi-100m

## Resumen

Angad-hi-100M es un modelo de lenguaje de 100 millones de parámetros especializado en hindi (escritura devanagari), desarrollado por el usuario ashishpatel26 dentro de su colección Ramayana Series. Se trata de la versión con ajuste de instrucciones (SFT) del modelo base Jambavan-hi-100M, que fue preentrenado desde cero. El modelo resuelve el problema de la generación de respuestas a preguntas en hindi en un entorno de recursos muy limitados: todo el entrenamiento se realizó en una única GPU RTX 3060 de portátil con 6 GB de VRAM en aproximadamente cuatro horas.

La relevancia del modelo es fundamentalmente educativa y experimental: demuestra el ciclo completo de preentrenamiento y ajuste por instrucciones de un transformer tipo Llama a pequeña escala, con mezcla de datos de preentrenamiento durante el SFT para mitigar el olvido catastrófico. No está pensado para uso en producción ni para tareas factuales, sino como línea base reproducible para experimentos de SFT en modelos pequeños y como ejemplo de entrenamiento en hardware de consumo.

La arquitectura es un transformer decoder-only estilo Llama con GQA (12 cabezas de consulta y 4 de clave-valor), 12 capas, dimensión oculta de 768 y una longitud de contexto de 1.024 tokens (aunque el SFT se realizó con ventanas de 512). El modelo se distribuye con licencia Apache 2.0 y solo soporta hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama con GQA (12 cabezas de consulta / 4 de clave-valor), 12 capas, hidden 768 |
| Parametros totales | 100.092.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en el modelo base; 512 tokens en el SFT |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors en precisión original; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Jambavan-hi-100M es un transformer decoder-only con atención de consultas agrupadas (GQA), 12 capas y dimensión oculta de 768, preentrenado desde cero sobre texto en hindi. Sobre él se aplicó un ajuste supervisado (SFT) con 38.681 pares pregunta-respuesta en hindi extraídos del dataset mashriram/AI4Bharat-Indic-Languages-and-Cultures, filtrados a al menos un 80 % de caracteres devanagari, con eliminación de marathi y deduplicación exacta. Se reservaron 393 ejemplos para validación.

La innovación técnica destacable es la mezcla de lotes de preentrenamiento durante el SFT: un 15 % de los micro-lotes se sustituyen por ventanas de texto plano de 512 tokens con pérdida de modelado de lenguaje completa. Esto reduce el "impuesto de alineación" (degradación del modelado de texto plano tras el ajuste por instrucciones) de forma medible. La pérdida se calcula solo sobre los tokens de respuesta. El entrenamiento usó AdamW con tasa de aprendizaje 1e-4 con decaimiento coseno hasta 1e-5, precisión bf16, checkpointing de gradientes, 2 épocas y 2.416 pasos con 32 ejemplos por paso. No hubo RLHF ni DPO.

## Capacidades

- Generación de texto en hindi con formato de pregunta-respuesta mediante la plantilla `<hi>प्रश्न: {pregunta}\nउत्तर:`.
- Respuesta a preguntas simples de conocimiento general en hindi (con alta tasa de error factual).
- Generación de listas numeradas y respuestas con estructura superficial correcta.
- Finalización de respuesta con el token de fin de secuencia `</s>` (id 3).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.
- Monolingüe: solo hindi; no hay soporte multilingüe.

## Casos de uso

- Aprendizaje del ciclo completo de SFT: el modelo sirve como ejemplo reproducible de ajuste por instrucciones sobre un modelo preentrenado desde cero, con código disponible en `scripts/sft.py`, útil para cursos y talleres sobre entrenamiento de LLM en hardware de consumo.
- Línea base para experimentos de mezcla de datos: permite comparar el efecto de mezclar lotes de preentrenamiento (MIX=0.15) frente a no hacerlo, midiendo el impuesto de alineación en perplejidad de texto plano.
- Demostración de GQA a pequeña escala: útil para estudiar el comportamiento de la atención con consultas agrupadas en modelos de 100M de parámetros.
- Generación de respuestas de relleno en hindi para pruebas de pipelines: sirve para validar integraciones de transformers, tokenización SentencePiece y generación con `LlamaForCausalLM` sin coste de cómputo.
- Investigación sobre olvido catastrófico: el modelo documenta explícitamente la degradación de perplejidad en Wikipedia (44,2 → 62,1) y texto web (30,8 → 38,9) tras el SFT, lo que lo convierte en un caso de estudio útil.
- Prototipado de chatbots de juguete en hindi: para demostraciones internas donde la corrección factual no es requisito y el objetivo es mostrar el formato de interacción pregunta-respuesta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos de validación retenidos, con ventanas de 256 tokens. Menor perplejidad es mejor.

| Modelo | Perplejidad respuesta (Q&A) | Perplejidad Wikipedia | Perplejidad Wikipedia + web |
|---|---|---|---|
| Hanuman-hi-42M (base) | 57,7 | 47,1 | 87,8 |
| Angad-hi-42M (SFT, sin mezcla) | 13,9 | 104,7 | 181,9 |
| Jambavan-hi-100M (base) | 28,3 | 44,2 | 30,8 |
| Angad-hi-100M (este modelo) | 10,6 | 62,1 | 38,9 |

El modelo mejora la perplejidad de respuesta frente al Angad de 42M (10,6 frente a 13,9) y reduce el impuesto de alineación en texto plano de forma notable respecto al Angad-42M (Wikipedia 62,1 frente a 104,7; web 38,9 frente a 181,9). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K; el autor indica que la evaluación en IndicGLUE e IndicQA está planificada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en precisión original (bf16/fp32 según el checkpoint); menos de 1 GB en cualquier cuantización de 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una RTX 3060 de portátil con 6 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660, e incluso en CPU para inferencia.
- Opciones de despliegue: transformers con `LlamaForCausalLM` y tokenizador SentencePiece (`spm.model`); compatible con text-generation-inference según los tags del repositorio. No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (100M de parámetros) se espera una latencia de milisegundos por token en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad Q&A | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Angad-hi-100M | 100M | 1.024 (512 en SFT) | 10,6 | Apache 2.0 | Hugging Face |
| Angad-hi-42M | 42M | No disponible | 13,9 | No disponible | Hugging Face |
| Jambavan-hi-100M (base) | 100M | 1.024 | 28,3 | No disponible | Hugging Face |
| Hanuman-hi-42M (base) | 42M | No disponible | 57,7 | No disponible | Hugging Face |

Las alternativas comparables son los propios modelos de la Ramayana Series del mismo autor. No se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Alucinación severa: el propio autor documenta respuestas médicamente incorrectas ("añadir sal y azúcar") y respuestas sin sentido sobre el festival de Holi. El modelo ha aprendido la forma de responder, no la veracidad.
- No apto para uso factual, médico, legal, financiero ni educativo.
- Sin alineación de seguridad: no se aplicó RLHF ni DPO.
- Solo un turno: no mantiene conversaciones multi-turno.
- Contexto limitado: 512 tokens en el SFT y 1.024 en el modelo base; insuficiente para documentos largos.
- Impuesto de alineación residual: la perplejidad en texto plano sigue aumentando tras el SFT, aunque la mezcla la reduce.
- Sesgos y artefactos: el autor advierte de artefactos de traducción automática y contenido centrado en Occidente heredados del dataset.
- Restricción de licencia de datos: aunque el modelo es Apache 2.0, el dataset de entrenamiento no tiene licencia explícita; debe verificarse antes de un uso comercial.
- Sin evaluación en benchmarks estándar (IndicGLUE, IndicQA pendientes).
- Monolingüe: no comprende ni genera otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishpatel26/angad-hi-100m
- Modelo base: https://huggingface.co/ashishpatel26/jambavan-hi-100m
- Modelo predecesor (42M): https://huggingface.co/ashishpatel26/angad-hi-42m
- Colección Ramayana Series: https://huggingface.co/collections/ashishpatel26/ramayana-series-indic-llms-from-scratch-6af7e87d0a621b28fed81feb
- Página del proyecto: https://ashishpatel26.github.io/ramayana-llm/
- Dataset de entrenamiento: https://huggingface.co/datasets/mashriram/AI4Bharat-Indic-Languages-and-Cultures
- Código de entrenamiento SFT: https://github.com/ashishpatel26/Indian-Language-llm-model/blob/main/scripts/sft.py
