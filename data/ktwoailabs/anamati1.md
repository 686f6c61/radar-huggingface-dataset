# Ktwoailabs/ANAMATI1

## Resumen

ANAMATI ONE (`ANAMATI1`) es un modelo multimodal de generación de texto e imagen-texto desarrollado por KTwo AI Labs, con 119.401.317.952 parámetros totales (aproximadamente 119,4B) según los pesos en safetensors. Se trata de un Mixture-of-Experts (MoE) disperso con 36 capas de decoder, 128 expertos enrutados (4 activos por token) más un experto compartido, atención Multi-head Latent Attention (MLA) y una ventana de contexto nativa de 256K tokens. Está especialmente orientado al húngaro, inglés y razonamiento multilingüe, con énfasis en gramática, literatura e instrucciones.

La arquitectura incorpora un componente propietario denominado `Anamati1SwiGLUBridge`, un puente residual paralelo con RMSNorm y compuerta SwiGLU (`bridge_dim=256`, unos 113,4M de parámetros dedicados en BF16) integrado en cada capa del decoder, además de una compuerta de salida aprendible (`Anamati1OutputGate`) antes del `lm_head`. Los pesos se distribuyen en FP8 nativo, manteniendo BF16 en visión, cabeza de salida y módulos del puente y la compuerta.

El modelo es relevante por su enfoque en un idioma poco cubierto (húngaro) combinado con un diseño MoE de gran escala y huella activa reducida (unos 6,5B de parámetros enrutados activos más 113,4M del puente), lo que teóricamente permite despliegues más económicos. La licencia Apache 2.0 y la publicación de pesos abiertos facilitan su evaluación y uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Anamati1ForConditionalGeneration` (`model_type: anamati1`), transformer MoE disperso con MLA y puente SwiGLU residual paralelo |
| Parámetros totales | 119.401.317.952 (~119,4B) |
| Parámetros activos | ~6,5B enrutados + 113,4M del puente (~6,6B activos por token) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | FP8 nativo (pesos); preview evaluado en Int4; BF16 en visión, cabeza de salida y módulos puente/compuerta |
| Idiomas soportados | Húngaro (hu), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder de 36 capas con 128 expertos enrutados (4 activos por token) más un experto compartido, y atención Multi-head Latent Attention (MLA). Incluye un codificador de visión nativo para entrada multimodal texto-imagen. Sobre cada capa del decoder se integra el `Anamati1SwiGLUBridge`, un subnetwork residual paralelo de 256 dimensiones con RMSNorm y compuerta SwiGLU, y antes del `lm_head` se aplica un `Anamati1OutputGate` de escalado residual aprendible por canal. Los pesos son FP8 nativos, con BF16 en visión, salida y módulos del puente/compuerta.

El entrenamiento se realizó sobre una mezcla curada de datos húngaros, literarios y multilingües: `saillab/alpaca-hungarian-cleaned` y `MarkSikos2000/hunGECsmall` para instrucción y gramática húngara, clásicos de la literatura húngara de MEK (`mek.oszk.hu`) y `HuggingFaceH4/ultrachat_200k` para chat multilingüe general. La pérdida de entrenamiento pasó de 1,8891 a 1,1307 en 65 pasos de optimización. No se detalla en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en húngaro, inglés y otros idiomas.
- Razonamiento e instrucciones: orientado a seguimiento de instrucciones y gramática.
- Comprensión de imagen-texto (pipeline `image-text-to-text`) mediante codificador de visión nativo.
- Corrección gramatical y ortográfica en húngaro (evaluado en GEC fuera de dominio).
- Conocimiento literario en húngaro a partir de corpus de MEK.
- Capacidades multilingües generales (etiqueta `multilingual`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (reasoning mode): mencionado como pendiente de evaluación en el harness completo; los benchmarks presentados son en modo no-razonamiento.

## Casos de uso

- Corrección gramatical y ortográfica en húngaro: el modelo se entrenó con `hunGECsmall` y se evaluó en GEC fuera de dominio, por lo que encaja en pipelines de revisión de textos húngaros (documentos, prensa, publicaciones).
- Atención al cliente en húngaro e inglés: su ventana de 256K tokens permite gestionar conversaciones multi-turno con historial largo y contexto documental extenso.
- Procesamiento de documentos con imagen: al ser `image-text-to-text`, puede extraer y razonar sobre contenido de capturas, escaneos o figuras en flujos documentales.
- Generación y análisis literario en húngaro: el entrenamiento con clásicos de MEK lo hace adecuado para tareas de resumen, análisis estilístico o generación asistida en literatura húngara.
- Asistentes multilingües con foco en húngaro: útil para organizaciones que necesitan cobertura de un idioma poco atendido por modelos generalistas.
- Procesamiento por lotes de alto volumen: la tarifa de batch del autor (descuento del 50%) y la huella activa de ~6,6B lo orientan a pipelines asíncronos de GEC y documentos.
- Despliegue autoalojado con pesos abiertos: la licencia Apache 2.0 y el formato FP8/Int4 permiten integrarlo en infraestructura propia (según el autor, cabe en una H100/A100 de 80GB en Int4, 62,3 GiB, o en 2×80GB en FP8).

## Benchmarks y rendimiento

Los resultados publicados corresponden a una preview en Int4 sobre ZeroGPU, en chat plano sin system prompt y modo no-razonamiento (`n=81` llamadas). El autor advierte que el harness estandarizado completo (FP8 nativo, plantillas oficiales y modo razonamiento) está pendiente.

| Benchmark | Métrica | ANAMATI ONE (Int4 preview) | Mistral Small 4 (no-R) | Mistral Small 4 (reasoning) |
|---|---|---|---|---|
| AA Intelligence Index v5.0.2 | Compuesto (estimado) | 1,76 (muestra 2) | no disponible | 4,30 (muestra 4) |
| AA-Omniscience v1.1 | Precisión (`n=42`) | 14,3% | no disponible | 21,4% |
| MMLU-Pro | No truncado (`n=10`) | 40,0% | no disponible | 78,0% |
| MMLU-Pro | Estricto all-14 (`n=14`, `max_tokens=256`) | 28,6% | no disponible | 78,0% |
| IFBench | Estricto por regla (`n=12`) | 25,0% | no disponible | no disponible |
| IFBench | Loose / estricto (`n=10`) | 20,0% / 10,0% | 32,8% | 48,2% |
| Hungarian GEC (OOD) | Gramática y puntuación | 4/5 fuerte | no disponible | no disponible |
| Latencia de inferencia | Media respuesta corta (ZeroGPU Int4) | 11,0 s | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: según el autor, 62,3 GiB en Int4 (cabe en una GPU de 80GB) y 2×80GB para FP8 nativo.
- GPU recomendadas: H100 o A100 de 80GB para Int4 en una sola tarjeta; 2×80GB para FP8.
- GPU de consumo: no disponible; el tamaño total (~119,4B) y el repo de 121,2 GB hacen improbable su ejecución en GPUs de consumo sin cuantización agresiva no documentada.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `trust_remote_code=True`; el autor menciona despliegue autoalojado y tiers de API. No se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: latencia media de 11,0 s para respuestas cortas en la preview Int4 sobre ZeroGPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANAMATI ONE | ~119,4B totales, ~6,6B activos (MoE) | 256K | MMLU-Pro 40,0% (Int4 preview); IFBench 20,0%/10,0% | Apache 2.0 | Pesos abiertos en HF |
| Mistral Small 4 | no disponible | no disponible | MMLU-Pro 78,0% (reasoning); IFBench 32,8% (no-R) / 48,2% (R) | no disponible | no disponible |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con Mistral Small 4 aparece en la model card del autor, pero las cifras de ANAMATI ONE corresponden a una preview Int4 sin harness completo, por lo que no son directamente equiparables a las del modelo de referencia.

## Limitaciones y advertencias

- Los benchmarks publicados son preliminares, en Int4, sin system prompt y en modo no-razonamiento; el harness completo aún no está disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad más allá de AA-Omniscience (14,3% de precisión en la preview).
- Rendimiento inferior a Mistral Small 4 en MMLU-Pro e IFBench según los datos del propio autor.
- Cobertura lingüística centrada en húngaro e inglés; el resto de idiomas multilingües no está cuantificado.
- Requiere `trust_remote_code=True` por el código personalizado (`custom_code`), lo que implica ejecutar código del autor.
- El entrenamiento reportado es muy corto (65 pasos de optimización), lo que puede limitar la robustez general.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias y el código personalizado antes de producción.
- Huella de hardware elevada: 121,2 GB de repo y necesidad de GPU de 80GB o superior en FP8.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ktwoailabs/ANAMATI1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Ktwoailabs/ANAMATI1-demo
- Sitio web del autor: https://ktwo.dev
- Tipografía Summit Sans (SIL OFL 1.1): https://github.com/tczollie/summit-sans
- Corpus literario húngaro MEK: https://mek.oszk.hu
- Dataset `saillab/alpaca-hungarian-cleaned`: https://huggingface.co/datasets/saillab/alpaca-hungarian-cleaned
- Dataset `MarkSikos2000/hunGECsmall`: https://huggingface.co/datasets/MarkSikos2000/hunGECsmall
- Dataset `HuggingFaceH4/ultrachat_200k`: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
