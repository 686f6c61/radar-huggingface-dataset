# 77ethers/alpa-sense

## Resumen

Alpa-Sense (अल्पार्थ) v0.5 es un modelo encoder-decoder especializado en sánscrito, desarrollado por el usuario 77ethers, que aborda la traducción, el análisis morfológico y la resolución de *sandhi* de textos sánscritos clásicos (śloka, śāstra, kāvya) hacia inglés. Su diseño se aleja de los LLM generalistas: combina un encoder fonológico "loopeado" de inspiración pāṇiniana con un decoder Flan-T5-base podado de vocabulario, unidos por un puente lineal aprendido. El resultado es un modelo compacto de 134,18 M de parámetros que corre en CPU en torno a 1,14 s por śloka y se distribuye como ONNX INT8 de 128,80 MiB para inferencia en navegador.

La relevancia del modelo reside en su enfoque "Sense-First": genera primero la etiqueta de sandhi, luego el sentido de la frase y después la palabra, replicando el orden analítico de la tradición gramatical sánscrita. Se entrenó sobre un dataset curado de 254.949 filas sin fugas de datos, con refuerzo en pasajes de śāstra y kāvya verificados, y sustituye glosas antiguas por anotaciones de un profesor de mayor calidad (DeepSeek-V4-Pro).

La versión v0.5 triplica la capacidad del decoder respecto a v0.4 (de 41,5 M a 134,18 M) manteniendo el encoder de 512 dimensiones, y mejora en 12 de 12 puertas de evaluación cuantitativas y de juicio ciego sin regresiones. Está pensada para despliegue local ligero, aplicaciones educativas y herramientas de análisis filológico, no para generación abierta de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder asimétrica: encoder fonológico pāṇiniano 3×4 loopeado (d_enc=512, ventana RoPE de 384 fonemas) + decoder Flan-T5-base (12 capas, d_model=768, 12 cabezas, GEGLU) con puente lineal `enc_to_dec` |
| Parametros totales | 134,18 M (decoder Flan-T5-base) + encoder pāṇiniano de 512 dim (total no desglosado en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_src_len=384 fonemas de entrada; max_tgt_len=576 tokens de salida |
| Tipos de cuantizacion | INT8 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | sánscrito (sa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_int8.onnx`, `decoder_step_int8.onnx`); paridad verificada con PyTorch (diferencia máxima de logits 2,98e-06) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder-decoder asimétrica. El encoder es un transformer loopeado de 3×4 pasadas sobre fonemas pāṇinianos con `d_enc=512` y una ventana RoPE de 384 fonemas, inspirado en la organización de los *śiva-sūtra* y el sistema morfofonológico de Pāṇini. Este encoder se conecta mediante un puente lineal aprendido (`enc_to_dec`) a un decoder Flan-T5-base podado de vocabulario (8.192 tokens SentencePiece más tokens atómicos de cadena de pensamiento pāṇiniana). El decoder es de 12 capas, `d_model=768`, 12 cabezas y activación GEGLU, con caché KV en el paso de decodificación.

El entrenamiento sigue un orden "Sense-First": el modelo emite primero la etiqueta de sandhi, después el sentido de la frase y finalmente la palabra. Se entrenó sobre `dataset-v5-r2` (254.949 filas, 0 fugas), que preserva íntegramente las 235.776 filas de v4-r2 (incluidas 39.909 filas `dcs_sandhi` sin espacios) y añade 7.740 ejercicios de *kāraka* y enclíticos pāṇinianos. Un total de 11.453 filas únicas de śāstra, kāvya y śloka completos (14.823 emparejadas por ID y sandhi exacto, 26.256 filas con énfasis 2×) fueron reanotadas con DeepSeek-V4-Pro como profesor, seleccionado tras un *shootout* de 14 modelos abiertos en sánscrito. Se aplicó un guard anti-repetición de 5-gramas globales, 3-gramas locales de 8 tokens y duplicados inmediatos, y se promediaron tres checkpoints de cola coseno (pasos 15k, 17,5k y 20k) en `soup.pt`.

## Capacidades

- Traducción de śloka y versos sánscritos al inglés con resolución explícita de sandhi.
- Análisis morfológico: identificación de lemas, casos, declinaciones y categorías gramaticales pāṇinianas.
- Segmentación de sandhi en texto sin espacios (`dcs_sandhi`), con F1 del 83,00 % y exactitud del 74,94 % en el split de evaluación.
- Descomposición *kāraka* (roles semánticos) y tratamiento de enclíticos (`naḥ`, `te`), causativos, pasivos, gerundivos, absolutos locativos y privativos `nañ`.
- Cadena de pensamiento pāṇiniana atómica: emite etiquetas de sandhi, sentido de frase y palabra en secuencia.
- Round-trip con la librería Vidyut (95,09 % en `test`, 88,96 % en `test_yaugika`).
- Capacidad de ejecución en navegador mediante ONNX Runtime Web (INT8, ~1,14 s en 2 hilos de CPU).
- Idiomas: sánscrito e inglés; no se documenta soporte multilingüe adicional.

## Casos de uso

- Herramienta educativa de sánscrito: un estudiante introduce un śloka y el modelo devuelve la segmentación de sandhi, el análisis morfológico y la traducción al inglés, aprovechando el orden Sense-First para mostrar el razonamiento gramatical paso a paso.
- Análisis filológico de corpus: investigadores pueden procesar lotes de versos de śāstra o kāvya para obtener lemas y categorías morfológicas de forma automática, con la ventaja de que el modelo corre en CPU sin GPU dedicada.
- Aplicación web de lectura de textos clásicos: al distribuirse como ONNX INT8 de 128,80 MiB y ejecutarse en ONNX Runtime Web, puede integrarse en un lector de textos sánscritos que funcione íntegramente en el navegador del usuario, sin servidor.
- Preprocesamiento para pipelines de NLP sánscrito: la segmentación de sandhi sin espacios (F1 83 %) sirve como paso previo para tokenizadores, lematizadores o motores de búsqueda sobre corpus como DCS.
- Enseñanza de gramática pāṇiniana: los ejercicios de *kāraka* y enclíticos del dataset permiten usar el modelo como corrector o generador de ejemplos en plataformas de aprendizaje de gramática sánscrita.
- Verificación de round-trip con Vidyut: en flujos de edición o digitalización de manuscritos, el modelo puede comprobar que una segmentación de sandhi es reversible (95,09 % en test), marcando discrepancias para revisión humana.
- Asistente de traducción asistida: un traductor humano puede usar las salidas del modelo como borrador de glosa y análisis morfológico, corrigiendo después las limitaciones conocidas en aforismos técnicos densos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre splits retenidos de la fase 4 y conjuntos ciegos:

| Benchmark | v0.4 (41,5 M) | v0.5 (134,2 M, soup.pt) | Delta |
|---|---:|---:|---:|
| TEST chrF / Word F1 (2.500) | 0,7125 / 0,6790 | 0,7198 / 0,6829 | +0,73 / +0,39 |
| Blind Alpa-173 LINE chrF / F1 (150 versos) | 0,4745 / 0,3459 | 0,4779 / 0,3472 (100 %) | +0,34 / +0,13 |
| Blind Alpa-173 JOINT chrF (150 versos) | 0,4485 (99,42 %) | 0,4488 (0,4531 multi-línea) | +0,03 |
| Unseen-Work DCS(13) chrF / Word F1 (672) | 0,5947 / 0,5389 | 0,5988 / 0,5401 | +0,41 / +0,12 |
| Unseen Śāstra chrF / Morph Acc (316) | 0,5934 / 91,35 % | 0,5990 / 91,55 % | +0,56 / +0,20 % |
| Space-Free dcs_sandhi F1 / Exact (423) | 80,93 % / 71,87 % | 83,00 % / 74,94 % | +2,07 % / +3,07 % |
| Space-Free dcs_sandhi Lemma / Morph Acc | 83,20 % / 80,61 % | 86,16 % / 83,98 % | +2,96 % / +3,37 % |
| Live Vidyut Round-Trip test (1.405) | 94,23 % | 95,09 % (1.336/1.405) | +0,86 % |
| Live Vidyut Round-Trip test_yaugika (2.138) | 86,30 % | 88,96 % (1.902/2.138) | +2,66 % |
| Unseen Yaugika chrF / F1 (2.138) | 0,8235 / 0,8122 | 0,8320 / 0,8226 | +0,85 / +1,04 |
| Blind Alpa-Unseen-40 L / J chrF (40 versos) | 0,5818 / 0,5733 | 0,6575 / 0,6314 | +7,57 / +5,81 |
| Blind Judge Nemotron-3-Ultra-550B Primary (/5) | 2,025 | 2,325 (2,400 en línea) | +0,300 |

No se han publicado resultados de benchmarks estándar de NLP general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: ~1,14 s por śloka en 2 hilos de CPU con el bundle INT8 ONNX.
- VRAM estimada: no aplica para el modo CPU; el bundle INT8 ocupa 128,80 MiB (encoder 21,93 MiB + decoder 106,87 MiB), por lo que cabe en cualquier GPU consumer con más de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se documentan requisitos específicos de A100, H100 o RTX 4090 porque el modelo está optimizado para CPU y navegador.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de gama baja.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: ~1,14 s/śloka en CPU de 2 hilos; throughput no documentado para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpa-Sense v0.5 | 134,18 M (decoder) + encoder 512 dim | 384 fonemas / 576 tokens | Sánscrito ↔ inglés, morfología pāṇiniana, ONNX navegador | Apache 2.0 | Hugging Face (ONNX) |
| Flan-T5-base (base del decoder) | 134,18 M | 512 tokens | Texto general multilingüe | Apache 2.0 | Hugging Face |
| Flan-T5-small (versión previa v0.4) | 41,5 M | 512 tokens | Texto general multilingüe | Apache 2.0 | Hugging Face |
| DeepSeek-V4-Pro (profesor) | no disponible | no disponible | LLM general usado como anotador | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos con otros modelos especializados en sánscrito en la información proporcionada. La comparación con Flan-T5-base es estructural (Alpa-Sense reutiliza su decoder), no de rendimiento en la misma tarea.

## Limitaciones y advertencias

- Aforismos técnicos densos de śāstra (Vyākaraṇa, Nyāya, Alaṅkāra, kārikās como *Vaiyākaraṇabhūṣaṇasāra* y *Kāvyaprakāśa*) siguen siendo difíciles: 1,13–1,25 / 5 bajo el juez estricto de 550B.
- Las cláusulas prohibitivas raras con `mā` en versos multi-línea pueden perder la negación en modo conjunto; se recomienda decodificar línea a línea.
- El modelo está especializado en sánscrito e inglés; no es un LLM general y no debe usarse para generación abierta de texto en otros idiomas.
- Ventana de entrada limitada a 384 fonemas y salida a 576 tokens, lo que restringe el análisis a versos o fragmentos, no a textos completos.
- Riesgo de alucinación en glosas de pasajes poco representados en el dataset de entrenamiento (obras no cubiertas por DCS o śāstra raro).
- El juicio ciego principal se realizó con un modelo juez (Nemotron-3-Ultra-550B) y una puntuación media de 2,325/5, lo que indica calidad moderada en la evaluación subjetiva.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye solo en ONNX INT8; no hay pesos en safetensors ni GGUF documentados.
- El bundle INT8 es de 128,80 MiB, un aumento de 88,54 MiB respecto a v0.4, lo que puede afectar a despliegues en navegador con restricciones de ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/77ethers/alpa-sense
- Repositorio GitHub: https://github.com/77ethers/Alpa
- Demo en vivo: https://alpa.blog/sense/
