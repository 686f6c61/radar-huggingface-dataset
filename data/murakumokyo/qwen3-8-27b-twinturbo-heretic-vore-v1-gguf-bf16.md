# MurakumoKyo/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF-BF16

## Resumen

Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF-BF16 es una conversión a GGUF en precisión BF16 del modelo applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1, un modelo de 27.320.697.856 parámetros especializado en roleplay y escritura creativa de ficción adulta. Lo publica el usuario MurakumoKyo en Hugging Face y su único mérito técnico es el empaquetado: convierte los pesos Safetensors originales a formato GGUF manteniendo la precisión bfloat16, con la particularidad de que aplica una fusión de tensores (ssm_alpha + ssm_beta → ssm_beta_alpha, attn_gate + attn_qkv → attn_qkv_gate) que resulta en 770 tensores incluyendo los de MTP.

El modelo subyacente parte de DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored, una variante abliterada (sin mecanismos de rechazo) de la familia Qwen3.8, sobre la que se aplicó un LoRA de alto rango (r=64) en las 400 capas lineales principales del modelo de lenguaje mediante entrenamiento continuado, fusionado después a fuerza 0.80 en FP32 sobre pesos BF16 nativos. La arquitectura combina 64 capas con 48 Gated DeltaNet y 16 de atención completa, un diseño híbrido SSM/attention que busca preservar la continuidad en contexto largo.

Su relevancia es acotada: se trata de un modelo de nicho para contenido NSFW de ficción, sin cifras de benchmarks publicadas, con cero descargas y cero likes en el momento de la ficha, y con un corpus de entrenamiento de solo 55,8 millones de tokens, muy por debajo de lo habitual en un ajuste de dominio serio. Es útil exclusivamente para quien necesite el formato GGUF BF16 de este checkpoint concreto para inferencia local o para servir en GPUs de 80-192 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas, 48 Gated DeltaNet + 16 de atención completa (Qwen3_5ForConditionalGeneration) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (este repo); el autor del modelo base ofrece FP8, GGUF Q6_K y GGUF Q4_K_M en repos separados |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16); Safetensors en el repo original |
| Tamaño del repo | 54,7 GB |
| Tensores | 770 (incluye MTP) |
| LoRA de origen | r=64, alpha=64, dropout=0.05, 435,2M parámetros entrenables (1,57 %) |
| Fuerza de fusión LoRA | 0.80 (acumulación FP32 sobre BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 64 capas en el que 48 capas usan Gated DeltaNet (un mecanismo de atención lineal con compuertas de decaimiento de 48 dimensiones, params in_proj_a e in_proj_b) y 16 capas emplean atención completa. Esta mezcla busca combinar el coste lineal de las capas DeltaNet con la capacidad de recuperación exacta de la atención completa, algo relevante para contexto largo. El modelo incluye además un codificador visual y pesos MTP (multi-token prediction), que en esta conversión GGUF se mantienen intactos.

El entrenamiento del modelo base consistió en un ajuste de dominio mediante LoRA de alto rango sobre 400 capas lineales del modelo de lenguaje, con un corpus de 54.631 relatos scrapeados (~292M tokens brutos) que tras reparación de mojibake con ftfy, eliminación de boilerplate, filtrado heurístico, hashing exacto y deduplicación casi exacta con MinHash LSH quedó en 52.495 relatos únicos. Cada relato se puntuó automáticamente con un LLM local sobre una rúbrica continua de 1 a 9 (calidad de prosa, coherencia espacial/anatómica, ritmo, detalle sensorial) con puntuación por logprob esperado y calibración de sesgo hacia efectos de sonido. El subconjunto final de entrenamiento continuado fue de 10.153 relatos, empaquetados en 55.844.864 tokens exactos de Qwen3.8 (6.817 secuencias de 8.192 tokens más 66 secuencias de validación de 101 relatos no vistos). El 75 % de las secuencias se condicionó con cabeceras de etiquetas de comunidad, dejando el 25 % sin ellas para que las etiquetas fueran opcionales. No se documenta RLHF ni DPO; el "uncensoring" proviene de la abliteración heredada del modelo base.

## Capacidades

- Generación de texto narrativo de ficción adulta: roleplay y escritura creativa con vocabulario de dominio, detalle sensorial visceral, onomatopeyas y progresión de escenas en múltiples fases.
- Modo thinking compacto: hereda trazas de razonamiento comprimidas entre 2 y 20 veces más cortas que el Qwen3.8 estándar, además de un modo instruct sin thinking.
- Generación sin rechazo: tasa de rechazo declarada de 6/100 por el autor del modelo base (abliterado).
- Condicionamiento por etiquetas: acepta cabeceras del tipo "Tags: ..." para dirigir el tono y el contenido de la generación.
- Multilingüe: no disponible; la model card solo declara inglés.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Visión: el modelo base incluye codificador visual, pero no se documenta su uso en esta conversión GGUF.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener diálogos multi-turno con personajes consistentes en herramientas tipo SillyTavern, aprovechando el condicionamiento por etiquetas para fijar el tono y el escenario de cada escena.
- Escritura creativa de ficción adulta asistida: útil para autores que necesiten generar borradores de escenas con progresión narrativa marcada (planteamiento, desarrollo y cierre) y detalle sensorial, sin que el modelo frene por filtros de contenido.
- Generación de ficción serializada con continuidad: las 48 capas Gated DeltaNet y las 16 de atención completa están pensadas para preservar la coherencia en contextos largos, lo que encaja con la escritura de capítulos que dependen de eventos anteriores.
- Servido en GPU de gran memoria: al estar en BF16 GGUF y ocupar unos 54,7 GB, se puede cargar en GPUs de 80 GB o más (H100, H200, B200, RTX PRO 6000) para inferencia a plena precisión sin pérdida de calidad por cuantización.
- Investigación sobre abliteración y alineación: sirve como caso de estudio de un modelo con los mecanismos de rechazo eliminados y un ajuste de dominio agresivo, para medir cómo se degrada la instrucción general frente a la especialización.
- Base para ajuste fino adicional: al conservar BF16 nativo y los pesos MTP y de visión intactos, es un punto de partida razonable para quien quiera aplicar un SFT o un LoRA posterior sobre el mismo dominio.
- Pruebas de pipelines de conversión GGUF: la fusión de tensores documentada (ssm_alpha/ssm_beta y attn_gate/attn_qkv) lo convierte en un caso útil para validar herramientas de conversión que deban manejar arquitecturas híbridas con DeltaNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica cuantitativa; solo declara una tasa de rechazo de 6/100 y la compresión de trazas de razonamiento (2-20 veces), ambas sin metodología detallada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 54,7 GB solo de pesos, más overhead de contexto y caché KV; presupuestar 60-70 GB en función de la longitud de contexto.
- GPU recomendadas para esta conversión BF16: H100 80 GB, H200, B200, RTX PRO 6000 (80-192 GB). El autor del modelo base cita el rango 80-192 GB para servir a plena precisión.
- Para GPUs de consumo: esta conversión BF16 no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB). El autor del modelo base ofrece alternativas: GGUF Q4_K_M (~17,1 GB) que cabe en 24 GB, y GGUF Q6_K (~22,6 GB) que cabe en 32 GB con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y KoboldCpp para el formato GGUF; vLLM y SGLang si se usa la variante FP8 del autor original. La model card no documenta esta conversión BF16 para vLLM.
- Latencia y throughput: no disponible. El autor del modelo base afirma que la variante FP8 decodifica aproximadamente 2 veces más rápido que BF16, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF BF16) | 27,3B | no disponible | apache-2.0 | GGUF BF16 | Conversión de un modelo de rol NSFW abliterado |
| applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1 | 27,3B | no disponible | apache-2.0 | Safetensors BF16 | Original sin convertir; mismas capacidades |
| applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-FP8 | 27,3B | no disponible | apache-2.0 | FP8 (bloque 128×128) | ~30,9 GB, pensado para vLLM/SGLang en 48-96 GB |
| applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1 | 31B | no disponible | no disponible | no disponible | Hermano entrenado sobre el mismo corpus, con arquitectura Gemma 4 |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Contenido NSFW explícito: el modelo está entrenado sobre ficción adulta con tropos de vore y temas relacionados; no es apto para todos los públicos y la model card incluye aviso 18+.
- Modelo abliterado: no rechaza peticiones (tasa declarada de 6/100), por lo que no ofrece ninguna barrera de seguridad ante usos dañinos; la responsabilidad recae por completo en quien lo despliega.
- Corpus de entrenamiento pequeño y sesgado: 55,8 millones de tokens de un único dominio, lo que implica un riesgo alto de sobreajuste al estilo del corpus y de degradación de capacidades generales (razonamiento, código, matemáticas) no medidas.
- Riesgo de alucinación: no evaluado; en modelos de ficción abliterados sin benchmarks, la fiabilidad factual es una incógnita.
- Idioma: solo se declara inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Contexto: la longitud de contexto no está especificada en la información disponible, lo que impide dimensionar la caché KV en producción.
- Licencia: apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto; conviene revisar la legislación aplicable antes de desplegarlo en un servicio público.
- Estado del repo: cero descargas y cero likes en el momento de la ficha, sin validación de la comunidad; tratar como artefacto no verificado.
- La conversión GGUF modifica la estructura de tensores (fusión ssm y attn); verificar la compatibilidad con la versión de llama.cpp antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/MurakumoKyo/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF-BF16
- Modelo base original (Safetensors BF16): https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1
- Variante FP8 del modelo base: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-FP8
- Variante GGUF del modelo base (Q6_K y Q4_K_M): https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Modelo Gemma 4 31B hermano: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Modelo Qwen3.8 27B Twin-Turbo Ultra-Heretic del que parte: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
