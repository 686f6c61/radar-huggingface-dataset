# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-006

## Resumen

Este repositorio contiene un checkpoint denso de Qwen3-4B-Instruct-2507 afinado por el equipo hyu-nlp-eva5 dentro de la ejecución experimental `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. Se trata de un ajuste fino orientado a rúbricas online en el dominio de la medicina, derivado del modelo base Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros), y distribuido en formato transformers/safetensors en BF16 para inferencia.

El artefacto corresponde al paso 6 (`step-006`) de una fase de entrenamiento con veRL, una librería de aprendizaje por refuerzo para modelos de lenguaje. El repositorio conserva además la carpeta `original_checkpoint/` con los ficheros originales de veRL (solo parámetros del modelo), lo que permite reproducir o continuar el entrenamiento.

Por su naturaleza de checkpoint intermedio de investigación, el modelo es relevante para quien necesite evaluar experimentos de RL con rúbricas aplicadas a contenido médico, no como un modelo listo para producción. La model card no publica evaluaciones, datos de entrenamiento ni idiomas soportados, y declara explícitamente que su uso es solo para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; pesos publicados en BF16 (cuantizaciones GGUF/AWQ no disponibles en el repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (uso declarado por el autor: solo investigación) |
| Formato de pesos | safetensors (BF16); checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros, y se distribuye en precisión BF16. El ajuste se realizó con veRL sobre una fase denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11` (semilla 11), lo que sugiere un proceso de aprendizaje por refuerzo guiado por rúbricas evaluadas de forma online en el dominio médico. El checkpoint corresponde al paso 6 del entrenamiento.

La model card no detalla el volumen ni la composición de los datos de entrenamiento (filtrado médico, proporción de datos generales, técnicas de alineación adicionales como DPO/RLHF), ni describe innovaciones técnicas concretas más allá del uso de veRL para el ciclo de RL. Tampoco se especifica si el checkpoint intermedio sufrió degradación del comportamiento conversacional del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`), heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y ajuste orientado a contenido médico bajo el esquema experimental de rúbricas online del autor.
- Compatibilidad con `transformers` y con Text Generation Inference (`endpoints_compatible`).
- No hay evidencia publicada de soporte de tool calling, agentes, visión, audio o modo de pensamiento en este checkpoint; aunque el base Qwen3 lo incluye, la model card no lo confirma tras el ajuste.
- Capacidades multilingües: no disponibles (no declaradas).

## Casos de uso

- Evaluación de investigación en RL con rúbricas: el checkpoint permite analizar la evolución del comportamiento a lo largo de pasos de entrenamiento y comparar el paso 6 con el modelo base.
- Replicación de experimentos: la presencia de `original_checkpoint/` con los ficheros de veRL facilita continuar el entrenamiento o reproducir la fase desde el estado guardado.
- Estudio de deriva del modelo base: comparar respuestas de Qwen3-4B-Instruct-2507 frente al checkpoint ajustado en tareas médicas de texto para detectar cambios de estilo y precisión.
- Prototipado de clasificación/extracción de texto clínico en entornos aislados, verificando manualmente las salidas antes de cualquier uso posterior.
- Integración de referencia en pipelines de `transformers` para desarrolladores que quieran comprobar la compatibilidad del formato safetensors con su infraestructura de experimentación.
- Base para pruebas comparativas de cuantización (BF16 frente a GGUF) en GPUs de consumo, dado el tamaño de 4.000 millones de parámetros y los 25,7 GB del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8-10 GB en BF16 para los 4.000 millones de parámetros (pesos ~8 GB más caché de KV); aproximadamente 3-4 GB en cuantización de 4 bits si se convierte a GGUF.
- GPU recomendadas: A100 (40/80 GB), H100, L40S para pruebas de mayor lote; NVIDIA RTX 4090 (24 GB) sobrada para BF16 en inferencia single-stream.
- Consumer GPU: cabe en GPUs de 12 GB en BF16 con contexto moderado; en GPUs de 8 GB sería necesaria cuantización a 4 bits.
- Opciones de despliegue: `transformers` y Text Generation Inference (TGI) por la compatibilidad declarada; llama.cpp/Ollama/vLLM serían opciones tras conversión a formatos soportados, aunque no están verificadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Este checkpoint (hyu-nlp-eva5, step-006) | 4.022.468.096 | No disponible | Apache 2.0 (research use only) | Checkpoint intermedio de veRL, 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 millones | No disponible en la ficha | Apache 2.0 | Modelo base oficial, con evaluaciones públicas |
| Otros derivados Qwen3-4B | No disponible | No disponible | Variable | No analizados aquí |

El único comparable directo identificable en la información proporcionada es el modelo base Qwen/Qwen3-4B-Instruct-2507; no hay números de rendimiento para este ajuste que permitan una comparación cuantitativa con otros checkpoints.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 6): puede presentar degradación de coherencia o alucinaciones respecto al modelo base.
- La model card declara "Research use only", aunque la licencia del repositorio es Apache 2.0; existe ambigüedad sobre si el uso comercial está autorizado, por lo que conviene tratarlo como restringido a investigación.
- No hay datos de idiomas soportados, contexto máximo ni datos de entrenamiento publicados.
- El dominio médico no exime de responsabilidad: no debe usarse como herramienta de diagnóstico ni de consejo clínico.
- 0 descargas y 0 likes: sin validación externa por parte de la comunidad.
- Riesgo de sesgos: no evaluado; dependen del dataset de rúbricas y del modelo base.
- Repo de 25,7 GB: requiere bandwith y almacenamiento significativos para descargar los dos checkpoints almacenados.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-006
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
