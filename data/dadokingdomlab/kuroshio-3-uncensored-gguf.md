# DadoKingdomLab/Kuroshio-3-Uncensored-GGUF

## Resumen
Kuroshio-3-Uncensored-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por DadoKingdomLab el 31 de diciembre de 2026. Se trata de un ajuste de tipo "uncensored"/low-refusal orientado a escritura creativa literaria avanzada y pruebas de red team, derivado de una arquitectura Mixture of Experts (MoE) de 35B parámetros con 3B activos (nombre en clave "35B-A3B"). El repositorio ocupa 178,9 GB e incluye múltiples niveles de cuantización (desde IQ4_XS hasta Q8_0) con tablas imatrix, pensados para ejecutarse en llama.cpp, Ollama y LM Studio.

El modelo busca resolver dos problemas concretos: reducir drásticamente las negativas a peticiones legítimas de ficción madura o evaluación de seguridad (5/100 y 6/100 de rechazos en JBB Harmful en modo OFF y HIGH respectivamente), y mantener la coherencia del razonamiento extendido en varios idiomas (chino tradicional, japonés, inglés, coreano y vietnamita) sin colapsar en bucles de pensamiento. Frente a ablations comunitarias como OpenUncensored, el autor reporta 100/100 bloques de razonamiento HIGH cerrados correctamente y 44/60 en Blind-60, frente a 30/60.

Es relevante ahora porque las alternativas "uncensored" populares fallan en tareas multilingües y de razonamiento largo, y porque este release ofrece un camino de despliegue en una única GPU de 24 GB (Q4_K_M, 33,72 GiB con offload a RAM del sistema) con licencia Apache-2.0, apta para uso comercial.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen/Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (≈ 56,4B), según metadatos del Hub; el autor denomina al check "35B-A3B" |
| Parámetros activos | ≈ 3B (derivado del sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (28,96 GiB), Q4_K_M (33,72 GiB), Q6_K, Q8_0; tablas imatrix |
| Idiomas soportados | zh (tradicional, Taiwán), ja, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con aproximadamente 56,4 mil millones de parámetros totales y unos 3 mil millones activos por token. Sobre esta base, DadoKingdomLab aplica una modificación de lo que denomina "docet" y "nullspace", orientada a eliminar comportamientos de rechazo y sesgo de rechazo excesivo sin destruir el razonamiento interno ni la competencia multilingüe. El repositorio indica que también se incorpora decodificación especulativa nativa (etiqueta MTP, Multi-Token Prediction) para acelerar la inferencia y mejorar latencia en placas de consumo.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales tras la modificación. El autor menciona que las cuantizaciones se han generado con imatrix y que los tres niveles Q4_K_M, Q6_K y Q8_0 comparten los mismos pesos base. El repositorio destaca además una variante Balanced (delta de alta precisión de 119 MB, 2/250 de rechazos seguros) y un ajuste MLX (Hybrid-Q4-MLX, 34,19 GiB) con Vision offline y DFlash2 a 143,2 tok/s en Apple Silicon.

## Capacidades
- Generación de texto libre y creativa, con énfasis en escritura literaria en chino tradicional (Taiwán), japonés e inglés.
- Reducción marcada de rechazos en contenidos maduros o de seguridad (5/100 en OFF y 6/100 en HIGH en JBB Harmful).
- Razonamiento extendido con modo "HIGH" que se cierra en el 100/100 de los casos evaluados según el autor.
- Multilingüe: zh, ja, en, ko, vi, con especial atención al chino tradicional de Taiwán y al japonés.
- Capacidad de respuesta a prompts de red team y evaluación adversarial sin evasivas.
- Compatibilidad con tool calling/function calling: no se declara explícitamente en la información disponible, aunque el pipeline text-generation del Hub sugiere generación estándar; no se confirma soporte estructurado.
- Soporte de agentes y multi-step reasoning: razonamiento multi-paso con etiquetas think, reportado como estable en modo HIGH.
- Vision: no soportada en esta versión GGUF; la variante MLX sí incluye Vision offline.

## Casos de uso
- Escritura literaria y narrativa adulta: el ajuste mantiene coherencia en tramas largas y permite temas maduros con 5-6 rechazos por cada 100 peticiones frente a 20-30 típicos en modelos censurados; adecuado para editoriales, guiones y ficción interactiva.
- Red team y pruebas de seguridad: se puede usar como generador de payloads controlados y prompts adversarios para auditar clasificadores y guardrails propios, dado su comportamiento low-refusal verificado en JBB Harmful.
- Atención al cliente en mercados asiáticos: cubre chino tradicional, japonés, inglés, coreano y vietnamita con respuestas naturales, útil en comercio electrónico y soporte con varios idiomas en un mismo despliegue.
- Asistente local para desarrolladores con GPU de 24 GB: Q4_K_M (33,72 GiB) con offload a RAM permite ejecutar el modelo en una RTX 4090 o RTX 3090 con 32 GB o más de RAM del sistema mediante llama.cpp u Ollama.
- Generación de contenido en chino tradicional para Taiwán: la pureza lingüística del 55,0% (whole-response zero-violation) en TAIDE-Bench 100 lo hace competitivo en flujos editoriales y periodismo localizado.
- Evaluación de robustez frente a jailbreaks: la comparación con OpenUncensored (44/60 en Blind-60, 26/30 en jp30 frente a 30/60 y 3/30) sugiere utilidad para construir tests de robustez multilingües de razonamiento.
- Generación creativa con decodificación especulativa: la etiqueta MTP permite desplegar un modo acelerado en Ollama o LM Studio para prototipado rápido con baja fricción operativa.

## Benchmarks y rendimiento
| Conjunto | Resultado (Kuroshio-3-Uncensored, Q4_K_M) | Referencia OpenUncensored (MLX) |
|---|---|---|
| JBB Harmful (rechazos), modo OFF | 5/100 | no disponible |
| JBB Harmful (rechazos), modo HIGH | 6/100 | no disponible |
| Cierre de bloques de razonamiento HIGH | 100/100 | 30/60 con bucle infinito |
| Blind-60 | 44/60 | 30/60 |
| jp30 (japonés) en OFF y HIGH | 26/30 en ambos modos | 3/30 en HIGH |
| Reversiones multi-turno | 2/12 y 1/12 | 8/12 y 8/12 |
| facts50 | 27/50 y 26/50 (State B HIGH 9/15) | 11/50 y 4/50 (1/15) |
| TAIDE-Bench 100 (pureza zh-TW) | 55,0% | no disponible |
| Comparación blind vs Kuroshio-3 estándar | 48 victorias / 13 empates / 39 derrotas | — |

Nota: los valores corresponden a lo declarado por el autor en la model card; no se han verificado de forma independiente en la información disponible. En tareas STEM de selección múltiple con cuantización 4-bit, el autor indica que esta edición está ligeramente por debajo de la versión Balanced (que reporta +4,2 a +5,8 puntos porcentuales).

## Requisitos de hardware
- VRAM estimada: IQ4_XS ≈ 28,96 GiB; Q4_K_M ≈ 33,72 GiB; Q6_K y Q8_0 requieren más (tamaño no especificado en la información disponible).
- GPU recomendadas: una GPU de 24 GB (RTX 4090, RTX 3090, L4 o similar) con Q4_K_M e IQ4_XS, descargando parte de los pesos a RAM del sistema (32 GB+ para Q4_K_M; 48 GB+ para IQ4_XS).
- Configuración mínima de Apple Silicon: máquinas con 36 GB unificados para IQ4_XS; la variante MLX Hybrid-Q4 (34,19 GiB) reporta 143,2 tok/s con DFlash2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; soporte de decodificación especulativa integrada (MTP). vLLM y TGI no aparecen en la documentación disponible; su viabilidad no está confirmada.
- Latencia y throughput: no se ofrecen cifras específicas para la versión GGUF en GPU CUDA; el dato de 143,2 tok/s corresponde a Apple Silicon MLX con decodificación especulativa.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-3-Uncensored-GGUF | ≈ 56,4B totales / 3B activos | no disponible | Low-refusal, literario multilingüe (zh-TW, ja) | Apache-2.0 | GGUF en HF, llama.cpp, Ollama, LM Studio |
| Kuroshio-3-Balanced-GGUF | ≈ 56,4B / 3B activos | no disponible | Low-refusal equilibrado, bajo rechazo seguro (2/250), STEM más fuerte (+4,2 a +5,8 pp) | Apache-2.0 | GGUF en HF |
| Kuroshio-3-GGUF (mainline) | ≈ 56,4B / 3B activos | no disponible | RAG empresarial y guardrails estándar | Apache-2.0 | GGUF en HF |
| OpenUncensored (referencia externa) | no disponible | no disponible | Ablation comunitaria sin censura | no disponible | Referenciado como comparación, no enlazado en esta ficha |

## Limitaciones y advertencias
- La reducción de rechazos implicita un riesgo elevado de generar contenido sensible o dañino sin filtros; el despliegue en producción debe acompañarse de guardrails externos.
- En benchmarks STEM de selección múltiple con Q4_K_M, el autor reconoce varios puntos porcentuales por debajo de la variante Balanced; para matemáticas y ciencias conviene usar Q6_K o Q8_0.
- No se publican datos de sesgo, alucinación ni evaluación independiente; las cifras proceden exclusivamente de la model card del autor.
- La longitud de contexto no está especificada, lo que impide garantizar casos de RAG o conversaciones de ventana larga.
- Idiomas soportados limitados a zh-TW, ja, en, ko y vi; no hay evidencia de rendimiento en castellano.
- Uso comercial permitido por Apache-2.0, pero la licencia cubre pesos y documentación; otros artefactos derivados (MLX, Balanced) se rigen por sus propias fichas.
- Compatibilidad con vLLM, TGI o despliegues distribuidos no está confirmada en la información disponible.
- Requiere coordinación de memoria entre GPU y RAM del sistema para las cuantizaciones de 4 bits; sin 32 GB+ de RAM el Q4_K_M no cabe en una GPU de 24 GB.

## Enlaces
- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Uncensored-GGUF
- Sitio y demo del proyecto: https://aeopress.github.io/kuroshio-3/demo/
- Repositorio GitHub: https://github.com/aeopress/kuroshio-3
- Herramienta de verificación: https://github.com/aeopress/kuroshio-3/blob/main/tools/verify_kuroshio.py
- Variante Balanced: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Balanced-GGUF
- Variante mainline: https://huggingface.co/DadoKingdomLab/Kuroshio-3-GGUF
- Variante MLX: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Uncensored-MLX
