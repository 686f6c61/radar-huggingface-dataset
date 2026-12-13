# Aditya02/Qwen3.5-9B-SOB-SFT-Exp1

## Resumen

Qwen3.5-9B-SOB-SFT-Exp1 es un checkpoint fusionado (merged) del modelo Qwen3.5-9B de Alibaba Qwen, publicado por el usuario Aditya02 en Hugging Face. Se trata de un ajuste fino supervisado (SFT) mediante LoRA con rango 64 sobre el modelo base, posteriormente fusionado en los pesos originales para producir un checkpoint autónomo listo para inferencia con `transformers`. El modelo mantiene la modalidad image-text-to-text del base y está orientado a tareas de extracción estructurada y formato SOB (texto, audio y conjuntos tipo ExtractBench, ExtractBenchPro, VAREX y SIMORD).

Con 9.409.813.744 parámetros totales y un repositorio de 18,8 GB en safetensors, es un modelo de escala media (9B) que cabe en GPUs de gama alta para consumidor con cuantización. Su relevancia es acotada: se trata de un experimento de investigación (sufijo "Exp1") con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y con resultados mixtos frente al base (mejora en SOB text, regresión en sys130 y caída en SOB audio).

La ficha se basa exclusivamente en los metadatos de Hugging Face y en la model card del autor; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | LoRA r=64 SFT, fusionado en los pesos base |
| Pipeline | image-text-to-text |
| Tamano del repo | 18,8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 orientado a entradas de imagen y texto. Sobre ese base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 64, y posteriormente se fusionaron los adaptadores en los pesos del modelo base para generar un checkpoint standalone. No se especifican en la informacion disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO.

Los datos de entrenamiento declarados son una mezcla en formato SOB que incluye SOB text, ExtractBench, ExtractBenchPro, VAREX y SIMORD, lo que sugiere un enfoque hacia extracción estructurada y tareas de formato específico. No se detallan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del propio procedimiento de LoRA SFT y fusión.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del base Qwen3.5-9B.
- Procesamiento de entradas image-text-to-text (pipeline declarado en los metadatos).
- Extracción estructurada y formateo en estilo SOB, reforzado por el entrenamiento SFT.
- Capacidades de razonamiento y matemáticas del base: no verificadas de forma específica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (thinking mode, audio, visión): el pipeline declara imagen-texto; el conjunto SOB audio aparece en la evaluación, pero con rendimiento inferior al base.

## Casos de uso

- Extracción de campos estructurados de documentos: el ajuste sobre ExtractBench y ExtractBenchPro apunta a tareas de extracción de entidades y campos; se usaría como modelo de extracción en pipelines de procesamiento documental, con validación adicional por la regresión observada en sys130.
- Formateo y normalización en estilo SOB: útil para generar salidas con un esquema concreto en flujos internos de investigación, dado que la mejora medida en SOB text pasa de 0,805 a 0,849.
- Prototipado de investigación en ajuste fino: sirve como referencia de un pipeline LoRA SFT + merge reproducible para equipos que experimentan con Qwen3.5-9B.
- Procesamiento multimodal de imagen y texto: al conservar el pipeline image-text-to-text, puede emplearse en tareas de descripción o extracción a partir de imágenes, aunque sin benchmarks publicados que lo respalden.
- Evaluación comparativa de checkpoints: útil como punto de comparación frente al base en experimentos de extracción estructurada.
- Despliegue en entornos con GPU de gama alta para consumidor: con 9,4B parámetros y pesos en safetensors, es viable en una RTX 4090 con cuantización, para pruebas internas.

## Benchmarks y rendimiento

Resultados de validación en precisión (Val.Acc) publicados en la model card, base frente a Exp1:

| Conjunto | Base | Exp1 |
|---|---|---|
| SOB text | 0,805 | 0,849 |
| sys130 | 0,524 | 0,442 (regresión) |
| SOB audio | 0,204 | 0,189 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más.
- VRAM estimada con cuantización de 8 bits: en torno a 10-12 GB; con 4 bits, en torno a 6-7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) viable en FP16 ajustado o con cuantización.
- GPU de consumidor: cabe en RTX 4090 en FP16 con margen limitado; en RTX 3090 (24 GB) similar; en GPUs de 16 GB requiere cuantización.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-SOB-SFT-Exp1 | 9,41B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental con SFT LoRA fusionado |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | según el base (no confirmada aquí) | Hugging Face | Referencia directa; mejor en sys130 y SOB audio |
| Alternativas de 9B de otras familias | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Regresión medida en sys130 (0,524 a 0,442) y en SOB audio (0,204 a 0,189) frente al base: no usar en esos dominios sin validación.
- Licencia no declarada: no hay garantía de uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Idiomas no especificados: el comportamiento multilingüe no está documentado.
- Contexto máximo no disponible: no se puede planificar el uso con documentos largos sin verificarlo empíricamente.
- Riesgo de alucinación inherente a los modelos generativos; en tareas de extracción estructurada debe validarse la salida con reglas o esquemas.
- Modelo experimental (Exp1) sin descargas ni validación comunitaria; sin benchmarks estándar publicados.
- Sesgos conocidos: no disponibles; se heredan presumiblemente los del base Qwen3.5-9B, no documentados aquí.
- El rendimiento en audio es bajo en términos absolutos (0,189), por lo que no es adecuado para tareas de audio sin un ajuste específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aditya02/Qwen3.5-9B-SOB-SFT-Exp1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
