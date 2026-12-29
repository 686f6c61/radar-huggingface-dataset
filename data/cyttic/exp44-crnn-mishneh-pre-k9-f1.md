# cyttic/exp44-crnn-mishneh-pre-k9-f1

## Resumen

exp44-crnn-mishneh-pre-k9-f1 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *Handwritten Text Recognition*) basado en una arquitectura CRNN (*Convolutional Recurrent Neural Network*) con decodificación CTC. Lo publica el usuario cyttic en Hugging Face como parte del experimento exp44, que evalúa un método de entrenamiento con páginas sin etiquetar sobre el manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardí).

El modelo contiene 5.329.926 parámetros y se ha entrenado desde cero (sin preentrenamiento) sobre 50.000 líneas sintéticas generadas localmente (`mt_glyph_d_f1_50k`), con semilla 42 y *fold* 1. Su función es transcribir líneas de texto hebreo manuscrito a caracteres, sirviendo como referencia *baseline* dentro de un estudio comparativo de variantes (la nomenclatura `pre-k9` sugiere una configuración previa a una iteración `k9`, aunque el detalle no está documentado en la model card).

El modelo es relevante como punto de partida reproducible para investigación en HTR de hebreo histórico: el autor reporta sobre páginas de desarrollo (2 páginas, 152 líneas, decodificación *greedy*) un CER de 0,2846 y un WER de 0,9013. Es un modelo experimental de bajo perfil (0 descargas, 0 *likes* en el momento de la consulta) y no está pensado para transcripción de producción sin ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card (el manuscrito de entrenamiento es en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN clásico para HTR: una pila de capas convolucionales extrae características de la imagen de la línea de texto y una capa recurrente modela la secuencia, con salida CTC para alinear la secuencia de caracteres sin segmentación previa. No se documenta el detalle de capas, canales ni unidades recurrentes en la información disponible.

El entrenamiento parte de cero (*pretrain from scratch*) con 50.000 líneas sintéticas del conjunto local `mt_glyph_d_f1_50k`, generadas a partir de glifos del manuscrito objetivo. Se trata del *fold* 1 con semilla 42, dentro de la variante `d_f1_pre_s42` del experimento exp44. No se indican volúmenes de cómputo, número de épocas, ni si hubo aumentos de datos adicionales.

## Capacidades

- Transcripción de líneas de texto manuscrito en escritura hebrea sefardí (siglo XV).
- Reconocimiento caracter a caracter mediante CTC sin segmentación previa.
- Entrenamiento con dato sintético generado a partir de glifos del propio manuscrito, lo que permite adaptarse a un estilo de mano concreto.
- Evaluación métrica con CER y WER sobre páginas de desarrollo.
- Capacidad de servir como *baseline* reproducible (semilla y *fold* fijados) para comparar variantes de entrenamiento.
- No hay constancia de capacidades de visión general, tool calling, agentes, razonamiento multilingüe ni modo *thinking*.

## Casos de uso

- Investigación en HTR hebreo histórico: usar el modelo como línea base en experimentos de reconocimiento de manuscritos sefardíes, replicando la configuración `d_f1_pre_s42` y comparando variantes con el mismo *split*.
- Transcripción asistida de manuscritos de la British Library: el modelo puede producir una transcripción inicial (aunque ruidosa) de líneas de Or. 10037 que después un paleógrafo revisa manualmente.
- Generación de datos sintéticos y validación del método: el conjunto de entrenamiento sintético (`mt_glyph_d_f1_50k`) permite validar cómo de bien generaliza el modelo a texto real con un CER de ~0,28.
- Integración en *pipelines* de evaluación de herramientas HTR: sirve para probar métricas de CER/WER con una referencia pública y reproducible.
- Educación y formación: material de partida para enseñanza de arquitecturas CRNN-CTC aplicadas a alfabetos no latinos.
- Prototipo de catalogación digital: detección de palabras clave o nombres propios sobre transcripciones preliminares, siempre que se tolere una tasa de error alta (WER > 0,9).

## Benchmarks y rendimiento

Sólo se reportan métricas sobre páginas de desarrollo (2 páginas, 152 líneas, decodificación *greedy*):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0.2846 |
| WER (word error rate) | 0.9013 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de HTR y no de un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (5,3 M de parámetros); el cuello de botella real es la longitud de la línea de imagen, no el tamaño de los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; CPU es viable para inferencia por lotes pequeños.
- Cabe en GPU *consumer* (GTX/RTX, incluso integradas modernas) y en Raspberry Pi para inferencias puntuales.
- Opciones de despliegue: PyTorch (carga directa con `safetensors`) y cualquier *runtime* compatible con el código del repositorio; no está confirmado soporte en llama.cpp, Ollama, vLLM ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / foco | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-k9-f1 | CRNN-CTC para HTR hebreo | 5,3 M | OCR de líneas manuscritas | CER 0,2846 / WER 0,9013 | MIT |
| Kraken (Hidalgo et al.) | HTR basado en RNN/BLSTM | no disponible | HTR multilingüe histórico | no disponible | Apache 2.0 |
| Nodo / eScriptorium (Archetype) | Segmentación + HTR | no disponible | HTR para lenguas históricas | no disponible | no disponible |
| TrOCR (Microsoft, fine-tuning) | Transformer encoder-decoder para OCR | 334 M (base) | OCR manuscrito e impreso | no disponible | MIT (base) |

Los datos de los modelos comparables no provienen de la información proporcionada para esta ficha y deberían verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Modelo experimental (exp44): el WER de 0,90 indica que más del 90% de las palabras transcritas contienen un error; no es apto para transcripción directa sin corrección humana.
- Entrenado únicamente sobre un estilo de mano (Mishneh Torah, Or. 10037) y glifos sintéticos derivados de él; no se espera generalización a otros manuscritos o impresos sin reentrenar.
- Evaluación sobre sólo 2 páginas (152 líneas): los valores de CER/WER tienen alta varianza y no son fiables como estimación global.
- La model card no publica los datos de entrenamiento ni las páginas de test por motivos de colaboración con las instituciones; la reproducibilidad de la evaluación es limitada.
- El corpus de transcripciones (HTR Winter School 2025) está bajo CC BY-SA 4.0, por lo que cualquier derivado que se publique debe mantener esa licencia; la licencia del modelo es MIT, pero la licencia del dato fuente debe respetarse.
- No hay información sobre sesgos ni sobre otros idiomas; el modelo sólo se ha validado en hebreo histórico.
- El contenido de las imágenes fuente pertenece a la British Library / National Library of Israel (proyecto Ktiv); las restricciones de uso de esas imágenes no están cubiertas por la licencia MIT del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f1
- Repositorio de transcripciones (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Manuscrito digitalizado: British Library, Or. 10037 (accesible vía el proyecto Ktiv de la National Library of Israel; el enlace directo no se proporciona en la model card).
