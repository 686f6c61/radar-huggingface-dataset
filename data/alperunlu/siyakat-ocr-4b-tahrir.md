# alperunlu/Siyakat-OCR-4B-Tahrir

## Resumen

Siyakat-OCR-4B-Tahrir es un modelo de vision-lenguaje ajustado a partir de Qwen/Qwen3-VL-8B-Instruct por el desarrollador alperunlu, especializado en la transcripcion de anotaciones otomanas en escritura Siyakat procedentes de registros cadastrales y fiscales *Tapu Tahrir* de los siglos XV y XVI. El modelo transforma imagen de folio manuscrito en texto directamente en turco latinizado, lo que evita el paso intermedio de transcribir a alfabeto arabe otomano.

El problema que aborda es el de la lectura paleografica de documentacion fiscal otomana: la escritura Siyakat emplea disposiciones y abreviaturas cifradas poco legibles para modelos OCR generalistas, que producen tasas de error de caracter (CER) muy elevadas en este dominio. Aunque el ID del repositorio indica "4B", los metadatos del Hub registran 8.767.123.696 parametros de pesos completos y la model card describe el entrenamiento sobre Qwen3-VL-8B-Instruct, por lo que existe una discrepancia entre el nombre del repositorio y el tamano real del checkpoint.

Su relevancia actual radica en que esta orientado a humanistas digitales, genealogistas y desarrolladores de ML que necesitan un asistente de prelectura ejecutable en local, seguido de cotejo manual contra el folio original, o bien un punto de partida ya adaptado al dominio para post-entrenamiento con GRPO/RL y mineria de ejemplos dificiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL, `model_type: qwen3_vl`); parametros internos de atencion no disponibles |
| Parametros totales | 8.767.123.696 (metadatos del Hub); el nombre del repositorio indica "4B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en precision completa (17,5 GB) |
| Idiomas soportados | turco (`tr`) y turco otomano (`ota`) segun las etiquetas de idioma de la model card; el campo `language` del Hub figura como no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tarea / pipeline | `image-text-to-text` |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Fecha de creacion / actualizacion | 2026-12-27 / 2026-12-30 |
| Metricas declaradas | CER y WER |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen/Qwen3-VL-8B-Instruct, un modelo vision-lenguaje de la familia Qwen3-VL con `model_type` `qwen3_vl`, orientado a entrada imagen-texto y salida de texto. No se detalla en la informacion disponible la configuracion interna de la torre de vision, el numero de capas, la dimension oculta ni la ventana de contexto maxima.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el entrenamiento se centra en registros *Tapu Tahrir* de los siglos XV y XVI, con evaluacion sobre un conjunto de 100 bloques denominado `eval_set_100`, y menciona como lineas de trabajo futuras o recomendadas para terceros el post-entrenamiento con GRPO/RL, la mineria de ejemplos dificiles, el TTA/MBR selectivo, la mezcla de datasets y la normalizacion paleografica. Toda la evaluacion se calcula con una pipeline de normalizacion comun: plegado de circunflejos, eliminacion de separadores de miles y normalizacion de espacios a una sola linea.

## Capacidades

- Transcripcion de imagen de documento manuscrito a texto en turco latinizado (OCR de dominio especifico sobre Siyakat y registros Tahrir).
- Conversion directa de grafia otomana Siyakat a transliteracion/transcripcion latina, sin paso intermedio por alfabeto arabe.
- Salida conversacional: la model card etiqueta el modelo como `conversational`, por lo que admite interaccion por turnos en formato imagen-texto a texto.
- Manejo de las tres categorias de contenido presentes en la evaluacion: personas/hogares/tierras, impuestos y numerales, y encabezados/villas.
- Procesamiento de cifras y expresiones fiscales otomanas (por ejemplo, "Öşr-i hınta", "Resm-i çift", "Hasıl-ı divani" con cantidades numericas).
- Soporte para investigadores en bucle humano (human-in-the-loop) como asistente de borrador y prelectura.
- Punto de partida para desarrolladores de ML que quieran aplicar post-entrenamiento RL (GRPO), mineria de casos dificiles o normalizacion paleografica.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio o modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Transcripcion asistida de registros Tapu Tahrir para archivos y bibliotecas: digitalizacion de folios de los siglos XV y XVI con generacion de un borrador en turco latinizado que el paleografo revisa linea por linea contra el original. Es adecuado porque el modelo esta ajustado especificamente al vocabulario fiscal y onomastico de estos registros.
- Investigacion genealogica y de historia local: extraccion de nombres de personas, relaciones de parentesco ("veled-i", "birader-i") y categorias de hogar ("Caba", "Çift", "Bennak") para construir bases de datos prosopograficas, siempre con verificacion manual posterior.
- Analisis fiscal y demografico historico: reconocimiento de partidas de impuestos y numerales ("Resm-i ağnam 1300", "Resm-i çift 147", "Cizye 364") para cuantificar cargas fiscales por villa y periodo.
- Indexacion y busqueda en corpus de humanidades digitales: uso del modelo como generador de transcripciones iniciales sobre las que aplicar busqueda por palabras clave, con una etapa de validacion para evitar publicar salidas sin revisar.
- Punto de partida para post-entrenamiento: equipos de ML que necesiten un checkpoint ya adaptado al dominio Siyakat para aplicar GRPO/RL, TTA/MBR selectivo o mezcla de datasets, reduciendo el coste frente a partir de Qwen3-VL-8B-Instruct sin ajustar.
- Mineria de casos dificiles y evaluacion comparativa: generacion de candidatos de transcripcion sobre folios no vistos para localizar lineas con CER alto y priorizar la revision humana o la ampliacion del dataset de entrenamiento.
- Normalizacion paleografica y comparacion de variantes: uso del modelo junto con una pipeline de normalizacion (plegado de circunflejos, eliminacion de separadores de miles) para homogeneizar variantes ortograficas de un mismo termino fiscal entre folios.

## Benchmarks y rendimiento

Los resultados disponibles corresponden al conjunto `eval_set_100` (100 bloques) con normalizacion comun, medidos en CER / WER (menor es mejor). La model card no publica resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros); unicamente CER y WER de dominio.

| Categoria | N | Siyakat-OCR-8B-Tahrir | Siyakat-OCR-4B-Tahrir | Qwen3-VL-8B Base | Gemini Neon | GPT Astra 6.2 |
|---|---:|---:|---:|---:|---:|---:|
| Persona / hogar / tierra | 52 | 21,22 % / 35,0 % | 53,62 % / 72,0 % | 119,26 % / 137,6 % | 34,95 % / 52,1 % | 71,52 % / 88,3 % |
| Impuestos / numerales | 33 | 35,21 % / 58,5 % | 46,52 % / 64,4 % | 196,54 % / 197,2 % | 29,90 % / 59,5 % | 86,61 % / 96,7 % |
| Encabezado / villa | 13 | 37,71 % / 58,6 % | 56,26 % / 82,3 % | 142,58 % / 208,3 % | 33,90 % / 54,4 % | 72,42 % / 92,6 % |
| Total (100 bloques) | 100 | 29,09 % / 47,6 % | 52,17 % / 71,9 % | 147,48 % / 166,4 % | 33,32 % / 55,2 % | 76,99 % / 92,5 % |

Observaciones sobre la tabla: la marca ★ de la model card indica el CER normalizado mas bajo de cada fila. En la tabla se publica el resultado de la fila "Siyakat-OCR-4B-Tahrir" (52,17 % CER / 71,9 % WER global), que es el checkpoint hermano de menor tamano y no el de 8B. El mejor resultado global por CER lo obtiene Siyakat-OCR-8B-Tahrir (29,09 %), seguido de cerca por Gemini Neon (33,32 %); en las categorias de impuestos y encabezados, Gemini Neon obtiene el mejor CER (29,90 % y 33,90 % respectivamente). El modelo base Qwen3-VL-8B-Instruct sin ajustar rinde muy por detras en el dominio (147,48 % CER global), lo que confirma que la adaptacion al dominio es el factor determinante.

Comparativa por bloques individuales (extracto de la model card, conjunto Kayseri p124, 1484):

| # | Referencia (ground truth) | Siyakat-OCR-8B-Tahrir | Gemini Neon | GPT Astra 6.2 |
|---:|---|---|---|---|
| 001 | İsa veled-i İlbey | 17,6 % | 17,6 % | 17,6 % |
| 003 | Öşr-i hınta 10 müdden 700 | 12,0 % | 84,0 % | 24,0 % |
| 004 | Resm-i ağnam 1300 | 23,5 % | 5,9 % | 0,0 % |
| 011 | Resm-i çift 147 | 0,0 % | 20,0 % | 20,0 % |
| 012 | Asiyab-ı baban Fi sene 120 | 11,5 % | 34,6 % | 73,1 % |

En estos bloques se aprecia que el modelo ajustado obtiene CER muy bajos en partidas de impuestos y numerales (0,0 % en "Resm-i çift 147"), mientras que modelos generalistas con mas capacidad eliminan o sustituyen cifras con mayor frecuencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican mediciones. Para un checkpoint de 8.767.123.696 parametros, una estimacion habitual seria de aproximadamente 17,5 GB en BF16/FP16 (que coincide con el tamano del repo), alrededor de 9 GB en cuantizacion de 8 bits y unos 5 GB en cuantizacion de 4 bits, mas el sobrecoste de la torre de vision y del cache KV, que depende de la longitud de imagen y de contexto no especificada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por volumen de parametros, el despliegue en BF16 requiere GPUs de 24 GB o mas (por ejemplo, clase RTX 4090, A10, L4 con cuantizacion o A100/H100 para mayor concurrencia).
- Compatibilidad con GPU de consumo: previsiblemente viable en GPUs de 24 GB con cuantizacion de 8 o 4 bits; la model card no incluye confirmacion ni pruebas.
- Opciones de despliegue: `transformers` (libreria declarada) y `endpoints_compatible` (etiqueta del Hub, compatible con endpoints gestionados). No se documenta soporte verificado para vLLM, llama.cpp, Ollama o TGI; al ser un modelo `qwen3_vl` de entrada imagen, llama.cpp y Ollama requeririan soporte especifico de la arquitectura Qwen3-VL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER global (eval_set_100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Siyakat-OCR-8B-Tahrir | 8,77 B (metadatos) | no disponible | 29,09 % | apache-2.0 | Hugging Face, pesos safetensors |
| Siyakat-OCR-4B-Tahrir | no disponible | no disponible | 52,17 % | apache-2.0 | checkpoint hermano de menor tamano en el mismo proyecto |
| Qwen3-VL-8B-Instruct (base) | 8 B segun el nombre | no disponible | 147,48 % | no disponible en esta ficha | Hugging Face, modelo base publico |
| Gemini Neon | no disponible | no disponible | 33,32 % | no disponible | servicio gestionado |
| GPT Astra 6.2 | no disponible | no disponible | 76,99 % | no disponible | servicio gestionado |

Comparativa por categoria: el checkpoint de 8B supera a Gemini Neon en la categoria de personas/hogares/tierras (21,22 % frente a 34,95 % CER), mientras que Gemini Neon lidera en impuestos/numerales (29,90 % frente a 35,21 %) y encabezados/villas (33,90 % frente a 37,71 %). Frente al modelo base Qwen3-VL-8B-Instruct, el ajuste reduce el CER global de 147,48 % a 29,09 %, una mejora de mas de cuatro veces. No hay datos de otros modelos OCR especificos de Siyakat en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo OCR universal para archivos otomanos: esta entrenado principalmente sobre registros *Tapu Tahrir* de los siglos XV y XVI, por lo que el rendimiento fuera de ese genero y periodo no esta garantizado.
- El autor desaconseja explicitamente su uso para publicacion, cita o indexacion sin verificacion linea por linea contra el manuscrito original ("zero-touch publishing" no recomendado).
- Cer global alto en categorias de encabezados/villas e impuestos/numerales (37,71 % y 35,21 % de CER normalizado respectivamente), con errores frecuentes en cifras y nombres propios que pueden alterar el significado fiscal de una entrada.
- Riesgo de alucinacion en cifras y nombres: los ejemplos de la evaluacion muestran sustituciones de numerales (por ejemplo, "130" en lugar de "1300") y de nombres de persona o de villa.
- Discrepancia entre el nombre del repositorio ("4B") y el numero de parametros registrado en el Hub (8.767.123.696): conviene verificar el tamano real antes de planificar los requisitos de hardware.
- Licencia apache-2.0: permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia; no se documentan restricciones adicionales de uso en la model card.
- Idiomas limitados a turco y otomano segun las etiquetas de la model card; no se declara soporte de otros idiomas.
- No se publican datos de sesgo, de robustez frente a variaciones de iluminacion, resolucion o calidad del escaneo, ni limites de longitud de contexto.
- Al ser un finetune de un modelo vision-lenguaje, hereda los sesgos y riesgos de Qwen3-VL-8B-Instruct, no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/alperunlu/Siyakat-OCR-4B-Tahrir
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
