# cyttic/hmt-trocrscratchstem-elastic2-s42

## Resumen

cyttic/hmt-trocrscratchstem-elastic2-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por cyttic dentro de un estudio de aumento de datos bautizado como "htr-metrics-transfer". Concretamente, se trata de la variante `trocrscratchstem` entrenada con la estrategia de aumento `elastic2` y la semilla 42, evaluada sobre el conjunto de test HHD Option-B.

El modelo sigue el esquema TrOCR con cabecera CTC: un encoder de visión seguido de un decoder entrenado con *Connectionist Temporal Classification* en lugar de la decodificación autorregresiva clásica de TrOCR. Cuenta con unos 24,9 millones de parámetros y está especializado exclusivamente en hebreo (`he`), por lo que su utilidad es muy concreta: transcripción de documentos manuscritos en hebreo dentro de experimentos de transferencia de métricas.

Es relevante ahora únicamente como artefacto de investigación reproducible: el autor publica los resultados junto a `results.json`, lo que permite comparar el efecto de distintas estrategias de aumento sobre CER y WER en un mismo *split*. No es un modelo de propósito general ni está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder de visión + decoder) con cabecera CTC, según las etiquetas de la model card (`htr`, `ctc`) |
| Parametros totales | 24.928.588 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de imagen a texto, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como `trocrscratchstem`, es decir, una variante de TrOCR entrenada desde cero (o con el *stem* del encoder congelado/inicializado de forma específica, el detalle exacto no está documentado). La cabecera es CTC, tal y como indican las etiquetas `htr` y `ctc`, lo que implica decodificación greedy sin modelo de lenguaje externo en la evaluación reportada.

El entrenamiento se realizó sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores que componen el conjunto de desarrollo (práctica habitual para evitar fuga de identidad de escritor entre dev y test). La estrategia de aumento aplicada es `elastic2`, una deformación elástica de las imágenes de entrada, y la semilla es 42. Con decodificación greedy y sin LM, el autor reporta CER 0,0802 y WER 0,3488 sobre HHD Option-B test. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si hubo fases de ajuste fino adicionales.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imágenes de documentos.
- Salida a nivel de carácter/secuencia mediante decodificación CTC greedy.
- No dispone de generación de texto libre, razonamiento ni capacidades conversacionales.
- No soporta *tool calling*, *function calling* ni uso como agente.
- No tiene capacidades multimodales más allá de la entrada de imagen para transcripción.
- No se documenta soporte multilingüe: solo hebreo.
- No se documenta *thinking mode*, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Transcripción de manuscritos hebreos históricos: el modelo convierte imágenes de páginas escaneadas en cadenas de texto, útil para digitalización de archivos en proyectos de investigación.
- Generación de transcripciones preliminares en corpus de HTR: sirve como línea base para comparar el efecto de la deformación elástica (`elastic2`) frente a otros aumentos en el mismo *split*.
- Replicación de experimentos de transferencia de métricas: al publicarse CER y WER junto a `results.json`, permite reproducir y contrastar resultados en el conjunto HHD Option-B.
- Anotación asistida de bajo coste: una transcripción automática con CER ~8 % puede servir de punto de partida para revisión humana en documentos de dominio reducido.
- Evaluación de *pipelines* de reconocimiento CTC: al no usar modelo de lenguaje en la decodificación, resulta útil para medir el comportamiento crudo del modelo acústico/visual.
- Investigación en aumentos de datos: se puede comparar frente a otras variantes del estudio (`elastic2` vs. otras estrategias) manteniendo la misma arquitectura y semilla.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto HHD Option-B test con decodificación greedy y sin modelo de lenguaje:

| Conjunto | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,0802 | 0,3488 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no serían aplicables a un modelo HTR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 24,9 M de parámetros y pesos en safetensors, el peso en fp32 ronda los 100 MB (el repo ocupa 0,1 GB), por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son más que suficientes. Para lotes grandes de imágenes conviene GPU dedicada.
- Cabe en GPU de consumo: sí, incluso en GPUs de gama baja o en CPU para volúmenes pequeños.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo safetensors estándar, puede cargarse con PyTorch/Transformers. No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-elastic2-s42 | 24,9 M | No aplica (HTR) | CER 0,0802 / WER 0,3488 en HHD Option-B test | CC BY-NC-SA 4.0 | Hugging Face (cyttic) |
| Otras variantes del estudio `htr-metrics-transfer` | No disponible | No aplica | No disponible en esta ficha | No disponible | Hugging Face (cyttic) |
| TrOCR estándar (Microsoft) | No disponible en la información proporcionada | No aplica (HTR) | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

Comparativa limitada: no se dispone de datos de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales sin permiso del autor.
- Modelo de investigación: el propio autor lo enmarca como un estudio de aumento (`htr-metrics-transfer`), no como un modelo listo para producción.
- Idioma único: solo hebreo; no hay garantías de comportamiento en otros alfabetos o idiomas.
- Sin modelo de lenguaje en la decodificación: el WER reportado (0,3488) es elevado y refleja el comportamiento crudo del CTC greedy; un LM podría reducir errores de palabra.
- Riesgo de sobreajuste al *split*: los resultados se reportan sobre un único conjunto (HHD Option-B test) y con exclusión de escritores de dev; la generalización a otros escritores o dominios no está documentada.
- Sesgos: no se documentan análisis de sesgo por escritor, género, época o tipo de documento.
- Alucinación: aunque un modelo CTC no "inventa" texto libre, puede producir transcripciones erróneas de forma sistemática en manuscritos atípicos.
- No se documentan requisitos de preprocesado (resolución, normalización de imagen) más allá del aumento `elastic2` usado en entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: nulo soporte de la comunidad y escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-elastic2-s42
- Conjunto de datos referenciado (`cyttic/hhd-optionb-split`): https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Archivo de resultados citado (`results.json`): incluido en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
