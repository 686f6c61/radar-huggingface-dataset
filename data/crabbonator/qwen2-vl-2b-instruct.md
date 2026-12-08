# crabbonator/Qwen2-VL-2B-Instruct

## Resumen

Qwen2-VL-2B-Instruct es la variante de 2.000 millones de parametros de la familia Qwen2-VL, desarrollada por el equipo Qwen de Alibaba Cloud. Es un modelo multimodal de tipo vision-language que acepta imagenes, video y texto como entrada y genera texto, resolviendo tareas de comprension visual, OCR, razonamiento sobre documentos y dialogo multimodal. El repositorio analizado (crabbonator/Qwen2-VL-2B-Instruct) es una publicacion derivada del modelo base oficial Qwen/Qwen2-VL-2B, con licencia Apache 2.0.

La relevancia de este modelo radica en su relacion calidad-tamano: con solo 2.209 millones de parametros alcanza resultados competitivos frente a alternativas de su categoria en benchmarks como DocVQA (90,1), OCRBench (794) y RealWorldQA (62,9). Incorpora dos innovaciones arquitectonicas destacables: resolucion dinamica nativa (Naive Dynamic Resolution), que mapea imagenes de cualquier resolucion y relacion de aspecto a un numero variable de tokens visuales, y Multimodal Rotary Position Embedding (M-ROPE), que descompone el embedding posicional para capturar informacion 1D de texto, 2D de imagen y 3D de video.

El modelo esta pensado para despliegues con recursos limitados, incluyendo GPUs de consumo, y soporta comprension de videos de mas de 20 minutos, operacion de agentes sobre entornos visuales y lectura de texto en multiples idiomas dentro de imagenes. Su ventana de contexto y su formato de pesos lo hacen compatible con el ecosistema transformers y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen2-VL) con Naive Dynamic Resolution y M-ROPE |
| Parametros totales | 2.208.985.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, tipicamente bfloat16) |
| Idiomas soportados | Ingles (declarado); comprension de texto en imagenes en la mayoria de lenguas europeas, japones, coreano, arabe y vietnamita segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen2-VL-2B-Instruct es un transformer multimodal que combina un codificador visual con un modelo de lenguaje. La innovacion principal es la resolucion dinamica nativa: en lugar de redimensionar las imagenes a una resolucion fija, el modelo las procesa a su resolucion original y las proyecta en un numero dinamico de tokens visuales, con un rango configurable por el usuario (por defecto entre 4 y 16.384 tokens visuales por imagen, ajustable mediante `min_pixels` y `max_pixels`). El segundo avance es M-ROPE (Multimodal Rotary Position Embedding), que descompone el embedding posicional rotatorio en componentes para capturar posiciones 1D (texto), 2D (imagen) y 3D (video), lo que mejora el modelado de secuencias multimodales largas.

El modelo forma parte de una familia de tres tamanos (2B, 7B y 72B) y esta ajustado por instrucciones. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card oficial indica que la version sucesora es Qwen3-VL-2B-Instruct.

## Capacidades

- Comprension de imagenes de resolucion y relacion de aspecto arbitrarias gracias a la resolucion dinamica nativa.
- Comprension de video de mas de 20 minutos para question answering, dialogo y creacion de contenido.
- OCR y comprension de documentos: lectura de texto en imagenes en multiples idiomas, con resultados altos en DocVQA, InfoVQA y OCRBench.
- Razonamiento visual y matematico sobre figuras y graficos (MathVista, MathVision, ChartQA).
- Capacidad de agente: razonamiento complejo y toma de decisiones para operar moviles, robots y otros dispositivos a partir del entorno visual y de instrucciones de texto.
- Soporte multilingue en la comprension de texto dentro de imagenes (lenguas europeas, japones, coreano, arabe, vietnamita).
- Generacion de texto y dialogo multi-turno en formato conversacional.
- Compatibilidad con text-generation-inference y con endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion y extraccion de datos de documentos: el modelo puede procesar facturas, formularios y documentos escaneados a resolucion nativa y responder preguntas sobre su contenido, apoyandose en su alto rendimiento en DocVQA (90,1) e InfoVQA (65,5).
- Atencion al cliente con soporte de imagenes: un asistente que reciba capturas de pantalla o fotos del producto del usuario y responda en conversaciones multi-turno, aprovechando la naturaleza conversacional del modelo y su capacidad de OCR.
- Analisis de video para monitorizacion o resumen: con soporte de videos de mas de 20 minutos, puede responder preguntas sobre el contenido de grabaciones, generar resumenes o extraer eventos, util en vigilancia, formacion o auditoria.
- Automatizacion de agentes sobre interfaz grafica: el modelo puede interpretar el estado visual de una pantalla de movil o de un entorno robotico y decidir la siguiente accion a partir de instrucciones en lenguaje natural.
- Procesamiento de graficos y tablas en informes: con resultados en ChartQA (73,5) y MathVista (43,0), sirve para extraer tendencias y valores de graficos en informes financieros o cientificos.
- Accesibilidad: descripcion de imagenes y lectura en voz alta de contenido visual para usuarios con discapacidad visual, con la ventaja de caber en GPUs de consumo para despliegue local.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes en pipelines de revision, con la posibilidad de ejecutarse en infraestructura propia gracias a su tamano reducido y licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados publicados en la model card para Qwen2-VL-2B frente a InternVL2-2B y MiniCPM-V 2.0:

| Benchmark | InternVL2-2B | MiniCPM-V 2.0 | Qwen2-VL-2B |
|---|---|---|---|
| MMMU (val) | 36,3 | 38,2 | 41,1 |
| DocVQA (test) | 86,9 | - | 90,1 |
| InfoVQA (test) | 58,9 | - | 65,5 |
| ChartQA (test) | 76,2 | - | 73,5 |
| TextVQA (val) | 73,4 | - | 79,7 |
| OCRBench | 781 | 605 | 794 |
| MTVQA | - | - | 20,0 |
| VCR (en easy) | - | - | 81,45 |
| VCR (zh easy) | - | - | 46,16 |
| RealWorldQA | 57,3 | 55,8 | 62,9 |
| MME (sum) | 1876,8 | 1808,6 | 1872,0 |
| MMBench-EN (test) | 73,2 | 69,1 | 74,9 |
| MMBench-CN (test) | 70,9 | 66,5 | 73,5 |
| MMBench-V1.1 (test) | 69,6 | 65,8 | 72,2 |
| MMT-Bench (test) | - | - | 54,5 |
| MMStar | 49,8 | 39,1 | 48,0 |
| MMVet (GPT-4-Turbo) | 39,7 | 41,0 | 49,5 |
| HallBench (avg) | 38,0 | 36,1 | 41,7 |
| MathVista (testmini) | 46,0 | 39,8 | 43,0 |
| MathVision | - | - | 12,4 |

Benchmarks de video:

| Benchmark | Qwen2-VL-2B |
|---|---|
| MVBench | 63,2 |
| PerceptionTest (test) | 53,9 |
| EgoSchema (test) | 54,9 |
| Video-MME (sin/con subtitulos) | 55,6 / 60,4 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos; con cache KV y tokens visuales, se recomienda reservar entre 6 y 8 GB.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF/AWQ a partir del modelo base) el consumo puede reducirse a unos 2-3 GB, aunque la informacion proporcionada no incluye pesos cuantizados de este repositorio.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia individual.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (con `qwen-vl-utils`), text-generation-inference (el repo incluye el tag), vLLM (soporte de Qwen2-VL en versiones recientes), llama.cpp y Ollama si se dispone de pesos convertidos a GGUF.
- Se recomienda `flash_attention_2` para acelerar y reducir memoria en escenarios multi-imagen y video.
- El numero de tokens visuales por imagen es configurable (por defecto 4-16.384); ajustarlo a un rango de 256-1.280 tokens equilibra velocidad y memoria.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMMU (val) | DocVQA | OCRBench | Licencia |
|---|---|---|---|---|---|---|
| Qwen2-VL-2B | 2,2B | no disponible | 41,1 | 90,1 | 794 | Apache 2.0 |
| InternVL2-2B | ~2B | no disponible | 36,3 | 86,9 | 781 | no disponible en la informacion |
| MiniCPM-V 2.0 | ~2,8B | no disponible | 38,2 | - | 605 | no disponible en la informacion |

Qwen2-VL-2B supera a InternVL2-2B y MiniCPM-V 2.0 en la mayoria de benchmarks visuales de la tabla, con la excepcion de ChartQA (donde InternVL2-2B obtiene 76,2 frente a 73,5) y MathVista (donde InternVL2-2B obtiene 46,0 frente a 43,0). La licencia Apache 2.0 y la disponibilidad en el ecosistema transformers son ventajas para uso comercial y despliegue.

## Limitaciones y advertencias

- El repositorio analizado (crabbonator/Qwen2-VL-2B-Instruct) es una publicacion derivada del modelo base oficial; conviene verificar la integridad de los pesos y preferir el repositorio oficial Qwen/Qwen2-VL-2B-Instruct para produccion.
- La model card declara solo ingles como idioma soportado a nivel de generacion de texto; el soporte multilingue se limita a la comprension de texto dentro de imagenes.
- Riesgo de alucinacion en la descripcion de imagenes y en la lectura de documentos con texto poco legible o baja resolucion; el resultado en HallBench (41,7) indica margen de mejora en fidelidad.
- Rendimiento bajo en MathVision (12,4) y MTVQA (20,0): no es adecuado para razonamiento matematico visual complejo ni para tareas multilingues de OCR exigentes.
- El numero de tokens visuales afecta directamente al coste y a la latencia; en imagenes de muy alta resolucion el consumo de memoria crece de forma significativa.
- Requiere versiones recientes de transformers (instalacion desde el repositorio fuente) para evitar el error `KeyError: 'qwen2_vl'`.
- El modelo tiene una version sucesora (Qwen3-VL-2B-Instruct); para nuevos proyectos conviene evaluar esa alternativa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base y las condiciones de los datasets de entrenamiento no detallados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/crabbonator/Qwen2-VL-2B-Instruct
- Modelo base oficial: https://huggingface.co/Qwen/Qwen2-VL-2B
- Version sucesora: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Blog de Qwen2-VL: https://qwenlm.github.io/blog/qwen2-vl/
- Repositorio GitHub: https://github.com/QwenLM/Qwen2-VL
- Chat de Qwen: https://chat.qwenlm.ai/
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
