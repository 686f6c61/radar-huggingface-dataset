# huaweilin/ViRA-9B

## Resumen
ViRA-9B es un modelo de visión-lenguaje de 9.409.813.744 parámetros desarrollado por huaweilin (Huawei Lin) y presentado en el artículo "ViRA: Toward Ultra-High-Resolution Visual Agents via Cross-Input Relative Policy Optimization" (arXiv:2611.21605). Se construye mediante ajuste fino por aprendizaje por refuerzo sobre Qwen/Qwen3.5-9B y está diseñado como agente visual para responder preguntas sobre detalles pequeños en fotografías de alta resolución.

El modelo resuelve un problema concreto: cuando la información relevante ocupa pocos píxeles dentro de una imagen grande, los modelos vision-language convencionales tienden a responder a partir del contexto global de la escena en lugar de leer el objeto específico. ViRA-9B aborda esto con un bucle de agente: primero observa la imagen completa con un presupuesto de píxeles, después amplía con una herramienta de zoom las regiones que necesita y finalmente responde.

La innovación principal es el método de entrenamiento CrossRPO (cross-input relative policy optimization), que entrena sobre conjuntos de contraste: K versiones de una misma foto que difieren solo en un objeto pequeño, con una pregunta y una respuesta correcta distinta para cada versión. Esto obliga al modelo a leer el objeto en lugar de adivinar por el resto de la imagen. El modelo soporta imágenes de hasta 16,8 MP y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (image-text-to-text) basado en Qwen3.5-9B, con bucle de agente visual y herramienta de zoom |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card no especifica la ventana de texto; la imagen máxima son 16.384 tokens visuales) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
ViRA-9B parte de Qwen3.5-9B, un transformer vision-language, y se ajusta mediante aprendizaje por refuerzo con CrossRPO, con lambda = 0,5 y una recompensa basada únicamente en la corrección de la respuesta. El entrenamiento usa 3.642 elementos del dataset ViRA-Train (columna `in_vira9b_train`): 1.664 conjuntos de contraste y 1.978 imágenes individuales, en una sola pasada. En cada paso se muestrean 16 elementos con 12 rollouts por elemento, y el presupuesto de píxeles se extrae de forma log-uniforme entre 0,5 y 16,8 MP. El optimizador es AdamW con tasa de aprendizaje 1e-6.

La innovación técnica central es el entrenamiento sobre conjuntos de contraste. Cada conjunto contiene K versiones de una foto que difieren solo en un objeto pequeño, con una pregunta y una respuesta correcta distinta por versión; un agente que responde por el contexto general daría la misma respuesta en todas las versiones y no resolvería el conjunto. El modelo opera con un bucle de agente que combina una vista global con recortes ampliados mediante herramienta de zoom, y admite imágenes de entrada de hasta 16,8 MP (16.384 tokens visuales de 32 x 32 px). El modo de razonamiento ("thinking mode") está desactivado; el agente escribe su razonamiento dentro de etiquetas think.

## Capacidades
- Generación de texto y razonamiento visual sobre imágenes de alta resolución.
- Respuesta a preguntas sobre detalles pequeños mediante zoom iterativo con herramienta dedicada.
- Razonamiento multi-paso en formato de agente: vista global, recortes y respuesta final.
- Procesamiento de imágenes de hasta 16,8 MP con 16.384 tokens visuales.
- Escritura de razonamiento intermedio dentro de etiquetas think (modo thinking desactivado).
- Comprensión image-text-to-text (entrada de imagen y texto, salida de texto).
- Soporte de tool calling limitado a la herramienta de zoom descrita en la model card; no se documentan otras herramientas.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso
- Inspección de imágenes satelitales o aéreas: el modelo puede localizar un vehículo, una infraestructura o un cambio en el terreno ampliando regiones concretas dentro de una imagen de 16,8 MP, donde un modelo de una sola pasada perdería el detalle.
- Revisión de documentación técnica y planos: permite leer etiquetas, cotas o números de pieza en planos escaneados de gran tamaño haciendo zoom sobre cada zona relevante.
- Control de calidad industrial: detección de defectos pequeños en fotografías de alta resolución de piezas o superficies, con el bucle de zoom como mecanismo para confirmar el defecto antes de responder.
- Análisis de imágenes médicas de alta resolución (con las cautelas correspondientes): localización de hallazgos pequeños en radiografías o fotografías dermatológicas ampliando regiones sospechosas.
- Verificación de inventario y logística: lectura de códigos, etiquetas o matrículas en fotos de almacén de gran formato, ampliando cada objeto para responder con precisión.
- Análisis de imágenes de teledetección medioambiental: conteo o identificación de elementos pequeños (árboles, embarcaciones, animales) en ortofotos de alta resolución mediante recortes sucesivos.
- Asistencia en tareas de agente visual dentro de pipelines: integración como componente de un agente que decide qué región ampliar antes de emitir una respuesta, útil en sistemas de inspección automatizada.

## Benchmarks y rendimiento
Resultados de precisión por conjunto (%) en ViRA-Bench (762 conjuntos de contraste) y ViRA-Bench-Real (78 conjuntos). Un conjunto se considera resuelto solo si se responden correctamente la imagen original y ambas variantes. El presupuesto de píxeles limita la primera vista y cada recorte. La columna "Max" corresponde a la resolución máxima de cada modelo: 16,8 MP para ViRA y Qwen, 3,8 MP para Claude Haiku 5.5 y 30,7 MP para GPT-6-Luna.

| Benchmark | Presupuesto | Qwen3.5-9B + tool | ViRA-9B | Qwen3.8-27B + tool | ViRA-27B | Claude Haiku 5.5 (max thinking) | GPT-6-Luna (max thinking) |
|---|---|---|---|---|---|---|---|
| ViRA-Bench | 0,5 MP | 21,1 | 38,7 | 26,5 | 64,0 | 58,8 | 46,2 |

No se han publicado en la informacion disponible el resto de filas de la tabla de resultados (otros presupuestos de píxeles ni los resultados de ViRA-Bench-Real), ni resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 18,8 GB solo para pesos, más memoria para activaciones y tokens visuales; se recomienda al menos 24 GB.
- En cuantización de 8 bits: en torno a 9-10 GB de pesos; en 4 bits: en torno a 5-6 GB, aunque el autor no publica pesos cuantizados y habría que generarlos.
- GPU recomendadas: A100 (40/80 GB) o H100 para el bucle de agente con imágenes de 16,8 MP y múltiples recortes; RTX 4090 (24 GB) para BF16 en una sola GPU con margen ajustado.
- GPU de consumo: cabe en RTX 4090 en BF16; en RTX 3090 (24 GB) también con margen limitado; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería indicada en el repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles. El coste por consulta crece con el número de recortes y con el presupuesto de píxeles, ya que cada vista y cada crop consumen tokens visuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion maxima | ViRA-Bench 0,5 MP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViRA-9B | 9.409.813.744 | 16,8 MP (16.384 tokens visuales) | 38,7 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B + tool | no disponible | 16,8 MP | 21,1 | no disponible | Hugging Face |
| ViRA-27B | no disponible | 16,8 MP | 64,0 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B + tool | no disponible | 16,8 MP | 26,5 | no disponible | Hugging Face |
| Claude Haiku 5.5 | no disponible | 3,8 MP | 58,8 | propietaria | API |
| GPT-6-Luna | no disponible | 30,7 MP | 46,2 | propietaria | API |

## Limitaciones y advertencias
- El modelo solo declara soporte de inglés; no se documentan capacidades en castellano ni en otros idiomas.
- El modo thinking está desactivado; el razonamiento se escribe en etiquetas think, lo que puede afectar a la interpretación de las salidas en producción.
- Riesgo de alucinación inherente a los modelos vision-language, especialmente cuando el objeto no es legible tras el zoom; el entrenamiento con conjuntos de contraste reduce el sesgo de adivinar por el contexto, pero no lo elimina.
- La ventana de contexto de texto no está documentada, lo que dificulta planificar conversaciones multi-turno largas.
- El bucle de agente con múltiples recortes incrementa el coste computacional y la latencia por consulta; no se publican cifras de throughput.
- No se publican pesos cuantizados ni integraciones con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue en entornos de producción estándar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-9B y de los datasets asociados.
- Solo 198 descargas y 2 likes en el momento de la ficha: ecosistema pequeño y poca validación externa.
- Los resultados comparativos se limitan a un único presupuesto de píxeles (0,5 MP) en la información disponible; no hay datos de benchmarks generales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/huaweilin/ViRA-9B
- Modelo ViRA-27B: https://huggingface.co/huaweilin/ViRA-27B
- Articulo (arXiv): https://arxiv.org/abs/2611.21605
- Codigo (GitHub): https://github.com/huawei-lin/ViRA
- Dataset de entrenamiento ViRA-Train: https://huggingface.co/datasets/huaweilin/ViRA-Train
- Benchmark ViRA-Bench: https://huggingface.co/datasets/huaweilin/ViRA-Bench
- Coleccion ViRA: https://huggingface.co/collections/huaweilin/vira
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://github.com/huawei-lin/ViRA/blob/main/LICENSE
