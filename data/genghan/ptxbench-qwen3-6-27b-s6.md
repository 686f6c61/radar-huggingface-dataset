# Genghan/PTXBench-Qwen3.6-27B-s6

## Resumen

PTXBench-Qwen3.6-27B-s6 es un adaptador LoRA de tipo PEFT publicado por el usuario Genghan, obtenido mediante fine-tuning del modelo base Qwen/Qwen3.6-27B. El adaptador está especializado en generación y reparación de kernels CUDA, tal como indica el pipeline declarado de image-text-to-text y los tags de la model card (cuda, ptx, code-generation). El nombre hace referencia a PTXBench, un conjunto de evaluación orientado a código PTX/CUDA, y a la configuración "s6" del dataset de SFT del autor.

El entrenamiento se realizó con rango 32 sobre 258 filas de entrenamiento durante 5 épocas, con una tasa de aprendizaje de 4,65e-4 y una longitud máxima de 65.536 tokens. Una particularidad técnica relevante es que Qwen3.6 representa las proyecciones Q/K/V de atención lineal como un único módulo fusionado `in_proj_qkv`, por lo que el adaptador publicado convierte cada triplete Q/K/V entrenado de forma independiente en un adaptador equivalente en bloque diagonal de rango 96, mientras el resto de módulos permanece en rango 32.

El modelo es relevante para investigadores interesados en la aplicación de modelos multimodales de gran tamaño a tareas de bajo nivel de GPU, como la síntesis de kernels o la corrección de código PTX. No obstante, se trata de un artefacto de investigación con muy poca tracción (17 descargas, 0 likes), sin licencia declarada y sin benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.6-27B; el modelo base emplea atención lineal en proyecciones Q/K/V fusionadas (`in_proj_qkv`) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.6-27B tiene 27B (según nomenclatura) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el merge produce un directorio de modelo completo |
| Rango LoRA | 32 (96 en bloque diagonal para `in_proj_qkv`) |
| Tamano del repo | 1,1 GB |
| Dataset de entrenamiento | Genghan/PTXBench-Qwen3.6-27B-SFT (configuración `s6`) |
| Filas de entrenamiento | 258 |
| Epocas | 5 |
| Learning rate | 4,65e-4 |
| Receta interna | `fixit-v6` |
| Revision base probada | `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.6-27B, un modelo multimodal (pipeline image-text-to-text) que, según la model card, representa cada proyección de entrada Q/K/V de atención lineal como un único módulo fusionado `in_proj_qkv` en Transformers. El adaptador LoRA se entrenó con rango 32 sobre la configuración `s6` del dataset Genghan/PTXBench-Qwen3.6-27B-SFT, con 258 filas, 5 épocas, learning rate 4,65e-4 y longitud máxima de 65.536 tokens.

La innovación técnica destacable del release es la reescritura de los tripletes Q/K/V entrenados de forma independiente en un único adaptador en bloque diagonal de rango 96, matemáticamente equivalente, para alinearse con la representación fusionada del modelo base. El resto de módulos conserva rango 32. El repositorio incluye un script `merge_adapter.py` para generar un modelo fusionado independiente y un fichero `FUSION_PROVENANCE.json` con los detalles de la conversión. No se especifica en la información disponible si hubo RLHF, DPO ni la composición detallada del dataset más allá del nombre y el número de filas.

## Capacidades

- Generación de código CUDA y PTX, orientada a la síntesis y reparación de kernels.
- Razonamiento sobre código de bajo nivel (identificación de errores, propuesta de correcciones).
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text).
- Soporte de contexto largo: hasta 65.536 tokens, útil para ficheros de kernel extensos o trazas de compilación.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el nombre de receta `fixit-v6` sugiere un flujo iterativo de corrección, pero no se documenta.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de kernels CUDA para operaciones específicas: el adaptador puede proponer implementaciones de kernels a partir de una descripción funcional, aprovechando el fine-tuning sobre el dataset PTXBench para producir código CUDA idiomático.
- Reparación de kernels que fallan en compilación: dado un error de `nvcc` o de PTX, el modelo puede sugerir correcciones, alineado con la receta `fixit-v6` y el propósito declarado de "generation and repair".
- Optimización de kernels existentes: con contexto de 65.536 tokens, puede analizar ficheros de kernel completos e identificar cuellos de botella o patrones subóptimos de acceso a memoria.
- Investigación en síntesis de código de bajo nivel: como artefacto de investigación para estudiar cómo los LLM multimodales abordan PTX y CUDA, incluyendo la representación de diagramas o esquemas de memoria como imagen.
- Evaluación comparativa de modelos en PTXBench: el adaptador sirve como referencia de fine-tuning específico para medir la mejora sobre el modelo base en tareas de generación de kernels.
- Docencia y prototipado de kernels: para generar ejemplos didácticos de kernels CUDA que luego se validan manualmente en un entorno aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base de 27B requiere, en precisión de 16 bits, del orden de 54 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información; por tamaño del base, se requerirían GPUs de clase A100/H100 (80 GB) para FP16, o configuraciones multi-GPU.
- Cabe en consumer GPU: no en FP16; podría intentarse en cuantización de 4 bits en GPUs de 24 GB (RTX 3090/4090) siempre que el base lo soporte, dato no confirmado.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained`), con `merge_adapter.py` para generar un modelo fusionado. Soporte de vLLM, llama.cpp, Ollama o TGI no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTXBench-Qwen3.6-27B-s6 | Adaptador sobre base 27B | 65.536 (entrenamiento) | CUDA/PTX | No disponible | Hugging Face (17 descargas) |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | General multimodal | No disponible | Hugging Face |
| Alternativas especializadas en CUDA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que está destinado a investigación sobre generación y reparación de kernels CUDA.
- Puede emitir código CUDA incorrecto o inseguro; los kernels generados deben compilarse y evaluarse en un entorno aislado antes de su uso.
- Hereda las limitaciones del modelo base Qwen3.6-27B, incluidas sesgos y riesgo de alucinación no documentados aquí.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base sin consultar la licencia del base Qwen3.6-27B.
- Dataset de entrenamiento muy reducido (258 filas, 5 épocas): riesgo alto de sobreajuste y de generalización limitada fuera de la distribución de PTXBench.
- Idiomas soportados no documentados.
- El merge requiere descarga completa del base y recursos sustanciales de CPU y disco.
- Tracción mínima (17 descargas, 0 likes): sin validación comunitaria ni benchmarks independientes.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Genghan/PTXBench-Qwen3.6-27B-s6
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de SFT: https://huggingface.co/datasets/Genghan/PTXBench-Qwen3.6-27B-SFT
- Fichero de procedencia de la fusión: `FUSION_PROVENANCE.json` en el repositorio del adaptador
- Script de merge: `merge_adapter.py` en el repositorio del adaptador
