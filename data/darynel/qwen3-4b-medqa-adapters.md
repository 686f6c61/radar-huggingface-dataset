# dARYNel/qwen3-4b-medQA-adapters

## Resumen

medQA adapters es una colección de adaptadores LoRA publicada por el usuario dARYNel sobre el modelo base Qwen3-4B (en su variante cuantizada a 4 bits de Unsloth), orientada a respuesta de preguntas médicas en inglés, ruso y kazajo. No se trata de un modelo completo, sino de un conjunto de cinco adaptadores PEFT que representan distintas etapas de un proceso de entrenamiento continuado sobre el corpus MedQuAD del NIH, combinando ajuste supervisado, RAFT (Retrieval-Augmented Fine-Tuning) y DPO (Direct Preference Optimization).

El objetivo declarado es mejorar la calidad de las respuestas médicas de un bot previo (`medbot_old`, publicado como dARYNel/qwen3-4b-medQA-kklang) en tres idiomas, con especial énfasis en kazajo, un idioma de bajos recursos. El autor recomienda el adaptador `raft/` combinado con recuperación RAG v2 en el prompt de sistema, que obtiene la mejor puntuación de jueces LLM (3,22 y 2,79 sobre 5 con dos jueces Gemini Flash-Lite). El adaptador `dpo2/` logra el mejor chrF en inglés y ruso y el menor porcentaje de cifras inventadas (19,1 %), aunque empeora en kazajo según los jueces.

Es relevante ahora porque documenta de forma transparente un pipeline completo (SFT, RAFT, DPO) sobre un modelo pequeño de 4B parámetros, con evaluación mediante LLM-as-a-judge y métricas automáticas, y porque reconoce explícitamente sus limitaciones: entre el 29 % y el 39 % de las respuestas contienen algún hecho médico falso. El autor advierte que no es una herramienta médica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (r = alpha = 16, todas las proyecciones) sobre Qwen3-4B, transformer decoder-only con atención completa |
| Parametros totales | 4B en el modelo base; los adaptadores LoRA añaden un número no especificado de parámetros (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | El modelo base indicado es `unsloth/Qwen3-4B-unsloth-bnb-4bit` (bitsandbytes 4 bits); los adaptadores se publican en safetensors PEFT |
| Idiomas soportados | en, ru, kk |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), organizados en subcarpetas `plus_A/`, `plus_B/`, `raft/`, `dpo/`, `dpo2/` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros. Sobre él se entrenan adaptadores LoRA con rango y alpha iguales a 16, aplicados a todas las proyecciones. El pipeline parte de un adaptador previo (`medbot_old`) y avanza en etapas: `plus_A` añade una época adicional sobre las filas de entrenamiento; `plus_B` incorpora paráfrasis de preguntas en ruso y kazajo; `raft` entrena con contexto recuperado de RAG v2; `dpo` aplica DPO v1 desde RAFT con learning rate 5e-6 durante una época (cambio mínimo); y `dpo2` aplica DPO v2 desde RAFT con learning rate 5e-5 durante dos épocas, penalizando cifras inventadas.

Los datos de entrenamiento provienen de MedQuAD (NIH) en inglés, con respuestas traducidas automáticamente a ruso y kazajo. Las 450 preguntas del conjunto de test quedaron excluidas del entrenamiento. El código, los resultados y el informe están en el repositorio de GitHub del autor (https://github.com/darneo/medQA, documento `docs/PROGRESS_REPORT.md`). No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de la fuente MedQuAD y las paráfrasis.

## Capacidades

- Generación de respuestas a preguntas médicas en inglés, ruso y kazajo, con especial atención al kazajo como idioma de bajos recursos.
- Ajuste específico para reducir la invención de cifras y datos numéricos falsos (especialmente en `dpo2/`).
- Integración con recuperación aumentada (RAG v2) mediante contexto inyectado en el prompt de sistema; el adaptador `raft/` está entrenado para ese escenario.
- Respuesta multi-turno heredada del modelo base Qwen3-4B.
- Soporte de tool calling y function calling heredado del modelo base (no validado específicamente en los adaptadores).
- Capacidades multilingües limitadas a en, ru y kk según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas de los adaptadores.

## Casos de uso

- Asistente de información médica en kazajo: el adaptador `raft/` con RAG v2 permite responder preguntas en un idioma con pocos recursos, usando recuperación de documentos para anclar la respuesta y reducir alucinaciones.
- Chatbot de triaje informativo en ruso para clínicas: el modelo puede gestionar conversaciones multi-turno y responder preguntas frecuentes sobre síntomas y procedimientos, siempre con supervisión humana y aviso de que no sustituye a un profesional.
- Generación de material educativo sanitario: a partir de preguntas del corpus MedQuAD, el adaptador `dpo2/` produce respuestas con mayor fidelidad léxica (mejor chrF en inglés y ruso) y menos cifras inventadas, útil para borradores que un revisor humano valida.
- Evaluación comparativa de pipelines RAG: el conjunto de adaptadores (`plus_A`, `plus_B`, `raft`, `dpo`, `dpo2`) sirve como banco de pruebas para medir el impacto de RAFT y DPO en un modelo de 4B, con métricas de jueces LLM y chrF.
- Investigación en alineación para idiomas de bajos recursos: el adaptador `dpo2/` documenta el efecto de DPO con learning rate alto sobre la invención de datos, un caso de estudio reproducible para quienes trabajan en kazajo.
- Despliegue ligero en entornos con recursos limitados: al ser adaptadores LoRA sobre un base de 4B cuantizado a 4 bits, puede ejecutarse en una GPU de consumo con la configuración adecuada, útil para prototipos y demos internas.
- Fine-tuning incremental sobre un bot existente: el pipeline por etapas muestra cómo continuar el entrenamiento de un adaptador previo sin perder el conjunto de test, patrón reutilizable en otros dominios verticales.

## Benchmarks y rendimiento

La model card reporta evaluaciones con dos jueces LLM (Gemini Flash-Lite) sobre una escala de 1 a 5, además de chrF y el porcentaje de cifras inventadas. No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica | Resultado reportado |
|---|---|
| Puntuación de jueces LLM (raft + RAG v2) | 3,22 / 2,79 sobre 5 (dos jueces) |
| chrF en inglés y ruso | mejor con `dpo2/` (valor numérico no especificado) |
| Porcentaje de cifras inventadas (`dpo2/`) | 19,1 % |
| Porcentaje de respuestas con algún hecho médico falso | 29-39 % (jueces LLM) |
| DPO v1 (`dpo/`) | cambio casi nulo respecto a RAFT |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 4B parámetros; en cuantización 4 bits (bitsandbytes) ocupa aproximadamente 2,5-3 GB de pesos, más overhead de activaciones y contexto. Con los adaptadores LoRA cargados, el consumo adicional es mínimo (repo de 0,3 GB).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 permite inferencia cómoda con contexto largo; A100 o H100 para servir varias peticiones concurrentes o fine-tuning adicional.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4 bits, y en 16 GB con holgura para contexto extendido.
- Opciones de despliegue: transformers + peft (como en el ejemplo de la model card), vLLM (requiere fusionar los adaptadores o usar soporte LoRA), llama.cpp/Ollama (requiere convertir a GGUF tras fusionar), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| medQA adapters (este) | 4B (base) + LoRA | no disponible | en, ru, kk | apache-2.0 | Adaptadores especializados en QA médica; 29-39 % de hechos falsos |
| Qwen3-4B (base) | 4B | no disponible | multilingüe amplio | apache-2.0 | Modelo generalista sin especialización médica ni kazajo específico |
| medbot_old (dARYNel/qwen3-4b-medQA-kklang) | 4B (base) + LoRA | no disponible | en, ru, kk | no disponible en la información | Punto de partida del pipeline; sin RAFT ni DPO |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es una herramienta médica: entre el 29 % y el 39 % de las respuestas contienen al menos un hecho médico falso según los jueces LLM.
- El adaptador `dpo2/` reduce las cifras inventadas al 19,1 %, pero empeora en kazajo según los jueces; no hay una configuración que domine en todas las métricas.
- El adaptador `dpo/` (DPO v1) produjo un cambio casi nulo respecto a RAFT, por lo que no aporta mejora práctica.
- Los idiomas cubiertos son únicamente inglés, ruso y kazajo; el rendimiento en otros idiomas no está evaluado.
- Las traducciones al ruso y al kazajo son automáticas, lo que puede introducir errores o sesgos en los datos de entrenamiento.
- La evaluación se basa en jueces LLM (Gemini Flash-Lite) y chrF, no en revisión clínica humana; los resultados deben interpretarse con cautela.
- El modelo base está cuantizado a 4 bits, lo que puede degradar ligeramente la calidad frente a la versión en precisión completa.
- Licencia apache-2.0 permite uso comercial, pero la naturaleza médica del contenido exige supervisión profesional y avisos legales claros en cualquier despliegue.
- Riesgo de alucinación inherente a modelos de 4B en dominios especializados; no se recomienda su uso autónomo en decisiones clínicas.

## Enlaces

- Hugging Face: https://huggingface.co/dARYNel/qwen3-4b-medQA-adapters
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Adaptador previo: https://huggingface.co/dARYNel/qwen3-4b-medQA-kklang
- Repositorio de código y resultados: https://github.com/darneo/medQA
- Informe de progreso: https://github.com/darneo/medQA/blob/main/docs/PROGRESS_REPORT.md
