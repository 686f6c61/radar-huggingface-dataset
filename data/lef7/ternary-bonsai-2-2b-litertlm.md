# lef7/Ternary-Bonsai-2-2B-litertlm

## Resumen

Ternary Bonsai 2 2B para LiteRT-LM es un empaquetado no oficial de los pesos ternary de Prism ML en formato `.litertlm`, el formato nativo del runtime LitERT-LM de Google para Android y escritorio. Lo publica el usuario `lef7` y no guarda relación con Prism ML ni con Google. El interés radica en que traslada un modelo de 2.000 millones de parámetros cuantizado de forma extrema (pesos ternary con escalas de 16 bits por grupo de 128) a un runtime pensado para inferencia en dispositivo, con variantes de 519 MB en 2 bits y 989 MB en 4 bits.

El modelo base es Ternary Bonsai 2 2B, derivado de Qwen3.5-2B de Alibaba Cloud, con arquitectura transformer y capas de atención propias de Qwen3.5 más rotaciones de Hadamard integradas en el grafo. El empaquetado ofrece dos ventanas de contexto (4.096 y 8.192 tokens) y conserva exactamente los valores de peso del paquete MLX de Prism ML (151 de 151 tensores verificados bit a bit), de modo que la única diferencia es el formato contenedor.

Es relevante ahora porque permite ejecutar un modelo de 2B en un móvil de gama media-alta (Galaxy S21 FE, Snapdragon 888) a 10,3 tokens por segundo en GPU con un pico de 1.140 MB de memoria, sin dependencias de servidores externos. El coste es una calidad limitada (MMLU-Pro 21,0), lo que lo sitúa como modelo para tareas acotadas y asistentes ligeros, no para razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (capas Qwen3.5 con rotaciones de Hadamard) |
| Parametros totales | 2B (2.000 millones, modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 u 8.192 tokens segun variante de archivo |
| Tipos de cuantizacion | Ternary (pesos -1/0/+1) con escalas de 16 bits por grupo de 128; almacenado como 2-bit o 4-bit segun archivo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), empaquetado desde el pack MLX 2-bit de Prism ML |

Tamanos de archivo: 989 MB (4-bit) y 519 MB (2-bit), cada uno en versiones de 4K y 8K de contexto. Tamano del repositorio: 3,0 GB.

## Arquitectura y entrenamiento

El modelo base es Ternary Bonsai 2 2B de Prism ML, construido sobre Qwen3.5-2B de Alibaba Cloud. Los pesos son ternary (-1, 0, +1) con una escala de 16 bits compartida por cada grupo de 128 pesos; el empaquetado los repackea en códigos de 2 bits o de 4 bits según el archivo, sin recuantizar. Las rotaciones de Hadamard de Bonsai forman parte del grafo del modelo e se exportan con litert-torch.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se documenta una verificación exhaustiva: los 151 tensores de peso empaquetados son bit a bit idénticos a los del pack MLX de Prism ML en los cuatro archivos, y antes de la exportación el grafo daba 24 de 24 tokens greedy idénticos a MLX con una diferencia máxima de logit de 0,0007. El modelo es "Plain Bonsai": no incluye el bucle (loop) de la variante Looped. La parte de visión del pack de Prism ML no se incluye: es un modelo solo de texto.

## Capacidades

- Generación de texto en un único idioma no especificado (idiomas no disponibles).
- Razonamiento básico y matemáticas aritméticas de nivel escolar (responde correctamente 36 x 25 = 900).
- Instrucción simple: IFEval 76,0 con 100 preguntas en decodificación greedy.
- Modo de pensamiento (etiquetas think) activado por defecto mediante la plantilla de chat de Qwen3.5 de LiteRT-LM; se desactiva con `enable_thinking=false` o `--thinking false`.
- Muestreo integrado: top-k 20, top-p 0,95, temperatura 1,0 (ajuste de Prism ML para modo pensamiento); con pensamiento desactivado, Prism ML sugiere temperatura 0,7, top-p 0,8, top-k 20 y presencia 1,5.
- Sin soporte de visión, audio, tool calling ni capacidades de agente documentadas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de texto en móvil sin red: con los archivos 2-bit de 519 MB y la ventana de 4K, el modelo permite respuestas conversacionales locales con 1.140 MB de memoria pico en GPU y 10,3 tok/s en un Snapdragon 888, sin enviar datos fuera del dispositivo.
- Aplicaciones Android con requisitos de privacidad: integrable mediante la API Kotlin de LiteRT-LM con `ExperimentalFlags.enableYnnpack = true`; adecuado para apps donde el texto no puede salir del teléfono.
- Rellenado de plantillas y respuestas cortas: los 225 tok/s de lectura de prompt permiten procesar instrucciones largas y generar respuestas breves en menos de 1,2 s hasta el primer token.
- Formación y demos de inferencia ternary: el repositorio sirve como referencia verificable de cómo empaquetar pesos ternary en `.litertlm` y cómo medir la calidad frente al pack MLX original.
- Cuaderno de escritorio offline: en un M4 Pro con LiteRT-LM 0.20.1, el archivo 4-bit responde en 3,6 s con 0,79 GB de pico, útil para borradores de texto y experimentación local sin GPU dedicada.
- Clasificación y extracción ligera: con IFEval 76,0 en modo instructivo, puede emplearse en tareas de extracción de campos o resúmenes cortos con plantillas fijas, siempre que se valide la salida por su tasa de error.

## Benchmarks y rendimiento

Evaluación cualitativa del modelo base (Plain Bonsai 2B), 200 preguntas por benchmark (100 en IFEval), decodificación greedy, pensamiento desactivado, sobre el pack MLX con los mismos pesos:

| Benchmark | Resultado |
|---|---|
| GSM8K | 65,0 |
| IFEval | 76,0 |
| MMLU-Pro | 21,0 |
| ARC-Challenge | 57,0 |

Velocidad en Samsung Galaxy S21 FE (Snapdragon 888, 6 GB RAM), benchmark propio de LiteRT-LM con 256 tokens de prompt y 64 de respuesta:

| Configuración | Lectura de prompt | Escritura | Primer token | Memoria pico |
|---|---|---|---|---|
| 2-bit 4K, GPU (compilado desde fuente) | 224,8 tok/s | 10,3 tok/s | 1,2 s | 1.140 MB |
| 2-bit 8K, GPU, contexto 8K | 225,4 tok/s | 10,4 tok/s | 1,2 s | 1.314 MB |
| 2-bit 4K, CPU con YNNPACK (compilado) | 22,8 tok/s | 6,7 tok/s | 11,4 s | 1.186 MB |

En Mac M4 Pro con LiteRT-LM 0.20.1 (pregunta "What is 36 x 25?", pensamiento desactivado): archivo 4-bit 4K en 3,6 s y 0,79 GB pico; archivo 2-bit 4K en 22,5 s y 1,03 GB pico sobre el kernel de referencia lento (sin YNNPACK). El archivo 2-bit del modelo 4B escribió 0,45 tok/s en un móvil de 2021 con el kernel de referencia. Los archivos 4-bit no se midieron en el móvil.

## Requisitos de hardware

- VRAM/memoria estimada: archivos de 519 MB (2-bit) y 989 MB (4-bit); el pico medido en móvil es de 1.140 MB (2-bit, 4K) y 1.314 MB (2-bit, 8K); en escritorio, 0,79 GB (4-bit) y 1,03 GB (2-bit).
- GPU recomendadas: no disponibles. El modelo está pensado para NPU/GPU móviles y CPU de escritorio; no se documentan GPU de servidor.
- Cabe en hardware de consumo: sí, en móviles Android (Snapdragon 888 como referencia) y en CPU de portátiles (M4 Pro).
- Despliegue: LiteRT-LM en escritorio (`pip install litert-lm`) y Android (API Kotlin). Los archivos 2-bit requieren LiteRT-LM compilado desde fuente (main en `a1aec81f`, LiteRT `dbc2decd`, ML Drift `e7f9a213`, Bazel 7.6.1, Android NDK r28c) con `enable_blockwise_quantization` activado; en GPU, LiteRT a partir de `921d2892`/`8f4773ce`.
- Caché de primera ejecución: XNNPACK escribe una caché de pesos reempaquetados de 986 MB en 4-bit junto al archivo; hay que indicar una carpeta de caché si el directorio no es escribible.
- Latencia y throughput: 10,3-10,4 tok/s en GPU móvil con 1,2 s hasta el primer token; 6,7 tok/s en CPU móvil con 11,4 s hasta el primer token; 3,6 s de respuesta en Mac 4-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark clave | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 2B LiteRT-LM (este) | 2B (ternary) | 4K u 8K | MMLU-Pro 21,0; GSM8K 65,0 | Apache 2.0 | `.litertlm`, 519-989 MB |
| Prism ML Ternary Bonsai 2 2B (MLX 2-bit) | 2B (ternary) | no disponible | Mismas cifras que este (pesos idénticos) | Apache 2.0 | MLX; pensamiento apagado por defecto; incluye visión |
| Qwen3.5-2B (Alibaba Cloud) | 2B (denso) | no disponible | no disponible | Apache 2.0 | safetensors, pesos completos |
| Prism ML Ternary Bonsai 2 4B | 4B (ternary) | no disponible | no disponible | Apache 2.0 | MLX; 0,45 tok/s en móvil con kernel de referencia |

## Limitaciones y advertencias

- No es oficial: el repositorio no está hecho ni respaldado por Prism ML ni por Google.
- El conversor litert-torch utilizado no está publicado, lo que dificulta reproducir el empaquetado.
- Calidad limitada: MMLU-Pro 21,0 y ARC-Challenge 57,0 indican un modelo débil en razonamiento de conocimiento; el riesgo de alucinación en preguntas factuales es alto.
- Evaluaciones de calidad con muestras pequeñas (200 preguntas, 100 en IFEval) y decodificación greedy: no representan el rendimiento en uso libre ni en modo pensamiento.
- El camino CPU de LiteRT-LM convierte activaciones a 8 bits en tiempo de ejecución, por lo que las respuestas pueden diferir ligeramente de las del pack MLX.
- Sin soporte multimodal: la parte de visión del pack de Prism ML no se incluye.
- Sin datos de idiomas: no hay garantía de hacer un castellano de calidad.
- Los archivos 2-bit solo son rápidos con LiteRT-LM compilado desde fuente; con la versión publicada (0.20.x) caen al kernel de referencia (22,5 s en lugar de 3,6 s para una respuesta corta).
- El modo de pensamiento está activado por defecto, al contrario que el pack de Prism ML; quienes quieran respuestas directas deben desactivarlo explícitamente.
- Licencia Apache 2.0 con NOTICE de LiteRT-LM: revisar los avisos por uso comercial en productos derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lef7/Ternary-Bonsai-2-2B-litertlm
- Modelo base (MLX 2-bit): https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Repositorio hermano con detalle de mediciones: `Ternary-Bonsai-2-2B-Looped`
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
