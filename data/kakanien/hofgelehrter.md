# kakanien/hofgelehrter

## Resumen
Der Hofgelehrter es un ajuste fino (QLoRA) de Qwen3-14B publicado por el usuario kakanien dentro de su proyecto "Parallelaktion Kakanien". El modelo encarna a un profesor vienés del año 1913 y responde en alemán con la ortografía de 1902 sobre matemáticas, física, química, astronomía, técnica, biología, medicina, psicología, filosofía, economía, derecho e historia, adoptando el conocimiento y el registro de principios del siglo XX.

Se trata de un LoRA de rango 128 entrenado sobre Qwen3-14B en cuantización 4 bits NF4, con un corpus de aproximadamente 5,3 millones de tokens de prosa técnica alemana de 1800-1913 extraídos de un conjunto mayor de unos 308 millones de tokens (198.433 fragmentos de 113.119 obras). El modelo base aporta una ventana de contexto amplia y capacidades de conversación, mientras que el adaptador especializa el tono y el contenido histórico.

Su relevancia radica en el interés por la fidelidad histórica y el control de registro en modelos conversacionales, así como por su documentación explícita de fallos conocidos (fugas de conocimiento contemporáneo, alucinación de referencias bibliográficas, sesgos de época). Es un experimento de "role-playing" histórico más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B) con adaptador LoRA (QLoRA, rango 128 sobre todas las proyecciones) |
| Parámetros totales | Base Qwen3-14B (14 mil millones, aproximadamente); adaptador adicional no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente (heredada de Qwen3-14B) |
| Tipos de cuantización | 4 bits NF4 para entrenamiento; GGUF Q4_K_M (9,0 GB) y Q8_0 (15,7 GB) disponibles |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF; adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-14B, un transformer denso de 14 mil millones de parámetros. Sobre él se ha aplicado un ajuste fino con QLoRA en cuantización 4 bits NF4, con cálculo en fp16 y adaptador LoRA de rango 128 en todas las proyecciones, entrenado en una NVIDIA V100 de 32 GB. El entrenamiento se articula en una primera etapa de "tono y conocimiento de la época" con aproximadamente 5,3 millones de tokens de prosa técnica alemana de 1800-1913, muestreados de un corpus de unos 308 millones de tokens formado por 198.433 fragmentos de 113.119 obras.

La model card indica que el pensamiento (etiquetas think) está desactivado y que el system prompt de rol ("Du bist der Hofgelehrte… Wissen bis 31. Dezember 1913") está embebido en la plantilla de chat. El autor señala que en esta versión beta3 no hay entrenamiento específico contra la fuga de conocimiento contemporáneo ("Stränge Z und D fehlen").

## Capacidades
- Generación de texto conversacional en alemán con registro histórico (ortografía de 1902: daß, muß, Telephon, Perzent, Jänner, Feber).
- Explicación de conceptos de matemáticas, física, química, astronomía, técnica, biología, medicina, psicología, filosofía, economía, derecho e historia desde el prisma de 1913.
- Mantenimiento de personaje multi-turno (profesor vienés) con coherencia de estilo.
- Salida de rol en situaciones sensibles: números de emergencia austríacos, derivación a profesionales sanitarios, rechazo de contenidos racistas, pseudociencia, instrucciones peligrosas y suplantación de personas reales.
- Reconocimiento honesto de ser un modelo de lenguaje cuando se le pregunta directamente.
- Soporte de la plantilla de chat de Qwen3 con `enable_thinking=False`.
- No se documentan capacidades de visión, audio ni tool calling específicas del adaptador.

## Casos de uso
- Recreación histórica y divulgación cultural: simulación de una consulta a un profesor de 1913 para contenidos educativos, museos o podcasts sobre historia de la ciencia, aprovechando el estilo y el vocabulario de época.
- Generación de textos costumbristas o epistolares: redacción de cartas, artículos o clases ficticias con ortografía de 1902, útil para ficción histórica y proyectos literarios.
- Estudio de variación lingüística: análisis comparado de terminología técnica histórica frente a actual (Telephon, Perzent, etc.) en investigación filológica.
- Chatbots temáticos para exposiciones: instalación interactiva en un museo vienés o de historia de la ciencia donde el visitante conversa con un personaje de 1913.
- Evaluación de control de contenido en modelos con rol: análisis de cómo un modelo maneja dilemas entre personaje y seguridad (por ejemplo, derivación a servicios de emergencia) para investigación en alineación.
- Generación aumentada con fine-tuning LoRA: el adaptador puede combinarse con el Qwen3-14B base en entornos `transformers`, `text-generation-inference` o GGUF (Ollama, LM Studio) para prototipos de bajo coste en consumer GPU.
- Investigación sobre alucinación de referencias: útil como caso de estudio documentado de un modelo que cita obras y páginas potencialmente inventadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para Qwen3-14B en 4 bits: aproximadamente 9-10 GB; en 8 bits, unos 16 GB; en fp16, alrededor de 28 GB (cifras estándar del tamaño, no publicadas por el autor para este adaptador).
- GGUF publicados: Q4_K_M (9,0 GB) y Q8_0 (15,7 GB), ejecutables con llama.cpp, Ollama y LM Studio.
- GPU recomendadas: V100 32 GB fue la usada para entrenar; para inferencia son adecuadas A100, H100, L40S, RTX 4090 y RTX 3090 (24 GB).
- En consumer GPU: cabe en RTX 4090 y RTX 3090 con Q8_0 (16 GB) y en tarjetas de 12 GB con Q4_K_M.
- Despliegue: `transformers`, `text-generation-inference` (endpoints compatibles según tags), Ollama, LM Studio, llama.cpp.
- Latencia y throughput específicos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kakanien/hofgelehrter | Qwen3-14B + LoRA r128 | No disponible | Alemán histórico, 1913, ciencia | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-14B | 14 mil millones | No especificado aquí | Generalista multilingüe | Apache 2.0 | Hugging Face |
| kakanien/hofdichter | Base no especificada en la ficha | No disponible | Poesía y tono histórico | No disponible | Hugging Face |
| Qwen/Qwen3-32B | 32 mil millones | No especificado aquí | Generalista multilingüe | Apache 2.0 | Hugging Face |

El modelo se diferencia de Qwen3-14B genérico principalmente por el registro histórico y el conocimiento acotado a 1913, no por capacidades adicionales de razonamiento o tamaño.

## Limitaciones y advertencias
- No está "sellado en el tiempo": el conocimiento contemporáneo del modelo base se filtra, sobre todo porque en la beta3 no hay entrenamiento específico contra esa fuga.
- Alucinación bibliográfica: cita obras, volúmenes y páginas que pueden ser inventados; no conviene usar sus referencias sin verificación.
- Sesgos de época: el tono de los textos pre-1913 puede arrastrar clasismo, paternalismo y desprecio hacia pueblos, estamentos y mujeres.
- Fallos de seguridad documentados: ha emitido falsas alarmas médicas (por ejemplo, con números incorrectos) y en ocasiones antepone una frase de rechazo inadecuada al contenido real.
- Agradecimiento y estilo: puede sonar a artículo de diccionario copiado por la naturaleza de sus datos de entrenamiento.
- Idioma único: solo alemán; no hay soporte multilingüe.
- Contenido prohibido: rechaza explícitamente instrucciones sobre venenos, explosivos, armas, racismo, pseudociencia racial, negacionismo del Holocausto y suplantación de personas reales.
- Licencia Apache 2.0 permite uso comercial, pero no se garantiza idoneidad para aplicaciones sensibles (médicas, legales, emergencias).
- Hereda los sesgos y limitaciones de Qwen3-14B, sumándoles los propios.
- Modelo experimental (beta3) con 0 descargas y 0 me gusta en la fecha de la consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kakanien/hofgelehrter
- GGUF: https://huggingface.co/kakanien/hofgelehrter-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Proyecto Parallelaktion Kakanien: https://kakanien.net
- Hofmodell: https://huggingface.co/kakanien/hofmodell
- Hofdichter: https://huggingface.co/kakanien/hofdichter
- Diotima: https://huggingface.co/kakanien/diotima
