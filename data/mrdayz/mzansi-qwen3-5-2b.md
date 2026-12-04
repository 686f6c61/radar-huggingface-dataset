# mrDayz/Mzansi-Qwen3.5-2B

## Resumen
Mzansi-Qwen3.5-2B es un modelo de lenguaje de 2.274 millones de parámetros desarrollado por mrDayz mediante post-entrenamiento del modelo base Qwen/Qwen3.5-2B. Su objetivo es cubrir las once lenguas oficiales escritas de Sudáfrica (inglés, afrikáans, isiZulu, isiXhosa, siSwati, isiNdebele, sepedi, setsuana, sesoto, xitsonga y tshivenda), además de jerga coloquial sudafricana, kaaps y conversaciones con code-switching típicas de WhatsApp. Está pensado para funcionar completamente offline en CPU sobre equipos con 4 GB de RAM, como PC con Celeron, ordenadores de bibliotecas comunitarias o dispositivos edge de baja potencia.

La propuesta diferencial es doble: por un lado, un ajuste fino orientado a lenguas de bajos recursos que mejora de forma medible la comprensión y la traducción respecto al modelo base; por otro, una cuantización QAT (quantization-aware training) en int4 que permite construir GGUF de 3 y 4 bits con pérdida mínima, de modo que el modelo quepa en menos de 1,3 GB de RAM en su variante IQ4_XS.

El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y su relevancia actual radica en demostrar que un modelo de 2B puede superar a alternativas de 4B en comprensión SA→inglés (43,6 chrF++ frente a 43,3 del Qwen3.5-4B estándar) en el dominio lingüístico sudafricano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), post-entrenado con LoRA y QAT |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16; GGUF int4 e int3 vía QAT (`UD-IQ4_XS`, `UD-Q4_K_XL`, `UD-IQ3_M`) |
| Idiomas soportados | en, af, zu, xh, ss, nr, nso, tn, st, ts, ve (más kaaps y code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo hermano `mrDayz/Mzansi-Qwen3.5-2B-GGUF`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-2B, un transformer decoder-only de 2.274 millones de parámetros. El post-entrenamiento se estructuró en dos etapas. La primera consistió en un continued pretraining (CPT) equilibrado sobre 89,8 millones de tokens sudafricanos descontaminados y balanceados por temperatura, procedentes de `uctnlp/mzansi-text-deduplicated`, `dsfsi/vukuzenzele-monolingual` y `dsfsi/PuoData`, con aproximadamente un 18 % de replay de inglés sudafricano. Se usó Unsloth con rango LoRA 64, entrenando `embed_tokens` y `lm_head` completos con un learning rate desacoplado de 2e-5. Esta etapa redujo la perplejidad de validación en las once lenguas, con descensos destacados en xitsonga (-87,0 %), tshivenda (-86,7 %) y sepedi (-82,9 %).

La segunda etapa combinó SFT multilingüe y coloquial en modo directo (no-thinking) sobre datasets estrictamente humanos y verificados (`dsfsi/vukuzenzele-sentence-aligned`, `dsfsi/govza-sa-cabinet-statements-sentence-aligned`, `dsfsi/za-mafoko-dsac`, filas sudafricanas de `CohereLabs/aya_dataset`, splits de entrenamiento de AfriSenti e Injongo-Intent, diálogos curados de WhatsApp y `HuggingFaceTB/smoltalk` como replay en inglés), seguida de un QAT con LoRA int4 de Unsloth (`qat_scheme="int4"`) para permitir cuantización a 4 y 3 bits sin pérdida apreciable. El autor declara descontaminación estricta con n-gramas de 10 contra FLORES devtest, el test de Vukuzenzele y el Mzansi Golden Eval Set de 60 prompts, con cero fugas verificadas.

## Capacidades
- Generación de texto y conversación multilingüe en las once lenguas oficiales escritas de Sudáfrica.
- Traducción bidireccional inglés↔lenguas sudafricanas, con mejoras notables en comprensión SA→inglés.
- Comprensión de jerga coloquial sudafricana, kaaps y code-switching nguni/sotho-inglés.
- Clasificación de intenciones en zu, xho y sot (evaluado en Injongo-Intent).
- Análisis de sentimiento en tuits en xitsonga (evaluado en AfriSenti).
- Clasificación de noticias zero-shot en isiXhosa (evaluado en MasakhaNEWS).
- Funcionamiento offline en CPU sin GPU, orientado a entornos de bajos recursos.
- Modo directo (non-thinking): el SFT se realizó en modo no-thinking, por lo que no se entrena explícitamente un modo de razonamiento extendido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Atención ciudadana en lenguas locales: el modelo puede gestionar consultas en isiZulu, isiXhosa o sepedi en mostradores públicos o quioscos con hardware de 4 GB, funcionando offline y sin depender de conectividad.
- Traducción de documentos oficiales: traducción bidireccional entre inglés y las diez lenguas sudafricanas no inglesas, útil para comunicados de gobierno, folletos sanitarios o material educativo, con chrF++ de 43,6 de media en SA→inglés.
- Procesamiento de mensajes de WhatsApp con code-switching: clasificación y respuesta a conversaciones mixtas nguni/sotho-inglés, un registro muy frecuente en la comunicación real sudafricana y que los modelos genéricos manejan mal.
- Clasificación de intenciones en asistentes de voz o chatbots: el modelo alcanza un 29 % de acierto medio en Injongo-Intent (zu, xho, sot) frente al 11 % del base, lo que lo hace viable como clasificador de intenciones en sistemas de atención automatizada de bajo coste.
- Análisis de sentimiento en redes sociales: monitorización de opinión pública en tuits en xitsonga y otras lenguas, con un 53,2 % en AfriSenti tso, adecuado para paneles de escucha social en contextos con recursos limitados.
- Despliegue en bibliotecas escolares y centros comunitarios: con la variante `UD-IQ4_XS` (1,16 GB de fichero, 1,31 GB de RSS pico) el modelo corre en CPU a 27,6 tok/s con 2 hilos y 40,7 tok/s con 4 hilos, lo que permite ofrecer asistencia lingüística local sin conexión.
- Etiquetado y moderación de contenido multilingüe: clasificación de textos en once lenguas para filtros de contenido o triaje documental en organizaciones que operan en toda Sudáfrica.

## Benchmarks y rendimiento

Traducción bidireccional (chrF++) entre inglés y las diez lenguas oficiales no inglesas:

| Lengua | Base en→SA | Mzansi en→SA | Base SA→en | Mzansi SA→en |
|---|---|---|---|---|
| Tshivenda (ven) | 10,7 | 18,9 (+8,2) | 13,6 | 35,4 (+21,8) |
| Xitsonga (tso) | 16,4 | 19,8 (+3,4) | 27,6 | 41,5 (+13,9) |
| siSwati (ssw) | 15,7 | 17,4 (+1,6) | 26,2 | 40,1 (+13,8) |
| Sepedi (nso) | 16,8 | 23,8 (+7,1) | 30,1 | 41,3 (+11,2) |
| Sesotho (sot) | 24,3 | 26,6 (+2,4) | 36,7 | 47,5 (+10,9) |
| isiNdebele (nbl) | 17,9 | 17,5 (-0,4) | 26,3 | 36,5 (+10,2) |
| isiZulu (zul) | 19,2 | 20,1 (+0,9) | 32,8 | 41,5 (+8,7) |
| isiXhosa (xho) | 18,5 | 19,2 (+0,8) | 35,9 | 43,5 (+7,6) |
| Setswana (tsn) | 23,9 | 26,8 (+3,0) | 35,0 | 41,3 (+6,3) |
| Afrikaans (afr) | 51,8 | 54,2 (+2,4) | 68,7 | 67,7 (-1,0) |
| Media macro 10 lenguas | 21,5 | 24,4 (+2,9) | 33,3 | 43,6 (+10,3) |

Benchmarks sudafricanos de terceros (splits de test oficiales):

| Benchmark | Base 2B (BF16) | Mzansi 2B (BF16) | Base 2B Q4_K_M CPU | Mzansi 2B UD-Q4_K_XL CPU |
|---|---|---|---|---|
| Injongo-Intent zul (n=100) | 10,0 % | 33,0 % (+23,0) | 10,0 % | 33,0 % (+23,0) |
| Injongo-Intent xho (n=100) | 11,0 % | 32,0 % (+21,0) | 8,0 % | 29,0 % (+21,0) |
| Injongo-Intent sot (n=100) | 12,0 % | 22,0 % (+10,0) | 11,0 % | 29,0 % (+18,0) |
| Injongo-Intent media 3 lenguas (n=300) | 11,0 % | 29,0 % (+18,0) | 9,7 % | 30,3 % (+20,7) |
| AfriSenti tso tweets (n=254) | 48,4 % | 53,2 % (+4,7) | 53,2 % | 50,4 % (-2,8) |
| MasakhaNEWS xho zero-shot (n=150) | 26,7 % (F1 20,9) | 28,0 % (F1 28,6) | 21,3 % (F1 18,7) | 24,7 % (F1 25,8) |

Verificación edge en CPU pura con llama.cpp:

| Build | Tamaño | RSS pico CPU | Gen 2 hilos | Gen 4 hilos | Mzansi Golden (CPU) |
|---|---|---|---|---|---|
| UD-IQ4_XS | 1,16 GB | 1,31 GB | 27,6 tok/s | 40,7 tok/s (15,2 palabras SA/s) | Lang QA 90,9 % / Eng 85,4 % / WA 70,8 % |
| UD-Q4_K_XL | 1,23 GB | 1,93 GB | 34,8 tok/s | 39,6 tok/s (14,8 palabras SA/s) | Lang QA 90,9 % / WA 74,6 % |
| UD-IQ3_M | 1,02 GB | 1,37 GB | 15,9 tok/s | 26,8 tok/s (10,0 palabras SA/s) | WA 70,4 % / Slang 57,5 % |

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 4,5 GB (2.274 millones de parámetros × 2 bytes), más overhead de activaciones y contexto.
- VRAM en cuantización int4: en torno a 1,2-1,4 GB en GGUF; el autor reporta 1,31 GB de RSS pico para `UD-IQ4_XS` y 1,37 GB para `UD-IQ3_M` en CPU.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16 (RTX 3060, RTX 4060, RTX 4090, A100, H100); para cuantizaciones int4 basta con GPUs de 2-4 GB o incluso CPU.
- Cabe en GPU de consumo: sí, en todas las RTX modernas y en muchas integradas con suficiente memoria compartida; el objetivo declarado es funcionar en PC de 4 GB de RAM sin GPU.
- Opciones de despliegue: Transformers (BF16), llama.cpp (GGUF), y presumiblemente Ollama y vLLM a partir de los GGUF y safetensors; el autor solo documenta explícitamente Transformers y llama.cpp.
- Latencia y throughput medidos en CPU: 27,6-40,7 tok/s con `UD-IQ4_XS` según hilos; 15,9-26,8 tok/s con `UD-IQ3_M`. En GPU no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-2B | 2,27 B | no disponible | 11 lenguas SA + coloquial | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,27 B | no disponible | Multilingüe general | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | Multilingüe general | Apache 2.0 | Hugging Face |
| mrDayz/Mzansi-Qwen3.5-4B | ~4 B | no disponible | 11 lenguas SA + coloquial | Apache 2.0 | Hugging Face |

Frente al Qwen3.5-2B base, Mzansi mejora la media macro SA→inglés de 33,3 a 43,6 chrF++ y multiplica por más de dos el acierto en Injongo-Intent. Frente al Qwen3.5-4B estándar, el Mzansi 2B supera su comprensión SA→inglés (43,6 frente a 43,3) con la mitad de parámetros. El hermano Mzansi-Qwen3.5-4B está orientado a equipos de 8 GB y Raspberry Pi 5, con mayor matiz coloquial.

## Limitaciones y advertencias
- El modelo se entrenó en modo directo (non-thinking); no se documenta un modo de razonamiento extendido ni etiquetas think.
- El contexto máximo no está especificado en la información disponible, lo que impide planificar cargas de documentos largos con garantías.
- El rendimiento en tareas de código, matemáticas o razonamiento general no se ha evaluado en la información proporcionada.
- En isiNdebele la traducción en→SA empeora ligeramente (-0,4 chrF++) y en afrikáans SA→en también (-1,0), lo que indica que no todas las direcciones mejoran por igual.
- En AfriSenti tso con cuantización Q4_K_XL en CPU el rendimiento baja respecto al base (50,4 % frente a 53,2 %), por lo que la cuantización puede degradar tareas específicas de clasificación.
- El objetivo declarado son equipos de 4 GB de RAM; en hardware más potente conviene valorar el hermano de 4B para mayor calidad coloquial.
- Riesgo de alucinación inherente a un modelo de 2B, especialmente en tareas de conocimiento factual fuera del dominio sudafricano.
- Sesgos: al entrenarse sobre datasets gubernamentales y de dominio público sudafricano, puede reproducir sesgos presentes en esas fuentes; no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B
- GGUF: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B-GGUF
- Hermano 4B: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset CPT: https://huggingface.co/datasets/uctnlp/mzansi-text-deduplicated
- Dataset CPT: https://huggingface.co/datasets/dsfsi/vukuzenzele-monolingual
- Dataset CPT: https://huggingface.co/datasets/dsfsi/PuoData
- Dataset SFT: https://huggingface.co/datasets/dsfsi/vukuzenzele-sentence-aligned
- Dataset SFT: https://huggingface.co/datasets/dsfsi/govza-sa-cabinet-statements-sentence-aligned
- Dataset SFT: https://huggingface.co/datasets/dsfsi/za-mafoko-dsac
- Dataset SFT: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset replay: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Framework de entrenamiento: https://github.com/unslothai/unsloth
