# DISCOStudy/PhenoGemini

## Resumen

PhenoGemini (PhenoGemini-LLM) es un modelo de diagnóstico de enfermedades genéticas desarrollado por DISCOStudy, ajustado a partir de Qwen/Qwen3-30B-A3B-Thinking-2507. En lugar de generar texto libre, realiza un ranking sobre el subespacio de tokens de genes en los logits de la última posición y devuelve una lista priorizada de genes candidatos a partir de los fenotipos del paciente.

El modelo aborda el problema del diagnóstico genético asistido: dado un conjunto de fenotipos clínicos, ordena los genes potencialmente patogénicos. Es relevante porque introduce un mecanismo de predicción restringido al vocabulario de genes (tokens especiales con identificador Entrez), lo que evita la generación abierta y reduce el espacio de salida a una lista ordenada y evaluable.

La versión publicada en diciembre de 2026 corresponde a PhenoGemini-LLM sin router loss, entrenada únicamente con la pérdida de predicción de genes. El repositorio pesa 194,3 GB e incluye pesos base en formato safetensors, un adaptador LoRA y un tokenizador específico con tokens de genes. La información disponible no detalla el número de tokens de entrenamiento ni la longitud de contexto efectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-MoE) con 136 expertos: 128 originales + 8 expertos de genes añadidos; atención ajustada mediante LoRA (q/k/v/o_proj) |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; el modelo base es Qwen3-30B-A3B) |
| Parametros activos | No disponible (el modelo base Qwen3-30B-A3B es MoE con 30B totales y ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos base + adaptador LoRA en `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

PhenoGemini parte de Qwen/Qwen3-30B-A3B-Thinking-2507, un transformer MoE, y le añade 8 expertos de genes a los 128 originales, alcanzando 136 expertos. El entrenamiento afecta a las filas de tokens de genes en los embeddings y en `lm_head`, a las filas de router-gate de los 8 expertos de genes y a los propios 8 expertos. Las capas de atención se ajustan mediante un adaptador LoRA con r=16, alpha=32 sobre q/k/v/o_proj, que debe mantenerse sin fusionar en la inferencia.

El modelo se entrena con la pérdida de predicción de genes; la versión de diciembre de 2026 elimina el router loss y utiliza únicamente esa pérdida. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La inferencia no genera texto: toma los logits de la última posición, enmascara todos los tokens que no pertenecen al subespacio de tokens de genes (`<|PhenoGemini-Special-Token-Entrez-ID-...`) y ordena los genes por logit descendente.

El flujo de uso requiere generar el prompt con PhenoGemini Atlas (https://phenogemini.org/), que incorpora "pacientes gemelos" recuperados de la literatura, y aplicar una función de envoltura (`wrap_prompt`) que inserta el chat template y la etiqueta think de cierre. El prompt no debe terminar con espacios ni saltos de línea, ya que el ranking depende del token final.

## Capacidades

- Ranking de genes candidatos a patogénicos a partir de fenotipos clínicos del paciente, mediante puntuación de logits en el subespacio de tokens de genes.
- Integración con pacientes gemelos recuperados de la literatura para enriquecer el prompt.
- Clasificación y priorización de una lista ordenada de genes con puntuaciones (logits).
- Manejo de tokens especiales de genes con identificadores Entrez.
- No genera respuestas en texto libre: la salida es una lista priorizada de genes.
- Soporte de razonamiento intermedio mediante la plantilla de chat de Qwen3 con etiquetas think.
- Solo inglés.
- No se documentan tool calling, function calling, soporte de agentes, visión ni audio.

## Casos de uso

- Apoyo al diagnóstico clínico de enfermedades genéticas raras: dado un fenotipo detallado del paciente, el modelo ordena genes candidatos para que el genetista priorice pruebas confirmatorias. El ranking restringido al vocabulario de genes reduce el espacio de búsqueda frente a la generación abierta.
- Investigación en cohortes reales: integrado con el pipeline del repositorio (https://github.com/discostudy/phenogemini), permite procesar datos de cohortes y evaluar la recuperación del gen causal en el top-k.
- Enriquecimiento de prompts con pacientes gemelos: combinado con PhenoGemini Atlas, el modelo aprovecha casos similares recuperados de la literatura para mejorar la priorización.
- Evaluación comparativa de modelos de predicción de genes: sirve como referencia para medir ranking de genes con logits en el último token.
- Sistemas de apoyo a la decisión en genética médica: integrable en una plataforma donde el clínico introduce fenotipos y obtiene una lista priorizada con puntuaciones.
- Automatización de triaje de variantes candidatas: en pipelines de análisis genómico, el ranking puede ordenar genes antes de la revisión manual, reduciendo el número de candidatos a inspeccionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 194,3 GB en disco (pesos base en bfloat16 más adaptador LoRA y tokenizador); se recomienda almacenamiento local con al menos esa capacidad.
- El modelo base es un MoE de 30B (Qwen3-30B-A3B) en bfloat16; no se especifica VRAM exacta en la información disponible.
- No se indican GPU recomendadas (A100, H100, RTX 4090) en la información disponible.
- No se confirma si cabe en GPU de consumo; depende del tamaño real de pesos en bfloat16, dato no verificado en la información proporcionada.
- Despliegue: la model card documenta carga con `transformers>=4.56`, `peft>=0.17`, `accelerate` y `torch`, usando `device_map="auto"`, pesos en bfloat16 y el adaptador LoRA sin fusionar.
- No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, ni latencia o throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhenoGemini (PhenoGemini-LLM) | Base Qwen3-30B-A3B + 8 expertos de genes (total no verificado) | No disponible | Sin benchmarks publicados en la información disponible | MIT | Hugging Face: DISCOStudy/PhenoGemini; GitHub y phenogemini.org |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales (MoE) | No disponible en la información proporcionada | No disponible en la información proporcionada | No indicada en la información proporcionada | Hugging Face (Qwen/Qwen3-30B-A3B-Thinking-2507) |

No se dispone de otros modelos comparables de ranking de genes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el modelo se limita a inglés y depende de datos fenotípicos y de la literatura recuperada por Atlas.
- Riesgo de alucinación: el diseño restringe la salida al vocabulario de genes, pero las puntuaciones pueden priorizar genes incorrectos; no se ofrecen métricas de calibración.
- Restricción crítica de uso: el peso base debe usarse siempre junto al adaptador LoRA; `base_model/` por sí solo está incompleto porque la atención se ajustó con LoRA.
- El tokenizador debe ser el del repositorio (`PhenoGemini-LLM/tokenizer/`), ya que los IDs de tokens de genes son específicos.
- El prompt no puede terminar con espacios, saltos de línea u otros blancos al final, porque el ranking depende del token de la última posición.
- La inferencia requiere aplicar `wrap_prompt` y la etiqueta think de cierre conforme a la plantilla documentada.
- Licencia MIT: permite uso comercial, pero no se aclaran responsabilidades en aplicaciones clínicas; el modelo no sustituye el diagnóstico médico.
- No se documentan longitud de contexto ni cuantizaciones, lo que limita la planificación de despliegue en producción.
- El modelo no genera texto libre, por lo que no es adecuado para tareas conversacionales generales o explicaciones clínicas.

## Enlaces

- Hugging Face: https://huggingface.co/DISCOStudy/PhenoGemini
- Repositorio GitHub: https://github.com/discostudy/phenogemini
- Plataforma PhenoGemini Atlas: https://phenogemini.org/
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
