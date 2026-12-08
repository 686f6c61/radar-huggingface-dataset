# labadain/Labadain-MedQA-QLoRA-LLaMA-3.2-1B-it-Tetun

## Resumen

Labadain-MedQA-QLoRA-LLaMA-3.2-1B-it-Tetun es un adaptador LoRA (QLoRA) que adapta el modelo base Llama 3.2 1B-Instruct al tetun, una lengua de bajos recursos hablada en Timor-Leste, para tareas de respuesta a preguntas de dominio médico. Lo desarrolla el Labadain Research Center (Dili, Timor-Leste) en colaboración con INESC TEC (HumaNISE, Porto, Portugal), con autoría de Gabriel de Jesus y Sérgio Nunes. El modelo resuelve el problema de la escasez de recursos lingüísticos médicos en tetun, ofreciendo un sistema de generación de texto y respuesta a preguntas adaptado a ese idioma.

El artefacto publicado es un adaptador PEFT, no una copia completa de los pesos del modelo base: se carga el checkpoint `unsloth/Llama-3.2-1B-Instruct` (cuantizado en 4 bits) y se le adjunta el adaptador entrenado. El modelo base es un transformer decoder-only de 1.240 millones de parámetros con una ventana de contexto de 128.000 tokens (según la familia Llama 3.2 1B), aunque la model card no detalla explícitamente el contexto efectivo tras el ajuste.

Es relevante ahora porque demuestra la viabilidad del ajuste eficiente de parámetros (QLoRA) para transferir conocimiento médico a lenguas de bajos recursos, y porque publica de forma abierta tanto los datasets traducidos (39.077 pares de QA) como los resultados de evaluación sobre preguntas USMLE traducidas al tetun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.240 millones (modelo base Llama 3.2 1B-Instruct); el adaptador LoRA añade un número reducido de parámetros entrenables (rango y alpha no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 1B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | Base cargado en 4 bits (QLoRA, bitsandbytes); el adaptador se distribuye en safetensors |
| Idiomas soportados | Tetun (tdt); el inglés está presente en los recursos de origen |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo se construye sobre Llama 3.2 1B-Instruct, un transformer decoder-only de 1.240 millones de parámetros. El ajuste se realizó con QLoRA: el modelo base se carga en forma cuantizada (4 bits) mientras los parámetros del adaptador LoRA se entrenan por separado. El adaptador publicado no contiene una copia completa de los pesos del modelo base; la configuración específica (rango, alpha, módulos objetivo) debe consultarse en `adapter_config.json`. El entrenamiento utilizó Unsloth, Transformers y PEFT.

Los datos de entrenamiento proceden de dos colecciones traducidas del inglés al tetun: el dataset de flashcards médicas (33.135 pares de QA) y el dataset de información al paciente WikiDoc (5.942 pares), sumando 39.077 pares de QA disponibles. La traducción se realizó automáticamente con Gemini 2.5 Flash, con refinamiento iterativo de prompts y revisión ortográfica posterior. Un estudio separado de calidad de traducción evaluó 100 documentos médicos (50 pares de QA) con profesionales sanitarios nativos de tetun, considerando precisión médica y fluidez en tetun.

## Capacidades

- Generación de texto y respuesta a preguntas de dominio médico en tetun.
- Seguimiento de instrucciones conversacionales (heredado del ajuste instruct del modelo base).
- Respuesta a preguntas de estilo USMLE (opción múltiple) traducidas al tetun.
- Transferencia cross-lingüe de conocimiento médico del inglés al tetun.
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno.
- Inferencia solo de texto (la model card especifica text-only inference).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Investigación en respuesta a preguntas en tetun: el modelo sirve como base para experimentos de QA médico en una lengua de bajos recursos, aprovechando los 39.077 pares de entrenamiento publicados y los conjuntos de evaluación USMLE traducidos.
- Evaluación de ajuste eficiente de parámetros: permite estudiar el comportamiento de QLoRA sobre un modelo instruct pequeño (1B) al transferir conocimiento a una lengua de bajos recursos, comparando configuraciones de rango y módulos objetivo.
- Prototipos educativos no clínicos: con supervisión adecuada, puede emplearse en materiales de formación sanitaria en tetun, dado que la model card restringe su uso a prototipos educativos no clínicos.
- Estudio de transferencia cross-lingüe: sirve para medir cuánto conocimiento médico en inglés se retiene tras el ajuste en tetun, usando los conjuntos USMLE Step 1, 2 y 3 traducidos.
- Acceso a información sanitaria para pacientes: el dataset WikiDoc de información al paciente sugiere aplicaciones de divulgación sanitaria en tetun, siempre con revisión profesional.
- Base para futuros ajustes: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores sobre el mismo modelo base para ampliar dominios o idiomas.

## Benchmarks y rendimiento

Evaluación sobre 325 preguntas USMLE traducidas al tetun (resultados del QLoRA de Llama 3.2 1B-Instruct en los experimentos Labadain):

| Conjunto de evaluación | Preguntas | Precisión |
|---|---:|---:|
| USMLE Step 1 (tetun) | 94 | 15,96% |
| USMLE Step 2 (tetun) | 109 | 22,94% |
| USMLE Step 3 (tetun) | 122 | 13,93% |
| Media macro entre pasos | 325 | 17,61% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en 4 bits ocupa aproximadamente 1-2 GB, más el adaptador LoRA (de tamaño reducido); el ejemplo de la model card carga el base en 4 bits con bitsandbytes.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente para el base en 4 bits; para precisión completa (fp16) se requieren en torno a 3 GB solo para pesos, más overhead de activaciones.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el ejemplo oficial usa Unsloth + PEFT + Transformers + bitsandbytes; también puede desplegarse con vLLM, TGI o llama.cpp tras fusionar el adaptador con el base y convertir a GGUF (no documentado en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Labadain-MedQA-QLoRA-LLaMA-3.2-1B-it-Tetun | 1B (base) + adaptador LoRA | No disponible (base: 128k) | QA médico en tetun vía QLoRA | llama3.2 | Hugging Face (adaptador) |
| Llama 3.2 1B-Instruct (base) | 1B | 128k | Instruct general multilingüe | llama3.2 | Hugging Face |
| Modelos médicos en lenguas de bajos recursos | No disponible | No disponible | Ajuste específico por idioma | Variable | No disponible |

No se dispone en la información proporcionada de comparaciones con otros modelos médicos en tetun ni con adaptadores equivalentes para lenguas de bajos recursos.

## Limitaciones y advertencias

- Precisión baja en QA médico: la media macro de 17,61% en USMLE traducido indica un rendimiento limitado para uso clínico o decisiones médicas.
- Riesgo de alucinación: al ser un modelo de 1B ajustado sobre datos traducidos automáticamente, puede generar respuestas médicas incorrectas o inventadas.
- Calidad de la traducción: los datos se tradujeron automáticamente con Gemini 2.5 Flash y solo se validaron 50 pares de QA con profesionales, por lo que puede haber errores de traducción en el resto del corpus.
- Sesgos: no se documentan análisis de sesgos; el modelo hereda los del base Llama 3.2 y los de los recursos médicos en inglés traducidos.
- Limitaciones de idioma: el modelo está orientado a tetun; su rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones para uso comercial y requiere cumplir la política de uso aceptable de Meta.
- Uso previsto restringido: la model card limita su uso a investigación, experimentos de transferencia cross-lingüe, evaluación de PEFT y prototipos educativos no clínicos con supervisión.
- El artefacto es un adaptador, no un modelo completo: requiere descargar el modelo base y cargarlo en 4 bits para la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labadain/Labadain-MedQA-QLoRA-LLaMA-3.2-1B-it-Tetun
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Dataset de flashcards médicas: https://huggingface.co/datasets/labadain/Labadain-MedQA-MedAlpaca-Medical-Flashcards-English-Tetun
- Dataset WikiDoc de información al paciente: https://huggingface.co/datasets/labadain/Labadain-MedQA-MeadAlpaca-WikiDoc-Patient-Information-English-Tetun
- Dataset USMLE Step 1 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-1-English-Tetun
- Dataset USMLE Step 2 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-2-English-Tetun
- Dataset USMLE Step 3 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-3-English-Tetun
- Paper (arXiv): https://arxiv.org/abs/2611.00935
