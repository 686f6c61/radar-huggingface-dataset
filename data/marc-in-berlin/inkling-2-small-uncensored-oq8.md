# marc-in-berlin/Inkling-2-Small-uncensored-oQ8

## Resumen

Inkling-2-Small-uncensored-oQ8 es una cuantización mixta de precisión del modelo base Inkling-2-Small-uncensored, publicada por el usuario marc-in-berlin en Hugging Face. El checkpoint está empaquetado en formato MLX, la librería de Apple para ejecutar modelos de aprendizaje automático de forma nativa en chips de la serie M (M1, M2, M3, M4), y emplea la herramienta oQ (oMLX v0.8.5) para aplicar una cuantización de precisión mixta que combina NVFP4, MXFP8, affine de 8 bits y algunos tensores en BF16 y FP32.

El dato más llamativo es su escala: el checkpoint contiene 594.050.672.640 parámetros según los safetensors, lo que lo sitúa en la categoría de modelos de más de medio billón de parámetros, muy por encima de lo que suele denominarse "Small" en la mayoría de familias. A pesar de ese tamaño, la cuantización agresiva reduce el almacenamiento a 387,3 GB con un promedio efectivo de 5,201 bits por peso, lo que lo hace potencialmente viable en configuraciones de memoria unificada de gama alta (Mac Studio con 512 GB, por ejemplo), aunque no en equipos de consumo convencionales.

La información pública disponible es muy limitada: la model card solo documenta el proceso de cuantización y el desglose de bits, sin especificar arquitectura, datos de entrenamiento, licencia, idiomas ni benchmarks. Se trata además de un modelo "uncensored", lo que implica que el autor ha eliminado o reducido los mecanismos de rechazo del modelo base, con las implicaciones éticas y de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no especificada en la model card) |
| Parametros totales | 594.050.672.640 (594,05 B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: NVFP4 grupo 16 (82,1% de los pesos), MXFP8 grupo 32 (16,4%), affine 8-bit grupo 128 (0,95%), affine 8-bit grupo 64 (0,16%), BF16 (0,34%), FP32 (0,01%); promedio efectivo 5,201 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repositorio de 387,3 GB |
| Libreria | mlx |
| Componentes | Modelo de lenguaje: 595,435 B (386,663 GB); Vision: 0,328 B (0,655 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Inkling-2-Small-uncensored: la model card no detalla si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura híbrida o cualquier otra variante. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste fino con retroalimentación humana.

Lo único verificable es el proceso de cuantización. Se aplicó oQ (oMLX v0.8.5), una técnica de cuantización de precisión mixta que asigna distintos formatos numéricos según la sensibilidad de cada tensor: la mayor parte de los pesos (82,1%) se almacena en NVFP4 con grupos de 16, un formato de 4 bits con escala compartida por grupo; un 16,4% se conserva en MXFP8 con grupos de 32; una fracción menor usa affine de 8 bits con grupos de 128 y 64; y apenas un 0,36% permanece en BF16/FP32, presumiblemente para capas críticas (normalizaciones, embeddings o cabezas de salida). El resultado es un promedio de 5,201 bits por peso, lo que reduce el checkpoint a 360,7 GiB de almacenamiento real.

La presencia de un componente de visión de 0,328 B de parámetros indica que el modelo base es multimodal (procesa imágenes además de texto), aunque no se detalla el codificador visual ni la resolución soportada.

## Capacidades

- Generación de texto y razonamiento general: heredadas del modelo base, aunque sin documentación específica sobre calidad o modo de pensamiento.
- Procesamiento de imágenes: el checkpoint incluye un módulo de visión de 0,328 B de parámetros, por lo que cabe esperar entrada multimodal, si bien no se especifican detalles.
- Modo "uncensored": el autor ha eliminado o reducido los rechazos del modelo base, de modo que responde a solicitudes que un modelo alineado rechazaría.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un sistema sin censura y compararlo con su versión alineada, útil para analizar sesgos, toxicidad y mecanismos de rechazo en entornos controlados.
- Evaluación de cuantización extrema: al ser un checkpoint de 594 B comprimido a 5,2 bits/peso, sirve para medir la degradación de calidad de técnicas como NVFP4 y MXFP8 frente al modelo original en tareas de razonamiento y generación.
- Inferencia local en Apple Silicon de gama alta: con 387 GB de almacenamiento, puede ejecutarse en un Mac Studio con 512 GB de memoria unificada mediante MLX, lo que permite experimentar con un modelo de escala frontera sin infraestructura de GPU dedicada.
- Generación de contenido creativo sin restricciones: para proyectos de escritura, guion o narrativa que requieran respuestas sin filtros de contenido, siempre que el usuario asuma la responsabilidad legal y ética.
- Análisis de documentos e imágenes: gracias al módulo de visión, podría emplearse para tareas de descripción de imágenes o extracción de información visual, aunque sin datos de rendimiento que lo respalden.
- Base para ajuste fino posterior: al ser un checkpoint MLX cuantizado, puede servir como punto de partida para experimentos de adaptación (LoRA, por ejemplo) en hardware Apple, aunque la cuantización complica el entrenamiento directo.
- Estudio de eficiencia de memoria: útil para comparar el rendimiento real de un modelo de 594 B en 5,2 bits frente a alternativas de menor tamaño y mayor precisión en tareas de latencia y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 387,3 GB en disco (360,7 GiB de pesos). Para inferencia se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de activaciones y caché KV, por lo que conviene reservar 400-450 GB.
- GPU recomendadas: no cabe en GPUs de consumo ni en A100/H100 de 80 GB individuales. Requeriría configuraciones multi-GPU (por ejemplo, 6-8 H100 de 80 GB) o, más realista, un Mac Studio/ Mac Pro con 512 GB de memoria unificada.
- ¿Cabe en consumer GPU?: no. Ni siquiera en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB).
- Opciones de despliegue: MLX (librería nativa para Apple Silicon, la única soportada oficialmente por el formato del checkpoint). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato MLX cuantizado y no en GGUF.
- Latencia y throughput: no disponible. Dado el tamaño y la cuantización de 4-8 bits, se espera un throughput bajo en comparación con modelos de decenas de miles de millones de parámetros, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-uncensored-oQ8 | 594 B | no disponible | no disponible | MLX safetensors (5,2 bits/peso) | Hugging Face (0 descargas) |
| Modelo base Inkling-2-Small-uncensored | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de escala similar (p. ej. DeepSeek-V3, Llama 3.1 405B) | 671 B / 405 B | 128 K / 128 K | MIT / Llama | safetensors, GGUF | ampliamente disponible |

No se dispone de información suficiente para una comparativa rigurosa: no se conocen el modelo base, su licencia ni su rendimiento, y no hay benchmarks publicados de esta cuantización. Las alternativas de la tabla se incluyen solo como referencia de escala, no como comparación directa validada.

## Limitaciones y advertencias

- Ausencia total de documentación: no se especifican arquitectura, contexto, idiomas ni licencia, lo que impide evaluar su idoneidad para producción.
- Licencia desconocida: sin licencia declarada, no puede asumirse permiso para uso comercial; hay que contactar con el autor antes de cualquier despliegue.
- Modelo "uncensored": la eliminación de rechazos implica riesgo de generar contenido dañino, ilegal o inexacto; requiere moderación externa si se expone a usuarios.
- Riesgo de alucinación: sin benchmarks ni evaluación de calidad, no hay garantías sobre la fiabilidad factual, especialmente tras una cuantización agresiva a 4 bits en la mayoría de los pesos.
- Degradación por cuantización: el 82% de los pesos está en NVFP4, lo que puede afectar a tareas sensibles a la precisión numérica (matemáticas, código, razonamiento largo).
- Hardware muy restrictivo: 387 GB de almacenamiento y ~400 GB de memoria lo limitan a estaciones Apple de gama alta o clústeres multi-GPU; no es desplegable en entornos convencionales.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la integridad y procedencia del repositorio.
- Sin garantías de soporte: al ser una publicación de un usuario individual, no hay mantenimiento ni actualizaciones previsibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marc-in-berlin/Inkling-2-Small-uncensored-oQ8
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Librería MLX (Apple): https://github.com/ml-explore/mlx
- Perfil del autor: https://huggingface.co/marc-in-berlin
