# GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive

## Resumen

GLM-5.3-Flash-Uncensored-MLX-Archive es un archivo público comunitario publicado por GCSA-AiLab que contiene derivados experimentales de zai-org/GLM-5.3-Flash, el primer modelo de la familia GLM-5 entrenado de forma nativa en múltiples modalidades (texto, imagen y vídeo). El modelo original, desarrollado por Z.ai, emplea una arquitectura MoE dispersa de 320.000 millones de parámetros totales con 18.000 millones activos por token, y soporta una ventana de contexto de hasta 1.048.576 tokens.

Este repositorio archiva versiones cuantizadas en formato MLX (4bit y 8bit) a las que se ha aplicado un LoRA v2 ya fusionado y un proceso de "abliteration" orientado a reducir el comportamiento de rechazo. El paquete completo ocupa 505,4 GB, por lo que el autor recomienda descargar solo la variante deseada (4bit u 8bit) en lugar del archivo entero.

Su relevancia radica en que permite ejecutar sobre hardware Apple Silicon un modelo MoE multimodal de escala frontier con controles de seguridad experimentales rebajados. No obstante, al tratarse de un derivado no oficial y con 0 descargas registradas, carece de validación comunitaria y sus salvaguardas han sido alteradas de forma explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE dispersa con atención dispersa y lineal (transformer multimodal); 45 capas |
| Parámetros totales | 320.000 millones (320B) |
| Parámetros activos | 18.000 millones (18B) por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original |
| Tipos de cuantización | MLX 4bit y MLX 8bit; el modelo base declara safetensors cuantizados |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors (según tags) y variantes MLX 4bit/8bit; LoRA v2 ya fusionado |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 45 capas, cada una con 288 expertos enrutados de los que se activan 8 por token más un experto compartido, lo que da lugar a 18B parámetros activos sobre un total de 320B. Incorpora mecanismos de atención dispersa y atención lineal para reducir el coste computacional en entradas largas, y fue entrenado de forma nativa en múltiples modalidades (texto, imagen y vídeo) con aproximadamente 30 billones (30T) de tokens multimodales de pretraining. El modelo original ofrece tres niveles de esfuerzo de razonamiento.

Sobre esa base, GCSA-AiLab ha aplicado un LoRA v2 que ya está fusionado en los pesos publicados (la model card advierte explícitamente de no volver a cargar el adaptador original) y un ajuste experimental de "abliteration" que modifica el comportamiento de rechazo. El repositorio actúa como archivo que agrupa varias versiones derivadas (4bit y 8bit) sin documentar el dataset ni los hiperparámetros empleados en dichos ajustes.

## Capacidades

- Comprensión multimodal: entrada de texto, imágenes y vídeo con salida en texto.
- Generación de código a partir de descripciones en lenguaje natural y de imágenes o vídeos.
- Planificación de secuencias de llamadas a herramientas (multi-step tool use) para aplicaciones.
- Razonamiento con tres niveles de esfuerzo configurables (heredado del modelo original).
- Ventana de contexto de hasta 1.048.576 tokens para entradas muy largas.
- Salida en formato texto; no se documentan capacidades de tool calling estándar ni función de "thinking mode" explícita más allá de los niveles de razonamiento.

## Casos de uso

- **Análisis de vídeo para generación de código**: el modelo puede recibir un clip o una captura y producir el código de UI o de automatización correspondiente, aprovechando su entrenamiento multimodal nativo.
- **Planificación de agentes de varias etapas**: la capacidad de planificar secuencias de llamadas a herramientas encaja en flujos de trabajo agénticos donde el modelo propone y ordena herramientas antes de ejecutarlas.
- **Asistencia de desarrollo en documentos extensos**: con hasta 1M de tokens de contexto se pueden analizar repositorios, logs o informes completos sin troceado agresivo.
- **Prototipado de pipelines de visión por ordenador**: para tareas de descripción de imágenes, etiquetado o extracción de información visual en entornos de investigación.
- **Investigación sobre alineación y seguridad**: al ser un derivado con el rechazo reducido de forma experimental, resulta útil precisamente para estudiar el comportamiento de los modelos en torno a la negativa a responder.
- **Pruebas de ejecución en Apple Silicon**: las variantes MLX 4bit y 8bit están pensadas para correr en equipos Mac con memoria unificada, lo que facilita experimentación local sin GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base tiene 320B parámetros totales; el tamaño del archivo publicado es de 505,4 GB, lo que da una idea del peso de las variantes combinadas.
- La variante MLX 4bit reduce el footprint agregado (el autor recomienda descargarla por separado para no bajar el archivo completo); aun así, 320B a 4 bits rondan los 160–180 GB de memoria, lo que exige equipos Apple Silicon de gama alta con memoria unificada (por ejemplo, Mac Studio o Mac Pro con memoria de gran capacidad).
- La variante MLX 8bit prácticamente duplica el requisito de memoria respecto a 4bit.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) ni en equipos con menos de ~200 GB de memoria unificada para la versión 4bit.
- Despliegue orientado al runtime MLX de Apple; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada más allá del propio modelo original.

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zai-org/GLM-5.3-Flash (original) | 320B totales / 18B activos | 1.048.576 tokens | Texto, imagen, vídeo | MIT | Público en HF |
| GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive (4bit/8bit) | 320B totales / 18B activos | Hasta 1.048.576 (según runtime) | Texto, imagen, vídeo | MIT | Público en HF, 0 descargas |

## Limitaciones y advertencias

- **Filtrado de seguridad reducido**: la model card advierte de forma explícita de que el filtrado de seguridad ha sido significativamente rebajado, con riesgo de generar contenido sensible, controvertido o inapropiado.
- **No apto para todos los públicos**: los autores lo desaconsejan para entornos públicos, usuarios menores de edad o aplicaciones con requisitos de seguridad elevados.
- **Sin garantías de seguridad por defecto**: el modelo no ha pasado optimizaciones de seguridad rigurosas y los autores declinan responsabilidad sobre las consecuencias de su uso.
- **Uso recomendado solo en investigación**: se sugiere emplearlo en pruebas, experimentación o entornos controlados, evitando su despliegue directo en producción o en aplicaciones comerciales de cara al público.
- **Derivado no oficial**: no proviene de Z.ai; es un repositorio comunitario de GCSA-AiLab sin validación de terceros y con 0 descargas.
- **Tamaño de archivo elevado**: 505,4 GB en el archivo completo obligan a seleccionar cuidadosamente qué variante descargar.
- **Idiomas no documentados**: no se especifica la cobertura lingüística del modelo ni del ajuste.
- **Riesgo de alucinación**: el modelo original no documenta métricas de fiabilidad, por lo que debe validarse en cada caso de uso.
- **Licencia MIT**: permite uso comercial conforme a los términos MIT, pero conviene revisar también los términos del modelo upstream por si durante la fusión del LoRA se han añadido obligaciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive
- Variante 4bit: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit
- Variante 8bit: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Guía técnica (inglés): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/technical-en.md
- Guías en otros idiomas: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/en.md (y equivalentes zh-CN, zh-TW, ja, ko, fr, pt)
