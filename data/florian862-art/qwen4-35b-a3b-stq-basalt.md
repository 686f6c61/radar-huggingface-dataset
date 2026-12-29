# florian862-art/Qwen4-35B-A3B-STQ-Basalt

## Resumen

Qwen4-35B-A3B-STQ-Basalt es una familia de cuantizaciones del modelo Qwen4-35B-A3B (un modelo MoE multimodal de Qwen) publicada por el usuario de Hugging Face florian862-art. El repositorio no contiene pesos en formatos convencionales (safetensors o GGUF), sino paquetes STQ (`PAIR1` v8) diseñados para cargarse con el motor Basalt, una librería de inferencia de terceros. El modelo base es de tipo image-text-to-text, con 35.000 millones de parámetros totales y 3.000 millones activos (MoE).

La propuesta es reducir el requisito de VRAM del modelo original hasta niveles de GPU de consumo mediante una técnica de compresión propietaria (trellis coding sobre tiles de pesos rotados con Hadamard, asignación de bits por experto y compensación de error). El autor publica varias variantes segmentadas por presupuesto de VRAM (24, 16, 12, 8 y 6–8 GB) y reporta métricas de fidelidad frente al modelo en BF16 (KLD y Top-1) en lugar de benchmarks de tareas.

La relevancia práctica es alta para quien quiera ejecutar un MoE multimodal de 35B en una sola GPU de consumo, pero depende por completo de Basalt v0.7.3 o superior y no ofrecerá los mecanismos habituales del ecosistema (llama.cpp, vLLM, Ollama). El repositorio acumula unas 1,3 millones de descargas y una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con compresión STQ `PAIR1` v8 sobre trellis; detalles finos de la arquitectura del modelo base no disponibles |
| Parametros totales | 35.000 millones (según el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (MoE) |
| Longitud de contexto | no disponible (se menciona estabilidad en pruebas de bucle de 16k, sin especificar si es la ventana oficial) |
| Tipos de cuantizacion | STQ `PAIR1` v8 (trellis), con variantes por tasa de bits y presupuesto de VRAM: 4.000 bpw / 24 GB, 3.000 bpw / 16 GB, 2.750 bpw / 12 GB, 2.500 bpw / 8 GB y 2.000 bpw / 6–8 GB |
| Idiomas soportados | en, de, zh y multilingüe (según etiquetas del modelo; no se detalla la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes STQ propietarios para la librería Basalt (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de Qwen, con 35B parámetros totales de los que 3B se activan por token, y con entrada multimodal (pipeline `image-text-to-text`). El repositorio no distribuye el modelo reentrenado, sino una cuantización: los pesos han pasado por un pipeline de calibratción y codificación denominado STQ, que aplica codificación trellis estructurada sobre tiles de pesos rotados con Hadamard, reparte distinto número de bits por experto en función de su impacto y compensa el error considerando las activaciones. Según el autor, el proceso opera cerca del límite de Shannon.

El recalibrado v3 (diciembre de 2026) se compara con la versión v2 del mismo repositorio: en el pack de 16 GB (3.000 bpw) se reporta una KLD respecto a BF16 de 0,1117 frente a 0,1330 (−16,0 %) y un Top-1 de 91,95 % frente a 91,22 %. El pack insignia de 24 GB (4.000 bpw) reporta KLD 0,0628 y Top-1 94,03 %, frente a KLD 0,0721 y Top-1 93,71 % del pack NVFP4 de Basalt, con 1,7 GiB menos de memoria. El nivel de entrada de 6–8 GB (2.000 bpw) reporta KLD 0,2624 y Top-1 87,32 %, con 7,65 GiB de expertos enrutados. No se detallan los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y de imágenes a texto (pipeline `image-text-to-text`), con entrada de imágenes verificada hasta el nivel de 6–8 GB según el autor.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B; no detallados en la ficha.
- Llamada a herramientas (tool calling): el autor indica que el "Parallel Tools" está verificado en el nivel de 6–8 GB.
- Soporte multilingüe declarado en inglés, alemán, chino y "multilingual" genérico.
- Enrutamiento MoE con expertos cuantizados a distinto bitrate según su relevancia.
- Ejecución en una sola GPU desde 6–8 GB de VRAM hasta 24 GB y superiores, con varios niveles de calidad.

## Casos de uso

- Asistente multimodal en una estación de trabajo con GPU de consumo: el pack de 12 o 16 GB permite ejecutar el MoE completo en memoria con menos de 1 GPU de gama media, manteniendo calidad cercana al BF16 según las métricas KLD reportadas.
- Chat y análisis de documentos en inglés, alemán y chino: el modelo base soporta varios idiomas y el cuantizado conserva el Top-1 en el rango del 87–94 % según el pack, adecuado para tareas de extracción de información y resumen.
- Agentes y flujos con llamada a herramientas: el soporte de tool calling y de herramientas en paralelo, mediante motores Basalt, permite montar flujos de automatización con respuestas basadas en imágenes y en valores de texto.
- Integración en pipelines locales de procesamiento de imágenes y texto: por el pipeline `image-text-to-text`, se pueden usar para describir, clasificar o etiquetar imágenes sin enviar datos a la nube.
- Prototipado de aplicaciones MoE de 35B en hardware limitado (16 GB de RAM/VRAM): el pack de 2.000 bpw permite experimentar con un MoE de esa escala en un portátil con GPU de 6–8 GB.
- Evaluación de cuantizaciones en investigación: el repositorio incluye métricas de KLD y Top-1 sobre 417 conversaciones, lo que permite usarlo como referencia para estudiar cuantizaciones MoE.
- Servidores de baja concurrencia con 24 GB: el pack insignia de 24 GB puede residir entero en VRAM en una RTX 4090 o A10, sirviendo una carga moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica, en su lugar, métricas de fidelidad frente al modelo en BF16:

| Pack (bpw) | VRAM objetivo | KLD BF16 | Top-1 | Notas |
|---|---|---|---|---|
| 4.000bpw-24GB | 24 GB y superior | 0,0628 | 94,03 % | −13,0 % KLD frente a NVFP4 de Basalt (0,0721 / 93,71 %) y 1,7 GiB menos de memoria |
| 3.000bpw-16GB | 16 GB | 0,1117 | 91,95 % | Mejora de −16,0 % KLD y +0,73 pp Top-1 frente a v2 |
| 2.750bpw-12GB | 12 GB | no disponible numéricamente | no disponible | Mejora de −21,8 % KLD frente a v2 |
| 2.500bpw-8GB | 8 GB | no disponible numéricamente | no disponible | Mejora de −21,8 % KLD frente a v2 |
| 2.000bpw-6GB-8GB | 6–8 GB | 0,2624 | 87,32 % | 7,65 GiB de expertos enrutados |

Las pruebas referidas se basan en 417 conversaciones; el autor indica que la estabilidad se comprobó con pruebas de bucle de 16k.

## Requisitos de hardware

- VRAM estimada: desde 6–8 GB para el pack de 2.000 bpw, 8 GB para 2.500 bpw, 12 GB para 2.750 bpw, 16 GB para 3.000 bpw y 24 GB para 4.000 bpw; el repo ocupa 271,5 GB por contener todos los packs.
- GPU recomendadas: NVIDIA con soporte CUDA; el autor cita tarjetas de 24 GB o más para el pack insignia, y el repositorio indica soporte de GPUs de 16 GB, 12 GB, 8 GB y 6 GB.
- En GPU de consumo: sí, el autor indica que el pack de 16 GB cabe completamente en VRAM en tarjetas de 16 GB, y el de 24 GB en tarjetas de 24 GB o más (RTX 4090, A10, etc.).
- RAM de sistema: el autor indica que todos los packs v3 funcionan con 32 GB de RAM usando el modo por defecto de Basalt (`--ple-io direct`), y que el pack de 24 GB se ejecuta en GPU de 16 GB o más con 32 GB de RAM de sistema sin desbordamiento a NVMe.
- Opciones de despliegue: únicamente la librería Basalt 0.7.3+ (con kernel nativo STQ `PAIR1` / `# experts v8`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor argumenta que, al ser un MoE, el cuello de botella es el ancho de banda de memoria y que los kernels CUDA y AVX2 desarrollados desempaquetan pesos al vuelo, pero no cuantifica latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Rendimiento | Licencia | Motor |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-STQ-Basalt (este) | 35B totales / 3B activos | no disponible | STQ `PAIR1` v8 | KLD 0,0628–0,2624; Top-1 94,03 %–87,32 % según pack | Apache 2.0 | Basalt 0.7.3+ |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | referencia BF16 | Apache 2.0 (según repo) | originales |
| Pack NVFP4 de Basalt (mismo autor) | 35B totales / 3B activos | no disponible | NVFP4 | KLD 0,0721; Top-1 93,71 % | Apache 2.0 | Basalt |
| Qwen4-35B-A3B-STQ-Basalt v2 (misma serie) | 35B totales / 3B activos | no disponible | STQ v2 | KLD 0,1330 y Top-1 91,22 % en el nivel de 16 GB | Apache 2.0 | Basalt |

No hay disponibles comparaciones con modelos de otras familias (Llama, DeepSeek, Mistral) ni con cuantizaciones GGUF de terceros.

## Limitaciones y advertencias

- Dependencia total de Basalt v0.7.3+; versiones anteriores (0.7.2 o inferiores) no pueden cargar los archivos y no hay soporte en motores estándar.
- El formato de pesos es propietario: no se puede usar con llama.cpp, Ollama, vLLM ni TGI, lo que limita su integración en producción.
- El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K); las métricas de KLD y Top-1 no sustituyen a la evaluación funcional del modelo.
- El pack de 6–8 GB baja hasta Top-1 de 87,32 % y KLD 0,2624, más alejado del BF16 que los packs superiores.
- El repositorio ocupa 271,5 GB por contener todos los niveles y versiones, lo que exige planificar el espacio en disco antes de descargarlo.
- No se detalla en la información disponible la longitud de contexto real ni si la ventana de 16k mencionada es la del modelo base.
- No se detallan sesgos, riesgos de alucinación ni restricciones adicionales del modelo base; la licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base Qwen4-35B-A3B.
- Las comparativas de rendimiento las publica el propio autor del cuantizado, sin revisión independiente.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Pull request #1793: https://github.com/jesdga95/basalt/pull/1793
- Pull request #1887: https://github.com/jesdga95/basalt/pull/1887
- Pull request #4462: https://github.com/jesdga95/basalt/pull/4462
- Pull request #2215: https://github.com/jesdga95/basalt/pull/2215
- Licencia en el repositorio: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/blob/main/LICENSE
- Árbol de la versión v2: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/tree/v2
- Ko-fi del autor: https://ko-fi.com/florian862art
