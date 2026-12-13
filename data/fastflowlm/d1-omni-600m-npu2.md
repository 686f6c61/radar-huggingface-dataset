# FastFlowLM/D1-Omni-600M-NPU2

## Resumen

D1-Omni-600M-NPU2 es un paquete de pesos del modelo de decisión LiquidAI/d1-omni-600M (revision `02b55d70`), adaptado por FastFlowLM para ejecutarse en la NPU AMD Ryzen AI (arquitectura XDNA 2) mediante la librería FastFlowLM 1.0.17 o superior. No es un modelo generativo al uso: responde peticiones de tipo *System One*, es decir, preguntas con nombre de tipo sí/no (`noul`), elección entre opciones (`choice`) y puntuación ordinal (`score`) sobre un estado dado, devolviendo las probabilidades asociadas a cada respuesta en lugar de tokens generados.

El modelo subyacente parte de LFM2.5-Encoder-350M y combina un tronco de decisión con una torre de visión y un codificador de audio, lo que le permite aceptar texto, imágenes o un clip de audio como parte del estado. La ventana de contexto es de hasta 16.384 posiciones por pregunta, contando conjuntamente posiciones de texto, imagen y audio. Con 769 millones de parámetros reales según safetensors (587 M declarados en la model card), está pensado para clasificación zero-shot y enrutamiento de decisiones de baja latencia en hardware de PC.

La relevancia de este paquete es fundamentalmente práctica: demuestra la viabilidad de ejecutar un modelo multimodal de decisión en la NPU integrada de un portátil con Ryzen AI, con latencias de decenas de milisegundos para textos cortos y alrededor de 1,2 GB de memoria residente. La licencia es lfm1.0 (Liquid AI), no estándar y con posibles restricciones para uso comercial, por lo que conviene revisarla antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de decisión (tronco LFM2.5-Encoder-350M + torre de visión + codificador de audio + cabeza de decisión) |
| Parametros totales | 769.318.401 (safetensors); 587 M declarados en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 posiciones por pregunta (texto, imagen y audio combinados); con imágenes el estado y la pregunta se truncan a 896 tokens |
| Tipos de cuantizacion | Pesos preempaquetados en bfp16 (8 bits, block floating point) con acumulación fp32; capas lineales del codificador de audio a ~15 bits (bfp16 + resto de redondeo); embeddings y capa oculta del scorer en bf16; sesgos, normas, convoluciones y proyecciones de posición de audio en fp32 |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (preempaquetados para NPU); repo de 0,9 GB, pesos totales de 859 MB (frente a 2,35 GB en fp32 upstream) |

## Arquitectura y entrenamiento

El paquete no introduce un entrenamiento nuevo: es una conversión de pesos del modelo upstream LiquidAI/d1-omni-600M, con el mismo contrato de prompts, ids de tokens, renderizado de opciones, truncamiento, lectura de salida y temperaturas por tipo de pregunta que el runtime original. La arquitectura combina un tronco de decisión derivado de LFM2.5-Encoder-350M con una torre de visión (que tilea imágenes grandes en hasta 10 teselas de 512 px más una miniatura) y un codificador de audio que remuestrea a 16 kHz y procesa un clip de hasta 30 s a razón de una posición cada 80 ms.

La innovación técnica del paquete es la cuantización para NPU: las capas lineales del tronco, la cabeza de decisión, la torre de visión y los proyectores se almacenan preempaquetadas en bfp16 y se multiplican en la NPU en bfp16 con acumulación fp32. El codificador de audio conserva unos 15 bits por capa mediante una parte bfp16 más una parte bfp16 del resto de redondeo. Los ficheros `tokenizer.json`, `tokenizer_config.json` y `LICENSE` son idénticos byte a byte a los upstream; `config.json` solo sustituye el `auto_map` de código remoto por la versión de FastFlowLM. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificación zero-shot mediante preguntas con nombre y tipo: `noul` (sí/no), `choice` (elección entre criterios con descripción) y `score` (puntuación ordinal sobre una escala de criterios).
- Devolución de probabilidades calibradas por respuesta, sin generación de tokens, lo que permite umbrales y decisiones programáticas.
- Entrada multimodal: estado en texto o JSON arbitrario, más imágenes (PNG, JPEG, WebP; hasta 32 MB y 16 MP) o un único clip de audio (WAV, FLAC, MP3, Ogg Vorbis, WebM Opus; no AAC).
- Procesamiento de audio de hasta 30 s por clip, con mezcla de canales y remuestreo a 16 kHz.
- Procesamiento de imágenes grandes mediante teselado automático.
- Múltiples preguntas por petición, cada una evaluada en su propia pasada sobre el estado.
- Integración con modelos de chat en el mismo servidor (`flm serve lfm3:1.7b --decision d1-omni:600m`).
- API HTTP compatible con la llamada upstream `system_one(state, questions, images, audio)` en `/v1/systemone` y alias `/v1/decisions`.
- No soporta vídeo, preguntas habladas ni los tipos de pregunta de texto, número, fecha o caja de los modelos d1 mayores (se rechazan con HTTP 422).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: con una sola petición se puede preguntar si el cliente pide reembolso (`noul`), a qué equipo corresponde (`choice` entre facturación, técnico o fraude) y cuál es la urgencia (`score`). La latencia de 90 ms para 5 preguntas sobre texto corto lo hace viable en línea.
- Triaje de correos o mensajes entrantes: clasificar intención, prioridad y departamento destino antes de que un modelo generativo redacte la respuesta, reduciendo coste y latencia del pipeline completo.
- Moderación y detección de riesgo: preguntas de sí/no sobre un texto para marcar contenido sospechoso, con probabilidades que permiten fijar umbrales y derivar casos dudosos a revisión humana.
- Análisis de imágenes en el dispositivo: contar o clasificar elementos en una foto (por ejemplo, verificar si una imagen de incidencia muestra daños) con 163 ms para una imagen de 640 x 426 y 5 preguntas, sin enviar datos a la nube.
- Análisis de llamadas de atención al cliente: clasificar un clip de audio de hasta 30 s según motivo, urgencia o solicitud de cancelación, con 128 ms para un clip de 4 s y 3 preguntas.
- Control de calidad en formularios con imagen: comprobar si una captura o foto cumple criterios definidos (legibilidad, presencia de un elemento) mediante preguntas `noul` sobre la imagen.
- Filtro previo a un LLM generativo: usar el modelo como primer clasificador barato que decide si merece la pena invocar un modelo mayor, ejecutándose en la NPU mientras la GPU queda libre.
- Clasificación por lotes de documentos largos: con hasta 16.384 posiciones por pregunta, se pueden evaluar contratos o informes extensos con varias preguntas de score en una sola pasada (1,09 s para 7.295 posiciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye una comparación de fidelidad frente al modelo upstream en fp32, sobre 235 peticiones que cubren todos los tipos de pregunta:

| Conjunto | Peticiones | Respuestas | Misma respuesta top | KL media |
|---|---:|---:|---:|---:|
| Texto | 133 | 294 | 97,96% | 0,0025 |
| Con imágenes | 54 | 106 | 98,11% | 0,0102 |
| Con clip de audio | 48 | 99 | 96,97% | 0,0027 |

Las discrepancias se dan en casos donde el propio modelo upstream está cerca del empate (las dos opciones top a 0,14 o menos de distancia; en 8 de 11 casos, a 0,05 o menos). Un ejemplo documentado: la imagen de dos gatos del ejemplo upstream, donde el modelo en fp32 responde "dos" (0,53) frente a "tres o más" (0,36), en bf16 ya se estrecha a 0,49/0,41 y este paquete responde "tres o más" (0,62) frente a "dos" (0,31), atribuido a la torre de visión de 8 bits.

Latencias medidas en un Ryzen AI 9 HX 370 (Strix Point, XDNA 2), Ubuntu 24.04, XRT y FastFlowLM 1.0.17, mediana de 7 ejecuciones sobre máquina inactiva:

| Petición | Posiciones por pregunta | Latencia mediana |
|---|---:|---:|
| 1 pregunta, texto corto | 44 | 40 ms |
| 5 preguntas, texto corto | 107 | 90 ms |
| 1 pregunta | 893 | 103 ms |
| 1 pregunta | 1.817 | 210 ms |
| 5 preguntas | 1.823 | 1,03 s |
| 1 pregunta | 7.295 | 1,09 s |
| 1 pregunta | 15.875 | 3,34 s |
| Imagen 640 x 426, 5 preguntas | 280 | 163 ms |
| Imagen 2560 x 1704 (teselada), 5 preguntas | 1.816 | 737 ms |
| Clip de 4 s, 3 preguntas | 82 | 128 ms |
| Clip de 30 s, 3 preguntas | 403 | 195 ms |

## Requisitos de hardware

- NPU AMD Ryzen AI con arquitectura XDNA 2 (por ejemplo, Ryzen AI 9 HX 370, Strix Point); es un requisito específico del paquete, no una opción.
- Memoria residente del servidor: 0,3 GB tras la carga; alrededor de 1,2 GB en uso, con la torre de visión y el codificador de audio cargándose en la primera petición correspondiente.
- Tamaño en disco: 859 MB de pesos (repo de 0,9 GB), frente a 2,35 GB del modelo upstream en fp32.
- Software: FastFlowLM 1.0.17 o superior, XRT y Ubuntu 24.04 en la configuración medida.
- Despliegue mediante `flm serve --decision d1-omni:600m`, opcionalmente junto a un modelo de chat en el mismo servidor.
- VRAM de GPU dedicada: no aplica; el modelo está empaquetado para NPU. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no se publica una cifra agregada de peticiones por segundo; las latencias por petición de la tabla anterior permiten estimarlo según la carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| D1-Omni-600M-NPU2 (este paquete) | 769 M (safetensors) | 16.384 posiciones por pregunta | Texto, imagen, audio | lfm1.0 | NPU AMD Ryzen AI (XDNA 2), FastFlowLM |
| LiquidAI/d1-omni-600M (upstream) | 587 M declarados | 16.384 posiciones por pregunta | Texto, imagen, audio | lfm1.0 | Runtime upstream en fp32 |
| Modelos d1 mayores de Liquid AI | No disponible | No disponible | Texto, imagen, audio y tipos de pregunta adicionales (texto, número, fecha, caja) | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas de clasificación zero-shot en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades sobre preguntas predefinidas de tipo `noul`, `choice` y `score`.
- Rechaza con HTTP 422 el vídeo, las preguntas habladas y los tipos de pregunta de texto, número, fecha y caja de los modelos d1 mayores.
- Una petición admite imágenes o un único clip de audio, no ambos a la vez.
- Con imágenes, el estado y el texto de la pregunta se truncan a 896 tokens, lo que limita la cantidad de contexto textual que acompaña a la imagen.
- Los clips de audio se cortan a 30 s y no se admite el formato AAC.
- Respuestas cercanas al empate pueden cambiar respecto al modelo upstream: el ejemplo de los dos gatos pasa de "dos" a "tres o más" por la torre de visión de 8 bits. Conviene verificar las respuestas críticas con imágenes propias.
- Riesgo de sesgo y alucinación: no se documenta en la información disponible; al devolver probabilidades calibradas, el riesgo se traslada a la elección de umbrales y a la formulación de las preguntas.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento multilingüe.
- Licencia lfm1.0 (Liquid AI, etiquetada como `other`): es necesario revisar el fichero LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones.
- Dependencia de hardware muy específica (NPU XDNA 2 y FastFlowLM 1.0.17 o superior); no hay ruta documentada para GPU o CPU convencionales.
- El paquete tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validación comunitaria independiente de los números del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/D1-Omni-600M-NPU2
- Modelo base upstream: https://huggingface.co/LiquidAI/d1-omni-600M
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía con ejemplos de petición (bash, PowerShell, Python): https://fastflowlm.com/docs/models/d1/
- Resultados de latencia y precisión: https://fastflowlm.com/docs/benchmarks/d1_results/
- Licencia: fichero LICENSE incluido en el repositorio del modelo
