# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-050

## Resumen

Checkpoint de ajuste fino de Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario hyu-nlp-eva5 en el marco de un experimento de investigación denominado `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, correspondiente al paso 50 de entrenamiento con veRL sobre rúbricas en línea del dominio médico. El modelo conserva la arquitectura densa del Qwen3-4B original, con aproximadamente 4.411 millones de parámetros y pesos en safetensors de precisión BF16.

Se trata de un artefacto de investigación, no de un modelo de producción: la propia model card indica "Research use only", no incluye datos de idiomas soportados ni resultados de evaluación, y el repositorio ocupa 26,5 GB por incluir tanto los pesos BF16 para inferencia como el directorio `original_checkpoint/` con los ficheros veRL de parámetros. Su relevancia es acotada: sirve para reproducir o inspeccionar una etapa concreta de un pipeline de alineamiento por rúbricas aplicado a medicina, y como punto de partida para estudios comparativos entre pasos de entrenamiento.

La etiqueta `online-rubrics` sugiere una metodología de recompensa basada en rúbricas generadas o evaluadas en línea (al estilo de RLVR o RL con rúbricas textuales), aunque la model card no detalla el algoritmo, el volumen de datos ni la composición del corpus médico utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.411.424.256 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (model card: "Research use only") |
| Formato de pesos | safetensors (BF16); checkpoint veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda el bloque transformer denso de Qwen3-4B-Instruct-2507, base sobre la que se ha realizado un ajuste fino con veRL (framework de reinforcement learning para LLM de Volcengine). El nombre del experimento indica una fase de entrenamiento con rúbricas en línea aplicadas al dominio médico (`rar-medicine_online`), con semilla 11 (`s11`) y el paso 50 como checkpoint exportado. La model card no especifica el número de tokens de entrenamiento, la composición del dataset médico, ni si se aplicaron etapas previas de SFT o DPO.

El repositorio incluye dos artefactos: en la raíz, el modelo completo en BF16 listo para inferencia con `transformers`; en `original_checkpoint/`, los ficheros nativos de veRL con únicamente los parámetros del modelo. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, hibridaciones SSM, etc.) ni detalles del proceso de recompensa por rúbricas.

## Capacidades

- Generación de texto conversacional en el dominio general, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta textual orientados a contenido médico, presumiblemente reforzados por el ajuste con rúbricas del dominio.
- Etiquetas think presumiblemente disponibles al ser un derivado de la familia Qwen3, aunque la model card no lo confirma explícitamente.
- Soporte multilingüe: no disponible en la información proporcionada (depende del modelo base).
- Tool calling, function calling o modo agente: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es únicamente `text-generation`.

## Casos de uso

- Reproducción de experimentos de RL con rúbricas: el directorio `original_checkpoint/` permite reanudar el entrenamiento veRL en el paso 50 para comparar configuraciones o semillas.
- Evaluación comparativa entre pasos de entrenamiento: los checkpoints intermedios de una misma ejecución sirven para medir cómo evoluciona la calidad de respuesta médica a lo largo del ajuste.
- Prototipado de asistentes de preguntas y respuestas médicas en entorno de laboratorio: el modelo puede generar respuestas a consultas clínicas sencillas, siempre con validación experta y sin uso en producción.
- Análisis de sesgos y seguridad en modelos médicos: útil como sujeto de estudio para medir alucinaciones, cobertura de idiomas o adherencia a guías clínicas en un modelo ajustado específicamente en medicina.
- Generación de resúmenes de artículos o notas clínicas sintéticas: aplicable en pipelines de investigación que necesiten texto de dominio médico controlado.
- Investigación sobre metodologías de recompensa: permite comparar el efecto de rúbricas en línea frente a otros esquemas (RLHF clásico, DPO) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, MedQA, PubMedQA, HumanEval ni de ningún otro conjunto, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 9 GB solo para pesos (4,41 mil millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12 GB.
- Con cuantización a 8 bits (no publicada oficialmente) se reduciría a unos 4,5 GB de pesos; a 4 bits, a unos 2,2 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para BF16 con contexto moderado; A100 o H100 solo si se necesita mayor contexto o concurrencia.
- Cabe en GPU de consumo (RTX 4090, 4080 con cuantización, incluso 3060 de 12 GB en 4 bits), siempre que se obtengan cuantizaciones GGUF/AWQ a partir de los pesos publicados.
- Opciones de despliegue: `transformers` (compatible con text-generation-inference según los tags), vLLM o llama.cpp/Ollama tras convertir a GGUF. No se documentan configuraciones probadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-050 | 4,41 B | no disponible | no disponible | Apache 2.0 (research use only) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,1 B aprox. | no disponible en esta ficha | benchmarks públicos del autor original | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (pre-entrenado) | 4,1 B aprox. | no disponible en esta ficha | benchmarks públicos del autor original | Apache 2.0 | Hugging Face |
| Otros ajustes médicos sobre Qwen3-4B | variable | no disponible | no disponible | variable | Hugging Face |

La comparación relevante es frente a su modelo base: este checkpoint solo se diferencia por el ajuste fino con rúbricas en línea del dominio médico y el paso 50 concreto, sin métricas publicadas que permitan afirmar mejoras.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research use only"; no debe desplegarse en entornos clínicos ni de producción sin evaluación independiente.
- Ausencia total de evaluaciones: no hay benchmarks, ni datos de seguridad, ni análisis de sesgos, ni descripción del dataset de entrenamiento.
- Riesgo elevado de alucinación en contenido médico: al ser un ajuste específico en medicina sin validación publicada, las respuestas pueden contener afirmaciones clínicas incorrectas o inventadas.
- Idiomas no documentados: aunque el modelo base es multilingüe, no hay garantía de calidad fuera del inglés o del chino.
- Longitud de contexto no documentada: no se puede asumir un valor concreto sin consultar la configuración del modelo base.
- Licencia: Apache 2.0 en metadatos, pero la model card restringe a uso de investigación; existe ambigüedad jurídica sobre uso comercial.
- Repositorio pesado (26,5 GB) por duplicar pesos en BF16 y checkpoint veRL; descargarlo completo es innecesario si solo se quiere inferencia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-050
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework de entrenamiento veRL (referencia): https://github.com/volcengine/verl
