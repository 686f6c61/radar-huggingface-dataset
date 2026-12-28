# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-057

## Resumen

RaR-Medicine OnlineRubrics-Every dense es un checkpoint de ajuste fino de Qwen3-4B-Instruct-2507, publicado por el usuario `hyu-nlp-eva5` el 28 de diciembre de 2026. Se trata del paso 57 de una ejecución de investigación (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) centrada en medicina y en un régimen de entrenamiento con rúbricas en línea (*online rubrics*), realizado sobre el marco veRL. El modelo es un transformer denso de 4.411.424.256 parámetros en precisión completa BF16.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de su publicación, la model card es mínima (cinco líneas de frontmatter más dos párrafos de descripción) y el autor etiqueta explícitamente el artefacto como «research use only». No se han publicado benchmarks, idiomas soportados ni detalles de composición del dataset en la información disponible.

En la práctica, el modelo se puede tratar como un ajuste fino experimental de Qwen3-4B-Instruct-2507 orientado a dominio médico, compatible con la pila `transformers` y descargable como safetensors BF16. El repositorio ocupa 26,5 GB porque incluye además el checkpoint original de veRL en `original_checkpoint/`, no solo los pesos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, etiqueta `qwen3`); detalles de capas no disponibles |
| Parametros totales | 4.411.424.256 (4,41 millardos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible como artefacto publicado; los pesos se distribuyen en BF16 y admiten cuantizacion posterior a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3-4B-Instruct-2507, no declarados por el autor) |
| Licencia | Apache 2.0 (restriccion adicional declarada por el autor: «research use only») |
| Formato de pesos | Safetensors BF16 en la raiz; checkpoint original de veRL en `original_checkpoint/` (solo parametros del modelo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4,41 millardos de parametros, y se ajusta con veRL (framework de reinforcement learning para LLM). La ejecución se identifica como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, con semilla 11 y en una configuración «full dense» (sin poda ni destilación), en la que el autor menciona un esquema de rúbricas generadas o aplicadas en línea (*online rubrics*) sobre datos de medicina. El checkpoint publicado corresponde al paso 57 de ese proceso.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni de innovaciones técnicas concretas más allá del propio pipeline de veRL. La model card no documenta hiperparámetros del ajuste ni una evaluación cualitativa del checkpoint.

## Capacidades

Las capacidades siguientes derivan del modelo base Qwen3-4B-Instruct-2507 y no están verificadas específicamente para este checkpoint por el autor:

- Generación de texto conversacional en formato instruct.
- Razonamiento y respuesta a preguntas de dominio general, con presumible especialización en contenido médico por el dataset de ajuste, no evaluada.
- Generación de código y matemáticas elementales (capacidades estándar de Qwen3-4B).
- Soporte de etiquetas think para razonamiento explícito, heredado de la familia Qwen3.
- Uso como modelo base para investigación en RL con rúbricas y evaluación automatizada.
- Capacidades multilingües y de tool calling: no disponibles de forma explícita en la model card; deben verificarse con el modelo base.

## Casos de uso

- Investigación en RL con rúbricas (*online rubrics*): el checkpoint reproduce el paso 57 de una ejecución con semilla 11, por lo que sirve para estudiar la dinámica de entrenamiento y comparar curvas con otros pasos del mismo run.
- Experimentos de ajuste en dominio médico: permite evaluar si el refinamiento con rúbricas mejora la precisión en preguntas clínicas frente a Qwen3-4B-Instruct-2507 sin ajustar.
- Evaluación de modelos en pipelines de verificación automatizada: útil como ejemplo de salida de veRL y para probar integraciones de `transformers` con checkpoints de RL.
- Reproducibilidad de experimentos académicos: el repositorio incluye el checkpoint original de veRL en `original_checkpoint/`, lo que facilita reanudar o inspeccionar el estado del entrenamiento en el paso 57.
- Pilotaje de asistentes médicos en entornos de laboratorio: con un modelo de 4,4B en BF16 se puede desplegar en una GPU única para pruebas de diálogo conversacional sin salir del ámbito de investigación.
- Generación de datos sintéticos para entrenamiento posterior: el modelo puede emplearse para producir borradores de texto médico que luego se filtran manualmente, evitando el uso directo en producción sanitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 9 GB para los pesos (4,41 millardos x 2 bytes) más la memoria de activaciones y caché KV, lo que sitúa la inferencia realista en aproximadamente 10-16 GB según longitud de contexto y batch.
- VRAM estimada con cuantización de 8 bits: ~5-6 GB; con cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): ~3-4 GB de pesos.
- GPU recomendadas: NVIDIA A100 40 GB, H100 80 GB o L40S para despliegue en producción experimental; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en 8 bits, y en RTX 3060/4060 Ti (12-16 GB) con cuantización de 4-8 bits.
- Opciones de despliegue: `transformers` (formato nativo declarado), TGI (etiqueta `text-generation-inference` presente), endpoints compatibles del Hub, y vLLM o llama.cpp/Ollama tras convertir los pesos a los formatos respectivos.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-057 | 4,41 B (denso) | No disponible | No publicado | Apache 2.0 (ademas «research use only» por el autor) | Checkpoint único en el Hub, 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4,41 B (denso) | No disponible en esta ficha | No disponible en esta ficha (existen publicaciones del autor del base, no incluidas aqui) | Apache 2.0 | Ampliamente distribuido en el Hub |
| Otros checkpoints de ajuste de Qwen3-4B | ~4,4 B (denso) | Variable | No disponible | Habitualmente Apache 2.0 | Repositorios comunitarios variados |

No se dispone de datos de rendimiento de este checkpoint ni de comparativas oficiales con alternativas. La comparativa se limita, por tanto, a parámetros y disponibilidad.

## Limitaciones y advertencias

- El autor declara «research use only»: no está destinado a uso clínico ni a producción sanitaria, pese a la licencia Apache 2.0.
- No hay benchmarks publicados: no se puede verificar que el ajuste con rúbricas mejore ni degrade el rendimiento respecto a Qwen3-4B-Instruct-2507.
- Riesgo de alucinación: al tratarse de un modelo de 4,4B en dominio médico, cualquier respuesta sobre dosis, diagnóstico o tratamiento debe ser revisada por personal sanitario cualificado.
- Sesgos: no disponibles; no se documenta la composición del dataset de medicina, por lo que se desconocen sesgos demográficos o de idioma.
- Idiomas: no declarados; el soporte multilingüe depende del base y no ha sido verificado.
- Longitud de contexto: no disponible en la información proporcionada; debe consultarse el modelo base antes de diseñar aplicaciones con ventanas largas.
- Checkpoint intermedio: corresponde al paso 57 de un entrenamiento en curso, por lo que puede no ser el estado óptimo de la ejecución.
- Repositorio de 26,5 GB: incluye no solo los pesos BF16 sino también el checkpoint original de veRL en `original_checkpoint/`, lo que aumenta los requisitos de disco.
- Adopción nula: 0 descargas y 0 likes en el momento de la publicación; sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-057
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del autor: https://huggingface.co/hyu-nlp-eva5
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
