# capalmer1013/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una compilación cuantizada en formato MLX del modelo Qwen/Qwen4-35B-A3B, creada por el usuario capalmer1013 con el cuantizador oQe de oMLX a nivel 3. El objetivo es disponer de un modelo MoE de gran tamano ejecutable en un Mac con 24 GB de memoria unificada, manteniendo la cabeza de predicción multi-token (MTP) y el codificador de visión del modelo original.

La compilación emplea precisión mixta: pesos de expertos a 3 bits (grupo de 64), tabla de búsqueda n-gram a 4 bits, proyecciones de atención seleccionadas por sensibilidad a 4-6 bits, cabeza de salida a 6 bits y tensores pequenos (expertos compartidos, hiperconexiones) a 8 bits, con una media de aproximadamente 4,3 bits sobre el total de parámetros almacenados. El repositorio ocupa 30,9 GB en disco y el modelo cargado consume unos 18,6 GiB, con un pico de 20,1 GiB cuando la tabla n-gram de 20,5B parámetros se mantiene en SSD mediante la opción SSD N-gram Offload de oMLX.

Es relevante porque demuestra una ruta práctica para ejecutar modelos MoE de ~35B parámetros activos en hardware Apple Silicon de gama alta con memoria limitada, a costa de depender de un runtime específico (oMLX) y de no haber sido validado en una máquina real de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con cabeza de predicción multi-token (MTP), codificador de visión y tabla de búsqueda n-gram |
| Parametros totales | 56,8B almacenados en BF16 en el modelo base (20,5B de tabla n-gram, ~35B de modelo de lenguaje, resto MTP y visión); el recuento del repo cuantizado no está verificado |
| Parametros activos | ~3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible (se probó con prompts de hasta 32.000 tokens) |
| Tipos de cuantizacion | Precisión mixta oQe: 3 bits por defecto (grupo 64), 4 bits en tabla n-gram, 4-6 bits en proyecciones de atención, 6 bits en cabeza de salida, 8 bits en tensores pequenos; media ~4,3 bits |
| Idiomas soportados | No disponibles (calibración realizada solo con texto en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35B parámetros en el modelo de lenguaje, una tabla de búsqueda n-gram de 20,5B parámetros y una cabeza de predicción multi-token, además de un codificador de visión (el pipeline declarado es image-text-to-text). Esta compilación cuantizada conserva tanto la cabeza MTP como el codificador de visión, ya que la versión de oMLX utilizada no permite generar una variante solo de texto de Qwen 4.

La cuantización se realizó con el método oQe de oMLX, que recoge una matriz de importancia a partir de texto de calibración, elige un ancho de bits por tensor y ajusta el redondeo capa por capa para reducir el error de salida. La calibración se hizo exclusivamente con texto en inglés: chat (HuggingFaceH4/ultrachat_200k, split test_sft, con marcadores de turno del modelo), código (m-a-p/CodeFeedback-Filtered-Instruction) y llamadas a herramientas (muestras incluidas en oMLX). Se descartaron textos de más de 6.000 caracteres y se barajaron con semilla 0. La matriz de importancia empleó 1.024 muestras de 512 tokens y se aplicó a 744 tensores (tres quedaron sin matriz: la cabeza de salida y dos pesos de mezclador de hiperconexión). De las 31.488 proyecciones de expertos, 18 (seis expertos) no recibieron tokens de calibración. Se refinaron 722 tensores, con una reducción de error ponderada por Hessiano reportada de 0,089. El proceso completo tardó 9 minutos reutilizando una matriz de importancia que requirió unos 14 minutos de recogida.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación y comprensión de código, con calibración específica en código y llamadas a herramientas.
- Razonamiento matemático y resolución de problemas (evidenciado por resultados en GSM8K).
- Capacidades de visión heredadas del modelo base mediante el codificador de visión conservado (pipeline image-text-to-text).
- Soporte de llamadas a herramientas (tool calling), incluido en el conjunto de calibración.
- Predicción multi-token (MTP) mediante la cabeza conservada, que puede acelerar la decodificación.
- Búsqueda n-gram de 20,5B parámetros, que actúa como mecanismo de memoria/recuperación de secuencias.
- Capacidades multilingües: no disponibles (calibración solo en inglés).
- Modo de razonamiento (thinking): el benchmark se ejecutó con thinking desactivado; no se detalla el comportamiento con thinking activado.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede integrarse en un editor o IDE apuntando a la API compatible con OpenAI en `http://localhost:8000/v1` de oMLX, aprovechando su calibración en código y su rendimiento en HumanEval (90,9%) y MBPP (77,5%) para autocompletado, explicación y refactorización sin salir del equipo.
- Agentes con llamadas a herramientas en local: la calibración incluye tool calling y el modelo conserva la cabeza MTP, lo que permite construir flujos de agente multi-paso (búsqueda, ejecución de comandos, consultas a APIs) en un entorno privado sin depender de la nube.
- Atención al cliente o chat multi-turno con contexto largo: se validó el manejo de prompts de hasta 32.000 tokens (con avisos de memoria pero respuesta correcta), lo que permite mantener conversaciones extensas o adjuntar documentos largos.
- Análisis de imágenes con texto asociado: al conservar el codificador de visión, el modelo puede describir imágenes, extraer información de capturas o responder preguntas sobre diagramas en aplicaciones de escritorio.
- Razonamiento matemático y resolución de problemas: con un 96,5% en GSM8K, es adecuado para tutores locales, verificación de cálculos o generación de explicaciones paso a paso en herramientas educativas.
- Prototipado de investigación en IA: al ser una compilación cuantizada de precisión mixta con licencia Apache 2.0, sirve para experimentar con cuantización, MTP y búsqueda n-gram en hardware Apple Silicon sin necesidad de GPUs NVIDIA.
- Evaluación comparativa de técnicas de cuantización: el repositorio documenta el proceso completo (matriz de importancia, anchos de bits, refinamiento) y resultados frente a otras compilaciones (oQ2.7e, Pruned 4-bit), lo que lo convierte en material de referencia para estudiar el impacto de la cuantización en modelos MoE.

## Benchmarks y rendimiento

Resultados del benchmark de precisión integrado en oMLX, con thinking desactivado y la misma muestra fija de preguntas para cada compilación, ejecutados en un Mac Studio (M5 Max, 128 GB) con límite de memoria de 21 GB y tabla n-gram en SSD:

| Conjunto de preguntas | Esta compilación (oQ3e) | oQ2.7e | Pruned 4-bit |
|---|---|---|---|
| MMLU-Pro (300) | 54,7% | 56,7% | 42,3% |
| GSM8K (200) | 96,5% | 95,5% | 94,5% |
| HumanEval (164) | 90,9% | 89,6% | 89,6% |
| MBPP (200) | 77,5% | 81,5% | 75,5% |
| LiveCodeBench (100) | 62% | 55% | 54% |
| Memoria pico | 20,1 GiB | 18,4 GiB | 17,9 GiB |

El autor indica que oQ3e y oQ2.7e están empatados dentro del ruido en estas cifras. No se ejecutó el modelo original sobre las mismas preguntas, por lo que no hay cifra de referencia del modelo sin cuantizar. Perfil de memoria medido: 18,6 GiB cargado, 19,8 GiB tras un prompt de 32.000 tokens y 20,1 GiB de pico.

## Requisitos de hardware

- VRAM/memoria estimada: unos 18,6 GiB cargado y 20,1 GiB de pico en oMLX con la tabla n-gram en SSD; sin SSD N-gram Offload el modelo no cabe en 24 GB.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor lo probó en un Mac Studio M5 Max de 128 GB con el límite de memoria fijado en 21 GB para simular un Mac de 24 GB.
- Cabe en GPU de consumo: no está pensado para GPUs NVIDIA; el formato es MLX, exclusivo de Apple Silicon. En un Mac de 24 GB deja unos 4 GB libres en el pico, por lo que conviene cerrar otras aplicaciones pesadas.
- Opciones de despliegue: oMLX 0.8.5 o superior (probado con una copia de desarrollo 36 commits por delante de 0.8.5), con Trust Remote Code activado y SSD N-gram Offload habilitado; expone una API compatible con OpenAI en `http://localhost:8000/v1`. No se probaron otros runners de MLX.
- Latencia y throughput: no disponibles.
- Almacenamiento: 30,9 GB en disco; se recomienda mantener el modelo en el SSD interno porque la tabla n-gram se lee en cada token.
- No probado en un Mac real de 24 GB: todas las mediciones se tomaron en un Mac Studio de 128 GB con el límite de memoria de 21 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU-Pro / HumanEval / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (esta compilación) | 56,8B almacenados (~35B LM + 20,5B tabla n-gram), ~3B activos | No disponible (probado a 32k) | 54,7% / 90,9% / 96,5% | Apache 2.0 | Pública en Hugging Face, solo MLX |
| Qwen4-35B-A3B-oQ2.7e | Mismo modelo base, cuantización ~2,7 bits | No disponible | 56,7% / 89,6% / 95,5% | Apache 2.0 | No publicada (descrita por el autor) |
| Pruned 4-bit (compilación podada) | Mismo modelo base, 4 bits con poda | No disponible | 42,3% / 89,6% / 94,5% | Apache 2.0 | No publicada (descrita por el autor) |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,8B almacenados, ~3B activos | No disponible | No ejecutado en las mismas preguntas | Apache 2.0 | Pública en Hugging Face |

Las dos compilaciones alternativas fueron creadas junto a esta pero no se publicaron porque rindieron peor en uso como agente. No hay datos de benchmarks del modelo base sobre las mismas preguntas, por lo que no se puede cuantificar la pérdida por cuantización.

## Limitaciones y advertencias

- No validado en un Mac real de 24 GB: las mediciones se hicieron en un Mac Studio de 128 GB con un límite artificial de 21 GB; el comportamiento real en una máquina de 24 GB puede diferir.
- Dependencia de oMLX: solo se probó en oMLX (copia de desarrollo posterior a 0.8.5); otros runners de MLX no se probaron. Requiere activar Trust Remote Code, lo que implica ejecutar archivos Python del repositorio.
- Requiere SSD N-gram Offload: sin esta opción el modelo no cabe en 24 GB; además, la tabla n-gram se lee del SSD en cada token, por lo que el rendimiento depende del almacenamiento interno.
- Memoria muy ajustada: el pico de 20,1 GiB deja unos 4 GB para el resto del sistema; oMLX registró avisos de memoria al leer un prompt de 32.000 tokens. No se probaron prompts más largos.
- Calibración solo en inglés: no hay datos sobre el rendimiento en castellano u otros idiomas; la cuantización puede degradar más el multilingüismo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en dominios no cubiertos por la calibración.
- Cobertura de calibración incompleta: 18 proyecciones de expertos (seis expertos) no recibieron tokens de calibración y tres tensores no tuvieron matriz de importancia (cabeza de salida y dos mezcladores de hiperconexión).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los datasets de calibración (ultrachat_200k y CodeFeedback-Filtered-Instruction) antes de desplegar en producción.
- Sin datos de latencia ni throughput: no se han publicado cifras de rendimiento en inferencia.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; es una compilación de un autor individual, no una publicación oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/capalmer1013/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX (runtime y cuantizador oQe): https://github.com/jundot/omlx
- Dataset de calibración de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibración de código: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
