# hletrd/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Qwen3.5-2B de Alibaba Qwen, publicada por el usuario hletrd en Hugging Face. Se trata de una variante "abliterated" (sin las capas de rechazo aplicadas en el ajuste de seguridad) pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX, con soporte multimodal de tipo imagen-texto-a-texto segun las etiquetas del repositorio.

El modelo resuelve el caso de uso de ejecucion local de un modelo conversacional pequeno (la familia base tiene 2.000 millones de parametros) en Macs con chip M-series, con un repositorio de solo 1,8 GB, lo que permite cargarlo en memoria unificada de equipos de gama de entrada. El pipeline declarado es image-text-to-text y la libreria de inferencia es mlx-vlm, lo que indica que la cuantizacion conserva la torre de vision del modelo base.

Es relevante ahora por dos motivos: la combinacion de un modelo de la generacion Qwen 3.5 con cuantizacion 4-bit nativa de MLX permite inferencia multimodal local sin GPU dedicada, y la variante "uncensored" atrae a desarrolladores que necesitan respuestas sin filtros para investigacion o generacion creativa. La licencia es Apache 2.0, pero el acceso esta restringido: requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto), segun etiquetas `qwen3_5` y `mlx-vlm`; detalles internos no disponibles |
| Parametros totales | 2.000 millones (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Ingles (`en` en la ficha de Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-2B, de la familia Qwen 3.5 desarrollada por Alibaba Qwen. La cuantizacion a 4 bits se ha realizado para el runtime MLX de Apple, con la libreria mlx-vlm como dependencia de inferencia, lo que confirma que se preserva la parte de vision del modelo base para tareas de imagen-texto-a-texto. El repositorio pesa 1,8 GB, consistente con pesos de 2.000 millones de parametros comprimidos a 4 bits (aproximadamente 1 nuc/parametro, sumado al proyector de vision y metadatos).

La variante es "abliterated", es decir, se ha modificado el modelo base para suprimir el comportamiento de rechazo aprendido en el ajuste de seguridad. La informacion disponible no detalla el metodo exacto de ablation, el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales mas alla del modelo base. No se han publicado innovaciones tecnicas propias de esta cuantizacion mas alla del uso de MLX y las convenciones de mlx-vlm para modelos multimodales.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes como entrada (pipeline image-text-to-text): preguntas y respuestas sobre imagenes, descripcion y extraccion de informacion visual.
- Razonamiento y respuesta a instrucciones generales heredadas del modelo base Qwen3.5-2B.
- Comportamiento "uncensored": el ajuste de rechazo ha sido eliminado, por lo que responde a solicitudes que el modelo base declinaria.
- Capacidad multilingue limitada al ingles en la documentacion del repositorio.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se ejecuta con MLX en chips Apple M-series sin GPU dedicada, gracias a un repositorio de 1,8 GB en 4 bits, permitiendo un chatbot privado offline con prompts en ingles.
- Analisis de imagenes en local para prototipos: con el pipeline image-text-to-text y mlx-vlm, se puede pasar una imagen y pedir descripcion, lectura de texto o interpretacion de escenas privadas sin enviar datos a la nube.
- Investigacion sobre seguridad en modelos: la variante abliterated sirve para estudiar el efecto de la supresion de capas de rechazo frente al base Qwen3.5-2B, comparando respuestas a prompts adversarios.
- Generacion creativa sin filtros: escritura de ficcion y contenido que el modelo base rechazaria, en un entorno local controlado.
- Educacion y demostraciones en dispositivo: el tamano reducido y la cuantizacion 4-bit permiten mostrar inferencia multimodal en talleres y demos sobre portatiles Apple, sin infraestructura GPU.
- Procesamiento de documentos con imagenes en local: extraccion de informacion de capturas y formularios en pipelines batch en Mac Studio o MacBook, manteniendo los datos dentro del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K ni equivalentes), ni comparaciones frente al modelo base sin cuantizar.

## Requisitos de hardware

- Repositorio de 1,8 GB; en 4 bits, el peso en memoria ronda ese orden de magnitud (la ficha advierte de que el recuento de parametros no esta verificado).
- Cabe en hardware Apple Silicon consumer: chips M1, M2, M3 y M4 con al menos 8 GB de memoria unificada (16 GB recomendables para margen de contexto y vision).
- No esta destinado a GPU NVIDIA: al ser una cuantizacion MLX, el despliegue se limita al stack de Apple (mlx, mlx-vlm). Para CUDA habria que recurrir al modelo base Qwen/Qwen3.5-2B o a cuantizaciones GGUF o AWQ alternativas no publicadas en este repositorio.
- Opciones de despliegue: Python con `mlx` y `mlx-vlm` como librerias; llama.cpp, Ollama, vLLM y TGI no aplican directamente al formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-MLX-4bit | 2.000 M (4 bits) | No disponible | Apache 2.0 | MLX safetensors | Acceso restringido (gated) |
| Qwen/Qwen3.5-2B (modelo base) | 2.000 M | No disponible | Apache 2.0 | Safetensors | Publico |
| Cuantizaciones GGUF equivalentes de Qwen3.5-2B | 2.000 M | No disponible | Apache 2.0 | GGUF / llama.cpp | No disponible en la busqueda |

El diferenciador de esta variante es el formato MLX optimizado para Apple Silicon y la supresion del comportamiento de rechazo; frente al modelo base, pierde las garantias de seguridad y solo documenta ingles.

## Limitaciones y advertencias

- La abliteracion elimina las capas de rechazo del modelo base: puede producir respuestas inapropiadas, inseguras o contrarias a las politicas de uso responsable, por lo que no es apta para productos de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a un modelo de 2.000 millones de parametros; no esta cuantificado en la informacion disponible.
- Contexto no documentado: se desconoce la ventana maxima efectiva de esta cuantizacion, y la cuantizacion 4-bit puede degradar la calidad respecto al modelo base.
- Solo se declara soporte de ingles (`en`), aunque la familia Qwen suele ser multilingue; no hay garantia para castellano u otros idiomas.
- Licencia Apache 2.0 permisiva para uso comercial, pero el acceso esta restringido en Hugging Face: hay que aceptar condiciones en el repositorio antes de descargar.
- Dependencia exclusiva de MLX: no se puede cargar en pipelines CUDA (vLLM, TGI, llama.cpp) sin conversion adicional.
- El repositorio advierte de que el recuento de parametros no esta verificado; cualquier estimacion de VRAM o memoria debe medirse en el dispositivo objetivo.
- Metadatos del modelo base y del procedimiento de abliteration no detallados: no se conoce la fecha de corte de datos ni el dataset de ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
