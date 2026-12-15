# bartowski/AlperKTS_KTS-Bilge-9B-Reasoning-GGUF

## Resumen

KTS-Bilge-9B-Reasoning es un modelo de lenguaje de 9.031 millones de parámetros desarrollado por AlperKTS, afinado sobre la base Bilge-9B y orientado a razonamiento paso a paso, matemáticas y tareas de escritura y traducción en turco. Esta ficha corresponde a la versión cuantizada en GGUF publicada por bartowski, generada con llama.cpp (release b13311) mediante cuantización con matriz de importancia (imatrix).

El modelo está etiquetado con la familia Qwen3 y soporta un modo de razonamiento seleccionable mediante etiquetas think en el formato de prompt ChatML. Está pensado para conversación instructiva en turco e inglés, con especial énfasis en el ecosistema lingüístico turco, un nicho con menos oferta de modelos abiertos de calidad.

Su relevancia actual radica en que ofrece una alternativa abierta y ejecutable localmente (incluso en GPU de consumo) para tareas de razonamiento y generación de texto en turco, con una licencia comunitaria propia (bilge-community-1.0) y una amplia matriz de cuantizaciones que van desde bf16 (18,07 GB) hasta Q3 (4,64 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del Hub) |
| Parámetros totales | 9.031.693.312 (9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M (y otras de menor tamaño) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de AlperKTS/KTS-Bilge-9B-Reasoning, un checkpoint de 9B afinado sobre Bilge-9B-base. Las etiquetas del Hub lo sitúan en la familia Qwen3, aunque la model card no detalla la configuración interna (número de capas, cabezas de atención, dimensión oculta ni mecanismo de atención). No se especifica si emplea atención lineal, decodificación especulativa (la model card indica explícitamente "Speculative decoding: no") ni otras innovaciones de inferencia.

El entrenamiento se realizó mediante fine-tuning supervisado (SFT) y ajuste por preferencias (DPO) sobre una colección de datasets en turco e inglés. Entre los datasets citados figuran MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, AlicanKiraz0/Turkish-CoT-Instruct-Dataset, erythropygia/ThinkingData-200K-Turkish, yeniguno/turkish-university-entrance-exam-questions, husnu/tquad2, cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset y malhajar/orca_dpo_pairs-tr. No se indica el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en turco e inglés con formato ChatML.
- Razonamiento paso a paso con profundidad seleccionable mediante etiquetas think en el prompt.
- Razonamiento matemático y resolución de problemas de tipo STEM (los datasets de entrenamiento incluyen Turkish-STEM-DPO y preguntas de exámenes de acceso a la universidad turcos).
- Escritura en turco y traducción entre turco e inglés.
- Instrucciones conversacionales multi-turno (pipeline text-generation, conversational).
- Cadena de pensamiento (CoT) entrenada explícitamente con Turkish-CoT-Instruct y ThinkingData-200K-Turkish.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales (visión o audio) en la información disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo gestiona diálogos multi-turno en turco con formato ChatML, adecuado para atención al cliente o soporte en mercados turcoparlantes donde escasean modelos abiertos de calidad.
- Resolución de problemas matemáticos y STEM: entrenado con datasets de DPO específicos de STEM y preguntas de exámenes universitarios turcos, puede usarse como tutor o generador de soluciones paso a paso.
- Traducción turco-inglés: su bilingüismo tr/en permite tareas de traducción y adaptación de contenidos entre ambos idiomas.
- Generación de contenido en turco: redacción de artículos, correos y textos comerciales con calidad lingüística nativa, aprovechando el fine-tuning sobre datasets SFT turcos.
- Razonamiento con modo think: para tareas que requieren cadena de pensamiento explícita (análisis, planificación, depuración lógica), se puede activar el modo de razonamiento mediante etiquetas think en el prompt.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_M (5,70 GB) o IQ4_XS (5,11 GB) permiten ejecutar el modelo en GPU de consumo o incluso en CPU con llama.cpp, útil para prototipado y aplicaciones offline.
- Investigación en NLP turco: como checkpoint abierto de 9B con licencia comunitaria, sirve de base para experimentos de fine-tuning y evaluación en tareas turcas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): bf16 ~18 GB; Q8_0 ~9,6 GB; Q6_K ~7,7 GB; Q5_K_M ~6,6 GB; Q4_K_M ~5,7 GB; IQ4_XS ~5,1 GB; Q3_K_M ~4,6 GB.
- GPU recomendadas: para bf16, A100 40 GB o H100; para cuantizaciones Q4/Q5, RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más usando Q4_K_M o inferiores; en 6 GB con cuantizaciones Q3 o IQ3.
- Opciones de despliegue: llama.cpp (versión b13311 o superior, usada para la cuantización), Ollama, LM Studio, y cualquier runtime compatible con GGUF; también vLLM o TGI si se usa el checkpoint original en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning (GGUF) | 9B | No disponible | tr, en | bilge-community-1.0 | Hugging Face (bartowski) |
| Qwen3-8B | 8B | No disponible en esta ficha | Multilingüe (incluye turco) | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K (según documentación pública) | Multilingüe | Llama 3.1 Community License | Hugging Face |

La comparativa se basa en la categoría (modelos de ~8-9B con capacidades de razonamiento). KTS-Bilge-9B-Reasoning destaca por su especialización en turco y su licencia comunitaria propia, mientras que Qwen3-8B y Llama 3.1 8B ofrecen licencias más permisivas o conocidas y contextos documentados. No hay datos de benchmarks para comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado mayoritariamente con datos en turco, puede presentar sesgos culturales y lingüísticos específicos de ese corpus.
- Riesgo de alucinación: como todo modelo de 9B, puede generar información incorrecta, especialmente en dominios fuera de su entrenamiento; el modo de razonamiento no elimina este riesgo.
- Limitaciones de contexto e idioma: solo se declaran turco e inglés; el rendimiento en otros idiomas no está garantizado. La longitud de contexto no está especificada, lo que dificulta planificar aplicaciones con ventanas largas.
- Restricciones de licencia: la licencia bilge-community-1.0 es una licencia comunitaria propia; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que las condiciones exactas no se detallan en la información proporcionada.
- Caveats para producción: el modelo está etiquetado como "experimental" en el Hub; no hay benchmarks publicados ni datos de latencia/throughput; la model card indica que la descripción del modelo es generada por IA, por lo que conviene verificar las afirmaciones.
- El repo GGUF ocupa 128,6 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/AlperKTS_KTS-Bilge-9B-Reasoning-GGUF
- Modelo base: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- llama.cpp (release b13311): https://github.com/ggml-org/llama.cpp/releases/tag/b13311
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Licencia: https://huggingface.co/bartowski/AlperKTS_KTS-Bilge-9B-Reasoning-GGUF/blob/main/LICENSE
