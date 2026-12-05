# dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5e-mtp es una cuantización de 5 bits en formato oMLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con el comportamiento de rechazo eliminado (abliterated) del Qwen/Qwen4-35B-A3B original del equipo Qwen. Lo publica el usuario dsif2012 y está pensado para ejecutarse en Apple Silicon mediante la librería oMLX, conservando la cabeza MTP (multi-token prediction) nativa del modelo base.

El modelo parte de una arquitectura MoE (mezcla de expertos) con 35B de parámetros nominales y aproximadamente 3B activos por token, según se deduce del nombre. Los pesos almacenados suman 56.823.261.843 parámetros reales en safetensors, lo que incluye la torre de visión en BF16 y la tabla n-gram (PLE). El repositorio ocupa 41,9 GB en disco y promedia unos 5,89 bits por peso.

Su relevancia es acotada: se trata de un build de nicho para usuarios de Mac que necesitan un modelo multimodal (image-text-to-text) sin filtros de rechazo, con cuantización de 5 bits que se sitúa entre las variantes de 4 y 6 bits. No hay descargas ni interacciones registradas en el momento de redactar esta ficha, y la información sobre idiomas, benchmarks públicos y detalles de entrenamiento es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (pesos almacenados, incluye tabla n-gram y torre de visión BF16) |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e (5 bits, cuantización mejorada con imatrix y refinamiento de error de salida), grupo de 64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX affine), librería mlx |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo. La arquitectura subyacente es un transformer MoE multimodal (pipeline image-text-to-text) con torre de visión y una cabeza MTP nativa que se ha preservado explícitamente (76 tensores). El código personalizado (`*_qwen4.py`, `qwen4_detector.py`, tokenizer y config) es byte-idéntico al de Qwen/Qwen4-35B-A3B, verificado por hashes de blob de git.

El proceso de cuantización usó oMLX v0.8.5 con `quantize_oq_streaming` a nivel 5 en modo oQe (enhanced), que combina redondeo imatrix y refinamiento de error de salida sobre las 40 capas. La calibración empleó 1024 muestras de 512 tokens del conjunto `oqe_code_multilingual`. El resultado ocupa 41,9 GB y tardó 21,6 minutos en un Mac Studio con M5 Max y 128 GB. No se dispone de información sobre los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) ni sobre la metodología exacta de la ablación de rechazo aplicada por OpenUncensored.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión incluida.
- Generación de código: la model card reporta pruebas con explicaciones de desensamblado y pseudo-código (CRC32, RC4, descifrado XOR).
- Tool calling / function calling: la model card incluye dos casos de tool calling en su conjunto de pruebas interno.
- Modo thinking: la model card menciona que las pruebas se hicieron con "thinking off", lo que implica que el modelo soporta un modo de razonamiento activable.
- Decodificación multi-token (MTP) para acelerar la generación.
- Capacidades multilingües: se probó con chino tradicional y chino simplificado, además de inglés en las pruebas de código; no hay lista oficial de idiomas.
- Comportamiento sin rechazo (abliterated): responde a peticiones que el modelo original declina.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en formato oMLX y probado en un Mac Studio M5 Max con 128 GB, lo que lo hace adecuado para desarrollo y experimentación en escritorio sin GPU dedicada.
- Análisis de imágenes con texto: al ser image-text-to-text, puede describir capturas, diagramas o documentación técnica y responder preguntas sobre ellas en local.
- Explicación de código de bajo nivel: las pruebas del autor cubren desensamblado y pseudo-código de algoritmos criptográficos, un escenario útil para ingeniería inversa y formación en seguridad.
- Asistencia en tareas de seguridad ofensiva/defensiva: al no rechazar peticiones, sirve para analizar conceptos que los modelos alineados suelen declinar, siempre bajo responsabilidad del operador.
- Automatización con tool calling: los casos de function calling del conjunto de pruebas indican que puede integrarse en flujos de agentes que invocan herramientas externas.
- Generación de código en pipelines internos: con ~156 tok/s en decodificación MTP, es viable para asistencia de código interactiva en local.
- Investigación sobre alineación y ablación: útil para estudiar cómo la eliminación del rechazo afecta al comportamiento y a la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pruebas internas:

| Prueba | Resultado |
|---|---|
| Conjunto interno de 9 casos (oQ5e + MTP) | 9/9 superados, 0 rechazos, 59,8 s totales |
| Mismo conjunto (oQ4e + MTP, hermano) | 9/9 superados, 0 rechazos, 57,8 s totales |
| Mismo conjunto (Qwen3.8-27B uncensored GGUF Q5_K_M, llama.cpp) | 9/9 superados, 0 rechazos, 268,0 s totales |

Velocidad de decodificación (Mac Studio M5 Max, 128 GB, oMLX v0.8.5, una petición, tabla n-gram residente, thinking off):

| Configuración | Mediana |
|---|---|
| MTP off | 129,2 tok/s |
| MTP on (Lightning MTP) | 156,3 tok/s |

## Requisitos de hardware

- VRAM/espacio: 41,9 GB en disco para los pesos; se necesita memoria unificada suficiente para cargar el modelo y la tabla n-gram residente (el autor usó 128 GB, aunque no indica el mínimo).
- GPU recomendadas: Apple Silicon de gama alta (M5 Max probado); no hay datos de rendimiento en GPU NVIDIA.
- Cabe en consumer GPU: no confirmado para GPUs de consumo tipo RTX 4090 (24 GB); el tamaño de pesos lo hace inviable en configuraciones de 24 GB sin offload.
- Despliegue: oMLX v0.8.5 con kernels nativos compilados (`make kernels`, requiere Metal Toolchain de Xcode). El autor no probó mlx-lm ni mlx-vlm.
- Latencia/throughput: mediana de 156,3 tok/s con MTP activo y 129,2 tok/s sin MTP en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (oQ5e + MTP) | 56,8B almacenados (≈3B activos) | no disponible | 9/9 en set interno, ~156 tok/s | apache-2.0 | Hugging Face (oMLX) |
| Qwen4-35B-A3B-Uncensored oQ4e-mtp | similar (4 bits) | no disponible | 9/9 en set interno, 57,8 s | apache-2.0 | Hugging Face (oMLX) |
| Qwen3.8-27B uncensored (RVN) GGUF Q5_K_M + DFlash2 | 27B | no disponible | 9/9 en set interno, 268,0 s | no disponible | GGUF / llama.cpp |

No se dispone de comparación con el modelo base Qwen4-35B-A3B original ni con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene eliminado el comportamiento de rechazo: responderá a peticiones que el original declina. El operador es responsable del uso y del cumplimiento legal.
- No debe desplegarse de cara a usuarios finales sin salvaguardas propias.
- Solo se probó con oMLX v0.8.5; no hay garantías de funcionamiento con mlx-lm o mlx-vlm.
- El autor advierte que la cuantización podría haber debilitado la ablación; solo dos de los nueve casos eran sondas específicas de rechazo.
- Se detectaron tres caracteres en chino simplificado en respuestas que debían ser en chino tradicional, lo que indica inconsistencia lingüística.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad publicados.
- Idiomas soportados no documentados oficialmente.
- Longitud de contexto no disponible.
- Sin descargas ni validación comunitaria en el momento de la ficha; modelo de nicho con soporte limitado.
- La licencia apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build hermano oQ3e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Build hermano oQ4e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- oMLX (repositorio): https://github.com/jundot/omlx
