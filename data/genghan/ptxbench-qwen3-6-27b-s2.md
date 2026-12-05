# Genghan/PTXBench-Qwen3.6-27B-s2

## Resumen

PTXBench-Qwen3.6-27B-s2 es un adaptador LoRA de tipo PEFT construido sobre el modelo multimodal Qwen/Qwen3.6-27B, desarrollado por el usuario Genghan. El adaptador está especializado en la generación y reparación de kernels CUDA y código PTX (Parallel Thread Execution), el lenguaje intermedio de la arquitectura NVIDIA utilizada en la compilación de kernels para GPU. El problema que aborda es la dificultad de producir código de bajo nivel correcto para GPUs, una tarea donde los modelos generalistas cometen errores de sintaxis, gestión de memoria y sincronización.

El adaptador se entrenó sobre el subconjunto `s2` del dataset Genghan/PTXBench-Qwen3.6-27B-SFT, con rango 32, 259 filas de entrenamiento, 5 épocas y una longitud máxima de 65.536 tokens. La relevancia actual radica en que la generación automática de kernels es un cuello de botella en flujos de trabajo de computación de alto rendimiento y en la optimización de operadores para frameworks de deep learning.

Al ser un adaptador y no un modelo completo, su utilidad está ligada al modelo base Qwen3.6-27B, que aporta la arquitectura subyacente (transformer con atención lineal en algunas proyecciones, según se deduce de la model card) y las capacidades multimodales (pipeline image-text-to-text). El adaptador modifica únicamente las proyecciones de atención y otras capas mediante LoRA, manteniendo el resto de pesos congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.6-27B con proyecciones de atención lineal fusionadas |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.6-27B tiene 27.000 millones según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima de entrenamiento del adaptador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.6-27B, un modelo multimodal con pipeline image-text-to-text. La model card indica que Qwen3.6 representa cada proyección de entrada Q/K/V de atención lineal como un único módulo fusionado `in_proj_qkv` en Transformers. Por ello, el adaptador de publicación reescribe cada triplete Q/K/V entrenado de forma independiente con rango 32 como un adaptador equivalente en bloque diagonal de rango 96, mientras que el resto de módulos permanece en rango 32. Los detalles de la conversión se documentan en `FUSION_PROVENANCE.json`.

El entrenamiento utilizó la receta interna `fixit-v2-glm-8turns`, con 259 filas, 5 épocas, tasa de aprendizaje de 4,65e-4 y longitud máxima de 65.536 tokens. El dataset de origen es Genghan/PTXBench-Qwen3.6-27B-SFT, orientado a la generación y reparación de kernels CUDA. No se especifica si hubo RLHF, DPO u otras fases de alineación adicionales sobre el adaptador; el adaptador hereda las del modelo base. La revisión base probada para la reconstrucción es `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`.

## Capacidades

- Generación de código CUDA y PTX para kernels de GPU, incluyendo reparación de kernels defectuosos.
- Generación de texto y razonamiento heredados del modelo base Qwen3.6-27B.
- Procesamiento multimodal imagen-texto, según el pipeline image-text-to-text del modelo base.
- Soporte de conversaciones multi-turno con contexto largo (hasta 65.536 tokens en entrenamiento).
- Capacidad de operar con tool calling y function calling en la medida en que lo soporte el modelo base (no detallado en la información disponible).
- Entrenamiento orientado a flujos de reparación iterativa (receta `fixit-v2-glm-8turns`), lo que sugiere capacidad de corregir código a partir de errores de compilación o ejecución.

## Casos de uso

- Generación de kernels CUDA para operadores personalizados: el adaptador puede producir código de kernel a partir de una descripción de operación, útil para equipos que optimizan operadores en frameworks de deep learning y necesitan prototipos rápidos antes de la validación manual.
- Reparación de kernels defectuosos: dado un kernel que falla al compilar o produce resultados incorrectos, el adaptador se entrenó con una receta de reparación iterativa, por lo que puede proponer correcciones sobre errores de sintaxis, gestión de memoria o sincronización.
- Traducción de código de alto nivel a PTX: para investigadores que necesitan inspeccionar o generar PTX intermedio, el adaptador puede producir fragmentos de PTX a partir de especificaciones, facilitando el análisis de bajo nivel.
- Asistencia en entornos de desarrollo de HPC: integrado en un asistente de código, puede sugerir implementaciones de kernels para álgebra lineal, reducciones o convoluciones, reduciendo el tiempo de escritura manual.
- Generación de variantes de kernels para distintas arquitecturas de GPU: el modelo puede producir versiones alternativas de un kernel para ajustar el uso de memoria compartida, registros o patrones de acceso, apoyando la optimización de rendimiento.
- Evaluación y docencia: como modelo de investigación, sirve para estudiar la capacidad de los LLM en la generación de código de bajo nivel y para construir benchmarks de kernels CUDA, dado su origen en PTXBench.
- Prototipado multimodal con contexto de código: al heredar capacidades imagen-texto, puede combinarse con diagramas de arquitectura de GPU o capturas de perfiles para asistir en la interpretación de cuellos de botella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 1,1 GB en el repositorio; la inferencia requiere cargar el modelo base Qwen3.6-27B completo.
- VRAM estimada para el modelo base en precisión completa (FP16/BF16): aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU con paralelismo de tensor para el modelo base a 65.536 tokens de contexto.
- En GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) no cabe el modelo base en FP16; sería necesario cuantizar el modelo base (no se especifican cuantizaciones del adaptador) o usar descarga en CPU, con latencia elevada.
- Opciones de despliegue: el adaptador se carga con `peft` y `transformers` (`PeftModel.from_pretrained`); para producción se puede fusionar con `merge_adapter.py` y desplegar con vLLM, TGI o llama.cpp si se generan pesos GGUF del modelo fusionado. La fusión requiere la descarga completa del modelo base y memoria y disco considerables en CPU, sin necesidad de GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTXBench-Qwen3.6-27B-s2 | Adaptador LoRA sobre 27B | 65.536 | Generación/reparación de kernels CUDA y PTX | No disponible | Hugging Face (12 descargas) |
| Qwen3.6-27B (base) | 27B | No disponible | Modelo multimodal generalista | No disponible | Hugging Face |
| Alternativas especializadas en código CUDA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables especializados en generación de kernels CUDA con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador hereda las limitaciones del modelo base Qwen3.6-27B, incluyendo sesgos y riesgos de alucinación propios de los LLM.
- Puede emitir código CUDA incorrecto o inseguro; la model card advierte explícitamente que los kernels generados deben compilarse y evaluarse en un entorno aislado antes de su uso.
- El entrenamiento se realizó con solo 259 filas y 5 épocas, lo que limita la generalización a dominios de kernels no cubiertos por el dataset.
- La licencia no está disponible, por lo que no se puede confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base Qwen3.6-27B antes de cualquier despliegue en producción.
- Los idiomas soportados no están documentados; el adaptador está orientado a código, no a conversación multilingüe.
- El adaptador requiere cargar el modelo base completo, lo que implica requisitos de hardware elevados y no es apto para GPU de consumo sin cuantización adicional del base.
- No se han publicado benchmarks que validen su rendimiento frente a alternativas, por lo que su eficacia real en generación de kernels no está cuantificada.
- El proceso de fusión de proyecciones Q/K/V en un adaptador de rango 96 es una transformación matemáticamente equivalente, pero cualquier modificación manual de los pesos puede romper esa equivalencia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Genghan/PTXBench-Qwen3.6-27B-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Genghan/PTXBench-Qwen3.6-27B-SFT
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentación de Transformers: https://huggingface.co/docs/transformers
