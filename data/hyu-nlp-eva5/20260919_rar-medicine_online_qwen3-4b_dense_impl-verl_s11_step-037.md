# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-037

## Resumen

Checkpoint de ajuste fino del modelo Qwen3-4B-Instruct-2507, publicado por el usuario `hyu-nlp-eva5`. Se trata de un modelo denso de 4.022.468.096 parametros en precision BF16 orientado a generacion de texto conversacional, en el contexto del experimento denominado "RaR-Medicine OnlineRubrics" (run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`), entrenado presumiblemente con el framework veRL y guardado en el paso 37.

El modelo se construye sobre la arquitectura Qwen3 en su variante densa de 4B y hereda la licencia Apache 2.0 del modelo base. Su interes radica en ser un checkpoint intermedio de un proceso de investigacion sobre recompensas basadas en rubricas (rubric-based rewards) aplicadas a textos medicos, lo que permite estudiar la evolucion del entrenamiento en cada paso.

El repositorio incluye el modelo en BF16 listo para inferencia en la raiz y el checkpoint original de veRL en el subdirectorio `original_checkpoint/`. No se han publicado detalles de datos de entrenamiento, benchmarks ni capacidades especificas adicionales mas alla de las heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se publica en BF16; el modelo base admite cuantizaciones GGUF/AWQ/BitsAndBytes, aunque no se especifica para este checkpoint) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); checkpoint original veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

Arquitectura transformer densa de la familia Qwen3 con 4.022.468.096 parametros, derivada de `Qwen/Qwen3-4B-Instruct-2507` mediante ajuste fino. El nombre del run (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) y la inclusion de un directorio `original_checkpoint/` con ficheros de veRL indican que el entrenamiento se realizo con el framework de RL de volatilidad de ByteDance (veRL), presumiblemente mediante tecnicas de refuerzo basadas en rubricas (online rubrics) aplicadas a la esfera de medicina.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas. El checkpoint corresponde al paso 37 (`step-037`) de la fase 1 del experimento.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Hereda las capacidades instruccionales del modelo base Qwen3-4B-Instruct-2507: razonamiento, generacion de codigo y matematicas, segun las especificaciones conocidas de ese modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponibles segun los metadatos del Hub.
- Capacidad especial: etiquetas think del modelo base Qwen3 (modo de razonamiento), aunque no se confirma su preservacion tras el ajuste fino.

## Casos de uso

- Investigacion sobre recompensas basadas en rubricas: el checkpoint permite analizar la evolucion del modelo en el paso 37 de un proceso de refuerzo con rubricas online sobre textos medicos.
- Evaluacion comparativa de checkpoints intermedios: al conservar el formato original de veRL, se puede comparar su calidad frente a otros pasos del mismo run.
- Generacion de texto de dominio medico en laboratorio: util como pieza intermedia en experimentos academicos de ajuste fino supervisado y por refuerzo sobre corpus clinicos, siempre en contexto de investigacion.
- Base para reanudar entrenamiento: el directorio `original_checkpoint/` permite continuar el proceso veRL desde el paso 37 si se dispone del entorno y los datos originales.
- Prototipado de asistentes conversacionales sanitarios en entorno controlado: por su tamano de 4B y formato safetensors, carga facilmente en `transformers` para pruebas de dialogo.
- Benchmarking de tecnicas de RLHF/refuerzo con rubricas: sirve como linea base para comparar frente a otros metodos de alineamiento en la misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones; en torno a 10-12 GB con contexto corto.
- En cuantizacion 8 bits: ~5 GB de pesos; en 4 bits: ~2,5-3 GB, aunque el repositorio solo distribuye BF16.
- GPU recomendadas para BF16: A100 40GB, H100, L40S, RTX 4090 (24 GB) suficiente para inferencia con contexto moderado; RTX 3090 24 GB tambien viable.
- Consumer GPU: cabe en GPUs de 12 GB o mas en BF16, y potencialmente en GPUs de 8 GB si se cuantiza externamente.
- Opciones de despliegue: `transformers` (etiqueta oficial), text-generation-inference y endpoints compatibles segun los tags del Hub; tambien cabria exportar a GGUF/llama.cpp/Ollama, no documentado para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-037 | 4,02 B (denso) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4,0 B (denso) | No disponible en la informacion proporcionada | Publicados por Qwen en su model card | Apache 2.0 | Hugging Face |
| Otros checkpoints del mismo run veRL | ~4 B (denso) | No disponible | No disponible | Apache 2.0 | Mismo autor en Hugging Face |

## Limitaciones y advertencias

- El autor indica "Research use only", a pesar de la licencia Apache 2.0 del repositorio; se recomienda tratar el modelo como artefacto de investigacion.
- Es un checkpoint intermedio (paso 37), no una version final; la calidad puede ser inferior a la del modelo base o a iteraciones posteriores.
- Sesgos conocidos: no disponibles de forma explicita; hereda los sesgos potenciales del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: no documentado; en dominio medico el riesgo es especialmente sensible, por lo que no debe usarse en aplicaciones clinicas sin validacion externa.
- Limitaciones de contexto e idioma: no disponibles en los metadatos.
- Formato: solo se publica BF16 en safetensors; no hay versiones cuantizadas oficiales.
- No se documentan warnings sobre contenido medico ni salvaguardas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-037
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: https://github.com/volcengine/verl
