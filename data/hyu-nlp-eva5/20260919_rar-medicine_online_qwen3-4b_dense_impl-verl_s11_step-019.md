# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-019

## Resumen

Este repositorio contiene un checkpoint denso del modelo Qwen3-4B-Instruct-2507 afinado por el equipo hyu-nlp-eva5 mediante la técnica RaR-Medicine con rúbricas online ("online rubrics"), correspondiente al paso 19 de un entrenamiento veRL (run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`). Se trata de un modelo de generación de texto de 4.022.468.096 parámetros (~4B) construido sobre la arquitectura Qwen3 en su variante densa, orientado a tareas del dominio médico y publicado con licencia Apache 2.0.

El interés de esta ficha radica en que documenta un experimento de fine-tuning de dominio sanitario sobre una base instructiva reciente (Qwen3-4B-Instruct-2507) con un pipeline de refuerzo/verificación por rúbricas. El checkpoint es un artefacto intermedio (step 19) de investigación, sin descargas ni validación pública, lo que condiciona su uso a evaluación controlada en laboratorio antes de cualquier despliegue.

Al ser un finetune de un modelo Qwen3 dense de 4B con formato de pesos safetensors y soporte nativo en transformers, su despliegue es viable en GPU de consumo, lo que facilita experimentación académica con modelos médicos de tamaño contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (heredada del modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (repositorio publicado en BF16; conversiones a GGUF/AWQ/INT8 no documentadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio transformers); incluye `original_checkpoint/` con ficheros veRL |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Instruct-2507 en variante densa: un transformer decoder-only con 4.022.468.096 parámetros totales, sin mezcla de expertos. Sobre esa base, el equipo hyu-nlp-eva5 aplica un entrenamiento de refuerzo/supervisión con rúbricas online en el dominio médico, gestionado mediante veRL (framework de RL para LLMs) en el run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. El checkpoint publicado corresponde al paso 19 de ese run, e incluye tanto los pesos BF16 listos para inferencia como la carpeta `original_checkpoint/` con los ficheros nativos veRL (solo parámetros del modelo).

"RaR-Medicine OnlineRubrics" sugiere un esquema de refuerzo por rúbricas evaluadas en línea (online), habitualmente empleado para alinear respuestas médicas con criterios de calidad clínica. La model card no detalla la composición del dataset de entrenamiento, el número de tokens consumidos, ni la existencia de etapas adicionales (RLHF, DPO, etc.) más allá de lo indicado. El checkpoint de 25,7 GB y ~4B parámetros en BF16 es consistente con un fine-tune completo del modelo base.

## Capacidades

- Generación de texto conversacional en el dominio médico (razonamiento clínico, explicaciones, resúmenes de casos).
- Capacidades generales heredadas de Qwen3-4B-Instruct-2507: razonamiento, código, matemáticas y generación en varios idiomas (idiomas concretos no disponibles en la información proporcionada).
- Soporte de conversaciones multi-turno (el pipeline declarado es "conversational").
- Integración con el ecosistema transformers y text-generation-inference (tags de compatibilidad con endpoints).
- No se documentan capacidades de visión, audio ni tool calling específicas para este fine-tune; las heredadas del modelo base no están confirmadas en la información disponible.
- Existe una variante "online rubrics" que sugiere entrenamiento orientado a evaluaciones con rúbricas, pero su efecto concreto sobre las capacidades del paso 19 no está publicado.

## Casos de uso

- Evaluación de razonamiento clínico en laboratorio: emplear el modelo para generar respuestas médicas sobre casos sintéticos y compararlas con rúbricas clínicas, aprovechando que el entrenamiento se realizó con esquemas de rúbricas online y que el checkpoint permite analizar el efecto del paso 19 en esa métrica.
- Investigación en RL con veRL: el repositorio incluye `original_checkpoint/` con los ficheros nativos veRL, lo que permite reanudar o reproducir el run `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y comparar checkpoints intermedios.
- Generación de borradores de educación sanitaria para revisión humana: el modelo puede redactar explicaciones médicas divulgativas en conversaciones multi-turno, siempre con supervisión de profesionales antes de publicar.
- Prototipos de asistentes de anotación clínica: para resumir notas o transcripciones de historia clínica sintética en entornos de I+D, aprovechando los 4B parámetros y el formato BF16 que permiten ejecución en una sola GPU.
- Análisis comparativo de fine-tunes médicos: servir como baseline adicional frente a otros modelos médicos del mismo tamaño (4B) al evaluar métricas de adherencia a guías y calidad de redacción.
- Experimentación docente en NLP clínico: el reducido tamaño, licencia Apache 2.0 y formato transformers lo hacen adecuado para demostraciones en cursos de IA aplicada a salud sobre datasets abiertos y sintéticos.
- Pipeline de generación con text-generation-inference: publicar el modelo en un endpoint interno para pruebas A/B de prompts médicos sin salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB de pesos (~4,02B × 2 bytes) más activaciones y KV cache; en la práctica se recomienda reservar 12-16 GB para lotes pequeños y contexto moderado.
- En cuantización INT8: ~5-6 GB de pesos, viable en RTX 4070/4080 o A10.
- En cuantización 4-bit (si se convierte a GGUF/AWQ, no documentado en el repo): ~2,5-3 GB, apta para RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso GPUs de 8 GB con contexto corto.
- En FP16 BF16 nativo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB, con margen limitado), A100 40/80 GB, H100 y L40S.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag de endpoints compatible), vLLM, llama.cpp/Ollama tras conversión a GGUF (conversión no documentada pero habitual para Qwen3 dense).
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 4B parámetros en RTX 4090 en BF16 es razonable esperar decenas de tokens por segundo, pero no se ha medido ni publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hyu-nlp-eva5/…qwen3-4b_dense_impl-verl_s11_step-019 | ~4,02B | No disponible | Apache 2.0 | Fine-tune médico experimental (paso 19) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4,02B | Contexto largo documentado por el autor del base (no detallado aquí) | Apache 2.0 | Modelo instructivo general, sin especialización médica |
| Qwen/Qwen3-8B-Instruct | ~8B | Superiores al modelo de 4B (según documentación del autor) | Apache 2.0 | Mayor capacidad pero el doble de VRAM |
| Fine-tunes médicos abiertos de ~4B (p. ej. variantes de Qwen3/Llama-3.2-3B en dominios clínicos) | ~3-4B | Variable | Variable (a menudo restricción de uso clínico) | No se dispone de comparativa cuantitativa en la información proporcionada |

No hay benchmarks públicos que permitan comparar directamente este checkpoint con alternativas; la tabla recoge solo parámetros y licencias verificables.

## Limitaciones y advertencias

- Checkpoint intermedio (step 19) de un run de investigación: la model card indica explícitamente "Research use only", por lo que no debe emplearse en producción clínica ni como sustituto de criterio médico profesional.
- Licencia Apache 2.0 en el repositorio, pero la etiqueta "Research use only" de la model card genera una ambigüedad que debe resolverse antes de cualquier uso comercial.
- No hay resultados de evaluación publicados; no se puede afirmar mejora frente al modelo base Qwen3-4B-Instruct-2507 en el dominio médico.
- El modelo es un fine-tune de dominio sanitario; existe riesgo de alucinaciones con apariencia clínica plausible, especialmente en dosis, diagnósticos y protocolos.
- Sesgos heredados del modelo base y del dataset de fine-tuning (sesgos de idioma, cultura y género) no evaluados.
- No se documenta qué idiomas mantienen rendimiento tras el fine-tuning; asumir comportamiento degradado fuera del inglés si el dataset de entrenamiento no estaba balanceado.
- Cero descargas y cero "likes" indican ausencia de validación comunitaria; el repositorio fue creado y actualizado el mismo día (28-12-2026).
- El tamaño del repositorio (25,7 GB) incluye tanto los pesos BF16 como el `original_checkpoint/` veRL; descargar solo los safetensors si no se pretende reproducir el entrenamiento.
- No hay confirmación de soporte de tool calling ni de modo "thinking" del modelo base en esta versión afinada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-019
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (referenciado en la model card): https://github.com/volcengine/verl
- Ecosistema transformers: https://huggingface.co/docs/transformers
- text-generation-inference: https://huggingface.co/docs/text-generation-inference
- No se han encontrado papers, blogs o demos adicionales en la busqueda web.
