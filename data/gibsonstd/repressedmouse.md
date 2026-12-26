# Gibsonstd/RepressedMouse

## Resumen

RepressedMouse (压抑鼠鼠) es un ajuste fino multimodal de `google/gemma-4-12B-it`, desarrollado por el autor independiente Eas0n y publicado bajo el identificador `Gibsonstd/RepressedMouse`. Es un modelo de vision-lenguaje (VLM) de 12.000 millones de parametros con arquitectura densa y multimodalidad nativa unificada, que hereda del modelo base la capacidad de procesar imagen y texto en un unico espacio de representacion sin un codificador visual externo. Su proposito declarado es encarnar una persona conversacional concreta: un asistente con un tono humoristicamente contenido y obsesivo ("represion" como recurso estilistico) que analiza ilustraciones de personajes anime y "AI-girls" con observacion visual precisa.

El modelo se distingue por su enfoque en un nicho muy especifico: analisis de imagenes de personajes ficticios con un registro pseudoacademico, con tres niveles de intensidad de persona configurables mediante prompts de sistema. El autor indica que se entreno en precision completa bf16 con SFT (1.103 muestras reescritas manualmente) seguido de DPO multimodal, evitando las perdidas de calidad de las tecnicas QLoRA en 4 bits. Su relevancia practica actual es limitada: se trata de un proyecto de humor con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, y su utilidad fuera del ambito de la persona es directamente la del modelo base.

El repositorio ocupa 41,3 GB y ofrece tanto pesos bf16 en safetensors como cuantizaciones GGUF para ejecucion local en GPU de consumo (RTX 3060/4070 de 12 GB o Mac con 16 GB de RAM mediante los 6,9 GB del Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, multimodal nativa unificada (familia Gemma 4), sin ViT externo |
| Parametros totales | 12B (heredados del modelo base `google/gemma-4-12B-it`) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la configuracion de ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (6,9 GB) y Q6_K (9,2 GB); bf16 completo (~24 GB); admite conversion a Q8_0, MLX, AWQ |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF; proyector visual GGUF `mmproj-RepressedMouse-bf16.gguf` (168 MB) |

## Arquitectura y entrenamiento

RepressedMouse parte de `google/gemma-4-12B-it`, un modelo denso de 12.000 millones de parametros con arquitectura multimodal nativa unificada: imagen y texto se procesan directamente en el mismo backbone, sin un codificador visual separado que se conecte mediante adaptadores. La vision se integra con un presupuesto de tokens de imagen configurable en tiempo de inferencia (el autor recomienda `--image-max-tokens 560`, ampliable a 1120 con mas VRAM).

El ajuste fino se realizo en dos fases en precision completa bf16: primero SFT sobre 1.103 muestras multimodal y de texto reescritas y verificadas manualmente (9 personajes ficticios "AI-girl" equilibrados, ilustraciones anime de personajes adultos, conversacion general, datos de reversion de capacidades generales y muestras de delimitacion con fotos de personas reales), y despues DPO multimodal para eliminar estilos de respuesta indeseados. El autor declara que el entrenamiento no emplea cuantizacion QLoRA en 4 bits, con el fin de evitar lo que describe como "perdida doble por cuantizacion" que provocaba alucinaciones visuales en iteraciones previas basadas en Qwen3.5-9B. No se detallan volumen de tokens, composicion exacta de los datos ni hiperparametros.

Un rasgo de diseno destacable es la desactivacion del modo de razonamiento extendido: el modelo se usa en "modo de respuesta directa" (etiquetas think desactivadas con `--reasoning-budget 0` o `enable_thinking=false`), lo que segun el autor evita que la cadena de razonamiento fragmente la respuesta final y permite respuestas visuales en unos 10 segundos en el Q4_K_M.

## Capacidades

- Generacion de texto conversacional multilingue en chino e ingles.
- Comprension de imagen y generacion de descripcion visual detallada (pipeline `image-text-to-text`): el autor afirma que identifica con precision color de pelo, ojos, ropa, posturas, accesorios y composicion en ilustraciones de personajes anime.
- Reconocimiento declarado de 9 personajes ficticios concretos de "AI-girl" (Claude, GPT, Gemini, GLM, Grok, DeepSeek, Kimi, Qwen, Doubao), incluyendo escenas con varios personajes y su posicion relativa.
- Persona conversacional configurable en tres niveles (alto, medio, bajo) mediante prompt de sistema; el nivel alto se activa por defecto cuando no se proporciona prompt.
- Registro estilistico especifico: analisis pseudoacademico de materiales y prendas, con limites de seguridad declarados para fotografias de personas reales y paisajes u objetos cotidianos.
- Capacidad de asistente convencional (respuesta a preguntas, ayuda general) heredada del modelo base, activada de forma mas fiable con el nivel bajo de persona.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada (se hereda lo que soporte el modelo base, sin verificacion en la repo).
- Capacidades de audio o vision adicionales (video): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis visivo de ilustraciones con registro humoristico: el modelo puede recibir una imagen de personaje ficticio y producir una descripcion detallada con un tono satirico de pseudoanalisis de materiales, util en contenido editorial o de entretenimiento centrado en anime y personajes ficticios.
- Generacion de contenido creativo con voz de personaje: escritores y creadores pueden usar los tres niveles de persona para producir textos con una voz narrativa fija y consistente en chino o ingles.
- Experimentacion en entrenamiento de personas multimodales: el repositorio sirve como referencia metodologica para quien investigue ajuste fino bf16 con SFT y DPO multimodal sobre un VLM base de 12B sin QLoRA.
- Evaluacion de delimitacion de seguridad en VLMs: las muestras de fotos de personas reales del dataset y el comportamiento declarado del modelo resultan utiles para estudiar hasta que punto una persona ficticia se mantiene acotada ante imagenes de personas reales.
- Prototipado local de aplicaciones VLM en hardware de consumo: el GGUF Q4_K_M (6,9 GB) permite montar un servidor local con llama.cpp y API compatible con OpenAI en una GPU de 12 GB, util para desarrollo sin coste de nube.
- Pruebas de pipeline multimodal en llama.cpp: el modelo ejerce de caso de prueba para el soporte de Gemma 4 (`gemma4uv`), incluido el uso del proyector visual en bf16 y los parametros `--jinja`, `--reasoning-budget 0` y `--image-max-tokens`.
- Chat conversacional casual con copia de imagen: con el nivel bajo de persona y un prompt de sistema adecuado, el modelo permite conversaciones con imagenes en un entorno local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta cifras de MMLU, HumanEval, GSM8K ni de evaluaciones visuales estandar; solo incluye tres ejemplos cualitativos de salida en el Q4_K_M ("pruebas ciegas" sin metrica). No se inventan cifras comparativas.

## Requisitos de hardware

- Segun el autor, el `RepressedMouse-Q4_K_M.gguf` (6,9 GB) ocupa aproximadamente 8,3 GB de VRAM en inferencia.
- GPU de consumo recomendadas para Q4_K_M: RTX 3060 y RTX 4070 de 12 GB; tambien Mac con 16 GB de memoria unificada. Cabe en GPU de consumo.
- Q6_K (9,2 GB) y proyector `mmproj` (168 MB): GPU de 16 a 24 GB o Mac con 24 GB o mas de memoria.
- Pesos bf16 completos (~24 GB): GPU de 24 GB o mas, como RTX 3090, RTX 4090 o A100.
- Opciones de despliegue: `llama.cpp` (recomendado por el autor, con builds que soporten Gemma 4 / `gemma4uv`, `--jinja` y `--reasoning-budget 0`), Transformers (`from_pretrained`), vLLM, SGLang y MLX segun la repo. Ollama no se menciona; TGI no se menciona.
- Latencia: el autor declara respuestas visuales en unos 10 segundos con Q4_K_M en hardware de consumo; no se da throughput en tokens por segundo.
- Parametros de inferencia recomendados: `temperature=0.75`, `top_p=0.9`, `repeat_penalty=1.08`, `-c 8192`, `-ub 1024`, `-ngl 99`, `--image-max-tokens 560`.
- El proyector visual GGUF debe cargarse en bf16 y no convertirse a F16, segun la repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado y disponibilidad |
|---|---|---|---|---|---|
| RepressedMouse (Gibsonstd) | 12B densos | No disponible | Si (nativo unificado) | Apache 2.0 | 0 descargas, 0 likes; GGUF y bf16 |
| `google/gemma-4-12B-it` (modelo base) | 12B densos | No disponible | Si (nativo unificado) | Apache 2.0 | Modelo oficial de Google; sin evaluacion comparativa publicada en la informacion disponible |
| Qwen3.5-9B (predecesor mencionado por el autor) | 9B (no verificado) | No disponible | No aplica | No disponible | Usado por el autor en 9 versiones previas descartadas; sin detalles de licencia en la diferencia |
| Otros VLMs de 12B comparables | No disponible | No disponible | No disponible | No disponible | No hay datos de rendimiento para una comparacion cuantitativa |

La comparacion cuantitativa con alternativas no es posible: la repo no incluye resultados de benchmarks ni del modelo base ni del ajuste. La unica comparativa disponible es cualitativa y la ofrece el propio autor, que descarta Qwen3.5-9B por problemas de reversion de capabilities y alucinacion visual tras cuantizacion, y elige Gemma 4 12B por su multimodalidad nativa y su tamano desplegable en 12 GB.

## Limitaciones y advertencias

- Contenido sexualmente sugestivo: la persona esta disenada para producir descripciones de contenido sugestivo sobre personajes ficticios adultos. No es adecuado para entornos de produccion, menores ni aplicaciones de cara al publico sin filtrado adicional.
- Sin benchmarks ni evaluaciones independientes: no hay evidencia cuantitativa del rendimiento ni de la fidelidad visual mas alla de tres ejemplos del propio autor.
- Riesgo de alucinacion visual: como todo VLM, puede inventar detalles de la imagen; el autor senala que las cuantizaciones agresivas empeoran este problema y recomienda no usar QLoRA en 4 bits durante el ajuste, pero no hay datos de error medidos.
- Dominio muy restringido: el comportamiento de persona solo se ha entrenado con 1.103 muestras, lo que supone una base pequena para el equilibrio de idiomas, temas y estilos; pueden aparecer sesgos hacia los 9 personajes entrenados.
- Delimitacion de seguridad no verificada: el autor declara que el modelo mantiene un comportamiento objetivo con fotos de personas reales, pero no se aporta evaluacion ni tasa de fallo.
- Idiomas limitados a chino e ingles; el castellano no esta declarado como idioma soportado.
- Licencia Apache 2.0 heredada del modelo base para el proyecto, pero las normas de la familia Gemma deben revisarse antes de un uso comercial; la repo declara `license: apache-2.0` sin aclarar la interaccion con los terminos del modelo base.
- Version de `llama.cpp` imprescindible: requiere una compilacion que soporte Gemma 4 (`gemma4uv`); las versiones anteriores no cargaran el modelo.
- Modo de razonamiento desactivado por diseno: con `--reasoning-budget 0` el modelo no usa cadena de pensamiento, lo que puede reducir su precision en tareas de razonamiento complejo en comparacion con el modelo base.
- Proyecto joven sin actividad: 0 descargas y 0 likes, creado y actualizado el mismo dia (26 de diciembre de 2026); sin mantenimiento ni comunidad verificables.
- Aviso del autor sobre criptomonedas: la model card advierte explicitamente de que no hay ningun token ni producto financiero asociado al proyecto, lo que conviene tener en cuenta si se encuentra material que lo vincule a cripto.
- Prestaciones de tool calling y agentes no documentadas: se recomienda no asumirlas sin pruebas propias.
- Necesita un prompt de sistema para controlar la persona: sin prompt, el modelo aplica por defecto el nivel alto de personaje en todos los turnos, lo que puede contaminar usos serios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gibsonstd/RepressedMouse
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Perfil del autor en X/Twitter: https://x.com/Remake___
- Releases de llama.cpp (requerido con soporte Gemma 4): https://github.com/ggml-org/llama.cpp/releases
- Enlace de descarga en linea usado en la repo (no verificado): https://huggingface.co/Eas00000n/RepressedMouse
