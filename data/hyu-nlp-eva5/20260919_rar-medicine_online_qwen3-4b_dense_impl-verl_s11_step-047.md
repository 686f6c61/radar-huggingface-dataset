# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-047

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario `hyu-nlp-eva5`. El modelo base pertenece a la familia Qwen3 de Alibaba, empleando una arquitectura transformer densa con aproximadamente 4.022 millones de parámetros. El ajuste se ha realizado mediante el marco de entrenamiento por refuerzo veRL, dentro de una ejecución cuyo identificador es `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, específicamente orientada al dominio de la medicina.

El checkpoint corresponde al paso 47 de dicha ejecución, y la nomenclatura del repositorio sugiere el uso de rúbricas en línea (online rubrics) como señal de recompensa para el ajuste. La relevancia de este artefacto reside en que documenta una trayectoria de entrenamiento con refuerzo aplicada a un modelo denso de 4B en el dominio médico, un enfoque poco común en modelos abiertos de este tamaño. La model card indica que el directorio raíz contiene un modelo en BF16 listo para inferencia, mientras que `original_checkpoint/` conserva los ficheros originales de veRL. El autor restringe el uso a fines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B-Instruct-2507 soporta 262.144 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (directorio raíz en BF16; checkpoint veRL en `original_checkpoint/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507, un transformer de atención estándar sin mezcla de expertos, con 4B parámetros. El ajuste se ha realizado con el framework veRL (un motor de aprendizaje por refuerzo para LLM) sobre una ejecución identificada como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, cuyo nombre indica el uso de rúbricas en línea (online rubrics) como mecanismo de evaluación del dominio médico. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la configuración de hiperparámetros.

Entre los artefactos disponibles, el directorio raíz contiene el modelo en precisión BF16 para inferencia directa, mientras que `original_checkpoint/` almacena únicamente los parámetros del modelo en el formato nativo de veRL. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno, heredada del modelo base instruct.
- Razonamiento y respuesta a preguntas, con especialización declarada en el dominio de la medicina (por el nombre y la configuración del entrenamiento).
- Capacidad de seguir instrucciones (fine-tuning sobre un modelo instruct).
- No se documentan soporte específico de tool calling, function calling, agentes ni modos de razonamiento extendido (etiquetas think) en esta ficha.
- Multilingüismo: no confirmado en la información disponible (el base Qwen3 soporta plurilingüismo, pero no se detalla aquí).

## Casos de uso

- **Asistente de consulta médica preliminar**: el modelo puede responder preguntas sobre síntomas y conceptos clínicos en entornos de investigación, gracias a su especialización declarada en dominio médico y a su capacidad conversacional multirrunda.
- **Generación de material educativo sanitario**: producción de explicaciones sobre patologías, tratamientos o procedimientos para personal no clínico, aprovechando el ajuste en rúbricas de calidad médica.
- **Evaluación comparativa de respuestas médicas**: verse como baseline para medir mejoras frente a Qwen3-4B-Instruct-2507 en tareas de QA clínico dentro de proyectos de investigación.
- **Análisis de casos clínicos sintéticos**: resúmenes estructurados de escenarios médicos ficticios para experimentación y validación de pipelines de NLP clínico.
- **Fine-tuning posterior en subdominios**: al ser un modelo denso de 4B en BF16 con licencia Apache-2.0, puede utilizarse como punto de partida para ajustes adicionales en especialidades médicas concretas.
- **Investigación en RLHF/RL con rúbricas**: el checkpoint documenta una trayectoria de entrenamiento con veRL, útil como referencia reproducible en estudios sobre métodos de refuerzo en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8–9 GB (cálculo a partir de 4,02B parámetros × 2 bytes + overhead), en torno a 10 GB recomendados.
- VRAM en cuantización 8-bit: aproximadamente 5–6 GB; en 4-bit (GGUF/AWQ): aproximadamente 3–4 GB.
- GPU consumer: cabe en tarjetas con 16 GB o más (RTX 4060 Ti, RTX 4080, RTX 4090) en BF16; en cuantizaciones 4/8-bit cabe en tarjetas de 8 GB (RTX 3070, RTX 4070).
- Opciones de despliegue: transformers, TGI (text-generation-inference), vLLM; para cuantización GGUF, llama.cpp u Ollama (no documentado en la ficha, pero compatible con la arquitectura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Estado |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-047 | 4B denso | no disponible | Medicina (RL con rúbricas, paso 47) | Apache-2.0 | checkpoint de investigación |
| Qwen/Qwen3-4B-Instruct-2507 | 4B denso | 262.144 tokens | General (instruct) | Apache-2.0 | modelo base estable |
| Modelos médicos abiertos similares (p. ej. Bio-Medical LLM de 3-7B) | 3-7B | variable | Medicina | variable | no disponible |

No se dispone de datos públicos de benchmarks para realizar una comparativa cuantitativa; la referencia principal es el modelo base Qwen3-4B-Instruct-2507, del cual este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- **Uso restringido**: la model card indica explícitamente "Research use only", por lo que no debe emplearse en producción clínica ni en contextos asistenciales reales.
- **Dominio sensible**: se trata de un modelo con especialización médica; sus respuestas pueden ser incorrectas y no deben usarse como consejo médico.
- **Checkpoint intermedio**: corresponde al paso 47 de una ejecución de entrenamiento por refuerzo, no a un modelo final validado.
- **Riesgo de alucinación**: como todo LLM de 4B, puede generar información clínica falsa de forma convincente.
- **Sesgos**: no se documenta ningún análisis de sesgos ni de evaluación de seguridad.
- **Licencia**: Apache-2.0, pero con la restricción de investigación declarada en la model card.
- **Idiomas**: no se especifica el soporte multilingüe del ajuste, aunque el modelo base soporta múltiples idiomas.
- **Cero tracción comunitaria**: 0 descargas y 0 likes en el momento de la consulta; sin validación externa.
- **Tamaño del repositorio**: 25,7 GB, considerable para un modelo de 4B; probablemente incluye artefactos de entrenamiento (optimizador, checkpoints intermedios).

## Enlaces

- [Hugging Face: hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-047](https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-047)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Framework veRL](https://github.com/volcengine/verl)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
