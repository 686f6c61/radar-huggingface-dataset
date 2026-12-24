# cyttic/hmt-trocrctc-geom3-s43

## Resumen

`cyttic/hmt-trocrctc-geom3-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) desarrollado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo combina un codificador tipo TrOCR con un cabezal de clasificación temporal conexionista (CTC), lo que permite emitir secuencias de caracteres sin necesidad de un decodificador autorregresivo ni de corrección posterior con modelo de lenguaje.

Se trata de un *checkpoint* experimental de una ablación sistemática: arquitectura `trocrctc`, política de aumento de datos `geom3` y semilla `43`. El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` (parte de entrenamiento, excluyendo los escritores de desarrollo) y se evaluó sobre el conjunto de test HHD Option-B con decodificación voraz. El resultado publicado es un CER de 0,0740 y un WER de 0,3294.

El modelo tiene 87.279.756 parámetros (aproximadamente 87,3 M), ocupa unos 0,3 GB en el repositorio y está orientado exclusivamente al hebreo (`he`). Su relevancia es acotada: no es un modelo de propósito general, sino una pieza de un estudio reproducible sobre transferencia de métricas en HTR, útil para investigadores que trabajen en reconocimiento de escritura manuscrita en hebreo o que quieran replicar el protocolo experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabezal CTC (reconocimiento óptico de caracteres manuscritos secuencia-a-secuencia, decodificación no autorregresiva) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es `trocrctc`: un codificador visual tipo TrOCR (basado en Vision Transformer, según la convención de la familia TrOCR; los detalles exactos de inicialización no se indican en la información disponible) seguido de un cabezal CTC. Este diseño evita la decodificación autorregresiva del decoder de TrOCR clásico, lo que reduce latencia y simplifica la inferencia, a costa de perder el modelado explícito de dependencias entre caracteres.

El entrenamiento se enmarca en el estudio `htr-metrics-transfer`, con aumento de datos `geom3` (transformaciones geométricas) y semilla 43. El conjunto de datos es la partición de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores que forman parte del split de desarrollo. No se especifican el número de tokens o imágenes de entrenamiento, la composición del conjunto, ni si se aplicó RLHF, DPO u otro ajuste posterior: todos esos datos figuran como no disponibles. La evaluación publicada corresponde al conjunto de test HHD Option-B, con decodificación voraz (greedy) y sin modelo de lenguaje: CER 0,0740, WER 0,3294.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo (transcripción de imagen a secuencia de caracteres).
- Decodificación greedy no autorregresiva mediante CTC, con la menor sobrecarga de inferencia asociada a este tipo de cabezal.
- Capacidad multilingüe: no disponible; solo se ha validado para hebreo.
- Tool calling / function calling: no disponible (el modelo no es de texto generativo conversacional).
- Razonamiento agéntico o multi-paso: no disponible.
- Modo *thinking*: no disponible.
- Entrada de imagen: sí, orientada a líneas o regiones de texto manuscrito.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: transcripción automática de documentos históricos o administrativos escaneados para su indexación y posterior búsqueda textual. El modelo es adecuado porque está entrenado específicamente sobre el corpus HHD con escritores reales y evaluado en CER por debajo del 8 %.
- Evaluación de la transferencia de métricas entre corpus HTR: el propio diseño del modelo (estudio `htr-metrics-transfer`) lo hace apto como punto de referencia en experimentos que midan cómo se trasladan las métricas al cambiar de dominio o de escritor.
- Ablaciones reproducibles de aumento de datos: al haberse fijado la semilla (43) y la política `geom3`, sirve como baseline controlado para comparar con otras políticas de aumento de datos.
- Integración en *pipeline* de transcripción con corrección posterior: al no usar modelo de lenguaje, se puede encadenar con un modelo de lenguaje hebreo externo para reducir el WER de 0,3294, algo que el estudio dejaría explícitamente fuera.
- Investigación sobre el compromiso entre CER y WER en sistemas CTC: la diferencia entre CER (0,0740) y WER (0,3294) lo convierte en un caso de estudio sobre la sensibilidad de estas métricas en sistemas no autorregresivos.
- Extracción de texto en aplicaciones de bajo coste computacional: con ~87 M de parámetros y un repositorio de 0,3 GB, cabe en hardware de consumo y permite desplegar OCR manuscrito local sin GPU de datacenter.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| HHD Option-B (test) | CER (greedy, sin LM) | 0,0740 |
| HHD Option-B (test) | WER (greedy, sin LM) | 0,3294 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones frente a modelos de referencia en HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 87 M de parámetros; en FP32 rondaría los 350 MB de pesos, y en FP16/BF16 en torno a 175 MB, más el coste de las activaciones de la imagen de entrada (que no se ha detallado).
- GPU recomendadas: cualquier GPU desde una GTX 1660 o RTX 3060 resultaría suficiente; para lotes grandes y latencia baja, una RTX 4090 o A100/H100 sobran.
- Cabe en GPU de consumo: sí, con holgura, incluida una GPU integrada o CPU.
- Opciones de despliegue: el repositorio solo publica safetensors; no se han publicado versiones GGUF, ONNX ni scripts de vLLM, llama.cpp u Ollama en la información disponible. Se puede servir con `transformers` y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-geom3-s43 | 87,3 M | no disponible | CER 0,0740 / WER 0,3294 en HHD Option-B | CC BY-NC-SA 4.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| TrOCR (Microsoft, modelo base) | ~62 M (base), ~334 M (large) | no disponible | no disponible en información proporcionada | MIT | Hugging Face |
| Otros modelos HTR del mismo autor (`cyttic/hhd-*`) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada no está disponible en la información proporcionada; la tabla anterior recoge únicamente los datos del propio modelo y la referencia general a la familia TrOCR.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir derivações bajo la misma licencia; para cualquier producto o servicio comercial no es utilizable.
- Ámbito idiomático restringido al hebreo; no hay evidencia de funcionamiento en otras lenguas.
- Se trata de un *checkpoint* experimental de un estudio de ablación (semilla 43), no de un modelo ajustado para producción.
- Riesgo de alucinación: los sistemas CTC con decodificación voraz no generan texto libre, pero pueden producir inserciones, omisiones y sustituciones de caracteres; el WER de 0,3294 indica una tasa de error por palabra notable.
- No se han publicado detalles de sesgos, composición del corpus ni procedencia de los escritores más allá de la exclusión de los escritores de desarrollo.
- El repositorio no ofrece pipeline declarado, cuantizaciones ni versiones para motores de inferencia habituales, lo que dificulta su integración directa en producción.
- El dato de descargas (0) y likes (0) en el momento de la consulta sugiere un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-geom3-s43
- Conjunto de datos: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
