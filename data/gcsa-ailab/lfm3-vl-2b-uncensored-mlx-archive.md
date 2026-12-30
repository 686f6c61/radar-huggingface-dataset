# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive

## Resumen

LFM3-VL-2B-Uncensored-MLX-Archive es un archivo publico de modelos derivados por la comunidad del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por GCSA-AiLab. Se trata de una variante de tipo "uncensored" obtenida mediante modificaciones de Abliterix en las proyecciones de atencion, orientada a eliminar el comportamiento de rechazo del modelo original. El repositorio agrupa varias cuantizaciones en formato MLX (4, 6, 8 bits y BF16) para ejecucion en Apple Silicon.

El modelo original combina un modelo de lenguaje LFM3 de 1,73B de parametros con un codificador visual propio de 164M y un proyector de 25M, sumando aproximadamente 1,92B de parametros totales. Acepta entradas de texto, imagen y video y produce texto, con una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada.

Su relevancia radica en dos aspectos: por un lado, ofrece capacidades de vision-lenguaje en un tamano pequeno apto para dispositivos edge; por otro, la modificacion del filtrado de seguridad lo convierte en una herramienta de investigacion sobre alineacion y comportamiento de rechazo, no en un modelo recomendado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3 LM + codificador visual + proyector); modificaciones Abliterix en proyecciones de atencion |
| Parametros totales | Aproximadamente 1,92B (1,73B LM + 164M vision encoder + 25M proyector), segun especificacion del modelo upstream |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imagenes, video, texto y salida |
| Tipos de cuantizacion | MLX en 4-bit, 6-bit, 8-bit y BF16 |
| Idiomas soportados | El modelo upstream soporta 16 idiomas; este archivo declara en y zh |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | MLX (safetensors); repositorio de 9,2 GB en total |

## Arquitectura y entrenamiento

El modelo upstream empareja el modelo de lenguaje LFM3 con un codificador visual propio de Liquid AI. El pipeline de vision comprende un codificador de 164M de parametros y un proyector de 25M que adapta las representaciones visuales al espacio del LM. El procesador de video muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens.

La variante publicada por GCSA-AiLab aplica cambios de tipo Abliterix sobre las proyecciones de atencion del modelo base. Esta tecnica elimina direcciones asociadas al comportamiento de rechazo, por lo que afecta directamente a las tasas de negativa del modelo. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la documentacion proporcionada. La model card advierte de que los cambios pueden afectar al comportamiento de rechazo y a las salvaguardas, y recomienda validar el formato exacto en la tarea concreta antes de usar el modelo.

## Capacidades

- Comprension de imagenes y texto: entrada image-text-to-text con generacion de texto en ingles y chino.
- Comprension de video: el procesador upstream muestrea dos fotogramas por segundo, con consumo de contexto por fotograma.
- Lectura de documentos, graficos y capturas de interfaces de aplicaciones.
- Localizacion de objetos en imagenes y descripcion de posiciones relativas.
- Conversacion multiturno (etiqueta conversational en el repositorio).
- Capacidades multilingues segun el modelo upstream: 16 idiomas; este archivo declara en y zh.
- Ejecucion en Apple Silicon mediante el formato MLX.
- Comportamiento de rechazo reducido respecto al modelo original, fruto de la modificacion Abliterix.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion sobre alineacion y comportamiento de rechazo: la variante permite comparar tasas de negativa frente al modelo upstream en el mismo conjunto de prompts, lo que resulta util para estudiar el efecto de las modificaciones Abliterix sobre las proyecciones de atencion.
- Prototipado de asistentes de lectura de documentos en local: el modelo acepta imagenes de documentos y graficos y devuelve texto, por lo que puede integrarse en flujos de extraccion de informacion que se ejecuten en un Mac con Apple Silicon.
- Analisis de capturas de interfaz en pruebas de software: permite describir pantallas de aplicaciones y localizar elementos, util en entornos de test donde los datos no salen del equipo.
- Descripcion de imagenes en idioma chino o ingles: la ventana de 128.000 tokens permite procesar lotes de imagenes en una sola conversacion, manteniendo coherencia entre turnos.
- Clasificacion y anotacion visual de conjuntos de datos de investigacion: el modelo puede generar descripciones para corpus de imagenes en fases de preetiquetado, siempre con revision humana posterior.
- Analisis de video en tareas offline: con el muestreo de dos fotogramas por segundo, puede resumir el contenido de clips cortos en un entorno controlado, teniendo en cuenta que cada fotograma consume contexto.
- Banco de pruebas de guardarrailes: al carecer de filtrado efectivo, sirve para validar sistemas de moderacion externos que deban detectar contenido inapropiado en las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 9,2 GB; la model card recomienda descargar una sola variante (4, 6, 8-bit o BF16) en lugar del archivo completo.
- El formato MLX esta orientado a Apple Silicon (chips M1, M2, M3 y posteriores) con memoria unificada.
- Estimacion orientativa segun tamano: la variante de 4 bits deberia caber en equipos con 8 GB de memoria unificada o mas; las variantes de 6 y 8 bits requieren mas margen; BF16 exige aproximadamente el doble del tamano en memoria de los pesos mas la cache KV.
- No se dispone de requisitos de VRAM especificos para GPU NVIDIA porque el repositorio distribuye pesos MLX, no GGUF ni safetensors PyTorch estandar.
- Opciones de despliegue: MLX (mlx-lm, mlx-vlm) en macOS. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- La entrada de video requiere un procesador y un runtime compatibles, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive | ~1,92B | 128.000 tokens | LFM Open License v1.0 | Derivado de LFM3-VL-2B con Abliterix; solo MLX; en/zh |
| LiquidAI/LFM3-VL-2B (upstream) | ~1,92B | 128.000 tokens | LFM Open License v1.0 | Modelo original de Liquid AI; 16 idiomas; salvaguardas intactas |
| Variantes MLX 4/6/8-bit/BF16 de este archivo | ~1,92B | 128.000 tokens | LFM Open License v1.0 | Mismas modificaciones Abliterix, distintos niveles de cuantizacion |

No se dispone de datos de rendimiento comparado para modelos de la misma categoria, ya que no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido, por lo que puede generar contenido sensible, controvertido o inapropiado. La model card recomienda uso exclusivo en investigacion, pruebas o entornos controlados.
- No es adecuado para audiencias generales, usuarios menores de edad ni aplicaciones con requisitos altos de seguridad.
- El modelo no ha recibido optimizacion de seguridad rigorosa segun el propio autor del repositorio.
- Las modificaciones en las proyecciones de atencion pueden degradar capacidades no relacionadas con el rechazo; la model card aconseja validar el formato exacto en la tarea concreta.
- El modelo upstream declara 16 idiomas, pero este archivo solo declara en y zh; otros idiomas pueden tener un rendimiento inferior.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE del repositorio antes de cualquier despliegue.
- La ventana de 128.000 tokens es compartida por imagenes, fotogramas de video, texto y salida; el video a dos fotogramas por segundo consume contexto rapidamente.
- La entrada de video requiere procesador y runtime compatibles que no se detallan en la informacion disponible.
- Los pesos estan en formato MLX, por lo que no son directamente utilizables en ecosistemas PyTorch, vLLM o llama.cpp sin conversion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de exactitud de las salidas.
- Se recomienda monitorizacion en tiempo real y revision humana de las salidas en cualquier entorno de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Variante 4-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit
- Variante 6-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit
- Variante 8-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/main
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/en.md
- Notas tecnicas en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/technical-en.md
- Notas tecnicas en chino: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/technical-zh-CN.md
