# axom-ai/axomai-brain-progya-8b

## Resumen

Axom AI Brain — Progya 8B es un modelo de lenguaje conversacional desarrollado por axom-ai, un proyecto de IA soberana centrado en la lengua asamesa y el contexto sociocultural del nordeste de la India. Se construye mediante ajuste fino supervisado (SFT) sobre Meta Llama 3.1 8B Instruct, partiendo de un corpus propietario de instrucciones y diálogos en asames (axomai-assamese-sft-corpus) que el autor cifra en más de 50 millones de diálogos verificados. El objetivo declarado es cubrir el hueco de los modelos abiertos en asames, una lengua con más de 30 millones de hablantes y escasa representación en los grandes modelos multilingües.

Técnicamente es un transformer decoder de 8.030 millones de parámetros con vocabulario BPE de 128.256 tokens, contexto nativo de 8.192 tokens (extensible hasta 128.000 mediante RoPE) y pesos publicados tanto en safetensors como en GGUF Q4_K_M. El modelo se distribuye con pesos completos de adaptador LoRA en 16 bits, lo que permite reproducir el ajuste o fusionarlo con la base. Su propuesta de valor principal es la fidelidad ortográfica del asames (glifos ৰ y ৱ), el conocimiento de historia y cultura regional y la capacidad de ejecutarse en CPU con 8 GB de RAM.

Es relevante ahora porque ejemplifica la tendencia de modelos "soberanos" de nicho: ajustes de bajo coste sobre bases abiertas que priorizan una lengua y un dominio concretos frente al multilingüismo genérico. No obstante, sus benchmarks son internos y no verificables de forma independiente, y la licencia es propietaria, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Meta Llama 3.1), ajuste fino SFT |
| Parametros totales | 8.030.261.312 (8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens nativos; extensible hasta 128.000 vía RoPE |
| Tipos de cuantizacion | GGUF Q4_K_M (4,58 GB); BF16; adaptador LoRA 16 bits |
| Idiomas soportados | Asames (as) e inglés (en) |
| Licencia | Other (propietaria y confidencial, según la model card) |
| Formato de pesos | Safetensors, GGUF, adaptador LoRA (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1 8B Instruct: transformer decoder denso con atención por grupos (GQA), RoPE para extensión de contexto y tokenizador BPE de 128.256 entradas. El ajuste se realizó con PyTorch, Unsloth y Hugging Face TRL, y se publican los pesos completos del adaptador LoRA en 16 bits junto con el modelo fusionado. La model card menciona 97 fases de expansión estructurada sobre el corpus axomai-assamese-sft-corpus, descrito como 50.704.480 diálogos instructivos verificados (162,37 GB de corpus maestro), aunque no se detalla la composición exacta ni la proporción de datos sintéticos o traducidos.

No se documentan detalles sobre RLHF, DPO ni preferencias humanas; el proceso descrito es exclusivamente SFT. Tampoco se especifica el número total de tokens de entrenamiento ni la mezcla entre asames e inglés. Las innovaciones destacadas por el autor son de naturaleza lingüística más que arquitectónica: tokenización nativa de UTF-8 asames, énfasis en honoríficos (আপুনি / তুমি / তই) y rechazo de artefactos de transliteración bengalí.

## Capacidades

- Generación de texto conversacional multi-turno en asames e inglés.
- Traducción zero-shot de inglés a asames y resumen de documentos.
- Razonamiento matemático con cadena de pensamiento (chain-of-thought).
- Conocimiento de historia y cultura regional: dinastía Ahom, Lachit Borphukan, Buranjis, tradición vaisnava (Srimanta Sankardev, Madhavdev) y literatura asamesa moderna.
- Competencia administrativa y legal: normativa de rentas de Assam, ILRMS, Mission Basundhara, Orunodoi y temarios SEBA/AHSEC.
- Ortografía asamesa nativa con predicción correcta de ৰ (U+09F0) y ৱ (U+09F1).
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente en asames: el modelo puede gestionar conversaciones multi-turno con honoríficos adecuados y contexto de hasta 8.192 tokens, útil para servicios públicos o telecos que operan en Assam y necesitan respuestas en lengua local.
- Traducción de documentación oficial: traducción inglés-asames de normativa, formularios y comunicados administrativos, aprovechando el entrenamiento declarado en marcos legales regionales.
- Asistente educativo para temarios SEBA/AHSEC: resolución de dudas de historia, literatura y gramática asamesa, con explicaciones paso a paso.
- Preservación cultural y patrimonio: generación de material divulgativo sobre tradición vaisnava, dinastía Ahom y folclore, con ortografía nativa correcta.
- Despliegue en edge o entornos sin GPU: con el GGUF Q4_K_M (4,58 GB) puede ejecutarse en CPU con 8 GB de RAM mediante llama.cpp u Ollama, lo que permite llevar el modelo a portátiles modestos o dispositivos de campo.
- Generación de contenido localizado: redacción de textos de marketing, noticias o redes sociales en asames con registro formal o coloquial según el honorífico elegido.
- Prototipado de asistentes bilingües: combinación de inglés y asames en un mismo hilo conversacional para equipos que trabajan en ambos idiomas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card, sobre un benchmark interno de 5.000 preguntas en asames. No se han verificado de forma independiente.

| Modelo | Pureza ortográfica asamesa | QA historia y cultura de Assam | Gramática y honoríficos | Traducción EN→AS zero-shot |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (base) | 48,2 % | 41,5 % | 52,0 % | 61,4 % |
| Gemma-2-9B-IT | 51,0 % | 44,2 % | 56,8 % | 63,1 % |
| Sarvam-1 (2B) | 68,4 % | 58,7 % | 67,2 % | 69,5 % |
| Axom AI Brain — Progya 8B | 98,6 % | 94,8 % | 96,4 % | 91,2 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6 GB en cuantización 4 bits; 16 GB en BF16 (según la model card).
- CPU: 8 GB de RAM con el GGUF Q4_K_M (4,58 GB), ejecución 100 % offline.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 en BF16.
- Cabe en GPU de consumo: sí, en 4 bits con 6 GB de VRAM (RTX 3050/4060 y superiores) y en BF16 con 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090).
- Opciones de despliegue: Ollama (comando `ollama run hf.co/axom-ai/axomai-brain-progya-8b:...`), llama.cpp / llama-cpp-python, transformers, text-generation-inference (tag declarado) y endpoints compatibles.
- Latencia y throughput: no disponibles. El autor afirma "ultra-low latency" en CPU sin aportar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Axom AI Brain — Progya 8B | 8,03 B | 8.192 (128.000 vía RoPE) | as, en | Propietaria | Asames soberano |
| Meta Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Multilingüe (8 oficiales) | Llama 3.1 Community | Propósito general |
| Gemma-2-9B-IT | 9 B | 8.192 | Multilingüe | Gemma Terms | Propósito general |
| Sarvam-1 (2B) | 2 B | No disponible | Lenguas indias | No disponible | Lenguas de la India |

La comparación de rendimiento solo puede hacerse con los datos internos del autor (ver sección de benchmarks), que sitúan a Progya por delante en tareas específicas de asames. No hay evaluaciones independientes que permitan contrastar estas cifras con Llama 3.1 o Gemma 2 en tareas generales.

## Limitaciones y advertencias

- Los benchmarks son internos, sobre un conjunto de evaluación propio y sin verificación externa; deben tomarse con cautela.
- La licencia es propietaria y confidencial ("Proprietary & Confidential"), lo que puede impedir el uso comercial, la redistribución o la modificación sin autorización expresa. Conviene revisar los términos antes de producción.
- El corpus de entrenamiento (más de 50 millones de diálogos) no está descrito en detalle; se desconoce la proporción de datos sintéticos, traducidos o generados automáticamente, lo que aumenta el riesgo de sesgos y de errores factuales reproducidos.
- Riesgo de alucinación en datos históricos, legales y administrativos: el énfasis en normativa regional no garantiza exactitud jurídica; no debe usarse como fuente legal sin verificación.
- Contexto nativo limitado a 8.192 tokens; la extensión a 128.000 vía RoPE no está validada empíricamente en la información disponible.
- Cobertura limitada a asames e inglés; el rendimiento en otras lenguas de la India o en español no está documentado.
- El modelo base Llama 3.1 impone sus propias restricciones de uso (política de Llama 3.1 Community License), que se suman a la licencia del ajuste.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debería asumirse su disponibilidad en pipelines automatizados.
- El autor afirma ejecución "ultra-low latency" en CPU sin aportar mediciones; el rendimiento real dependerá del hardware y de la implementación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axom-ai/axomai-brain-progya-8b
- Dataset de ajuste: https://huggingface.co/datasets/axom-ai/axomai-assamese-sft-corpus
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- GGUF Q4_K_M: https://huggingface.co/axom-ai/axomai-brain-progya-8b/blob/main/Meta-Llama-3.1-8B-Instruct.Q4_K_M.gguf
- Perfil del autor: https://huggingface.co/axom-ai
