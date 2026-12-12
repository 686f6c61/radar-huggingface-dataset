# mohammadsiwad/arabic-dialect-lab

## Resumen

Arabic Dialect Lab es un proyecto de demostración interactiva, publicado por Mohammad Siwad en el marco de un máster (MSc AIDA) en la Palestine Ahliya University, que agrupa varios modelos de clasificación de sentimiento y detección de sarcasmo en árabe. No se trata de un único modelo de lenguaje generativo, sino de un espacio de Hugging Face que contiene el código de una demo (Gradio y three.js) y referencias a cuatro checkpoints de tipo encoder fine-tuneados: XLM-R base, MARBERTv2 y una adaptación de MARBERTv2 al dialecto palestino, además de un detector de sarcasmo.

El objetivo es comparar en vivo cómo rinden un modelo multilingüe (XLM-R) frente a modelos específicos de árabe (MARBERTv2) y frente a una adaptación dialectal adicional, aplicados a la tarea de análisis de sentimiento sobre texto árabe, incluyendo dialectos. La demo permite introducir una frase y ver el veredicto de los tres clasificadores en una sala 3D, con un cuarto modelo dedicado al sarcasmo.

Es relevante como ejemplo docente y como punto de partida reproducible para experimentar con sentimiento en árabe dialectal, pero no constituye un modelo fundacional ni un sistema listo para producción: el espacio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta métricas, datos de entrenamiento detallados ni especificaciones técnicas de los checkpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de proyecto; los checkpoints referenciados son encoders tipo BERT (XLM-R base, MARBERTv2) |
| Parámetros totales | No disponible (XLM-R base ~278 M y MARBERTv2 ~163 M según sus model cards originales, no confirmado en esta ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Árabe (ar), con variantes dialectales; XLM-R es multilingüe por diseño |
| Licencia | MIT |
| Formato de pesos | No disponible (los checkpoints se descargan automáticamente, ~3 GB en total) |

## Arquitectura y entrenamiento

El proyecto no define una arquitectura propia: es un contenedor de demo que orquesta cuatro clasificadores. Los modelos base son XLM-R base (transformer encoder multilingüe) y MARBERTv2 (encoder preentrenado específicamente en árabe), sobre los que se aplica fine-tuning supervisado para clasificación de sentimiento. Según la model card, los checkpoints son: `marbertv2-arsarcasm-sentiment` (MARBERTv2 ajustado sobre ArSarcasm para sentimiento), `xlmr-base-arsarcasm-sentiment` (XLM-R base ajustado sobre ArSarcasm), `marbertv2-ps-sentiment` (el anterior con fine-tuning continuado sobre tuits palestinos de ArSenTD-LEV) y `marbertv2-arsarcasm-sarcasm` (detector de sarcasmo).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets más allá de las menciones a ArSarcasm y ArSenTD-LEV, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en clasificadores encoder). Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal; el interés técnico está en la comparación multilingüe frente a específico de árabe frente a adaptación dialectal.

## Capacidades

- Clasificación de sentimiento en texto árabe (positivo, negativo y, según el dataset ArSarcasm, probablemente neutro).
- Detección de sarcasmo en árabe mediante un checkpoint dedicado.
- Comparación lado a lado de tres clasificadores (XLM-R, MARBERTv2 y MARBERTv2-PS) sobre la misma frase.
- Adaptación a dialecto palestino mediante fine-tuning continuado sobre ArSenTD-LEV.
- Interfaz de demo en Gradio con sala 3D (three.js) para proyector y vista de audiencia en móviles.
- Ejecución reproducible en Google Colab con un notebook público.
- No se documenta soporte de tool calling, function calling, agentes, generación de texto libre, visión, audio ni modo de razonamiento.

## Casos de uso

- Docencia y demostración en clase: el proyecto está diseñado para presentar en vivo la diferencia entre un modelo multilingüe y uno específico de árabe; se abre el notebook en Colab, se ejecuta y se proyecta la sala 3D mientras la audiencia envía frases desde el móvil.
- Evaluación rápida de robustez dialectal: un investigador puede introducir frases en árabe estándar y en dialectos (palestino, levantino) y comparar la salida de MARBERTv2 frente a MARBERTv2-PS para detectar dónde falla el modelo no adaptado.
- Análisis de opinión en redes sociales árabes: los checkpoints ajustados sobre ArSarcasm y ArSenTD-LEV pueden emplearse para etiquetar tuits o comentarios como positivos o negativos, con la advertencia de que no hay métricas publicadas que garanticen su calidad.
- Detección de sarcasmo en moderación de comunidades: el checkpoint `marbertv2-arsarcasm-sarcasm` sirve para marcar mensajes irónicos que un clasificador de sentimiento convencional interpretaría mal.
- Prototipado de pipelines de NLP en árabe: al estar bajo licencia MIT y con código en `app.py`, se puede reutilizar la lógica de carga de modelos y la interfaz Gradio como esqueleto para una demo interna.
- Reproducción de experimentos académicos: el notebook y los enlaces a los cuatro checkpoints permiten replicar el flujo de fine-tuning y comparación descrito en la presentación del máster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con encoders de tamaño base (XLM-R base y MARBERTv2), la inferencia en FP32 requiere del orden de 1-2 GB por modelo, y la demo carga tres o cuatro a la vez.
- GPU recomendadas: no especificadas; para ejecutar los cuatro checkpoints simultáneamente se recomienda una GPU con al menos 8 GB de VRAM, aunque no está confirmado por el autor.
- GPU de consumo: previsiblemente cabe en tarjetas consumer (RTX 3060, RTX 4060, RTX 4090) al tratarse de encoders base, pero es una estimación, no un dato del proyecto.
- Despliegue: la vía documentada es Google Colab (notebook público) o ejecución local con `pip install -r requirements.txt` y `python app.py`, sirviendo Gradio en el puerto 7860. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic Dialect Lab (este proyecto) | Demo + 4 clasificadores encoder | Árabe (y multilingüe vía XLM-R) | No disponible | MIT | Hugging Face, 0 descargas |
| MARBERTv2 (UBC-NLP) | Encoder árabe | Árabe | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, ampliamente usado |
| XLM-R base (FacebookAI) | Encoder multilingüe | 100 idiomas | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, muy extendido |
| CAMeLBERT / AraBERT | Encoder árabe | Árabe | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparación se limita a la categoría (encoders para árabe) porque el proyecto no publica métricas que permitan contrastar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- No hay métricas publicadas (accuracy, F1) de ninguno de los cuatro checkpoints en la información disponible; no se puede afirmar su calidad.
- El proyecto tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso o validación por terceros.
- Los modelos están entrenados sobre ArSarcasm y ArSenTD-LEV, con posible sesgo hacia el dialecto palestino y levantino; el rendimiento en otros dialectos (magrebí, golfo, egipcio) es desconocido.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en frases ambiguas, irónicas o con mezcla de árabe y transliteración.
- La licencia MIT permite uso comercial del código y de los checkpoints, pero el autor no ofrece garantías ni soporte.
- La demo descarga ~3 GB de pesos en el primer arranque, lo que puede ser problemático en entornos con ancho de banda limitado o en Colab gratuito.
- No se documentan limitaciones de longitud de contexto ni el preprocesado aplicado (normalización, tokenización dialectal), lo que dificulta reproducir resultados fuera de la demo.

## Enlaces

- Espacio en Hugging Face: https://huggingface.co/mohammadsiwad/arabic-dialect-lab
- Checkpoint MARBERTv2 + ArSarcasm (sentimiento): https://huggingface.co/mohammadsiwad/marbertv2-arsarcasm-sentiment
- Checkpoint XLM-R base + ArSarcasm (sentimiento): https://huggingface.co/mohammadsiwad/xlmr-base-arsarcasm-sentiment
- Checkpoint MARBERTv2-PS (palestino): https://huggingface.co/mohammadsiwad/marbertv2-ps-sentiment
- Checkpoint detector de sarcasmo: https://huggingface.co/mohammadsiwad/marbertv2-arsarcasm-sarcasm
- Notebook de Google Colab: https://colab.research.google.com/drive/1TcrF67xrHhssafOuJ0RcOpctCshkCBsY
