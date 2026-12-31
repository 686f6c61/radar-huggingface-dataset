# alperunlu/Siyakat-OCR-8B-Tahrir

## Resumen

Siyakat-OCR-8B-Tahrir es un modelo de vision-lenguaje (VLM) especializado en la transcripcion de registros otomanos de *Siyakat* procedentes de los libros de *Tapu Tahrir* (catastrales y fiscales) de los siglos XV y XVI, convirtiendo directamente la escritura historica en turco latinizado. Lo desarrolla el usuario alperunlu y parte de un ajuste fino de `Qwen/Qwen3-VL-8B-Instruct`, lo que le dota de la arquitectura multimodal de su modelo base.

El modelo resuelve un problema muy concreto de las humanidades digitales: la lectura y transcripcion de documentos otomanos paleograficos con cifras y anotaciones fiscales de Siyakat, una tarea en la que los modelos genericos de OCR fallan de forma severa (el Qwen3-VL-8B base obtiene un CER del 147,48% en el conjunto de evaluacion del autor). Siyakat-OCR-8B-Tahrir reduce ese CER al 29,09% en las 100 muestras evaluadas, aunque sigue lejos de ser una solucion de precision plena.

Su relevancia actual radica en que ofrece un punto de partida ajustado al dominio, ejecutable en local y con licencia Apache 2.0, orientado a investigadores que trabajan con revision humana en el bucle y a desarrolladores de ML que quieran continuar el entrenamiento (GRPO/RL, mineria de ejemplos dificiles, TTA/MBR selectivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (`qwen3_vl`, transformer multimodal) |
| Parametros totales | 8.767.123.696 (8,77 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | Turco (tr) y otomano (ota) segun la model card; no disponibles en metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal `qwen3_vl` de `Qwen/Qwen3-VL-8B-Instruct`, con 8,77 mil millones de parametros y capacidad de entrada imagen-texto y salida de texto. Sobre esa base, el autor ha realizado un ajuste fino de dominio para transcribir entradas Siyakat de registros Tapu Tahrir del siglo XV y XVI a turco latinizado.

La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Si se menciona que el modelo se plantea como base para post-entrenamiento GRPO/RL, mineria de ejemplos dificiles, TTA/MBR selectivo, mezcla de datasets y normalizacion paleografica, y se detalla que la evaluacion usa una unica tuberia de normalizacion (plegado de circunflejos, eliminacion de separadores de miles y normalizacion de espacios en una linea). No se han documentado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Transcripcion OCR de documentos historicos otomanos en escritura Siyakat dentro de registros Tapu Tahrir de los siglos XV y XVI.
- Conversion directa de la imagen del folio a turco latinizado, incluyendo nombres de personas, hogares, tierras, encabezados de aldea y anotaciones fiscales.
- Manejo de categorias especificas: persona/hogar/tierra, impuestos/numeros y encabezado/aldea, segun la evaluacion del autor.
- Interaccion conversacional multimodal (entrada imagen-texto, salida texto) heredada de Qwen3-VL.
- Capacidad multilingue limitada al ambito turco/otomano; no se detallan capacidades multilingues generales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modelo se presenta como asistente de borrador y pre-lectura, no como agente autonomo.
- Capacidades especiales: no se documentan modos de pensamiento (etiquetas think), vision avanzada ni audio en la model card.

## Casos de uso

- Pre-lectura de manuscritos en archivos historicos: el investigador carga una imagen de folio Tapu Tahrir y obtiene un borrador latinizado que despues coteja linea por linea contra el original, reduciendo el tiempo de transcripcion manual inicial.
- Genealogia y estudios familiares otomanos: el modelo transcribe nombres de personas y hogares (por ejemplo, patrones del tipo "veled-i" o "birader-i"), utiles para reconstruir arboles familiares en registros censales del siglo XV-XVI.
- Analisis fiscal historico: la transcripcion de anotaciones de impuestos y numerales (por ejemplo, "Resm-i ağnam", "Hasıl-ı divani") permite construir series cuantitativas preliminares para estudios economicos, siempre con verificacion manual.
- Humanidades digitales y corpus historicos: generacion de transcripciones preliminares para indexacion y busqueda en repositorios de documentos otomanos, con marcado de incertidumbre por parte del investigador.
- Base para post-entrenamiento: equipos de ML pueden usar Siyakat-OCR-8B-Tahrir como punto de partida para GRPO/RL, mineria de ejemplos dificiles o normalizacion paleografica en un dataset propio.
- Evaluacion comparativa de OCR historico: servir de referencia en pipelines de evaluacion con metricas CER/WER normalizadas, comparando contra modelos genericos o propietarios.
- Asistente de investigacion en local: al ser un modelo de 8,77 B con licencia Apache 2.0, puede desplegarse en estaciones de trabajo de investigadores que necesiten procesar documentos sin enviar imagenes a servicios externos.

## Benchmarks y rendimiento

La model card publica resultados en un conjunto `eval_set_100` de 100 bloques, con CER y WER normalizados (menor es mejor). La marca ★ indica el CER normalizado mas bajo de la categoria.

| Categoria | N | Siyakat-OCR-8B-Tahrir | Siyakat-OCR-4B-Tahrir | Qwen3-VL-8B Base | Gemini Neon | GPT Astra 6.2 |
|---|---:|---:|---:|---:|---:|---:|
| Person / Household / Land | 52 | 21,22% ★ / 35,0% | 53,62% / 72,0% | 119,26% / 137,6% | 34,95% / 52,1% | 71,52% / 88,3% |
| Tax / Numerals | 33 | 35,21% / 58,5% | 46,52% / 64,4% | 196,54% / 197,2% | 29,90% ★ / 59,5% | 86,61% / 96,7% |
| Heading / Village | 13 | 37,71% / 58,6% | 56,26% / 82,3% | 142,58% / 208,3% | 33,90% ★ / 54,4% | 72,42% / 92,6% |
| Total (100 bloques) | 100 | 29,09% ★ / 47,6% | 52,17% / 71,9% | 147,48% / 166,4% | 33,32% / 55,2% | 76,99% / 92,5% |

La comparativa muestra que el ajuste fino mejora sustancialmente al Qwen3-VL-8B base y que el 8B supera al 4B en todas las categorias. Frente a modelos propietarios, el 8B lidera en la categoria Person/Household/Land y en el total, pero Gemini Neon obtiene mejor CER en Tax/Numerals y Heading/Village.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo denso de 8,77 B en fp16/bf16, el peso de los parametros ronda unos 17,5 GB, coherente con el tamano del repositorio (17,5 GB); en cuantizaciones de 8 bits o 4 bits el requisito seria menor, pero el autor no publica cifras.
- GPU recomendadas: no disponibles de forma especifica. Por tamano, encaja en GPU de centro de datos (A100, H100) sin problema y en GPU de consumo de gama alta con memoria suficiente (por ejemplo, RTX 4090) si se usan cuantizaciones adecuadas, aunque el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado en la documentacion disponible; depende de la cuantizacion y de la longitud del contexto vision.
- Opciones de despliegue: el modelo se distribuye con libreria `transformers` y pipeline `image-text-to-text`; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otras opciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER total (eval_set_100) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Siyakat-OCR-8B-Tahrir | 8,77 B | No disponible | 29,09% | Apache 2.0 | Hugging Face |
| Siyakat-OCR-4B-Tahrir | No disponible (variante 4B) | No disponible | 52,17% | No disponible | Comparado en la model card |
| Qwen3-VL-8B-Instruct (base) | Familia 8B | No disponible | 147,48% | Apache 2.0 | Hugging Face |
| Gemini Neon (propietario) | No disponible | No disponible | 33,32% | Propietaria | Servicio comercial |
| GPT Astra 6.2 (propietario) | No disponible | No disponible | 76,99% | Propietaria | Servicio comercial |

## Limitaciones y advertencias

- No es un modelo OCR universal para todos los archivos otomanos: esta entrenado principalmente con registros Tapu Tahrir de los siglos XV y XVI.
- No apto para publicacion cero-tactil: el autor advierte de que no debe usarse para publicar, citar o indexar salidas sin verificacion linea por linea contra el manuscrito original.
- Riesgo de alucinacion: en los ejemplos de la model card aparecen confusiones en nombres propios, cifras y encabezados de aldea; por ejemplo, "İsa veled-i İlbey" se transcribe como "İsa veled-i İlyas" y "Resm-i ağnam 1300" como "Resm-i ganem 130".
- CER total del 29,09%: la tasa de error sigue siendo alta para uso automatico en produccion y exige revision humana.
- Limitaciones de idioma: el alcance se limita al turco otomano de Siyakat y al turco latinizado; no se documentan capacidades en otros idiomas.
- Contexto: no se especifica la longitud de contexto soportada, lo que supone una incertidumbre para documentos de varias paginas.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero el autor no ofrece garantias sobre la exactitud de las transcripciones.
- Cualquier uso en flujos de investigacion debe documentar la tasa de error observada en el corpus concreto y los criterios de verificacion manual aplicados.

## Enlaces

- Hugging Face: https://huggingface.co/alperunlu/Siyakat-OCR-8B-Tahrir
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
