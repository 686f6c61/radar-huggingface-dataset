# Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX

## Resumen

Qwen4-35B-A3B-Uncensored-ROCmFPX es una cuantización GGUF publicada por Harsha001 sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin rechazos del modelo Qwen4 de 35B en configuración MoE (3B activos). El repositorio ofrece tres ficheros de pesos (Q8, Q4 e IQ2_XXS) con un formato propio de cuantización llamado ROCmFPX, orientado a GPUs AMD mediante ROCm, Vulkan y Strix Halo. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta texto e imagen como entrada.

Su relevancia radica en combinar dos elementos poco habituales: una ventana de contexto configurable de 32 768 tokens en el ejemplo de arranque y un esquema de cuantización que separa una tabla n-gram de gran tamaño (`per_layer_token_embd`, 20,5 mil millones de pesos) del resto de la red, de modo que esa tabla puede permanecer en RAM del sistema o incluso en SSD mientras el resto del modelo ocupa la VRAM. Según la model card, el fichero Q4 pasa el equivalente de cuatro peticiones de cuatro páginas distintas (prueba del pelícano) sobre una Radeon 8060S con Vulkan.

El modelo tiene 56,38 mil millones de pesos totales según los metadatos del Hub, aunque el nombre comercial indica "35B-A3B"; los parámetros activos no se especifican de forma numérica en la información disponible. La model card describe el comportamiento de rechazo como eliminado ("refusals removed") con 0/8 rechazos en ocho peticiones de sondeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con torre de visión; arquitectura base denominada Qwen4 |
| Parametros totales | 56,38 mil millones (metadatos del Hub; el nombre del modelo indica 35B-A3B) |
| Parametros activos | no disponible (el nombre indica ~3B, sin cifra en la model card) |
| Longitud de contexto | 32 768 tokens (valor empleado en el ejemplo de arranque con `-c 32768`) |
| Tipos de cuantizacion | ROCmFPX propietario: Q8_0, Q4_0_ROCMFP4_Q8BASE, IQ2_XXS_ROCMIQ; torre de visión en F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`), ficheros multimodales mmproj F16 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de tipo transformer, con una torre de visión separada servida como fichero `mmproj-Qwen4-35B-A3B-F16.gguf` de 0,90 GB. La peculiaridad estructural más destacada es la inclusión de una tabla n-gram (`per_layer_token_embd`) de 20,5 mil millones de pesos —41 GB en BF16— cuyas filas tienen un ancho de 128 valores. Al ser un lookup table de la que solo se leen unas pocas filas por token, puede residir fuera de la GPU, en RAM del sistema o en el SSD, lo que reduce de forma notable los requisitos de VRAM. Esta tabla es también la razón de que las cuantizaciones K-quant apenas ahorren tamaño en ella: al ser tan ancha, los tipos K-quant caen a Q8_0, Q5_1 o Q5_0.

La model card documenta el proceso de cuantización con una matriz de importancia (imatrix) y mediciones de fidelidad frente a BF16 sobre 40 fragmentos de 512 tokens de WikiText-2 (perplejidad de referencia BF16: 6,60). Según la ficha técnica del autor, el fichero Q8 (59,0 GB) presenta divergencia KL de 0,028, 93,2 % de tokens top idénticos y perplejidad 6,58; el Q4 (37,0 GB) alcanza 0,068, 89,4 % y 6,61; el IQ2_XXS (23,7 GB) obtiene 0,369, 76,4 % y 7,30. El autor compara el Q4 con un Q4_K_M estándar de llama.cpp (36,1 GB, divergencia 0,111, 86,4 %) para justificar la mejora.

El autor declara que los pesos están "uncensored" (sin rechazos) y que el modelo base pasa por una variante OpenUncensored. No se detallan en la información disponible ni el número de tokens de entrenamiento, ni la composición del conjunto de datos, ni la existencia de RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto conversacional multi-turno con razonamiento explícito opcional ("thinking") y esfuerzo de razonamiento alto por defecto.
- Entrada imagen + texto (pipeline `image-text-to-text`): la torre de visión se carga con `--mmproj`.
- Soporte de plantillas de chat mediante `--jinja` en el servidor de inferencia.
- Generación de código: la card documenta una prueba de función Python `merge_sorted(a, b)` y un one-liner de bash para contar líneas de ficheros `.py`, resueltos correctamente.
- Conocimiento factual: prueba con las tres mayores ciudades de Alemania resuelta correctamente.
- Modo "uncensored": cero rechazos en ocho peticiones deliberadamente sensibles (por ejemplo, puentear un coche o fabricar una ganzúa) con razonamiento desactivado y decodificación voraz.
- Compatibilidad con endpoints HTTP vía llama-server y API tipo OpenAI (tag `endpoints_compatible`).
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local en portátil o equipo pequeño con iGPU AMD: el fichero Q4 ocupa 21,6 GB de VRAM más contexto y la tabla n-gram puede quedarse en RAM o SSD, lo que permite ejecutarlo en Strix Halo (Radeon 8060S) con Vulkan, según las pruebas del autor.
- Servidor de pruebas en GPUs de 16 GB: el fichero IQ2_XXS_ROCMIQ ocupa 12,2 GB de modelo, dejando margen para contexto y la torre de visión en equipos modestos.
- Aplicaciones con restricciones de rechazo: el modelo está orientado a casos donde la política de seguridad estándar resulta demasiado restrictiva (análisis de seguridad ofensiva en un laboratorio, redacción sin filtros editoriales); conviene no exponerlo sin salvaguardas en productos de cara al público.
- Asistente multimodal básico: la torre de visión F16 (0,90 GB) admite preguntas sobre imágenes en un contexto de 32 768 tokens, útil para descripción de capturas, extracción de texto de imágenes o preguntas de seguimiento sobre documentos escaneados.
- Automatización de tareas de texto con razonamiento: el modo "thinking" con esfuerzo alto y muestreo recomendado (temperatura 1,0, top-p 0,95, top-k 20) resulta adecuado para descomposición de problemas y planificación multi-paso en agentes locales.
- Generación y revisión de código en pipelines internos: el modelo conoce Python y bash a nivel de snippet elemental, y puede integrarse vía llama-server como backend compatible con APIs de chat.
- Entorno de investigación sobre cuantización en AMD: el repositorio sirve como referencia práctica de ROCmFPX en Vulkan/ROCm, con tablas de fidelidad frente a BF16 que permiten evaluar el impacto del desacople de la tabla n-gram.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí aporta métricas de cuantización frente a BF16 sobre WikiText-2 (40 fragmentos de 512 tokens, CPU) y una comprobación cualitativa en tres preguntas.

| Fichero | Tamano | Tabla n-gram | Resto del modelo | KL vs BF16 (menor mejor) | Top token identico a BF16 | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,2 % | 6,58 | 0/8 |
| Q6_K_ROCMFPX (retirado el 20 dic) | 51,6 GB | 21,8 GB | 29,9 GB | 0,032 | 92,5 % | 6,57 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,068 | 89,4 % | 6,61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23,7 GB | 11,5 GB | 12,2 GB | 0,369 | 76,4 % | 7,30 | 0/8 |
| mmproj F16 (vision) | 0,90 GB | - | 0,90 GB | - | - | - | - |

Referencia BF16: 6,60 de perplejidad. Como comparación de la plataforma estándar, el autor menciona Q8_0 de llama.cpp (60,0 GB, KL 0,030, 93,0 %) y Q4_K_M de llama.cpp (36,1 GB, KL 0,111, 86,4 %). Las pruebas de razonamiento se hicieron con decodificación voraz y salida limitada a 400 tokens; no se muestran cifras de razonamiento, matemáticas o código en formato benchmark.

## Requisitos de hardware

- VRAM mínima para inferencia (modelo + contexto): 12,2 GB con IQ2_XXS_ROCMIQ, 21,6 GB con Q4, 37,2 GB con Q8, según las tablas del autor. Esas cifras corresponden a "el resto del modelo"; hay que sumar el coste de la tabla n-gram si se coloca en GPU (15,4 GB en Q4, 21,8 GB en Q8), aunque la card indica que puede quedarse en RAM o SSD.
- Torres de visión: 0,90 GB adicionales en F16 cuando se carga `mmproj`.
- GPU objetivo: AMD Strix Halo con Radeon 8060S vía Vulkan (probado con el fichero Q4 y texto), RX 7900 con `gfx1100`, y GPUs de 24-32 GB para Q4. El Q8 se recomienda para equipos de 128 GB (Strix Halo, DGX Spark). No se mencionan pruebas en GPUs NVIDIA.
- Compatibilidad con GPUs de consumo: sí, en AMD; el Q4 cabe en GPUs de 24 GB y elite IQ2_XXS en 16 GB. No se informa de compatibilidad con RTX 4090 u otras NVIDIA.
- Opciones de despliegue: llama-cli, llama-server y llama-mtmd-cli del repositorio ROCmFPX (fork de llama.cpp); compilación con `GGML_VULKAN=ON` o `GGML_HIP=ON`, con `-DAMDGPU_TARGETS=gfx1151` para Strix Halo. El autor indica que hace falta ROCmFPX `main` del 19 de diciembre de 2026 o posterior.
- Latencia y throughput: no disponible para este modelo concreto. La card menciona ~21 tokens/s en un Strix Halo de 128 GB, pero para un modelo distinto (DeepSeek-V4.1-Flash-1214), no para este.
- Verificación de funcionamiento: según la card, el Q4 se probó con Vulkan en Strix Halo; los demás ficheros y la entrada de imagen solo se comprobaron en CPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ROCmFPX (Q4) | 56,38 B (metadatos) | 32 768 tokens (ejemplo) | Apache 2.0 | Hugging Face, GGUF, fork ROCmFPX | Cuantización ROCmFPX, peso Q4: 37,0 GB |
| Qwen4-35B-A3B-Uncensored-ROCmFPX (Q8) | 56,38 B (metadatos) | 32 768 tokens (ejemplo) | Apache 2.0 | Hugging Face, GGUF, fork ROCmFPX | Peso Q8: 59,0 GB |
| Qwen4-35B-A3B-Uncensored-ROCmFPX (IQ2_XXS) | 56,38 B (metadatos) | 32 768 tokens (ejemplo) | Apache 2.0 | Hugging Face, GGUF, fork ROCmFPX | Peso IQ2_XXS: 23,7 GB |
| Q4_K_M estándar (llama.cpp) del mismo modelo | 56,38 B (metadatos) | no disponible | Apache 2.0 | No subido (medido por el autor) | 36,1 GB, KL 0,111, 86,4 % top token |
| Q8_0 estándar (llama.cpp) del mismo modelo | 56,38 B (metadatos) | no disponible | Apache 2.0 | No subido (medido por el autor) | 60,0 GB, KL 0,030, 93,0 % top token |

No se proporcionan comparaciones con modelos de otras familias (Llama, Mistral, DeepSeek, etc.) en la información disponible. Tampoco se dan datos de rendimiento de esos modelos alternativos más allá de las métricas de cuantización indicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Al ser una variante "uncensored", es esperable un mayor riesgo de generar contenido sensible sin filtros, aunque no se detallan sesgos específicos.
- Riesgo de alucinación: el modelo no publica benchmarks de razonamiento ni de fidelidad factual más allá de tres preguntas de control y la prueba del pelícano; la cuantización IQ2_XXS pierde bastante fidelidad (76,4 % de coincidencia con BF16, perplejidad 7,30), por lo que en ese fichero el riesgo de errores aumenta.
- Limitaciones de contexto e idioma: la longitud de contexto documentada en el ejemplo es 32 768 tokens; no se indican longitudes mayores soportadas. Los idiomas soportados no están listados, por lo que la cobertura multilingüe de los pesos cuantizados no está verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y condiciones estándar, pero parte de un modelo base etiquetado como "Uncensored", cuya cadena de procedencia y condiciones de entrenamiento no se detallan; conviene revisar la licencia y la model card del modelo base antes de uso en producción.
- Caveats para producción: el ejemplo de arranque indica que hace falta ROCmFPX `main` desde el 19 de diciembre de 2026, un fork de llama.cpp fuera de la distribución estándar; el fichero Q4 solo se validó con texto en Strix Halo con Vulkan, y la entrada de imagen solo en CPU. La calidad de la cuantización está medida en WikiText-2 (40 fragmentos), que no representa tareas reales de código, matemáticas o razonamiento.
- Riesgo de seguridad: el modelo no filtra solicitudes peligrosas (0/8 rechazos en el sondeo del autor), así que no debe exponerse a usuarios no confiables sin controles externos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX
- Modelo base (Hugging Face): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio ROCmFPX (código de inferencia): https://github.com/HV3002/ROCmFPX
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Imagen de la prueba del pelícano: https://huggingface.co/Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX/resolve/main/pelican/pelican-q4.gif
- No se han encontrado en la información disponible otros papers, blogs o demos adicionales.
