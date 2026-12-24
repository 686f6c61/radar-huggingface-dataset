# cyttic/hmt-trocrscratch-geom3-s42

## Resumen

`cyttic/hmt-trocrscratch-geom3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`. Se trata de un fine-tuning de TrOCR «scratch» (arquitectura encoder-decoder vision-language basada en transformer) entrenado con una configuración de *augmentation* identificada como `geom3` y semilla 42.

El modelo resuelve la transcripción automática de texto manuscrito en hebreo (`he`), empleando decodificación voraz (*greedy*) sin modelo de lenguaje externo. Sobre el conjunto de test HHD Option-B reporta un CER de 0,1213 y un WER de 0,5272, lo que lo posiciona como una referencia experimental para medir cómo distintas estrategias de aumento geométrico afectan a las métricas de reconocimiento.

Con 22,4 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto y ligero, útil para experimentación en HTR y para integrar en pipelines de digitalización de documentos hebreos, aunque su licencia no comercial y su escasa difusión (0 descargas, 0 likes) lo orientan a uso de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle (el nombre y las etiquetas `htr`/`ctc` sugieren TrOCR *scratch*, encoder-decoder transformer visión-lenguaje) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos `safetensors`; no se documentan cuantizaciones) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se enmarca en la familia TrOCR «scratch» (entrenamiento desde cero, sin preentrenamiento vision-language), con un encoder visual que procesa la imagen de la línea/página manuscrita y un decoder autoregresivo que emite la secuencia de caracteres, según indica el nombre `trocrscratch`. Las etiquetas `htr` y `ctc` aparecen en los metadatos; la model card no aclara si el objetivo de entrenamiento es CTC puro o decodificación secuencial con CTC como métrica/auxiliar, y no se aportan detalles del dataset (número de tokens, composición, si hubo RLHF/DPO).

Los datos de entrenamiento proceden de `cyttic/hhd-optionb-split`, partición de entrenamiento, excluyendo los escritores del conjunto de desarrollo (*dev writers*). La evaluación se realiza sobre el conjunto de test HHD Option-B con decodificación voraz y sin modelo de lenguaje. La variante concreta se distingue por el esquema de aumento `geom3` y la semilla 42, y los detalles completos se remiten al fichero `results.json` del repositorio, no incluido en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo.
- Decodificación secuencial de imágenes de líneas o documentos manuscritos.
- Evaluación mediante métricas CER (tasa de error de caracteres) y WER (tasa de error de palabras).
- Soporte explícito de atención a texto hebreo (alfabeto y diacríticos según el corpus de entrenamiento).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión general ni audio.
- No se documenta modo de razonamiento (*thinking*) ni etiquetas think en la model card.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas manuscritas escaneadas a texto plano, útil en proyectos de humanidades digitales con corpus hebreos.
- Automatización de la extracción de texto en manuscritos administrativos: integración como paso OCR dentro de un pipeline de gestión documental para documentos escritos a mano en hebreo.
- Investigación comparativa en HTR: sirve como punto de referencia para medir el impacto del aumento geométrico (`geom3`) frente a otras variantes del mismo estudio.
- Generación de transcripciones de borradores o notas manuscritas para revisión posterior: el CER bajo (~12 %) permite acelerar la transcripción humana corrigiendo los errores residuales.
- Benchmark interno de experimentos: al disponer de `results.json` y una semilla fija (42), facilita la reproducibilidad en estudios de transferencia de métricas.
- Base para fine-tuning en dominios específicos de escritura hebrea: por su tamaño reducido (22,4 M parámetros), es viable reentrenarlo en datasets pequeños con recursos limitados.
- Evaluación de robustez frente a variaciones geométricas en manuscritos: adecuado para estudiar cómo distintas distorsiones afectan al WER en escritura hebrea.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto HHD Option-B (test), decodificación voraz, sin LM:

| Metrica | Valor |
|---|---|
| CER | 0,1213 |
| WER | 0,5272 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- Inferencia con 22,4 millones de parámetros: cabe holgadamente en cualquier GPU de consumo. En FP32 se estiman ~90 MB de pesos, sin contar encoder visual y buffers de activaciones.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060 y superiores; en CPU es viable para cargas por lotes moderadas, dado el reducido tamaño del modelo.
- Despliegue: compatible con `transformers` (al ser `safetensors`), `onnxruntime` y librerías de OCR basadas en TrOCR; `vLLM`, `llama.cpp` o `Ollama` no son aplicables de forma estándar a un modelo visión-lenguaje tan específico.
- Latencia y throughput: no disponibles en la model card. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratch-geom3-s42` | 22,4 M | No disponible | CER 0,1213 / WER 0,5272 (HHD Option-B) | CC-BY-NC-SA-4.0 | Hugging Face (repo `cyttic`) |
| Otras variantes `cyttic/hmt-trocrscratch-*` | No disponible | No disponible | No disponible | CC-BY-NC-SA-4.0 (según autor) | No disponible en la información dada |
| TrOCR estándar (Microsoft) | ~334 M | ~512 tokens de salida (64 por defecto en TrOCR) | No entrenado específicamente en hebreo | MIT / disponible en HF | Hugging Face |

La comparación con TrOCR estándar es la más directa por familia arquitectónica; no se dispone de datos de benchmarks de TrOCR en escritura manuscrita hebrea en la información proporcionada, por lo que no se puede comparar el CER/WER entre ambos.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- Modelo experimental de un estudio de aumento de datos; los resultados provienen de un único conjunto de test y de una sola semilla, lo que limita la generalización a otros corpus.
- WER elevado (0,5272) incluso con CER moderado: la frontera de palabras en hebreo (escrito habitualmente sin separación diacrítica) puede penalizar fuertemente esta métrica; no sirve para tareas que exijan segmentación de palabras fiable.
- No se documenta el corpus de entrenamiento (dominio, escritores, tamaño); posible sesgo hacia la escritura de los escritores presentes en HHD Option-B.
- Al no usar modelo de lenguaje en la decodificación, la salida puede contener errores ortográficos y secuencias incoherentes generadas por el decoder.
- Sin datos de contexto o límites de longitud de secuencia, puede truncar líneas muy largas o mal segmentadas.
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad ni mantenimiento documentado más allá de la última actualización (17/12/2026).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-geom3-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se incluye URL en la información; se asume disponible en el namespace `cyttic` de Hugging Face)
- `results.json`: citado en la model card, sin URL directa en la información proporcionada
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la búsqueda web disponible.
