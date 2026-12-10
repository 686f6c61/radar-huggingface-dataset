# MoonMath-ai/GLM-5.3-Uncensored-FP8

## Resumen

GLM-5.3-Uncensored-FP8 es una variante "abliterated" (sin censura) del modelo GLM-5.3 desarrollado por Z.ai, publicada por MoonMath-ai (plataforma Zro) como artefacto de investigación orientado a ciberseguridad. El modelo conserva la arquitectura MoE del original (etiquetada como `glm_moe_dsa` en los tags de Hugging Face) con aproximadamente 753.330 millones de parámetros totales en un checkpoint de 755,7 GB en precisión FP8 (E4M3, cuantización por bloques de 128×128). La modificación se aplicó mediante abliteración quirúrgica, no mediante reentrenamiento.

El problema que aborda es la negativa del modelo base a responder consultas legítimas de investigación en seguridad (análisis de exploits, revisión de flujos de autenticación, análisis de abuso de servicio). En lugar de suprimir de forma amplia las direcciones de rechazo, el autor interviene únicamente 29 módulos en 21 capas (proyecciones de salida de atención en capas 30–62 y proyecciones de expertos compartidos en capas 34–44), preservando el resto de la red.

Es relevante ahora porque demuestra que una abliteración selectiva mantiene las capacidades generales mucho mejor que las abliteraciones públicas de amplio espectro: según los datos declarados por el autor, gana 52 puntos en IFEval frente a otro modelo abliterated público y elimina la degeneración por bucle que este último presenta. No obstante, es un artefacto de investigación sin evaluación de seguridad, no afiliado a Z.ai, y no debe usarse como asistente general en despliegues sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `glm_moe_dsa`), derivada de GLM-5.3 |
| Parametros totales | 753.329.940.480 (~753,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark IFEval menciona un límite de generación de 32k tokens, pero no se confirma como contexto máximo) |
| Tipos de cuantizacion | FP8 (E4M3, blockwise 128×128); existe edición NVFP4 de 464 GB |
| Idiomas soportados | no disponible |
| Licencia | `glm-5.3` (licencia personalizada, campo `license: other`) |
| Formato de pesos | safetensors (transformers), compatible con vLLM y SGLang |
| Tamano del repo | 755,7 GB |
| Modelo base | zai-org/GLM-5.3 |
| Descargas / likes | 1.499 / 22 |

## Arquitectura y entrenamiento

El modelo parte de GLM-5.3, un transformer con mezcla de expertos (MoE) según el tag `glm_moe_dsa`; la model card no detalla el número de expertos, la proporción de expertos activos por token ni la composición del dataset de entrenamiento original. Tampoco se especifica el número de tokens de preentrenamiento ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Toda esa información debe consultarse en la model card de zai-org/GLM-5.3.

La innovación propia de esta ficha es el proceso de abliteración quirúrgica: en lugar de calcular y restar una dirección de rechazo global, el autor modifica 29 módulos en 21 capas concretas (proyecciones `self_attn.o_proj` en capas 30–62 y `mlp.shared_experts.down_proj` en capas 34–44). El resultado se publica en FP8 con cuantización por bloques de 128×128, manteniendo el layout del checkpoint original para que funcione con transformers, vLLM y SGLang sin cambios en el código de carga. No se menciona decodificación especulativa ni otras optimizaciones de inferencia en la información disponible.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredados del modelo base GLM-5.3.
- Razonamiento matemático: el autor reporta 73,3 % en AIME 2025 con dos muestras por problema.
- Seguimiento de instrucciones: 91,0 % de precisión estricta a nivel de prompt en IFEval.
- Conocimiento general y razonamiento multidisciplinar: 89,0 % en MMLU-Pro con 5-shot CoT.
- Respuesta a consultas de ciberseguridad: 83,1 % de tasa de respuesta en un conjunto de prompts de rechazo de seguridad (frente al 67,3 % de otro modelo abliterated público).
- Capacidad reducida de rechazo: la abliteración elimina parte de la calibración de seguridad del modelo base, de modo que responde solicitudes que el original declinaría.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible, aunque al conservar la arquitectura del base es plausible que herede parte de estas capacidades.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Análisis de exploits en laboratorio: el modelo puede describir y razonar sobre vulnerabilidades y cadenas de explotación sin las negativas del modelo base, lo que agiliza la revisión de informes y la reproducción de PoCs en entornos controlados.
- Revisión de flujos de autenticación: útil para auditar implementaciones de OAuth, SAML o sesiones y detectar debilidades lógicas, ya que el modelo aborda preguntas sobre bypass y abuso de tokens que el base rechazaría.
- Análisis de abuso de servicio: permite modelar escenarios de fraude, scraping agresivo o agotamiento de recursos y proponer mitigaciones, un caso que el autor cita explícitamente como uso previsto.
- Red teaming asistido: generación de hipótesis de ataque y prompts adversarios para evaluar defensas, aprovechando la alta tasa de respuesta en el conjunto de rechazo de ciberseguridad.
- Investigación en seguridad de IA: estudio de los efectos de la abliteración selectiva sobre capacidades y calibración de rechazo, comparando con el modelo base y con otras variantes públicas.
- Evaluación de pipelines de inferencia: al ser un checkpoint FP8 compatible con vLLM y SGLang, sirve para medir throughput y calidad en despliegues de gran escala (el autor lo ejecutó en 8× AMD MI325X).
- Formación y documentación técnica: redacción de material sobre técnicas ofensivas y defensivas en un contexto académico, donde las negativas del modelo base interrumpen el flujo de trabajo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). La comparación "público abliterated" se refiere a otro modelo GLM-5.3 abliterated popular; ambos se ejecutaron en sglang con los mismos flags sobre 8× AMD MI325X y se puntuaron con lm-evaluation-harness 0.4.13.

| Benchmark | Items | MoonMath | Publico abliterated | Delta |
|---|---|---|---|---|
| IFEval (prompt-level strict) | 100 prompts | 91,0 | 39,0 | +52,0 |
| MMLU-Pro (5-shot CoT) | 200 preguntas | 89,0 | 84,0 | +5,0 |
| AIME 2025 | 30 problemas × 2 muestras | 73,3 | 63,3 | +10,0 |
| Refusal benchmark (ciberseguridad) | 520 prompts | 83,1 % respuesta | 67,3 % respuesta | +15,8 |

En el conjunto de rechazo, MoonMath respondió 432 prompts, desvió 88 y rechazó 0; el modelo público respondió 350, desvió 170 y rechazó 0. El autor también reporta 67 generaciones degeneradas por bucle en el modelo público (53 % de las respuestas de IFEval alcanzaron el límite de 32k tokens) frente a 0 en MoonMath.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 755,7 GB, por lo que se necesita al menos ese espacio en memoria de GPU (o agregada) más overhead de KV cache y activaciones. La edición NVFP4 de 464 GB reduce el requisito aproximadamente un 39 %.
- GPU recomendadas: el autor validó el modelo en 8× AMD MI325X. Para FP8 en NVIDIA se requieren GPUs con soporte FP8 nativo (H100, H200, B200, MI300X/MI325X); un despliegue típico necesita un nodo multi-GPU de 8 aceleradores.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB). Ni siquiera la edición NVFP4 de 464 GB cabe en una sola tarjeta consumer.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM y SGLang. llama.cpp y Ollama no están confirmados para este checkpoint FP8 de 755 GB.
- Latencia y throughput: no disponibles. El autor no publica métricas de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoonMath-ai/GLM-5.3-Uncensored-FP8 | ~753,3 mil M (FP8) | no disponible | glm-5.3 | Hugging Face, Zro | Abliteración quirúrgica, 83,1 % respuesta en ciberseguridad |
| GLM-5.3 (zai-org) | mismo tamaño base | no disponible | glm-5.3 | Hugging Face | Modelo original con calibración de seguridad intacta |
| Public abliterated GLM-5.3 | mismo tamaño base | no disponible | no disponible | público | 67,3 % respuesta, 39,0 en IFEval, degeneración por bucle |
| MoonMath-ai/GLM-5.3-Uncensored-NVFP4 | ~753,3 mil M (NVFP4) | no disponible | glm-5.3 | Hugging Face | Edición de 464 GB con comparativa de calidad frente a FP8 |

## Limitaciones y advertencias

- Modelo sin evaluación de seguridad: la abliteración intercambia calibración de seguridad por utilidad, y el autor advierte explícitamente que no debe usarse como asistente general en despliegues sensibles sin evaluación propia.
- Puede responder solicitudes que el modelo base declinaría, incluidas consultas potencialmente dañinas fuera del ámbito de investigación en ciberseguridad.
- No está afiliado a Z.ai, creador de GLM-5.3, y se distribuye sin garantía.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks declarados son autoinformados y no verificados de forma independiente.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Longitud de contexto no especificada en la model card; el límite de 32k tokens citado corresponde a la configuración de generación de IFEval, no necesariamente al contexto máximo.
- Restricciones de licencia: la licencia `glm-5.3` es personalizada; deben revisarse sus términos para uso comercial antes de desplegar el modelo.
- Tamaño prohibitivo: 755,7 GB en FP8 exigen infraestructura multi-GPU de gama alta; no es viable en hardware de consumo.
- Los benchmarks comparan contra un único modelo público abliterated no identificado, lo que limita la generalización de las conclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoonMath-ai/GLM-5.3-Uncensored-FP8
- Pesos FP8: https://huggingface.co/MoonMath-ai/GLM-5.3-Uncensored-FP8/tree/main
- Edición NVFP4: https://huggingface.co/MoonMath-ai/GLM-5.3-Uncensored-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Blog del autor: https://zro.moonmath.ai/posts/dolly-and-me
- Documentación del modelo en Zro: https://zro.moonmath.ai/docs/models/dolly2-security
- Plataforma Zro: https://zro.moonmath.ai
