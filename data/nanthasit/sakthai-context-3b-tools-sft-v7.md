# Nanthasit/sakthai-context-3b-tools-sft-v7

## Resumen
Adaptador LoRA en inglés denominado `Nanthasit/sakthai-context-3b-tools-sft-v7`, entrenado mediante SFT (supervised fine-tuning) sobre `Qwen/Qwen2.5-3B-Instruct`. La especialización declarada es el tool-calling (llamada a herramientas) en el contexto del proyecto personal "SakThai Model Family". Fue publicado por el usuario Nanthasit y su dataset de entrenamiento es `Nanthasit/sakthai-cycle-suite-v1`.

El autor lo señala explícitamente en la model card como un entrenamiento **abortado y no apto para uso**: el proceso se detuvo en el paso 150 de 748 porque la release `v1.9.0` del dataset contenía aproximadamente un 30 % de etiquetas incorrectas en `tool_schema_variety`. El adaptador ha sido reemplazado por `Nanthasit/sakthai-context-3b-merged-v8.1` y no cuenta con evaluación en `sakthai-bench-v2` ni en BFCL.

Es relevante únicamente como registro documental de un fallo de proceso de datos (dataset defectuoso detectado a mitad de entrenamiento), no como artefacto desplegable. El repositorio conserva el adaptador del paso 150 (0,7 GB) junto con los archivos de tokenizador, mientras que se eliminaron los directorios de checkpoints redundantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3B segun el modelo base (parametros LoRA del adaptador: no disponible; rango 16, alpha 32) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador puede combinarse con cuantizaciones del modelo base, no especificadas) |
| Idiomas soportados | en (ingles). El tag `language` indica unicamente `en` |
| Licencia | qwen-research (otra), solo uso no comercial |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`, archivos de tokenizador) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA (rank 16, alpha 32, dropout 0,05, 2 epochs planificados) aplicado sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. La librería declarada es `peft` y los pesos se guardan en safetensors. No se detalla la arquitectura interna del modelo base en la información proporcionada (contexto, atención, etc. no disponibles).

El entrenamiento se realizó con el dataset `Nanthasit/sakthai-cycle-suite-v1` en la versión `v1.9.0` (revisión `87b994539f9a68e0aad54ff171d53e80a7c98aa0`), que contenía etiquetas incorrectas en 177 de 600 filas de entrenamiento y 16 de 60 de validación en `tool_schema_variety` (aproximadamente el 30 %). El entrenamiento se detuvo en el paso 150 (2026-12-24). El autor indica que la run no debe continuarse y que se debe partir de nuevo desde el checkpoint limpio `Qwen/Qwen2.5-3B-Instruct` con un dataset corregido (v1.9.1, v1.9.2 o v2.0.1). La pérdida de validación registrada fue de 0,4155 (paso 75) y 0,3528 (paso 150), con precisión de tokens de 90,0 % y 91,7 % respectivamente. No se han publicado resultados de evaluación en BFCL ni en `sakthai-bench-v2`.

## Capacidades
- Generación de texto en inglés (pipeline: text-generation).
- Tool-calling / function-calling, objetivo principal del ajuste, según los tags (`tool-calling`) y el dataset empleado.
- No se declaran capacidades multilingües (solo `en`).
- No se declaran capacidades de visión, audio, agentes multi-paso ni modo de razonamiento.
- No disponible: descripción detallada de capacidades en la model card; el documento está dominado por la advertencia de run abortado.

## Casos de uso
Advertencia: dado que el autor marca el adaptador como abortado y no apto para producción, **no se recomienda ningún caso de uso real**. Se enumeran escenarios que, en caso de re-entrenar desde el modelo base con un dataset corregido, justificarían el enfoque:

- Investigación de la cadena de errores en datasets: inspeccionar el adaptador y comparar con versiones posteriores (`v1.9.1`, `v1.9.2`, `v2.0.1`) para entender el impacto de las etiquetas erróneas en el comportamiento de tool-calling.
- Auditoría de reverting de datasets: usar las métricas de validación del paso 150 (loss 0,3528, precisión de tokens 91,7 %) como punto de referencia para detectar en qué momento la calidad de las etiquetas se degrada.
- Reproducción de experimentos: replicar el entrenamiento con el notebook publicado (`SakThai_Context_3B_SFT_v7_kaggle.ipynb`, que apunta a `v1.9.1`), en lugar de reanudar este adaptador, para validar la corrección de las filas defectuosas.
- Evaluación comparativa interna: servir como línea base negativa en el banco `sakthai-bench-v2` o BFCL si se desea cuantificar el daño de un dataset con un 30 % de etiquetas erróneas.
- docencia/formación: ejemplo de gobernanza de datos y control de versiones de datasets en pipelines de fine-tuning.
- No usar para atención al cliente, generación de código en producción ni integración en agentes reales: no existe evidencia de calidad ni evaluación publicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son métricas de entrenamiento, no de evaluación:

| Paso | Pérdida de validación | Precisión de tokens de validación |
|---|---:|---:|
| 75 | 0,4155 | 90,0 % |
| 150 | 0,3528 | 91,7 % |

El autor indica explícitamente que no hay resultados de `sakthai-bench-v2` ni de BFCL para esta versión.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Orientativamente, un modelo base de 3B en fp16 requiere en torno a 6 GB de VRAM para pesos, más overhead de KV cache; el adaptador LoRA añade un coste mínimo. Los datos exactos de cuantización no constan.
- GPU recomendadas: no especificadas; el modelo base de 3B puede ejecutarse en GPUs consumer como RTX 4090, RTX 3090 o RTX 3060 con cuantización, según el modelo base.
- Opciones de despliegue: no especificadas. Por la librería `peft`, el adaptador se carga con `PeftModel.from_pretrained` sobre `Qwen/Qwen2.5-3B-Instruct`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanthasit/sakthai-context-3b-tools-sft-v7 | LoRA sobre Qwen2.5-3B-Instruct | 3B (base) | No disponible | qwen-research (no comercial) | Abortado, no apto; en HF |
| SakThai 3B v8.1 (`sakthai-context-3b-merged-v8.1`) | Modelo fusionado de la misma familia | 3B (base) | No disponible | No disponible | Sucesor recomendado por el autor |
| Qwen/Qwen2.5-3B-Instruct | Transformer base | 3B | No disponible | Qwen Research License | Modelo base de referencia |

No se dispone de datos de rendimiento comparables en la información proporcionada. La comparativa se limita a la relación base/adaptador/sucesor declarada por el autor.

## Limitaciones y advertencias
- **No apto para producción**: el autor lo marca como run abortado y pide no usarlo ni continuarlo.
- Dataset defectuoso: la release `v1.9.0` contenía un 30 % de etiquetas incorrectas en `tool_schema_variety`, lo que invalida el adaptador para tool-calling.
- Sin evaluación publicada en BFCL ni en `sakthai-bench-v2`.
- Licencia Qwen Research License: uso no comercial únicamente; conviene revisar el enlace a la licencia del modelo base.
- Idioma: solo inglés (`en`); no se declara soporte para castellano ni otros idiomas.
- Contexto: no disponible en la información; no asumir ventanas largas sin verificar el modelo base.
- Inconsistencia documental: los checkpoints archivados corresponden a `v1.9.0` mientras el notebook publicado apunta a `v1.9.1`, por lo que no está claro que este adaptador coincida con lo que reproduce el notebook.
- Repositorio con checkpoints de optimizador eliminados; solo se conserva el adaptador del paso 150.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Sucesor recomendado: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Dataset: Nanthasit/sakthai-cycle-suite-v1 (revisiones mencionadas: v1.9.0 `87b994539f9a68e0aad54ff171d53e80a7c98aa0`, v1.9.1 `ec2c7f2b7a6d2c9ade726ad6296b5b228e3856a0`, v1.9.2 `27dd3a06f990f662fde22cf1a49a05485aa0ea02`, v2.0.1 `583194423fc164d4ed9d5579cc9ca9dd4dcdf858`)
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Notebook de entrenamiento citado en la model card: `SakThai_Context_3B_SFT_v7_kaggle.ipynb` (sin URL directa en la información proporcionada)
- Documento de historia del proyecto: `STORY.md` (sin URL directa en la información proporcionada)
- Nota: la búsqueda web no devolvió enlaces relevantes sobre este modelo (el resultado obtenido corresponde a un torno Atlas TH54 y no guarda relación).
