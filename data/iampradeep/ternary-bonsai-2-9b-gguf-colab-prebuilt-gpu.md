# IamPradeep/Ternary-Bonsai-2-9B-GGUF-Colab-Prebuilt-GPU

## Resumen

Ternary-Bonsai-2-9B es una versión cuantizada en pesos ternarios `{-1, 0, +1}` del modelo Qwen3.5-9B, distribuida en formato GGUF por el usuario IamPradeep junto con un paquete binario precompilado de llama.cpp (fork de PrismML) pensado para ejecutarse en Google Colab. El objetivo del repositorio no es solo ofrecer los pesos, sino reducir el tiempo de puesta en marcha a menos de un minuto en una GPU T4 gratuita, incluyendo la descarga y la configuración del entorno.

El modelo conserva la arquitectura original de Qwen3.5-9B y es multimodal: acepta texto e imagen mediante un proyector de visión separado. La cuantización ternaria reduce el espacio ocupado por el modelo de lenguaje a aproximadamente 2,42 GB en la variante PQ2_0, frente a los cerca de 17,9 GB que ocuparía en FP16, manteniendo una ventana de contexto declarada de 262 000 tokens. El repositorio incluye además una interfaz de notebook con dos celdas (selector de modelo y chat interactivo).

Es relevante porque demuestra un caso práctico de inferencia de un modelo de casi 9 000 millones de parámetros en hardware consumer, con soporte de visión y contexto largo, algo que a tamaño completo en FP16 no cabe en una T4 de 16 GB. El repositorio cuenta con 2 554 descargas y 3 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B (arquitectura sin cambios según el autor); pesos ternarios `{-1, 0, +1}` |
| Parámetros totales | ~9B según la model card; los metadatos del Hub reflejan 1 470 621 184 pesos almacenados (efecto de la cuantización) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 000 tokens |
| Tipos de cuantización | PQ2_0 (~2,42 GB), PTQ1_0, Q2_0, PQ2_0 con MTP; proyector de visión en Q8_0 o BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen3.5-9B según la model card) |
| Formato de pesos | GGUF |
| Capacidad multimodal | Sí, mediante proyector de visión separado (`Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf`, ~624 MB) |
| Tamaño total del repositorio | 12,8 GB |

## Arquitectura y entrenamiento

La model card indica explícitamente que la arquitectura de Qwen3.5-9B se mantiene sin cambios y que la intervención consiste en una cuantización ternaria de los pesos del modelo de lenguaje. No se detalla el método exacto de cuantización (entrenamiento cuantizado o post-entrenamiento), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá de la propia cuantización ternaria y de las variantes de empaquetado (PQ2_0, PTQ1_0, Q2_0, MTP).

El componente multimodal se implementa mediante un proyector de visión independiente, ofrecido en dos precisiones (Q8_0 y BF16), más una opción de ejecución solo texto. El ejecutable incluido es un fork de llama.cpp de PrismML con soporte para estos pesos ternarios, estilos de línea de comandos estándar (`-ngl`, `-fa`, `-c`) y un modo de razonamiento activable mediante `--reasoning on`, que la model card describe como "thinking mode" y recomienda acompañar de al menos 8 192 tokens de salida y parámetros de muestreo más amplios (temperatura 1,0, top-p 0,95) para evitar degeneración.

## Capacidades

- Generación de texto conversacional en modo interactivo, con ajuste de parámetros de muestreo (temperatura, top-p, top-k, min-p, penalización de presencia y repetición).
- Razonamiento en modo explícito (etiquetas think) activable mediante `--reasoning on`, con una recomendación de presupuesto de salida de 8 192 tokens o más.
- Comprensión de imágenes mediante el proyector de visión en formato GGUF, con carga de imágenes desde el entorno de ejecución.
- Ventana de contexto muy amplia (262 000 tokens) que permite conversaciones y documentos extensos.
- Interfaz de chat con adjuntos de imagen y de archivos de código, renderizado matemático con KaTeX, gestión de personas y guardado/carga de sesiones en JSON.
- La model card menciona la variante `PQ2_0 + MTP` (multi-token prediction), aunque no se detallan sus efectos en velocidad.
- No se documenta soporte de tool calling, function calling ni capacidades de audio.

## Casos de uso

- Chat multimodal en cuadernos de Google Colab: usar la interfaz de dos celdas para cargar una imagen, adjuntar código y mantener una conversación con modo de razonamiento activable, sin instalar nada localmente.
- Análisis de documentos e imágenes combinados en entornos de investigación: aprovechar la ventana de 262 000 tokens para procesar informes extensos junto con figuras o capturas en una única sesión.
- Educación y demostraciones de cuantización ternaria: el repositorio sirve como ejemplo reproducible de cómo un modelo de ~9B con visión cabe en una GPU T4 de 16 GB, útil para comparar impactos de precisión frente a FP16.
- Asistencia de código con adjuntos de archivos: la interfaz admite añadir ficheros de código y renderizar expresiones matemáticas, adecuada para revisión de fragmentos y explicación de algoritmos en sesiones puntuales.
- Prototipado de pipelines multimodales: el binario de llama.cpp expone parámetros de línea de comandos estándar, lo que permite integrarlo en scripts y flujos de pruebas automatizadas en entornos con GPU compartida.
- Pruebas comparativas de variantes (PQ2_0, PTQ1_0, Q2_0, Q2_0 + MTP): permite evaluar el equilibrio entre huella de memoria y calidad de salida usando el mismo ejecutable y proyector.
- Sesiones de trabajo persistentes: el guardado y carga de sesiones en JSON facilita retomar conversaciones largas en entornos donde la sesión de Colab se reinicia con frecuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo aporta cifras de tamaño: ~2,42 GB en PQ2_0 frente a ~17,9 GB en FP16 para el modelo de lenguaje, y un proyector de visión Q8_0 de aproximadamente 624 MB. No se ofrecen resultados de MMLU, HumanEval, GSM8K ni métricas de velocidad o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con la variante PQ2_0 (~2,42 GB de pesos) más el proyector Q8_0 (~624 MB), el modelo cabe holgadamente en una GPU T4 de 16 GB, con espacio sobrado para la caché KV de un contexto muy largo.
- GPU recomendadas: Google Colab Free Tier con T4, que es el escenario objetivo del autor; cualquier GPU con más de 4-6 GB de VRAM debería poder cargar la variante PQ2_0.
- Compatibilidad con GPU consumer: sí, la reducción a ~2,42 GB hace viable la ejecución en tarjetas de gama media y baja, incluidas las T4 de Colab y GPUs consumer de 8 GB o más.
- Opciones de despliegue: fork de llama.cpp de PrismML incluido en el repositorio (`llama_bin.tar.gz`) con `llama-cli`, además de la interfaz de notebook de dos celdas. No se menciona compatibilidad con vLLM, Ollama o TGI.
- Requisitos de entorno: CUDA 12 (paquetes `nvidia-cuda-runtime-cu12`, `nvidia-cublas-cu12` y `nvidia-cuda-nvrtc-cu12`) con las rutas añadidas a `LD_LIBRARY_PATH` para que el binario precompilado encuentre `libcudart.so.12`.
- Latencia y throughput estimados: no disponibles. La model card solo afirma que la configuración completa, descarga incluida, se resuelve en menos de un minuto en una T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B (este repositorio) | ~9B (1,47B pesos almacenados) | 262 000 | Sí (proyector de visión) | Apache 2.0 declarada | GGUF |
| Qwen3.5-9B (origen) | ~9B | No disponible en la ficha | No indicado | Apache 2.0 | Pesos originales (formato no disponible) |
| Cuantizaciones GGUF estándar Q2_0 del mismo origen | ~9B | Según origen | No indicado | Apache 2.0 | GGUF |

La comparativa se limita al origen directo del modelo, porque la información disponible no incluye datos de rendimiento que permitan situar Ternary-Bonsai-2-9B frente a otros modelos de su categoría. La diferencia principal frente a Qwen3.5-9B es la representación ternaria de los pesos, que reduce el tamaño de ~17,9 GB en FP16 a ~2,42 GB en PQ2_0, a cambio de una posible pérdida de calidad no cuantificada en la información disponible.

## Limitaciones y advertencias

- No hay benchmarks publicados: no existe evidencia cuantitativa de que la cuantización ternaria mantenga la calidad de Qwen3.5-9B en tareas de razonamiento, código o visión.
- La licencia Apache 2.0 aparece en la model card del repositorio, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar el archivo de licencia antes de un uso comercial.
- Los idiomas soportados no están documentados en la información proporcionada.
- La versión ternaria del modelo de lenguaje no es un modelo completo listo para producción: depende de un binario específico (fork de llama.cpp de PrismML) y no se documenta compatibilidad con servidores de inferencia estándar.
- El modo de razonamiento consume muchos tokens (la propia model card advierte de que se necesitan al menos 8 192 tokens de salida y que las peticiones simples pueden superar 3 000 tokens de pensamiento), lo que incrementa coste y latencia.
- Riesgo de alucinación no evaluado; no hay datos de sesgo, toxicidad ni robustez.
- El repositorio agrupa pesos, binarios y notebooks de terceros: revisar el enlace de licencias antes de redistribuir.
- La variante con proyector de visión es un añadido del autor; no hay garantía de paridad con el modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IamPradeep/Ternary-Bonsai-2-9B-GGUF-Colab-Prebuilt-GPU
- Notebook interactivo (Colab): https://colab.research.google.com/#fileId=https://huggingface.co/IamPradeep/Ternary-Bonsai-2-9B-GGUF-Colab-Prebuilt-GPU/blob/main/Ternary-Bonsai-2-9B-GGUF-Interactive-UI.ipynb
- Paquete de binarios precompilados: https://huggingface.co/IamPradeep/Ternary-Bonsai-2-9B-GGUF-Colab-Prebuilt-GPU/blob/main/llama_bin.tar.gz
- Proyector de visión Q8_0: https://huggingface.co/IamPradeep/Ternary-Bonsai-2-9B-GGUF-Colab-Prebuilt-GPU/blob/main/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Pesos PQ2_0: https://huggingface.co/IamPradeep/Ternary-Bonsai-2-9B-GGUF-Colab-Prebuilt-GPU/blob/main/Ternary-Bonsai-2-9B-PQ2_0.gguf
