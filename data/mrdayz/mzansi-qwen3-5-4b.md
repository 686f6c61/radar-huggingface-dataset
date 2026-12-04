# mrDayz/Mzansi-Qwen3.5-4B

## Resumen
Mzansi-Qwen3.5-4B es un modelo de lenguaje de 4.660 millones de parámetros desarrollado por el usuario mrDayz, un ajuste fino (post-entrenamiento) del modelo base Qwen/Qwen3.5-4B de Alibaba. Su objetivo es cubrir las once lenguas oficiales escritas de Sudáfrica (inglés, afrikáans, isiZulu, isiXhosa, siSwati, isiNdebele, sepedi, setsuana, sesoto, xitsonga y tshivenda), además de jerga coloquial sudafricana, kaaps y conversaciones con cambio de código típicas de WhatsApp.

El modelo está diseñado para ejecutarse en hardware modesto, incluso solo con CPU: ordenadores de 4-8 GB de RAM, mini-PC y Raspberry Pi 5. Se distribuye en formato safetensors (BF16) y cuenta con una familia de versiones GGUF cuantizadas para despliegue local. La arquitectura subyacente es la de Qwen3.5, un transformer denso de 4B parámetros con modo de generación directa (no-thinking).

Su relevancia radica en que la mayoría de los modelos multilingües apenas cubren las lenguas sudafricanas de bajos recursos, y este ajuste demuestra mejoras notables en traducción, sentimiento e intención en esos idiomas, manteniendo un tamaño lo bastante pequeño para inferencia en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parámetros totales | 4.659.865.088 (~4,66 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (safetensors); GGUF UD-Q4_K_XL, UD-IQ4_XS, UD-IQ3_M (QAT int4) |
| Idiomas soportados | en, af, zu, xh, ss, nr, nso, tn, st, ts, ve (más jerga y code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,66 B parámetros. El post-entrenamiento se realizó en dos etapas. La primera consistió en un preentrenamiento continuado (CPT) equilibrado con 89,8 millones de tokens sudafricanos descontaminados y balanceados por temperatura, procedentes de los conjuntos uctnlp/mzansi-text-deduplicated, dsfsi/vukuzenzele-monolingual y dsfsi/PuoData, con aproximadamente un 18 % de repetición de inglés sudafricano. Se usó Unsloth con rango LoRA 64, entrenando embed_tokens y lm_head completos con una tasa de aprendizaje desacoplada de 2e-5. Esta etapa redujo la perplejidad de validación en las once lenguas (por ejemplo, tshivenda -84,1 %, xitsonga -80,5 %, siSwati -78,0 %, afrikáans -19,7 %, inglés -9,9 %).

La segunda etapa combinó SFT multilingüe y coloquial con QAT (quantization-aware training) int4 vía LoRA de Unsloth. Los datos de SFT fueron estrictamente de autoría humana y verificados: dsfsi/vukuzenzele-sentence-aligned, dsfsi/govza-sa-cabinet-statements-sentence-aligned, dsfsi/za-mafoko-dsac (terminología en 11 lenguas), filas sudafricanas humanas de CohereLabs/aya_dataset, particiones de entrenamiento de AfriSenti e Injongo-Intent, diálogos curados de WhatsApp/jerga/calendario y repetición de inglés con HuggingFaceTB/smoltalk. El modelo se entrena en modo directo (no-thinking). Se aplicó descontaminación estricta con n-gramas de 10 contra FLORES devtest, Vukuzenzele test y un conjunto de evaluación propio de 60 prompts (0 fugas verificadas).

## Capacidades
- Generación de texto multilingüe en las once lenguas oficiales escritas de Sudáfrica.
- Comprensión y generación de jerga sudafricana, kaaps y conversaciones con cambio de código (Nguni/Sotho-inglés).
- Traducción bidireccional inglés-lenguas sudafricanas y entre lenguas sudafricanas.
- Análisis de sentimiento en lenguas de bajos recursos (evaluado en AfriSenti).
- Clasificación de intenciones (evaluado en Injongo-Intent).
- Conversación multi-turno en modo directo (sin modo thinking).
- Capacidad de ejecución en CPU con cuantización int4/3-bit preservada mediante QAT.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Atención al cliente local en Sudáfrica: el modelo puede gestionar conversaciones multi-turno en las once lenguas oficiales y en registro coloquial, útil para centros de contacto que atienden a hablantes de isiZulu, isiXhosa o tshivenda sin depender de la nube.
- Traducción de documentos administrativos: traducción bidireccional inglés-lenguas sudafricanas con mejoras de chrF++ de hasta +21,8 puntos en tshivenda (SA→en), adecuada para comunicados gubernamentales y material sanitario.
- Moderación y análisis de sentimiento en redes sociales: clasificación de opiniones en xitsonga, isiZulu o sesoto con precisión superior al modelo base (por ejemplo, +7,1 % en AfriSenti xitsonga).
- Enrutamiento de intenciones en asistentes de voz o chatbots: clasificación de intenciones en isiZulu, isiXhosa y sesoto con mejoras de +11 a +24 puntos frente al base, útil para sistemas de atención telefónica automatizada.
- Despliegue en entornos sin conectividad: al caber en 2,4-2,6 GB de RAM con cuantización IQ4_XS y funcionar a ~19 tok/s en CPU de 4 hilos, sirve para escuelas rurales, clínicas o bibliotecas comunitarias con mini-PC o Raspberry Pi 5.
- Procesamiento de conversaciones de WhatsApp: el modelo está entrenado específicamente con diálogos de WhatsApp y cambio de código, por lo que puede resumir, responder o etiquetar hilos de mensajería en registro informal.
- Terminología y localización: con datos de za-mafoko-dsac, puede asistir en la creación de glosarios técnicos consistentes en las once lenguas.

## Benchmarks y rendimiento

Traducción bidireccional (chrF++, promedio macro de 10 lenguas):

| Métrica | Base Qwen3.5-4B | Mzansi-Qwen3.5-4B | Delta |
|---|---|---|---|
| en→SA (macro) | 27,3 | 31,6 | +4,3 |
| SA→en (macro) | 43,3 | 52,6 | +9,3 |

Verificación coloquial y cuantizada en CPU (llama.cpp):

| Build | Tamaño | RSS pico CPU | Generación (4 hilos) | WhatsApp coloquial | Jerga SA |
|---|---|---|---|---|---|
| Base BF16 (GPU) | 8,70 GB | — | — | 82,5 % | 71,7 % |
| Mzansi UD-Q4_K_XL | 2,62 GB | 4,26 GB | 18,6 tok/s | 90,0 % | 79,2 % |
| Mzansi UD-IQ4_XS | 2,44 GB | 2,62 GB | 19,3 tok/s | 92,1 % | 72,5 % |
| Mzansi UD-IQ3_M | 2,10 GB | 2,79 GB | 11,8 tok/s | 85,4 % | 72,5 % |

Benchmarks de terceros en particiones test oficiales (4-bit CPU):

| Benchmark | Base Q4_K_M | Mzansi UD-Q4_K_XL | Delta |
|---|---|---|---|
| AfriSenti (tso, sentimiento, n=254) | 49,6 % | 56,7 % | +7,1 % |
| Injongo-Intent (zul, n=100) | 46,0 % | 64,0 % | +18,0 % |
| Injongo-Intent (xho, n=100) | 52,0 % | 76,0 % | +24,0 % |
| Injongo-Intent (sot, n=100) | 45,0 % | 56,0 % | +11,0 % |
| Injongo-Intent (media 3 lenguas, n=300) | 47,7 % | 65,3 % | +17,7 % |
| MasakhaNEWS (xho, 7 clases, zero-shot, n=150) | 64,0 % | 50,7 % | -13,3 % |

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: ~9,3 GB (tamaño del repo); en GPU con 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090, A100) cabe holgadamente.
- Cuantizaciones GGUF: UD-Q4_K_XL ocupa 2,62 GB en disco y 4,26 GB de RSS pico en CPU; UD-IQ4_XS ocupa 2,44 GB y 2,62 GB de RSS; UD-IQ3_M ocupa 2,10 GB y 2,79 GB de RSS.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más puede ejecutar las cuantizaciones int4; en BF16 se recomienda 12 GB o más.
- Despliegue: transformers (BF16), llama.cpp (GGUF), y presumiblemente Ollama y TGI mediante conversión, aunque no se documentan explícitamente en la información disponible.
- Rendimiento en CPU: 18,6-19,3 tok/s con 4 hilos en UD-Q4_K_XL y UD-IQ4_XS; 11,8 tok/s en UD-IQ3_M. Equivale a 6,9-7,2 palabras sudafricanas por segundo en las cuantizaciones de 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-4B | ~4,66 B | No disponible | 11 lenguas SA + coloquial, CPU | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4,66 B | No disponible | Multilingüe general | Apache 2.0 | HF |
| Mzansi-Qwen3.5-2B (mismo autor) | ~2 B | No disponible | Edición ultraligera para PC Celeron de 4 GB | Apache 2.0 | HF (safetensors + GGUF) |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias
- El modelo se entrena en modo directo (no-thinking); no se documenta soporte del modo de razonamiento extendido de la familia Qwen3.5.
- En MasakhaNEWS (clasificación de temas en isiXhosa, zero-shot) el modelo empeora respecto al base (-13,3 puntos), lo que indica que el ajuste puede degradar tareas de clasificación no cubiertas por los datos de SFT.
- La traducción en→SA empeora en siSwati (-2,3) e isiXhosa (-1,2) respecto al base, por lo que la mejora no es uniforme en todas las direcciones.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en tareas de conocimiento factual y en lenguas con pocos datos.
- El modelo está centrado en Sudáfrica; su rendimiento fuera de ese contexto lingüístico y cultural no está evaluado.
- No se documentan evaluaciones de sesgos; al entrenarse con datos gubernamentales y de redes sociales, puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base Qwen3.5-4B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B
- GGUF de la familia: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B-GGUF
- Edición 2B: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B
- GGUF de la edición 2B: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
