# jermalk/Bielik-11B-v3.1-Instruct-int4-ov

## Resumen

Bielik-11B-v3.1-Instruct-int4-ov es una conversión comunitaria no oficial del modelo Bielik-11B-v3.1-Instruct de SpeakLeash al formato OpenVINO IR con compresión de pesos INT4. El modelo base es un transformer denso de 11.000 millones de parámetros desarrollado por SpeakLeash (ACK Cyfronet AGH), especializado en polaco e inglés. Esta versión cuantizada reduce el peso en disco a 5,64 GB y acelera la decodificación 1,6 veces respecto a la variante INT8, a cambio de un coste medible en calidad (perplejidad +4,2 %, MMLU-pl −1,95 puntos).

La relevancia de esta ficha radica en que demuestra un flujo de cuantización reproducible con NNCF y AWQ sobre hardware Intel, con evidencia empírica detallada de la degradación de calidad. El modelo no aplica la plantilla de chat internamente: el motor minja de OpenVINO GenAI no puede ejecutar las construcciones Jinja de la plantilla original, por lo que el prompt debe renderizarse externamente con el tokenizador de Hugging Face y pasarse con `apply_chat_template=False`.

Arquitectura de 50 capas, dimensión oculta 4096, 32 cabezas de atención y 8 cabezas KV, vocabulario de 32.128 tokens. Licencia Apache-2.0 heredada del modelo original. No está afiliado ni respaldado por SpeakLeash.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral, según nota de OpenVINO), 50 capas, hidden 4096, 32 heads / 8 KV heads, vocab 32128 |
| Parámetros totales | 11.000 millones (modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | INT4 simétrico, group size 64, AWQ + scale_estimation, ratio 1.0; embeddings y lm_head en 8-bit asimétrico |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF); 5,64 GB en disco (int4 5,08 GB, escalas fp16 0,32 GB, uint8 0,25 GB) |

## Arquitectura y entrenamiento

El modelo base Bielik-11B-v3.1-Instruct es un transformer denso de 50 capas con atención multi-cabeza agrupada (32 cabezas de consulta, 8 de clave-valor), dimensión oculta 4096 y vocabulario de 32.128 tokens. La model card de esta conversión no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO; esa información corresponde a la model card del modelo original de SpeakLeash, que esta ficha no reproduce.

La conversión a OpenVINO IR se realizó con nncf 2.18.0, openvino 2026.2.0, optimum 1.27.0 / optimum-intel 1.25.2, torch 2.6.0 y transformers 4.51.3, partiendo del commit `d6e755d356ad418d0f0e30b8c428db267415ddb9`. La compresión usó `OVWeightQuantizationConfig` con `bits=4, sym=True, group_size=64, ratio=1.0, quant_method="awq", scale_estimation=True` y 128 muestras de calibración en polaco de allenai/c4. Se probaron cuatro recetas INT4 (plana, mixta int4/int8, AWQ y AWQ con grupo 64); la elegida obtuvo la menor perplejidad y los mejores resultados en Belebele y MMLU-pl, con un 3 % más de tamaño y un 3 % más de lentitud que la receta plana con grupo 128. No hubo fine-tuning. La conversión tardó 134,5 minutos con un pico de RSS de ~59 GB.

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado con MMLU-pl, Belebele, PIQA).
- Comprensión gramatical y de modismos en polaco (evaluado con multiBLiMP-pl, 98,62 % de precisión).
- Análisis de sentimiento en polaco (evaluado con PolEmo2 in/out).
- Plantilla de chat con soporte de etiquetas think (el prompt de generación termina con un bloque think vacío); el modo de razonamiento debe gestionarse desde el prompt renderizado.
- Soporte de conversaciones multi-turno re-renderizando la lista completa de mensajes en cada turno.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional en polaco sobre hardware Intel: el modelo puede desplegarse con OpenVINO GenAI en CPU o GPU Intel Arc, renderizando el prompt con el tokenizador de Hugging Face y pasándolo con `apply_chat_template=False`. Adecuado para entornos donde no hay GPU NVIDIA.
- Clasificación y análisis de opiniones en polaco: el rendimiento en PolEmo2 (74,79 % in, 67,00 % out) permite usarlo como clasificador de sentimiento en reseñas o redes sociales, con la ventaja de un peso de solo 5,64 GB.
- Corrección gramatical y de estilo en polaco: los 98,62 % en multiBLiMP-pl lo hacen útil para tareas de validación lingüística y edición de textos.
- Respuesta a preguntas sobre conocimiento general en polaco: con 59,14 % en global_mmlu_full_pl, sirve para sistemas de FAQ y atención al ciudadano en dominios acotados, siempre con verificación humana.
- Despliegue en equipos de sobremesa con GPU Intel Arc: los 67,4 tokens/s de decodificación en una Arc Pro B70 de 32 GB permiten uso interactivo en estaciones de trabajo sin aceleradores dedicados.
- Prototipado rápido de aplicaciones bilingües pl/en: la licencia Apache-2.0 y el tamaño reducido facilitan pruebas en portátiles con CPU Intel mediante el backend CPU de OpenVINO.
- Evaluación comparativa de recetas de cuantización: el repositorio documenta cuatro recetas INT4 con métricas de perplejidad y benchmarks, lo que lo convierte en referencia para ingenieros que calibran sus propias cuantizaciones con NNCF.

## Benchmarks y rendimiento

Resultados de la model card (lm-eval-harness 0.4.13, zero-shot, log-likelihood sobre letras de respuesta, sin plantilla de chat, precisión en %; McNemar exacto pareado frente a bf16):

| Benchmark (n) | bf16 | INT8 | este INT4 | INT4 vs bf16 (p) |
|---|---|---|---|---|
| global_mmlu_full_pl (14.042) | 61,09 | 61,23 | 59,14 | −1,95 pt (p < 0,0001) |
| belebele_pol_Latn (900) | 84,89 | 84,44 | 82,78 | −2,11 pt (p = 0,011, nominal) |
| multiblimp_pol (3.272) | 98,81 | 98,53 | 98,62 | no significativo (p = 0,36) |
| include_base_44_polish (548) | 65,69 | 66,06 | 64,42 | no significativo (p = 0,34) |
| polemo2_in (722) | 75,07 | 74,93 | 74,79 | no significativo (p = 0,77) |
| polemo2_out (494) | 67,21 | 67,00 | 67,00 | no significativo (p = 1,0) |
| global_piqa cloze pol (103) | 36,89 | 37,86 | 36,89 | no significativo (p = 1,0) |

Con siete tests, el umbral de Bonferroni es p < 0,0071: solo la caída en MMLU-pl lo supera. Belebele es significativo solo a nivel nominal. Perplejidad sobre 98.208 tokens de Wikipedia en polaco (96 pasajes): bf16 2,5343; INT8 2,5327; este INT4 2,6405 (+4,2 %). Sonda de gramática/idioma/registro en polaco (196 ítems pareados): bf16 189 (96,4 %), este INT4 189 (96,4 %); 5 ítems perdidos y 5 ganados (McNemar p = 1,0), con n pequeña que solo descarta un efecto grande.

## Requisitos de hardware

- Peso en disco: 5,64 GB (INT4); la variante INT8 hermana ocupa 10,41 GB.
- VRAM estimada para inferencia: no se publica una cifra exacta; el peso de 5,64 GB más el estado de KV y overhead de runtime sugiere que encaja en GPUs con 8 GB o más, aunque no está confirmado en la información disponible.
- GPU validadas: Intel Arc Pro B70 de 32 GB (67,4 tokens/s de decodificación, media de dos cargas × 5 ejecuciones, sd ≤ 0,3 tok/s). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el backend OpenVINO está orientado a CPU y GPU Intel (Arc), no a CUDA.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`) con dispositivo "GPU" o "CPU"; requiere OpenVINO >= 2025.4 por un bug de precisión en la familia Mistral en versiones anteriores. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 67,4 tokens/s en decodificación con prompt pre-renderizado de ~1.090 tokens y 256 tokens nuevos, greedy. La velocidad de prefill no se midió de forma válida por el caché de prefijo. La receta plana con grupo 128 alcanzó 69,6 tokens/s (un 3 % más rápida).
- Conversión: 134,5 minutos y ~59 GB de RSS pico; requiere swap en una máquina de 62 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jermalk/Bielik-11B-v3.1-Instruct-int4-ov | 11B | no disponible | OpenVINO IR INT4 | Apache-2.0 | 5,64 GB; 67,4 tok/s en Arc Pro B70; MMLU-pl 59,14 |
| jermalk/Bielik-11B-v3.1-Instruct-int8-ov | 11B | no disponible | OpenVINO IR INT8 | Apache-2.0 | 10,41 GB; 42,9 tok/s; estadísticamente indistinguible de bf16 |
| speakleash/Bielik-11B-v3.1-Instruct | 11B | no disponible | safetensors (bf16) | Apache-2.0 | Modelo original; MMLU-pl 61,09; perplejidad 2,5343 |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (11B, polaco) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por SpeakLeash ni por ACK Cyfronet AGH; para uso en producción conviene validar contra el modelo original.
- La plantilla de chat no se aplica internamente: `pipe.generate(...)` con `apply_chat_template=True` falla. Es obligatorio renderizar el prompt con el tokenizador de Hugging Face y pasar `apply_chat_template=False`.
- Sin mensaje de sistema, la plantilla inyecta un largo prompt de sistema por defecto en polaco con la fecha; conviene fijar `current_date`, `current_day_of_week` y `current_time_of_day` para reproducibilidad.
- El texto renderizado ya empieza por `<s>`; el tokenizador de OpenVINO no añade un segundo BOS (verificado token a token).
- Pérdida de calidad medible: +4,2 % de perplejidad y −1,95 puntos en MMLU-pl frente a bf16; Belebele cae 2,11 puntos a nivel nominal. La sonda de gramática tiene n = 196, insuficiente para descartar efectos pequeños.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo es de 11B y responde a preguntas de conocimiento general, por lo que requiere verificación en dominios factuales.
- Cobertura lingüística limitada a polaco e inglés; no se documenta rendimiento en castellano.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo original y debe verificarse en la model card de SpeakLeash.
- Dependencia de hardware Intel: el formato OpenVINO IR no es portable a CUDA sin reconversión.
- Las mediciones de velocidad provienen de una sola máquina y una sola GPU; son indicativas, no garantías.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jermalk/Bielik-11B-v3.1-Instruct-int4-ov
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.1-Instruct
- Variante INT8 hermana: https://huggingface.co/jermalk/Bielik-11B-v3.1-Instruct-int8-ov
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
