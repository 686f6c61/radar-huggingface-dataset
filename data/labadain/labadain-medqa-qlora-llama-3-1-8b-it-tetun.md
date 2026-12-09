# labadain/Labadain-MedQA-QLoRA-LLaMA-3.1-8B-it-Tetun

## Resumen

Labadain-MedQA-QLoRA-LLaMA-3.1-8B-it-Tetun es un adaptador LoRA (PEFT) entrenado mediante QLoRA sobre Llama 3.1 8B-Instruct para responder preguntas de tipo médico en tetun, la lengua hablada en Timor-Leste. Lo desarrolla el Labadain Research Center (Dili, Timor-Leste) en colaboración con INESC TEC (HumaNISE, Porto), y aborda un problema clásico de las lenguas de bajos recursos: la práctica ausencia de modelos de instrucción con competencia real en dominios especializados como la medicina.

El artefacto publicado no contiene los pesos completos del modelo base (8B parámetros, transformer denso de Meta), sino únicamente los pesos del adaptador y su configuración, por lo que requiere descargar `unsloth/Llama-3.1-8B-Instruct` para la inferencia. El entrenamiento se apoya en 39.077 pares de pregunta-respuesta médicos traducidos del inglés al tetun, y se evalúa sobre 325 preguntas estilo USMLE también traducidas.

Su relevancia es doble: por un lado, es uno de los pocos recursos públicos para QA médico en tetun; por otro, los resultados de evaluación (21,75 % de precisión media en USMLE) documentan de forma honesta las limitaciones del transfer cross-lingual en dominios de alta exigencia, lo que lo convierte en una referencia útil para investigación más que en una herramienta lista para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador publicado ocupa 0,2 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens) |
| Tipos de cuantizacion | Base cargado en 4 bits (bitsandbytes) durante entrenamiento e inferencia de ejemplo; no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | Tetun (tdt, tet); el inglés está presente en los recursos de origen |
| Licencia | Llama 3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors o cuantizado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo entrenado con QLoRA sobre `unsloth/Llama-3.1-8B-Instruct`. El base es un transformer decoder-only denso de 8B parámetros con atención causal estándar y RoPE; el adaptador se entrena con el base congelado cargado en cuantización de 4 bits, de modo que solo se actualizan los parámetros LoRA. La model card no detalla el rango, alpha ni los módulos objetivo del adaptador; esos datos deben consultarse en `adapter_config.json`. El stack de entrenamiento es Unsloth, Transformers y PEFT.

Los datos de entrenamiento son 39.077 pares de QA médicos traducidos del inglés al tetun: 33.135 del dataset de flashcards médicas MedAlpaca y 5.942 del dataset WikiDoc de información para pacientes. La traducción se realizó automáticamente con Gemini 2.5 Flash, con refinamiento iterativo de prompts y revisión ortográfica posterior; un estudio separado de calidad de traducción evaluó 100 documentos con profesionales sanitarios nativos de tetun, considerando precisión médica y fluidez. No se documenta en la información disponible el uso de RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional e instrucciones en tetun, con el chat template de Llama 3.1.
- Question answering médico: respuestas a preguntas de tipo USMLE y de información para pacientes.
- Razonamiento clínico básico en formato de opción múltiple (evaluado sobre preguntas estilo USMLE Steps 1, 2 y 3).
- Transferencia cross-lingual de conocimiento médico desde el inglés hacia el tetun.
- Capacidades heredadas del base Llama 3.1 8B-Instruct (código, matemáticas, tool calling, agentes) potencialmente presentes, aunque no evaluadas ni garantizadas tras el fine-tuning.
- Capacidades multilingües limitadas al par inglés-tetun en el dominio médico; el resto de idiomas no se ha evaluado.

## Casos de uso

- Investigación en QA médico para lenguas de bajos recursos: punto de partida reproducible para estudiar transferencia cross-lingual de conocimiento clínico hacia el tetun, con datasets y métricas públicos.
- Prototipos educativos no clínicos en tetun: generación de explicaciones y material de estudio médico para formación, siempre con supervisión humana y sin uso diagnóstico.
- Evaluación de PEFT y QLoRA: referencia para comparar configuraciones de adaptadores LoRA sobre Llama 3.1 8B en dominios especializados y lenguas minoritarias.
- Información para pacientes en tetun: respuestas a preguntas frecuentes de salud a partir del corpus WikiDoc, útil en portales de divulgación con revisión editorial.
- Benchmarking de traducción automática médica: permite medir cómo afecta la calidad de la traducción (Gemini 2.5 Flash más revisión) al rendimiento downstream del modelo.
- Base para fine-tuning adicional: el adaptador puede servir como inicialización para tareas relacionadas en tetun (triaje, FAQs hospitalarias) con datasets propios.

## Benchmarks y rendimiento

Evaluación sobre 325 preguntas estilo USMLE traducidas al tetun:

| Conjunto de evaluación | Preguntas | Precisión |
|---|---:|---:|
| USMLE Step 1 (tetun) | 94 | 24,47 % |
| USMLE Step 2 (tetun) | 109 | 21,10 % |
| USMLE Step 3 (tetun) | 122 | 19,67 % |
| Media macro entre steps | 325 | 21,75 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas directas con otros modelos en tetun.

## Requisitos de hardware

- VRAM estimada: con el base en 4 bits (configuración del ejemplo de la model card), en torno a 6-8 GB; en fp16, unos 16 GB para los pesos más overhead de activaciones.
- GPU recomendadas: A100 o H100 para fp16 y batch alto; RTX 4090, RTX 3090 o incluso GPUs de 8 GB en 4 bits para inferencia individual.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en tarjetas de 8 GB o más; en fp16 requiere 16 GB o más.
- Opciones de despliegue: el ejemplo oficial usa Unsloth más PEFT más bitsandbytes; también es posible fusionar el adaptador con el base y servir con vLLM, TGI o llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Labadain-MedQA-QLoRA-LLaMA-3.1-8B-it-Tetun | 8B (adaptador LoRA) | No disponible | QA médico en tetun | Llama 3.1 | Hugging Face (adaptador) |
| Llama 3.1 8B-Instruct (base) | 8B | 128K | Instrucción general multilingüe | Llama 3.1 | Hugging Face |
| Modelos médicos en inglés (p. ej. MedAlpaca, Meditron) | 7B-8B | Variable | QA médico en inglés | Variable | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos en tetun; la comparación con el base y con modelos médicos en inglés es cualitativa y no incluye métricas homogéneas.

## Limitaciones y advertencias

- Precisión baja en conocimiento médico: 21,75 % de media en USMLE en tetun, lejos de un uso clínico fiable; puede producir respuestas plausibles pero incorrectas.
- Riesgo alto de alucinación en un dominio sensible: no debe usarse para diagnóstico, tratamiento ni triaje sin supervisión profesional.
- Calidad de datos dependiente de traducción automática: el corpus se tradujo con Gemini 2.5 Flash y solo 100 documentos se revisaron con profesionales sanitarios.
- Sesgos heredados del base Llama 3.1 y del corpus inglés de origen (MedAlpaca, WikiDoc), trasladados al tetun.
- Cobertura lingüística limitada: no se ha evaluado el rendimiento en otros idiomas ni en variantes dialectales del tetun.
- Licencia Llama 3.1: restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de desplegar en producción.
- El adaptador no incluye los pesos del base: el despliegue requiere descargar y servir el modelo base por separado.
- No hay datos publicados de latencia, throughput ni comportamiento con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labadain/Labadain-MedQA-QLoRA-LLaMA-3.1-8B-it-Tetun
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct
- Dataset de flashcards médicas: https://huggingface.co/datasets/labadain/Labadain-MedQA-MedAlpaca-Medical-Flashcards-English-Tetun
- Dataset WikiDoc de información para pacientes: https://huggingface.co/datasets/labadain/Labadain-MedQA-MeadAlpaca-WikiDoc-Patient-Information-English-Tetun
- USMLE Step 1 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-1-English-Tetun
- USMLE Step 2 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-2-English-Tetun
- USMLE Step 3 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-3-English-Tetun
- Paper (arXiv 2611.00935): https://arxiv.org/abs/2611.00935
