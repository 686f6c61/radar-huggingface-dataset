# moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B es un modelo multimodal de 9B parámetros desarrollado por Xiaomi MiMo, obtenido mediante ajuste fino supervisado (SFT) sobre Qwen3.5-9B con datos generados por el propio laboratorio. Está orientado a tareas agénticas: programación, tareas generales de agente, codificación visual y ciberseguridad. Esta ficha documenta la compilación GGUF publicada por moonbox-dev, pensada para ejecución local con llama.cpp en Metal, CUDA, Vulkan y CPU.

El checkpoint original tiene 8.953.803.264 parámetros y arquitectura Qwen3.5, que combina atención lineal (gated DeltaNet) con atención completa en un esquema híbrido. La compilación GGUF incluye además la torre de visión en un fichero `mmproj` separado, lo que habilita entrada de imagen y vídeo. El modelo activa razonamiento por defecto mediante etiquetas think, que llama-server devuelve en el campo `reasoning_content`.

La relevancia de esta publicación es práctica: ofrece pesos cuantizados verificados con métricas de divergencia KL frente al BF16 original, con seis precisiones distintas (de F16 a Q4_K_M) y un fichero de encoder compartido, lo que permite desplegar el modelo en hardware de consumo. La licencia es MIT tanto para el modelo base como para la derivación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: gated DeltaNet (atención lineal) + atención completa; torre de visión separada |
| Parámetros totales | 8.953.803.264 (≈8,95B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta última marcada como experimental) |
| Idiomas soportados | No disponible (los prompts de evaluación del publicador son 8 en inglés y 4 en chino) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); fichero `mmproj` F16 para el encoder de visión |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con dos tipos de capas de atención: capas de atención lineal basadas en gated DeltaNet y capas de atención completa. Según la model card de la compilación GGUF, el checkpoint no incluye capa de predicción multi-token. La torre de visión se distribuye aparte en `mmproj-mimo-v2-6-9b-F16.gguf` (918,2 MB) y es común a todas las precisiones; solo se necesita para entrada de imágenes o vídeo.

El entrenamiento del modelo original consistió en un ajuste fino supervisado sobre Qwen3.5-9B usando datos generados por Xiaomi MiMo, con cobertura de código, tareas agénticas generales, codificación visual y ciberseguridad. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas posteriores de RLHF o DPO. La compilación GGUF se generó con llama.cpp b12621: `convert_hf_to_gguf.py` produjo el fichero BF16 y el `mmproj`, y `llama-quantize` generó el resto de precisiones. Q6_K, Q5_K_M y Q4_K_M se cuantizaron con importance matrix calculada con `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-2 train, usando el fichero Q8_0.

Una particularidad técnica relevante es que el conversor reescribe por fórmula algunos tensores de atención lineal (`A_log` se almacena como `-exp(A_log)`, los kernels de convolución se comprimen y las cabezas de valor se reordenan). De los 760 tensores, 567 coinciden byte a byte con el checkpoint original y los 193 restantes son precisamente esos tensores reescritos, validados mediante la prueba de tokens descrita más abajo.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto mediante etiquetas think; el modelo puede omitirlo en preguntas triviales.
- Programación y codificación visual (visual coding), según el ámbito declarado de entrenamiento.
- Entrada multimodal de imagen y vídeo a través del fichero `mmproj`.
- Tareas agénticas generales y razonamiento multi-paso orientado a agentes.
- Ciberseguridad, según el dominio declarado en el ajuste fino.
- Conversación multi-turno mediante plantilla de chat propia del modelo.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el endpoint `/v1/chat/completions` de llama-server.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en un portátil con GPU de consumo usando Q5_K_M (6,49 GB), sin depender de servicios en la nube, gracias a su entrenamiento específico en código.
- Análisis de capturas de pantalla y diagramas: con el `mmproj` cargado, el modelo recibe imágenes junto al texto, lo que permite interpretar interfaces, diagramas de arquitectura o errores mostrados en pantalla y proponer correcciones.
- Agente de automatización de tareas: su orientación agéntica y el modo de razonamiento permiten descomponer tareas en pasos y mantener contexto conversacional en flujos de trabajo locales.
- Revisión de seguridad de código en entornos aislados: el entrenamiento declarado en ciberseguridad lo hace adecuado para analizar fragmentos de código sospechosos en máquinas sin conexión, donde no se pueden enviar datos a APIs externas.
- Prototipado de asistentes multimodales: el par de ficheros (modelo + `mmproj`) permite montar un servidor compatible con la API de chat de OpenAI mediante `llama-server` y validar ideas de producto sin coste de inferencia.
- Investigación sobre cuantización: los ficheros publicados incluyen métricas de KL y coincidencia del token más probable frente a BF16, lo que los convierte en material útil para estudiar el impacto de la cuantización en modelos híbridos con atención lineal.
- Docencia y experimentación con modelos híbridos: la arquitectura gated DeltaNet + atención completa es poco común y estos GGUF permiten estudiarla en hardware asequible.

## Benchmarks y rendimiento

La model card de la compilación GGUF publica una evaluación propia de fidelidad de cuantización, no benchmarks de capacidad del modelo. Los prompts son 12 cortos (8 en inglés, 4 en chino) en la plantilla de chat del modelo; la referencia es el fichero BF16 con decodificación greedy hasta 64 tokens (689 en total), y cada fichero se evalúa con teacher forcing en `llama-server` sobre CUDA (RTX 3080 Laptop).

| Precisión | Tamaño | Peso vs BF16 | KL de chat | Mismo token top-1 | Estado |
|---|---|---|---|---|---|
| F16 | 17,92 GB | Idéntico | 0,00001 | 99,9 % | Válido |
| BF16 | 17,92 GB | Referencia | — | — | Referencia |
| Q8_0 | 9,53 GB | 0,55 % | 0,0009 | 98,1 % | Válido |
| Q6_K | 7,36 GB | 1,83 % | 0,0027 | 97,8 % | Válido (importance matrix) |
| Q5_K_M | 6,49 GB | 3,17 % | 0,0057 | 97,0 % | Válido (importance matrix) |
| Q4_K_M | 5,68 GB | 5,85 % | 0,0173 | 94,8 % | Experimental (importance matrix) |

El criterio de aprobación del publicador es KL ≤ 0,01 nats y coincidencia del token top-1 ≥ 90 %. Todos los ficheros lo cumplen salvo Q4_K_M, que se marca como experimental; Q5_K_M es el fichero más pequeño dentro del umbral.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el `mmproj` (918,2 MB) y el espacio de caché KV. Orientativamente: Q4_K_M ≈ 5,7 GB, Q5_K_M ≈ 6,5 GB, Q6_K ≈ 7,4 GB, Q8_0 ≈ 9,5 GB, F16/BF16 ≈ 17,9 GB, en todos los casos más el encoder si se usan imágenes.
- GPU recomendadas: RTX 3080 Laptop fue la utilizada en la evaluación del publicador; una RTX 4090 (24 GB) permite Q8_0 o incluso F16 sin problemas. Para F16 con contexto amplio conviene una A100 o H100.
- Cabe en GPU de consumo: sí. Q4_K_M y Q5_K_M caben en GPUs de 8 GB; Q6_K y Q8_0 requieren 10-12 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con soporte Metal, CUDA, Vulkan y CPU; requiere la versión b12621 o superior. Ejemplo: `llama-server -m mimo-v2-6-9b-Q5_K_M.gguf --mmproj mmproj-mimo-v2-6-9b-F16.gguf -ngl 99`.
- Latencia y throughput: no disponibles. La evaluación se ejecutó con teacher forcing sobre 689 tokens en una RTX 3080 Laptop, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B (esta ficha) | 8,95B | No disponible | Sí (imagen y vídeo) | MIT | GGUF |
| Qwen3.5-9B (modelo base) | ≈9B | No disponible | No disponible en la información | No disponible en la información | Safetensors |
| Alternativas de 7-9B con GGUF | No disponible | No disponible | No disponible | No disponible | GGUF |

La información disponible solo permite comparar con el modelo base Qwen3.5-9B, del que este checkpoint es un ajuste fino supervisado. No se dispone de datos de benchmarks de capacidad ni de especificaciones de contexto para establecer comparaciones cuantitativas con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Q4_K_M no alcanza el umbral de calidad del publicador (KL 0,0173 frente al límite de 0,01) y está marcada como experimental; no se recomienda para producción.
- El modelo activa razonamiento por defecto, lo que incrementa los tokens generados y la latencia; en preguntas triviales puede omitir el bloque de pensamiento, lo que introduce variabilidad en el formato de salida.
- Riesgo de alucinación inherente a los modelos de 9B en tareas de razonamiento prolongado; no se han publicado evaluaciones de fiabilidad.
- No se especifican los idiomas soportados oficialmente; la evaluación del publicador solo cubre inglés y chino, por lo que el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues con ventanas largas.
- El modelo está entrenado para ciberseguridad; sin filtros adecuados puede generar contenido de doble uso (explotación, análisis ofensivo). Requiere moderación en producción.
- La licencia MIT permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en la información disponible; conviene verificar la model card original de XiaomiMiMo.
- El conversor reescribe 193 de 760 tensores por fórmula; aunque el publicador los valida con una prueba de tokens, cualquier herramienta distinta de llama.cpp b12621 o superior podría no interpretar correctamente esos tensores.
- El fichero `mmproj` es obligatorio para entrada de imagen; sin él, el modelo funciona solo como modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero F16: https://huggingface.co/moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/mimo-v2-6-9b-F16.gguf
- Fichero BF16: https://huggingface.co/moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/mimo-v2-6-9b-BF16.gguf
- Fichero Q8_0: https://huggingface.co/moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/mimo-v2-6-9b-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/mimo-v2-6-9b-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/mimo-v2-6-9b-Q5_K_M.gguf
- Fichero Q4_K_M: https://huggingface.co/moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/mimo-v2-6-9b-Q4_K_M.gguf
- Encoder de visión: https://huggingface.co/moonbox-dev/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/mmproj-mimo-v2-6-9b-F16.gguf
