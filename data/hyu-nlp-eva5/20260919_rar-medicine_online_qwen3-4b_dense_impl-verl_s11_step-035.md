# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-035

## Resumen

Este repositorio contiene un checkpoint intermedio (step 35) del modelo Qwen3-4B-Instruct-2507 ajustado mediante refinamiento supervisado con reinformento (RLHF/verl) sobre un conjunto de rúbricas médicas online ("online rubrics medicine"). Lo publica el usuario de Hugging Face `hyu-nlp-eva5` como parte de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`.

El modelo mantiene la arquitectura densa original de Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros, aproximadamente 4 mil millones, en precisión BF16) y hereda su licencia Apache 2.0. El interés radica en que documenta un paso intermedio de entrenamiento con rúbricas médicas, útil para investigar cómo evoluciona el comportamiento del modelo a lo largo del RL y para reproducir experimentos de alineación en el dominio sanitario.

Se trata de un artefacto de investigación (la model card indica explícitamente "Research use only"), no de un modelo listo para producción. El repositorio ocupa 25,7 GB e incluye tanto el modelo BF16 listo para inferencia en la raíz como la carpeta `original_checkpoint/` con los ficheros nativos de veRL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, sin mezcla de expertos) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta 262.144 tokens nativamente, pero este checkpoint no lo documenta) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones GGUF, GPTQ, AWQ ni FP8) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base Qwen3 es multilingue) |
| Licencia | Apache 2.0 (con nota "Research use only" en la model card) |
| Formato de pesos | Safetensors (BF16) en la raiz; ficheros nativos veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de la familia Qwen3 con 4,02 mil millones de parámetros. Sobre esa base se aplicó un ajuste adicional dentro de un pipeline de aprendizaje por refuerzo con rúbricas online en el dominio de la medicina, ejecutado con la librería veRL (identificada por el sufijo `impl-verl` y la carpeta `original_checkpoint/`).

El checkpoint corresponde al paso 35 de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset de rúbricas médicas ni hiperparámetros del algoritmo de RL. El resultado es un modelo denso en BF16 listo para inferencia con `transformers`, más los ficheros de entrenamiento originales de veRL por si se quiere continuar o auditar el proceso.

## Capacidades

- Generación de texto conversacional y de tipo instructivo, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas básicas propias de un modelo de 4B parámetros.
- Generación de código (capacidad del modelo base; no se documenta específicamente en este checkpoint).
- Capacidad multilingüe inherente al modelo base Qwen3 (no declarada formalmente en la model card).
- Modo de razonamiento con etiquetas think, como en la familia Qwen3 (no documentado explícitamente en este checkpoint).
- No se documentan capacidades de visión, audio, tool calling ni agentes específicas para este checkpoint; deben asumirse las del modelo base, sin garantía.

## Casos de uso

- Investigación en alineación médica: usar el checkpoint step 35 para estudiar la curva de mejora intermedia durante el RL con rúbricas y compararla con checkpoints anteriores y posteriores de la misma ejecución.
- Evaluación reproducible de RLHF en el dominio sanitario: el repositorio expone los ficheros originales de veRL, lo que permite auditar pesos y reproducir el entrenamiento en un entorno de investigación con GPUs adecuadas.
- Generación de respuestas médicas de referencia en entornos controlados: como modelo de 4B en BF16, cabe en una GPU de 24 GB y sirve para generar borradores de respuestas a preguntas clínicas que un revisor humano valida.
- Ludificación o evaluación de rúbricas: al haberse afinado con rúbricas online, puede emplearse en tareas de puntuación o crítica de respuestas médicas en pipelines de evaluación interna.
- Base para cuantización e integración en prototipos locales: al estar en formato safetensors estándar, se puede cuantizar a 4 u 8 bits y desplegar en GPUs de consumo para demos internas.
- Estudio de deriva o alucinación tras RL: comparar las salidas del step 35 con las del modelo base Qwen3-4B-Instruct-2507 para detectar cambios en el estilo de respuesta y la tendencia a alucinar contenido médico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, GSM8K, HumanEval, MedQA ni de ningún otro conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: entre 8 y 9 GB (pesos de 4,02 B parámetros más caché KV), por lo que cabe en GPUs de consumo con 12 GB o más.
- Cuantizado a 8 bits (cuando se generen cuantizaciones, no incluidas en el repo): aproximadamente 4,5-5 GB.
- Cuantizado a 4 bits: aproximadamente 2,5-3 GB, apto para GPUs de 8 GB.
- GPUs recomendadas: A100 40 GB, H100 80 GB, L40S, RTX 4090 24 GB o RTX 3090 24 GB; también cabe en RTX 4070 Ti Super o superiores.
- Opciones de despliegue: transformers (pipeline text-generation), text-generation-inference (el tag `text-generation-inference` está presente), además de vLLM, llama.cpp u Ollama si se convierte a GGUF (no se distribuyen conversiones).
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del backend empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento conocido |
|---|---|---|---|---|---|
| hyu-nlp-eva5/…qwen3-4b_dense_impl-verl_s11_step-035 | 4,02 B | no disponible | Apache 2.0 | Hugging Face (checkpoint de investigación) | Sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4,02 B | 262.144 tokens (según model card oficial) | Apache 2.0 | Hugging Face, oficial | Sí, benchmarks públicos de Qwen |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 tokens | Llama 3.1 Community License | Hugging Face, Meta | Sí, benchmarks públicos |
| Gemma 2 2B IT | 2,6 B | 8.192 tokens | Gemma Terms of Use | Hugging Face, Google | Sí, benchmarks públicos |

## Limitaciones y advertencias

- La model card indica explícitamente "Research use only"; aunque la licencia es Apache 2.0, el autor restringe su uso a investigación, por lo que no debe desplegarse en producción sin autorización expresa.
- Es un checkpoint intermedio (step 35) y no el modelo final de la ejecución; su calidad puede estar por debajo tanto del modelo base como del checkpoint final.
- No hay benchmarks publicados; no se puede afirmar que mejore al modelo base Qwen3-4B-Instruct-2507 en tareas médicas ni generales.
- El dominio de ajuste es medicina, lo que introduce riesgo de alucinaciones específicas en el ámbito sanitario; nunca debe usarse como sustituto de diagnóstico o consejo médico profesional.
- No se documentan idiomas soportados ni sesgos conocidos de esta versión concreta.
- No se documentan cuantizaciones ni ficheros GGUF; los usuarios deben generarlos por su cuenta con precaución.
- El repositorio pesa 25,7 GB, la mayor parte por `original_checkpoint/`; la descarga completa es necesaria solo para investigación, no para inferencia.
- La versión de veRL y los hiperparámetros del RL no están documentados en la ficha, lo que limita la reproducibilidad sin consultar el repositorio del usuario `hyu-nlp-eva5`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-035
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
