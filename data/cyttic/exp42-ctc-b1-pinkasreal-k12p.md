# cyttic/exp42-ctc-b1-pinkasreal-k12p

## Resumen

`exp42-ctc-b1-pinkasreal-k12p` es un modelo de visión por computador para reconocimiento óptico de texto manuscrito (HTR) basado en un Vision Transformer con cabeza CTC, publicado por el autor `cyttic` en Hugging Face. El identificador y la model card indican que se trata de un modelo de lectura de líneas manuscritas de los registros históricos conocidos como Pinkas (libros comunitarios judíos), entrenado sobre el dataset *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) con licencia CC-BY-4.0.

El modelo corresponde al experimento `exp42`, run `b1_k12_s42`: un ajuste fino desde cero (finetune from scratch) con semilla 42, sobre 326 líneas reales de Pinkas repartidas en 12 páginas adaptadas. El autor reporta en las páginas de desarrollo (3 páginas, 108 líneas, con contraste extendido y decodificación greedy) un CER de 0.4213 y un WER de 0.9315. Pesos totales de 87.279.756 parámetros y un repositorio de 0,3 GB.

Su relevancia es acotada: es un modelo de nicho, orientado a la literatura científica de reconocimiento de manuscritos históricos, con licencia no comercial (CC-BY-NC-SA-4.0). No dispone de pipeline declarado en el Hub, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificacion CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto por lineas; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas; las transcripciones corresponden a manuscritos historicos del dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader": un Vision Transformer que procesa la imagen de una línea manuscrita y produce, mediante una cabeza CTC (Connectionist Temporal Classification), la secuencia de caracteres sin necesidad de alineamiento previo a nivel de carácter. El entrenamiento declarado es un ajuste fino desde cero, con semilla 42 (`b1_k12_s42`), sobre 326 líneas reales de Pinkas correspondientes a 12 páginas adaptadas.

Los datos provienen del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y un registro de entrenamiento (train log). No se indica en la información disponible el número de tokens, la composición completa del dataset, ni si se emplearon técnicas de RLHF o DPO; en un modelo CTC supervisado de reconocimiento de texto estos pasos habitualmente no aplican. Tampoco se documentan innovaciones técnicas específicas más allá del propio esquema ViT + CTC y del aumento de contraste aplicado en la evaluación de desarrollo.

## Capacidades

- Reconocimiento óptico de texto manuscrito línea a línea en imágenes de documentos históricos (páginas del corpus Pinkas).
- Decodificación greedy sobre la salida CTC, con evaluación medida en CER y WER.
- Procesamiento de imágenes con contraste extendido (el conjunto de desarrollo se evaluó con contrast-stretching).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de visión general más allá del HTR.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos comunitarios: el modelo está entrenado específicamente sobre líneas de libros Pinkas, por lo que puede usarse como primer paso de transcripción asistida de estos registros, siempre con revisión humana dado su CER de 0.4213 en desarrollo.
- Investigación en reconocimiento de manuscritos: sirve como línea base reproducible (semilla 42, run `b1_k12_s42`) para comparar variantes de lectores ViT + CTC sobre el dataset Pinkas.
- Análisis documental en humanidades digitales: para indexar parcialmente líneas manuscritas y facilitar búsquedas por palabra clave en corpus ya digitalizados, aceptando una tasa de error elevada.
- Evaluación de técnicas de preprocesado: el contraste extendido usado en dev permite estudiar cómo afecta el realce de imagen al CER/WER en un lector CTC.
- Generación de transcripciones preliminares para validar anotaciones: con un WER de 0.9315, la salida es útil como borrador o para pre-anotación que luego se corrige manualmente.
- Experimentación académica con datos reales de baja cantidad: con solo 326 líneas de entrenamiento, el modelo ilustra el comportamiento de un ajuste fino desde cero en un régimen de datos muy reducido.

## Benchmarks y rendimiento

La única métrica publicada en la model card es la evaluación en desarrollo (3 páginas, 108 líneas, contraste extendido, decodificación greedy):

| Conjunto | Metrica | Valor | Condiciones |
|---|---|---|---|
| Dev (3 paginas, 108 lineas) | CER | 0.4213 | Contrast-stretched, greedy, semilla 42 |
| Dev (3 paginas, 108 lineas) | WER | 0.9315 | Contrast-stretched, greedy, semilla 42 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,28 M de parámetros en safetensors (≈0,35 GB en fp32 y ≈0,17 GB en fp16/bf16), la inferencia cabe holgadamente en menos de 1 GB de VRAM, más la memoria de activaciones de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no es necesario hardware de datacenter (A100, H100) para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas si el runtime lo permite.
- Opciones de despliegue: no disponible en la información proporcionada; no se han documentado integraciones con vLLM, llama.cpp, Ollama ni TGI (y al ser un modelo ViT + CTC, los runtimes de LLM no son el entorno habitual).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables concretos de HTR ViT + CTC sobre el mismo corpus Pinkas ni con la misma configuración de entrenamiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k12p | 87,28 M | no aplica (imagen a texto) | CER 0.4213 / WER 0.9315 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas HTR ViT + CTC sobre Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento reportado (CER 0.4213, WER 0.9315) es bajo para uso de producción sin revisión humana; el WER superior al 90 % implica que la mayoría de las palabras no se transcriben correctamente en el conjunto de desarrollo.
- Entrenamiento con solo 326 líneas reales de 12 páginas adaptadas: alta probabilidad de sobreajuste y de mala generalización a otras páginas, estilos caligráficos o resoluciones.
- Sesgos conocidos: no disponible en la información proporcionada, pero al entrenarse sobre un corpus histórico concreto, el modelo refleja las peculiaridades gráficas y lingüísticas de ese corpus.
- Riesgo de alucinación: en modelos CTC la salida está restringida al vocabulario de caracteres aprendido, pero no se documenta el vocabulario ni el comportamiento ante entradas fuera de distribución.
- Limitaciones de contexto o idioma: la model card no declara idiomas soportados; la ventana de contexto textual no aplica. Se desconoce el soporte para texto fuera de las líneas Pinkas.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia con atribución; hay que revisar además las condiciones del dataset subyacente (Pinkas, CC-BY-4.0).
- Caveat de producción: no hay pipeline declarado, ni descargas ni likes; el modelo debe considerarse experimental y de investigación.
- No hay documentación sobre cuantización, latencias ni requisitos de despliegue verificados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k12p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona la URL directa en la información disponible.
