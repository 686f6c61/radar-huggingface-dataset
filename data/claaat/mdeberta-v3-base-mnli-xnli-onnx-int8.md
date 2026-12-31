# claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8

## Resumen

mDeBERTa-v3-base-mnli-xnli-onnx-int8 es una versión cuantizada a int8 y exportada a ONNX del modelo MoritzLaurer/mDeBERTa-v3-base-mnli-xnli, publicada por el usuario claaat el 28 de diciembre de 2026. Se trata de un modelo de clasificación de texto en modalidad zero-shot: permite asignar etiquetas arbitrarias definidas por el usuario (temas, categorías, intenciones) a un texto sin necesidad de reentrenamiento, formulando cada etiqueta como una hipótesis de entailment NLI. Su principal aportación es el tamaño reducido (444 MB frente a los 1.116 MB del ONNX completo y 558 MB del checkpoint PyTorch en fp16) y la ejecución en CPU mediante transformers.js o onnxruntime, sin código remoto.

El modelo base es mDeBERTa-v3-base, un transformer encoder de tipo DeBERTa-v2 de 278 millones de parámetros entrenado con el objetivo NLI/X-NLI de Moritz Laurer, que cubre ocho idiomas: inglés, alemán, español, francés, ruso, árabe, chino e hindi. La cuantización int8 está diseñada específicamente para ejecución en CPU, lo que lo hace adecuado para entornos sin GPU. En la evaluación del autor sobre 504 frases con 7 temas en 8 idiomas, el modelo obtiene un 61,0 % de acierto frente al 61,4 % del original, a costa de un tamaño 2,5 veces menor que el ONNX de precisión completa.

Es relevante ahora porque cubre un hueco práctico: aplicaciones de clasificación multilingüe en cliente, navegador o servidor sin GPU, con etiquetas dinámicas. No obstante, el repositorio es muy reciente (dos días de vida en la fecha de esta ficha) y tiene 62 descargas y 1 like, por lo que la validación comunitaria es todavía mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (mDeBERTa-v3-base) |
| Parametros totales | 278 M (aproximado, heredados del modelo base; no disponible en la ficha) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explícito en el ejemplo de tokenizer) |
| Tipos de cuantizacion | int8 (fichero `model_quantized.onnx`) |
| Idiomas soportados | ar, de, en, es, fr, hi, ru, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (int8); tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v2 cuantizado a int8 en formato ONNX. La arquitectura base, mDeBERTa-v3-base, es un transformer encoder bidireccional de 278 millones de parámetros con mecanismo de atención desacoplada característico de DeBERTa, preentrenado con replace-span-denoiser. Sobre ese checkpoint, el autor original (Moritz Laurer) lo ajustó con datos de entailment/contradicción en múltiples idiomas (MNLI y XNLI) para la tarea de clasificación zero-shot: cada etiqueta candidata se reformula como la frase "This example is {label}." y se evalúa el logit de entailment.

La versión de claaat aplica cuantización dinámica a int8 sobre los pesos y exporta a ONNX, optimizada para CPU. No modifica el entrenamiento ni añade datos: es un proceso de compresión. No se ha publicado información sobre datos de RLHF o DPO (no aplicables a un encoder de clasificación). La innovación técnica destacable es el propio proceso de cuantización: el autor reporta haber elegido una variante que mantiene el rendimiento (61,0 % frente a 61,4 % del original) a diferencia de otro fichero int8 de 339 MB que cae al 33,4 %.

## Capacidades

- Clasificación de texto zero-shot con etiquetas arbitrarias definidas en tiempo de inferencia.
- Soporte multilingüe en ocho idiomas (ar, de, en, es, fr, hi, ru, zh), incluyendo etiquetas en inglés aplicadas a textos en otros idiomas.
- Clasificación de temas, intenciones, sentimiento o categorías sin reentrenamiento.
- Ejecución en CPU sin GPU y sin PyTorch (onnxruntime puro) o vía transformers.js en navegador/Node.
- Integrable con transformadores de la librería transformers.js y con Optimum ONNX.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutado de tickets de soporte en una web sin GPU: el modelo clasifica cada correo entrante en categorías como "facturación", "envío", "cuenta" o "producto" en ocho idiomas, usando etiquetas que se cambian sin reentrenar.
- Moderación de comentarios en foros multilingües: clasificación en "spam", "insulto", "off-topic" y "ok" ejecutada en el servidor con onnxruntime en CPU, con coste mínimo.
- Clasificación en el navegador con transformers.js: la app cliente puede analizar textos pegados por el usuario sin enviar datos a servidor, usando el modelo int8 de 444 MB con cache en browser.
- Análisis de reseñas de producto para extraer el tema dominante ("calidad", "precio", "envío", "servicio") en español, inglés, francés y alemán en un pipeline batch offline.
- Etiquetado semi-automático de datasets para arrancar un clasificador supervisado: el modelo propone etiquetas zeroshot que luego un humano valida, acelerando el primer prototipo.
- Detección de intención en chatbots ligeros de bajo presupuesto: clasificación de la consulta del usuario en un conjunto pequeño de intenciones antes de derivar a una FAQ o a un flujo específico.
- Clasificación de titulares de noticias por tema (ciencia, deporte, política, salud) en un agregador RSS que procesa feeds en múltiples idiomas en una sola máquina CPU.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 504 frases con 7 temas (science/technology, travel, politics, sports, health, entertainment y geography) en 8 idiomas.

| Modelo | Acierto de tema | Velocidad CPU | Tamano |
|---|---|---|---|
| Este modelo (int8 ONNX) | 61,0 % | 1,7x | 444 MB |
| Int8 del repo original | 33,4 % | 1,8x | 339 MB |
| Original (PyTorch) | 61,4 % | 1,0x | 558 MB (ONNX 1.116 MB) |
| HikmaAI/hikmaai-mdeberta-v3-base-xnli-multilingual | No disponible en detalle; el autor indica que la diferencia puede ser casual | No disponible | 339 MB |

La velocidad se midió con frases sueltas y 7 etiquetas sobre 12 hilos de un AMD Threadripper PRO 9975WX. No hay benchmarks estándar publicados (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, es un modelo ONNX para CPU; en memoria RAM el fichero ocupa 444 MB más overhead de tokenizer y buffers.
- GPU: no requiere GPU. Opcionalmente puede ejecutarse con ONNX Runtime sobre CUDA/ROCm, pero no es su objetivo.
- Cabe en cualquier portátil o incluso Raspberry Pi con más de 1 GB de RAM.
- Despliegue: onnxruntime (CPUExecutionProvider), transformers.js (dtype q8), Optimum ONNX (`ORTModelForSequenceClassification`), o vía pipeline de transformers.js.
- Latencia: el autor reporta 1,7x respecto al PyTorch original, con la salvedad de que el ONNX completo es casi tan rápido y que la ganancia "es el tamaño, no la velocidad".
- Nota: el coste crece linealmente con el número de etiquetas, porque cada etiqueta implica una pasada completa del texto.

## Comparativa con modelos similares

| Modelo | Tamano | Acierto (test autor) | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8 | 444 MB | 61,0 % | 8 idiomas | MIT | ONNX int8 |
| MoritzLaurer/mDeBERTa-v3-base-mnli-xnli | 558 MB (PyTorch) / 1.116 MB (ONNX) | 61,4 % | 8 idiomas | MIT | Safetensors / ONNX |
| Int8 del repo original | 339 MB | 33,4 % | 8 idiomas | MIT | ONNX int8 |
| HikmaAI/hikmaai-mdeberta-v3-base-xnli-multilingual | 339 MB | Calidad similar (según autor) | Multilingüe | No disponible | No disponible |

## Limitaciones y advertencias

- La precisión absoluta es limitada: el modelo acierta el tema en el 61,4 % de las frases del propio test del autor original. Es un punto de partida, no un clasificador definitivo; conviene validarlo con textos y etiquetas propios.
- El coste de inferencia escala con el número de etiquetas, porque cada una requiere una pasada completa del texto por el encoder.
- Truncado a 512 tokens: cualquier texto más largo pierde la parte final sin aviso.
- Calidad evaluada solo con frases sueltas y cortas; el comportamiento en documentos largos no ha sido testado por el autor.
- Riesgo de alucinación: como clasificador, puede asignar etiquetas incorrectas con confianza, especialmente cuando ninguna etiqueta encaja con el texto.
- Idiomas fuera de los ocho listados (ar, de, en, es, fr, hi, ru, zh) tendrán degradación sin garantías.
- Repositorio muy reciente y poco validado (62 descargas, 1 like a fecha de la ficha). Es un modelo derivado, no oficial, del checkpoint de MoritzLaurer.
- Licencia MIT y uso comercial permitido, sin restricciones adicionales detectadas. Aun así, la responsabilidad sobre el uso algorítmico en producción recae en el integrador.
- La diferencia de calidad entre este modelo y el de HikmaAI (339 MB) se considera dentro del margen de error según el autor; conviene evaluarlo en el caso de uso concreto antes de elegir uno u otro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/claaat/label-demo
- Ficheros ONNX del modelo original: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli/tree/main/onnx
- Alternativa HikmaAI: https://huggingface.co/HikmaAI/hikmaai-mdeberta-v3-base-xnli-multilingual
- Evaluación detallada: https://huggingface.co/claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8/blob/main/EVALUATION.md
