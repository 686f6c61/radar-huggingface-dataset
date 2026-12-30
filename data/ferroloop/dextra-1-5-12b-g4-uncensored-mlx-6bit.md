# FerroLoop/Dextra-1.5-12B-G4-Uncensored-MLX-6bit

## Resumen

Dextra-1.5-12B-G4-Uncensored-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo FerroLoop/Dextra-1.5-12B-G4-Uncensored, publicada por el autor FerroLoop. El pipeline declarado es image-text-to-text, lo que indica que acepta imagen y texto como entrada y genera texto; los tags la etiquetan como orientada a agentes de interfaz gráfica (gui-agent), computer-use y vision pura, sobre la arquitectura gemma4_unified y empaquetada con la librería mlx-vlm.

El modelo está pensado para ejecutarse en Apple Silicon mediante MLX, no en GPUs NVIDIA ni en configuraciones de servidor convencionales. El sufijo "G4" y "Uncensored" sugiere un ajuste derivado de una familia Gemma 4 con restricciones de contenido relajadas, y la cuantización de 6 bits busca reducir el espacio de pesos manteniendo una precisión superior a las versiones de 4 bits, algo relevante cuando el modelo se emplea como base para agentes visuales que necesitan seguimiento de instrucciones fiel.

Su relevancia es acotada pero concreta: es una forma de ejecutar un modelo multimodal de 12B en un Mac con memoria unificada, sin necesidad de infraestructura cloud. Las descargas y los "likes" son cero en el momento de la consulta, el repo ocupa 11,0 GB y el acceso está restringido: requiere aceptar condiciones en Hugging Face antes de poder descargarlo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (familia Gemma 4), modelo multimodal image-text-to-text |
| Parametros totales | 12B (según el nombre del modelo; recuento no verificado por la plataforma) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (la nomenclatura indica variante G4 del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 11,0 GB |

## Arquitectura y entrenamiento

La ficha de Hugging Face no documenta la arquitectura interna más allá del identificador gemma4_unified, que remite a la familia Gemma 4 de Google. El tag mlx-vlm indica que el modelo se ejecuta mediante la librería MLX-VLM, que adapta el cargador y el procesado de visión a MLX en Apple Silicon. Los tags "gui-agent" y "computer-use" apuntan a un ajuste orientado a interpretar capturas de pantalla y emitir acciones sobre una interfaz, aunque no se publica ni el número de tokens de entrenamiento ni la composición del dataset.

No hay información sobre uso de RLHF, DPO u otras técnicas de alineamiento, ni sobre innovaciones concretas como decodificación especulativa o atención lineal. El modelo base es FerroLoop/Dextra-1.5-12B-G4-Uncensored, y esta publicación es exclusivamente una cuantización de 6 bits de ese modelo.

## Capacidades

- Generación de texto condicionada por imagen: el pipeline image-text-to-text permite responder a instrucciones que incluyen una o varias imágenes.
- Uso como agente de interfaz: los tags gui-agent y computer-use indican soporte para interpretar pantallas y operar sobre interfaces gráficas.
- Conversación multi-turno: el tag conversational indica soporte de diálogo con historial.
- Capacidades "uncensored": el ajuste relaja las filtraciones de contenido del modelo base, útil para investigación sobre seguridad y evaluación de rechazos, no para producción sin revisión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso, matemáticas, código o modo de pensamiento: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Automatización de escritorio en Mac: el modelo puede analizar capturas de pantalla y emitir acciones sobre la interfaz dentro de un bucle de agente ejecutado localmente con MLX, sin enviar datos a la nube.
- Asistentes visuales para personas con discapacidad visual: un modelo image-text-to-text de este tamaño en un portátil permite describir escenas o leer documentos capturados con la cámara sin conexión.
- Extracción de información de documentos escaneados: procesar facturas o formularios fotografiados y devolver campos estructurados en conversación, aprovechando el tamaño de 12B para seguir instrucciones de formato.
- Investigación sobre seguridad en modelos abiertos: el ajuste "uncensored" permite estudiar tasas de rechazo y sesgos de alineamiento comparándolo con el modelo base y con la variante cuantizada.
- Pruebas de agentes de computer-use en entornos aislados: validar políticas de control de interfaz antes de desplegarlas, dado que el modelo está etiquetado para gui-agent.
- Evaluación de cuantización: comparar calidad de la variante de 6 bits frente al modelo base sin cuantizar en tareas de visión, generando métricas propias de fidelidad de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo está empaquetado para MLX y "apple-silicon": requiere un Mac con chip de la serie M (Apple Silicon). No se indica soporte para CUDA ni CPU x86.
- Tamaño del repo: 11,0 GB, que se corresponde con los pesos en 6 bits. La VRAM estimada equivaldría aproximadamente a esa cifra más el estado de activación y la caché KV, de modo que un Mac con 16 GB de memoria unificada sería el mínimo razonable y 24-32 GB lo recomendable para contexto largo.
- GPU recomendadas: chips Apple M de gama alta (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No aplica A100, H100 ni RTX 4090.
- Cabe en GPU de consumidor en el sentido estricto de Apple Silicon; no cabe en una RTX 4090 mediante MLX, que no soporta CUDA.
- Opciones de despliegue: MLX y mlx-vlm, ejecutando el modelo directamente en el Mac. No se dispone de versiones GGUF ni de integración con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| FerroLoop/Dextra-1.5-12B-G4-Uncensored-MLX-6bit | 12B (no verificado) | no disponible | Apache 2.0 | MLX safetensors, Apple Silicon |
| FerroLoop/Dextra-1.5-12B-G4-Uncensored (base) | 12B (no verificado) | no disponible | no disponible | no disponible |
| Gemma 4 (familia original) | no disponible | no disponible | no disponible | no disponible |

Como el modelo pertenece a una familia de desarrollo propio con pocas referencia públicas disponibles, no se dispone de comparativas de calidad con alternativas de la misma categoría de agentes visuales en Apple Silicon.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face; la descarga no es directa por URL.
- Es un modelo derivado con ajuste "uncensored", por lo que puede producir contenido que el modelo base rechazaría. Su uso en producción requiere filtrado y revisión propios.
- La cuantización a 6 bits introduce degradación frente al modelo base; no se han publicado evaluaciones comparativas.
- No hay información sobre idiomas, longitud de contexto ni sesgos; asumir sesgos del modelo base no documentado.
- Al estar restringido a MLX y Apple Silicon, no hay ruta de despliegue publicada para entornos Linux, CUDA ni servidores.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de 12B proviene del nombre.
- El número de descargas y "likes" es cero, lo que supone ausencia de validación comunitaria.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no documenta condiciones adicionales del ajuste; conviene verificar los términos al aceptar el acceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored
- MLX-VLM (runtime): https://github.com/Blaizzy/mlx-vlm
