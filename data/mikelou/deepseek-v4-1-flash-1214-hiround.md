# mikelou/DeepSeek-V4.1-Flash-1214-HiRound

## Resumen

DeepSeek-V4.1-Flash-1214-HiRound es una reempaquetado cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario mikelou en Hugging Face. Su objetivo no es mejorar el modelo base, sino hacerlo ejecutable en un PC con una sola tarjeta gráfica y 64 GB de RAM, distribuyendo los pesos entre VRAM, memoria del sistema y SSD. La versión es declarada "lossless": si se cargan todas las partes, se recuperan exactamente los pesos originales del modelo de DeepSeek.

El paquete cubre especialmente los expertos de la arquitectura MoE (384 expertos por capa en 40 capas) y añade el drafter DSpark y el componente de visión como ficheros opcionales. El modelo base es un modelo imagen-texto-a-texto con etiquetas de agentes, NVIDIA y on-device, y el repositorio ocupa 304,6 GB.

Su relevancia es fundamentalmente práctica y negativa en un punto clave: el programa que ejecuta estos ficheros, `pes`, no es público todavía. Por tanto, los ficheros se pueden descargar pero no usar con llama.cpp, vLLM ni Transformers. La ficha documenta el estado real a 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 384 expertos por capa; arquitectura transformer completa no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión de expertos en tres partes: 2,25 bits/peso (parte 1), 3,25 bits/peso (partes 1+2) y 4,25 bits/peso (partes 1 a 3, equivalentes a los pesos originales). El resto del modelo, incluyendo core y visión, permanece sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Ficheros binarios propios `parts/L00.bin` a `parts/L39.bin`, `parts/drafter.npy`, y safetensors para `core.safetensors` y `vision.safetensors` |
| Tamano del repositorio | 304,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una redistribución de pesos del modelo base DeepSeek-V4.1-Flash-1214. La arquitectura subyacente es MoE con 40 capas y 384 expertos por capa. Los expertos se reorganizan en tres partes por capa, permitiendo cargar 1, 2 o 3 partes según la memoria disponible. El resto del modelo (lo que el autor llama `core`) se conserva sin modificar bajo los nombres originales en `core.safetensors`.

El repositorio incluye además el drafter DSpark (parte del modelo base) en `parts/drafter.npy`, utilizado para decodificación especulativa, y un fichero opcional `vision.safetensors` (0,97 GB) para entrada de imágenes. El autor no publica datos de entrenamiento, datasets ni proceso de alineación (RLHF/DPO): toda esa información corresponde al modelo base y no está disponible en esta ficha.

## Capacidades

- Generación de texto y respuesta a preguntas sobre imágenes (pipeline image-text-to-text).
- Razonamiento textual y generación de código, según las pruebas del autor con seis preguntas de texto y dos de código.
- Decodificación especulativa mediante el drafter DSpark incluido.
- Procesamiento de imágenes con `vision.safetensors`: el autor indica que en diez imágenes leyó una página de texto y una tabla, aunque el texto de la model card queda truncado en ese punto.
- Ejecución distribuida entre VRAM, RAM y SSD en un PC con una sola GPU.
- Tool calling, soporte de agentes, modo thinking y capacidades multilingües: no disponibles en la documentación del repositorio.

## Casos de uso

- Inferencia de un MoE grande en hardware de consumo: el formato permite ejecutar el modelo en un PC con RTX 5090 (32 GB de VRAM) y 64 GB de RAM, una configuración inviable con los pesos originales en vLLM, que necesita todos los pesos en VRAM y RAM.
- Decodificación especulativa con DSpark: el drafter incluido produce predicciones de siguiente token con una coincidencia del 90,5% respecto al modelo original en el mejor ajuste medido, permitiendo velocidades de 43 tokens por segundo.
- Evaluación de compromisos precisión/velocidad: el formato expone tres niveles de precisión de expertos (2,25, 3,25 y 4,25 bits por peso) con tasas de coincidencia de 77,5%, 88,5% y pesos originales respectivamente, útil para calibrar calidad frente a memoria.
- Preguntas sobre imágenes en local: con `vision.safetensors` el modelo puede responder sobre páginas de texto escaneadas o tablas, leyendo el fichero por capas desde SSD solo cuando llega una imagen nueva.
- Prototipado de despliegue híbrido SSD/VIVI: los datos de rendimiento (hasta 117,5 tokens/s degradando calidad hasta el 81,2% de coincidencia) sirven para estudiar el trade-off de lectura desde almacenamiento de 10,8 GB/s.
- Benchmarking de kernels: el autor reporta comparaciones con llama.cpp b13759, Strata 0.2.44, Basalt 0.12.0 y SGLang 1.0.1, útil como referencia para evaluar kernels de GPU en MoE cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta mediciones de velocidad y fidelidad de tokens en un PC concreto: RTX 5090 (32 GB de VRAM), Ryzen 9 9950X, 64 GB de RAM (60 GB utilizables) y un SSD Samsung 9100 PRO de 10,8 GB/s. Las pruebas usan seis preguntas de texto y dos de código, respuestas de hasta 512 tokens, y miden tokens por segundo y coincidencia del siguiente token con el modelo original (cuatro textos web de 1.024 tokens).

| Programa | Tokens/s (media) | Solo código | Coincidencia siguiente token |
|---|---|---|---|
| pes (ajuste 1) | 43,0 | 52,1 | 90,5% |
| pes (ajuste 2) | 67,4 | 81,6 | 87,9% |
| pes (ajuste 3) | 100,1 | 128,7 | 83,8% |
| pes (ajuste 4) | 117,5 | 155,8 | 81,2% |
| Basalt 0.12.0 | 43,1 | 39,8 | 79,8% |
| llama.cpp b13759 | 34,1 | 35,5 | 79,5% |
| Strata 0.2.44 | 29,6 | 30,7 | 79,5% |
| SGLang 1.0.1 (pesos originales, sin drafter) | 5,7 | no disponible | 94,0% |

vLLM 0.36.0 no arrancó en esa configuración por requerir todos los pesos en VRAM y RAM. La precisión por partes de expertos se midió sobre 128 textos web:

| Partes usadas | Bits por peso | Coincidencia siguiente token |
|---|---|---|
| 1 | 2,25 | 77,5% |
| 1 y 2 | 3,25 | 88,5% |
| 1 a 3 | 4,25 | Pesos originales |

## Requisitos de hardware

- VRAM: el autor ejecutó con 32 GB de VRAM (RTX 5090) y 64 GB de RAM; el uso de RAM fue de 48 a 51 GB y el de VRAM del 93% (pes) hasta el 98% (otros programas).
- El modelo, con 2 bits por peso, no cabe en VRAM y RAM juntas en esa configuración: los programas leen del SSD mientras escriben, lo que exige almacenamiento rápido (10,8 GB/s en las pruebas).
- GPU recomendadas: RTX 5090 (32 GB) es la referencia medida; el autor también probó la parte de visión con H100 y 32 GB de VRAM y 64 GB de RAM.
- Opciones de despliegue: `pes` (no público), Straba, llama.cpp, Basalt y SGLang. llama.cpp, vLLM y Transformers no pueden leer estos ficheros según el autor. vLLM requiere todos los pesos en VRAM y RAM.
- Latencia y throughput: 43,0 a 117,5 tokens/s en texto y 52,1 a 155,8 tokens/s en código con `pes`; la lectura de prompts largos no está optimizada ni medida en `pes`.
- Ficheros adicionales necesarios del modelo original: embeddings (fichero 2), capa de salida (43), resto de DSpark (44 a 46), tablas de n-gramas (47 y 48) y tokenizer.

## Comparativa con modelos similares

| Modelo / programa | Formato | Licencia | Ejecutable hoy | Rendimiento (RTX 5090, 64 GB RAM) |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HiRound | Binarios propios + safetensors | MIT | No (pes no público; llama.cpp, vLLM y Transformers no lo leen) | 43,0–117,5 tokens/s con pes; calidad 90,5%–81,2% |
| DeepSeek-V4.1-Flash-1214 (original) | Pesos originales | no disponible | Sí con SGLang 1.0.1 (5,7 tokens/s sin drafter) | 5,7 tokens/s, 94,0% de coincidencia con sí mismo |
| llama.cpp b13759 con ficheros GSQ-RCO IQ2_XXS | GGUF/formatos propios | MIT (llama.cpp) | Sí | 34,1 tokens/s, 79,5% de coincidencia |
| Strata 0.2.44 / Basalt 0.12.0 con los mismos ficheros | Propios | no disponible | Sí | 29,6 y 43,1 tokens/s, 79,5% y 79,8% |

## Limitaciones y advertencias

- El programa `pes` no es público: a fecha de la ficha, los ficheros no se pueden ejecutar con llama.cpp, vLLM ni Transformers.
- Requiere ficheros adicionales del modelo base que no están en este repositorio (embeddings, capa de salida, parte del drafter, tablas n-grama y tokenizer).
- No se han publicado tamaño de parámetros totales/activos, contexto ni idiomas soportados.
- La calidad se mide como coincidencia del siguiente token con el modelo original, no con benchmarks estándar; no hay datos de MMLU, HumanEval, GSM8K u otros.
- Las velocidades están medidas en un PC concreto con SSD rápido y 64 GB de RAM; en máquinas con más RAM (por ejemplo 366 GB) los resultados no son comparables.
- La lectura de prompts largos no está optimizada ni medida en `pes`.
- El texto de la model card queda truncado en la descripción de la prueba de visión; no se detallan resultados completos.
- La licencia MIT del reempaquetado no aclara los términos del modelo base DeepSeek-V4.1-Flash-1214, que no están disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no disponibles en la documentación del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikelou/DeepSeek-V4.1-Flash-1214-HiRound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Resultados (imagen): https://huggingface.co/mikelou/DeepSeek-V4.1-Flash-1214-HiRound/resolve/main/results.png
- Resultados modo oscuro: https://huggingface.co/mikelou/DeepSeek-V4.1-Flash-1214-HiRound/resolve/main/results_dark.png
- Strata: https://github.com/Niko1221/Strata/releases
- Basalt: https://github.com/jesdga95/basalt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
