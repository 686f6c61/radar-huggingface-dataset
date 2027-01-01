# Geraldine/gpt2-lecarnet-fr

## Resumen
GPT-2 miniature LeCarnet (fr) es un modelo de lenguaje tipo GPT-2 de 13,9 millones de parámetros desarrollado por Geraldine y entrenado desde cero sobre historias infantiles en francés. Emplea una arquitectura decoder-only con 6 capas, 6 cabezas de atención y una dimensión de embedding de 384, con una ventana de contexto limitada a 256 tokens y un vocabulario BPE de 8.192 tokens entrenado sobre el corpus LeCarnet. Su propósito es fundamentalmente pedagógico: forma parte de un cuaderno de Jupyter (`01-gpt2-lecarnet.ipynb`) que documenta paso a paso la construcción de un modelo de lenguaje (tokenizador, atención y entrenamiento).

Resuelve un problema de aprendizaje y experimentación: permite observar de forma completa y reproducible el ciclo de vida de un decodificador, que consume únicamente 0,1 GB de almacenamiento y puede ejecutarse en CPU sin requisitos relevantes. Se distribuye en formatos FP32, BF16, FP16, GGUF y ONNX, además de exportaciones cuantizadas ONNX int8, y es compatible con la librería `transformers` sin código adicional. El modelo no está pensado para uso en producción; su atractivo reside en servir como referencia educativa minimalista, reproducible y licenciada bajo Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (transformer) |
| Parámetros totales | 13.891.584 (13,9 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | FP32, BF16, FP16, GGUF, ONNX, ONNX int8 |
| Idiomas soportados | francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (raíz, `bf16/`, `fp16/`), GGUF, ONNX |

## Arquitectura y entrenamiento
Es un transformer decoder-only de tipo GPT-2 con 6 capas, 6 cabezas de atención y dimensión de embedding de 384, que totaliza 13,9 millones de parámetros. El tokenizador es un BPE a nivel de bytes con un vocabulario de 8.192 tokens, entrenado específicamente sobre el corpus LeCarnet. La ventana de contexto es de 256 tokens.

El entrenamiento se realizó desde cero durante 5.000 pasos de actualización sobre LeCarnet, un corpus de 2 millones de historias cortas en francés generadas por Mistral-Large-Instruct-2411 y distribuidas con licencia ODC-By. La pérdida de validación final reportada es de 1,178, correspondiente a una perplejidad de 3,2. No se indica el número total de tokens procesados, la composición detallada del dataset ni si se aplicaron técnicas de ajuste por preferencias (RLHF/DPO); por el carácter didáctico del proyecto, no constan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto en francés mediante continuación de un contexto dado (no es un modelo de instrucciones).
- Producción de frases cortas y sencillas dentro del registro de historias infantiles.
- Salida compatible con la API estándar de `transformers` (`AutoModelForCausalLM`).
- Ejecución en CPU con los formatos BF16, FP16, GGUF y ONNX, y desempeño acelerado en GPU con los pesos en BF16/FP16.
- No dispone de soporte para tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni modo de pensamiento.

## Casos de uso
- Demostración educativa de un decodificador GPT-2: el cuaderno incluido permite recorrer tokenización, atención y bucle de entrenamiento con un modelo real de 13,9 M de parámetros, idóneo para cursos de introducción a los transformers.
- Generación de cuentos infantiles breves en francés: se puede alimentar con un inicio de historia ("Il était une fois") y obtener continuaciones coherentes dentro de su registro, gracias al entrenamiento específico sobre LeCarnet.
- Prototipado de pipelines de generación de texto: su huella de 0,1 GB y compatibilidad con `transformers` permiten montar y validar un servicio de generación de texto en cuestión de minutos en un portátil o un contenedor.
- Comparación de formatos y cuantizaciones: los pesos en FP32, BF16, FP16, GGUF y ONNX (incluido int8) permiten medir de forma empírica la pérdida de calidad y la velocidad de inferencia de cada opción de cuantización.
- Ejecución en entornos sin GPU: al tratarse de un modelo de 13,9 M de parámetros, puede correr en CPU de forma interactiva, lo que permite experimentar en máquinas antiguas o entornos con recursos limitados.
- Referencia base para proyectos de investigación didáctica: sirve como línea base mínima reproducible (con datos y código públicos) para comparar mejoras en tokenización, profundidad o datos de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación de 1,178 (perplejidad 3,2) obtenida tras las 5.000 actualizaciones de entrenamiento. El autor indica que las mediciones de perplejidad y velocidad por formato no han sido realizadas.

## Requisitos de hardware
- VRAM estimada para inferencia: por debajo de 1 GB en FP32; aproximadamente 28 MB en FP16/BF16; los formatos GGUF y ONNX reducen aún más el consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria resulta suficiente; la totalidad de GPU de consumo (por ejemplo RTX 4090) ejecuta el modelo sin problema.
- Cabe en GPU de consumo y, de hecho, en CPU: el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (FP32, BF16, FP16 mediante subcarpetas), GGUF, ONNX y ONNX int8, además de text-generation-inference y endpoints compatibles según las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 miniature LeCarnet (fr) | 13,9 M | 256 | francés | Apache-2.0 | Hugging Face, GGUF, ONNX |
| GPT-2 small (original) | 124 M | 1.024 | inglés | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1.024 | inglés | MIT | Hugging Face |
| nanoGPT entrenado desde cero | variable (según receta) | variable | variable | MIT | Repositorio GitHub |

## Limitaciones y advertencias
- Sesgos: el modelo se ha entrenado sobre historias sintéticas infantiles de vocabulario simple, por lo que hereda la distribución de ese corpus y no representa adecuadamente otros registros.
- Riesgo de alucinación: puede inventar contenido, repetirse o perder el hilo tras unas pocas frases, especialmente fuera del dominio de entrenamiento.
- Limitación de contexto: la ventana es de solo 256 tokens, lo que restringe la consistencia en salidas largas.
- Idiomas: cubre exclusivamente francés; no hay soporte multilingüe.
- Naturaleza del modelo: no sigue instrucciones ni responde a preguntas; únicamente continúa texto. No debe usarse en producción.
- Licencia: modelo y código bajo Apache-2.0; los datos LeCarnet están bajo ODC-By, con historias generadas por Mistral-Large-Instruct-2411, por lo que conviene revisar las condiciones de los datos si se redistribuyen derivados.

## Enlaces
- Hugging Face: https://huggingface.co/Geraldine/gpt2-lecarnet-fr
- Dataset LeCarnet: https://huggingface.co/datasets/MaxLSB/LeCarnet
- Cuaderno de entrenamiento: https://github.com/gegedenice/AI-models-training/blob/main/decoder-from-scratch/01-gpt2-lecarnet.ipynb
- Repositorio AI-models-training: https://github.com/gegedenice/AI-models-training
- Directorio decoder-from-scratch: https://github.com/gegedenice/AI-models-training/tree/main/decoder-from-scratch
- Script de conversión: https://github.com/gegedenice/AI-models-training/blob/main/hub/convert.py
- Script de ejecución `run_gpt2.py`: https://huggingface.co/Geraldine/gpt2-lecarnet-fr/resolve/main/run_gpt2.py
