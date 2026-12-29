# cyttic/exp44-crnn-mishneh-pre-k9-f0-seed44

## Resumen

`exp44-crnn-mishneh-pre-k9-f0-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en inglés) publicado por el usuario `cyttic` en Hugging Face dentro de una serie de experimentos denominada `exp44`. Se trata de un lector basado en una arquitectura CRNN (red convolucional recurrente) con cabecera CTC, entrenado desde cero sobre 50.000 líneas sintéticas para leer textos en escritura hebrea sefardí.

El modelo se enmarca en el test de "páginas sin etiquetar" sobre un segundo manuscrito: la *Mishneh Torah* conservada en la British Library con signatura Or. 10037 (siglo XV, escritura sefardí). El repositorio no publica las imágenes originales ni los conjuntos sintéticos de entrenamiento, solo los pesos en formato safetensors bajo licencia MIT.

Su relevancia es acotada pero técnica: representa una ejecución reproducible (semilla 44, fold 0, preentrenamiento desde cero) dentro de un protocolo experimental de HTR hebreo impulsado por transcripciones del HTR Winter School 2025 (grupo de hebreo dirigido por Bianca Plattner). El rendimiento reportado en las dos páginas de desarrollo es modesto: CER de 0,2796 y WER de 0,9177 en decodificación voraz (greedy), lo que lo sitúa como un punto de referencia experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors) |
| Idiomas soportados | no disponible; el manuscrito objetivo está en hebreo (escritura sefardí) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN con decodificación CTC: extracción de características mediante convoluciones sobre la imagen de línea, modelado secuencial mediante capas recurrentes y predicción a nivel de carácter mediante Connectionist Temporal Classification. La variante concreta de las capas recurrentes (LSTM, GRU u otra), el número de capas y la configuración de la cabeza CTC no se detallan en la información disponible.

El entrenamiento se realizó desde cero (pretrain from scratch) sobre 50.000 líneas sintéticas generadas localmente en el conjunto `mt_glyph_d_f0_50k`, con semilla 44 y fold 0. No se indica en la información disponible si hubo ajuste fino posterior con datos reales, aumento de datos, ajuste de hiperparámetros ni estrategias de regularización. El objetivo experimental es evaluar el método de páginas sin etiquetar sobre un segundo manuscrito, aplicando el modelo entrenado con datos sintéticos a imágenes reales de la *Mishneh Torah*.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de escritura hebrea sefardí.
- Decodificación CTC a nivel de carácter, transcrita a secuencia de caracteres.
- Evaluación cuantitativa mediante CER (tasa de error de caracteres) y WER (tasa de error de palabras).
- Entrenamiento reproducible documentado por semilla y fold (seed 44, fold 0).
- No se documentan capacidades de generación libre de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de pensamiento (thinking mode). El modelo es un lector de líneas, no un modelo conversacional.

## Casos de uso

- Transcripción de líneas de manuscritos hebreos medievales: el modelo puede procesar imágenes de línea segmentadas del manuscrito Or. 10037 y producir transcripciones preliminares con un CER de referencia de ~0,28, útiles como borrador para revisión humana.
- Generación de datos de entrenamiento asistida: las transcripciones del modelo pueden usarse como pseudoetiquetas para reentrenar o aumentar el conjunto sintético en un ciclo iterativo de autoentrenamiento.
- Investigación en HTR de bajo recurso: sirve como línea base reproducible para comparar experimentos de entrenamiento con datos sintéticos frente a datos reales en escritura hebrea sefardí.
- Evaluación de pipelines de segmentación de líneas: al operar por líneas, el modelo permite medir de forma aislada el impacto de la calidad de la segmentación en el CER final.
- Experimentos de transferencia entre manuscritos: el método de "páginas sin etiquetar" puede replicarse sobre otros manuscritos hebreos para estudiar la generalización del preentrenamiento sintético.
- Validación académica de protocolos: encaja en estudios comparativos de HTR (por ejemplo, escuelas de invierno y grupos de investigación en humanidades digitales) que necesitan resultados con semilla y fold explícitos.

## Benchmarks y rendimiento

Únicos datos disponibles (dos páginas de desarrollo, 152 líneas, decodificación voraz):

| Conjunto | Páginas | Líneas | CER | WER |
|---|---|---|---|---|
| Desarrollo (Mishneh Torah, Or. 10037) | 2 | 152 | 0,2796 | 0,9177 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval, GSM8K) en la información disponible, ni comparativas con otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5.329.926 parámetros y pesos en `float32`, el modelo ocuparía aproximadamente 21 MB en memoria, lo que sugiere que cabría en prácticamente cualquier GPU; sin embargo, este cálculo no está documentado por el autor y debe verificarse.
- GPU recomendadas: no disponibles.
- Cabida en GPU de consumo: no disponible como dato del autor; el tamaño de parámetros es compatible con GPU de gama baja, pero el modelo no está probado ni documentado en ese contexto.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama, TGI ni similares; el formato safetensors no es directamente compatible con herramientas de inferencia LLM estándar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables de HTR hebreo ni a variantes de la propia serie `exp44`.

## Limitaciones y advertencias

- El rendimiento reportado es bajo: CER de 0,2796 y WER de 0,9177 en 152 líneas de desarrollo, insuficiente para transcripción automática sin revisión humana.
- La evaluación se limita a dos páginas de un único manuscrito; no hay datos de validación o test independientes que confirmen generalización.
- Entrenamiento únicamente sobre datos sintéticos propios; el conjunto `mt_glyph_d_f0_50k` no está publicado, lo que impide reproducir el entrenamiento íntegramente.
- Las imágenes del manuscrito pertenecen a la British Library y al proyecto Ktiv de la National Library of Israel; su uso está sujeto a las condiciones de esas instituciones.
- Las transcripciones de referencia provienen del HTR Winter School 2025 bajo licencia CC BY-SA 4.0; su reutilización debe respetar esa licencia.
- La licencia MIT cubre los pesos del modelo, pero no exime de cumplir las licencias y condiciones de las fuentes de datos originales.
- No hay información sobre sesgos, comportamiento en otros idiomas ni robustez frente a variaciones de escritura.
- El modelo no es un LLM: no soporta instrucciones en lenguaje natural ni generación condicionada a prompts de texto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f0-seed44
- Transcripciones del HTR Winter School 2025, grupo de hebreo: https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (National Library of Israel): no disponible
- Manuscrito Mishneh Torah, Or. 10037 (British Library): no disponible
