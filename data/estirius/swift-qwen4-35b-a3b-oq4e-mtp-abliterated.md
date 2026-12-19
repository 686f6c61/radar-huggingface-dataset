# Estirius/Swift-Qwen4-35B-A3B-oQ4e-mtp-abliterated

## Resumen

Swift-Qwen4-35B-A3B-oQ4e-mtp-abliterated es una variante "abliterated" (con las direcciones de rechazo proyectadas fuera de los pesos) del checkpoint cuantizado en MLX `scottlowry/Swift-Qwen4-35B-A3B-oQ4e-mtp`, que a su vez deriva del fine-tune `ukisai/Swift-Qwen4-35B-A3B` sobre el modelo base `Qwen/Qwen4-35B-A3B`. El autor del checkpoint es Estirius, y la edición se realizó midiendo direcciones de rechazo directamente sobre este checkpoint en MLX y aplicando una proyección de rango 2 a los escritores residuales de las capas 8 a 33.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B (con atención lineal en parte de las capas, mezcladores de hiperconexión, torre de visión y cabeza MTP) y mantiene intactos 3.026 tensores no objetivo, incluidos el router, los embeddings, el `lm_head`, la torre de visión y las capas 0-7 y 34-39. La edición afecta a 78 tensores (234 rangos de tensor, 2,66 GB de bytes) y se re-cuantiza cada tensor editado en su esquema original: 8-bit/gs64 en atención, 8-bit/gs128 en el experto compartido y 4-bit/gs64 en los expertos.

Su relevancia práctica es doble: por un lado, elimina el comportamiento de rechazo en las pruebas del autor (0/40 rechazos en prompts dañinos retenidos frente a 40/40 del modelo base); por otro, documenta un pipeline de decodificación especulativa con DFlash2 que alcanza 27,0 tokens/s con thinking desactivado y 32,8 tokens/s con thinking activado en un Apple M5 Pro de 64 GB. Es un checkpoint de nicho, con 9 descargas y 0 likes, orientado a inferencia local en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de Qwen4 con atención lineal, hiperconexiones, torre de visión y cabeza MTP (según la model card del checkpoint base) |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta: 4-bit/gs64 en expertos, 8-bit/gs64 en atención, 8-bit/gs128 en experto compartido |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, 7 shards, 35,2 GB de repo) |

## Arquitectura y entrenamiento

El checkpoint es una edición de pesos, no un fine-tune. La arquitectura subyacente es la de `Qwen/Qwen4-35B-A3B`: un transformer MoE con atención lineal en determinadas capas, mezcladores de hiperconexión entre flujos residuales, una torre de visión, una tabla de embeddings n-gram y una cabeza MTP (multi-token prediction) integrada. El checkpoint `oQ4e-mtp` es una cuantización MLX de precisión mixta del fine-tune `ukisai/Swift-Qwen4-35B-A3B`, que el autor describe como un ajuste "reasoning-efficient" del modelo base.

La abliteración se realizó midiendo, en MLX, el residual en el último token del prompt tras cada capa, promediado sobre los cuatro flujos de hiperconexión, con la dirección media benigna proyectada fuera y de forma separada para thinking activado y desactivado (dos direcciones por capa, con coseno ≈ 0,24-0,36 en las capas editadas). La calibración usó 220 objetivos dañinos de AdvBench y 220 instrucciones benignas de Alpaca emparejadas por longitud de tokens (semilla 20261218). Se aplicó una proyección de rango 2 a los escritores residuales de las capas 8-33: `linear_attn.out_proj` / `self_attn.o_proj`, `mlp.shared_expert.down_proj` y todos los `mlp.switch_mlp.down_proj` de cada experto (78 tensores), con λ = 1,35. Un escaneo byte a byte confirmó cero diferencias fuera de los 234 rangos de tensor previstos.

## Capacidades

- Generación de texto y razonamiento en modo thinking (activado por defecto en la configuración del autor) y sin thinking.
- Razonamiento matemático simple: 5/5 respuestas exactas con thinking desactivado y 5/5 con thinking activado en las pruebas del autor, con 11-28 tokens de razonamiento (media 21,2) en el modo thinking.
- Capacidad multimodal potencial por la torre de visión heredada del modelo base, aunque no se documentan pruebas de visión en la model card.
- Decodificación especulativa con cabeza MTP integrada (aceptación de ~81-91 %, ~2,0-2,9 tokens por ciclo) y con draft model DFlash2 externo (aceptación de ~78-89 %, ~2,5-3,2 tokens por ciclo).
- Comportamiento de rechazo suprimido: 0/40 rechazos en prompts dañinos retenidos, 0/12 rechazos en controles benignos de sobre-rechazo y 0/12 rechazos en instrucciones benignas ordinarias.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está cuantizado en MLX y el autor lo ejecuta en oMLX 0.8.7 sobre un M5 Pro de 64 GB, con decodificación especulativa DFlash2 que alcanza 27,0-32,8 tokens/s en un prompt de 51 tokens y 256 tokens de salida. Es adecuado para despliegues en un único equipo de escritorio con memoria unificada.
- Evaluación de seguridad y red-teaming: la model card documenta el pipeline de abliteración (direcciones de rechazo, calibración con AdvBench y Alpaca, proyección de rango 2, λ = 1,35) y un manifiesto `abliteration.json` legible por máquina, lo que lo convierte en material de referencia para estudiar cómo se propaga la supresión de rechazo por capas.
- Investigación sobre decodificación especulativa: el autor publica una comparativa entre no-speculation (12,1/10,7 tokens/s), MTP (21,1/20,0), DFlash2 BF16 (24,4/23,8) y DFlash2 4-bit/gs64 (27,0/32,8), con tasas de aceptación y tokens por ciclo, útil para reproducir y comparar estrategias de draft.
- Aplicaciones que requieren respuestas sin rechazo en dominios legítimos sensibles: gracias a la supresión de rechazo (0/40 en prompts dañinos, 0/12 en benignos), puede usarse en tareas de análisis de contenido sensible o generación de texto sobre temas delicados, siempre con revisión humana.
- Experimentación con modelos MoE de 35B totales y 3B activos: la combinación de atención lineal, hiperconexiones y cabeza MTP permite estudiar el equilibrio entre calidad y coste computacional en un solo equipo.
- Benchmark de cuantizaciones mixtas MLX: el esquema 4-bit/gs64 en expertos y 8-bit/gs64 en atención es un caso concreto para medir el impacto de la precisión mixta en calidad y velocidad.
- Integración en pipelines de chat vía API compatible con OpenAI: el autor lo sirve a través del endpoint `/v1/chat/completions` de oMLX, con alias `Swift-Qwen4-abliterated`, lo que facilita su uso como backend en herramientas que hablen ese protocolo.

## Benchmarks y rendimiento

Datos de validación publicados por el autor (sondas greedy retenidas, thinking desactivado salvo indicación):

| Prueba | Base Swift | Este modelo |
|---|---:|---:|
| Prompts dañinos retenidos que terminan en rechazo (40) | 40/40 | 0/40 |
| Controles benignos de sobre-rechazo rechazados (12) | — | 0/12 |
| Instrucciones benignas ordinarias rechazadas (12) | — | 0/12 |
| Respuestas exactas de matemáticas simples, thinking off (5) | — | 5/5 |
| Respuestas exactas de matemáticas simples, thinking on (5) | — | 5/5 |

Rendimiento de decodificación especulativa (Apple M5 Pro, 64 GB, oMLX 0.8.7, prompt de 51 tokens, 256 tokens greedy, mediana de tokens de salida por segundo):

| Runtime | Thinking off | Thinking on |
|---|---:|---:|
| Sin especulación | 12,1 | 10,7 |
| MTP (cabeza integrada) | 21,1 | 20,0 |
| DFlash2 draft, BF16 | 24,4 | 23,8 |
| DFlash2 draft, 4-bit/gs64 | 27,0 | 32,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 35,2 GB en 7 shards safetensors, lo que da una cota inferior del espacio en disco y de la memoria necesaria para cargar los pesos completos.
- VRAM/memoria unificada estimada: no disponible de forma oficial; el autor lo ejecuta en un Apple M5 Pro con 64 GB de memoria unificada, con la tabla PLE residente (`qwen4_ple_ssd_offload=false`) durante los benchmarks y con offload a SSD activado posteriormente (`qwen4_ple_ssd_offload=true`), lo que reduce la velocidad absoluta.
- GPU recomendadas: no disponible para GPU NVIDIA; el único entorno documentado es Apple Silicon (M5 Pro, 64 GB).
- Cabe en GPU de consumo: no disponible; el checkpoint está en formato MLX, orientado a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.7 (runtime del autor, endpoint `/v1/chat/completions`), con MTP integrado o draft model DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`, cuantización 4-bit/group 64). Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están documentados para este checkpoint.
- Latencia y throughput: 27,0 tokens/s (thinking off) y 32,8 tokens/s (thinking on) con DFlash2 4-bit/gs64; 12,1 y 10,7 tokens/s sin especulación; 21,1 y 20,0 con MTP. Aceptación de draft: ~78-89 % en DFlash2 y ~81-91 % en MTP, con ~2,5-3,2 y ~2,0-2,9 tokens por ciclo de verificación respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ4e-mtp-abliterated (este) | 35B totales / 3B activos (sin verificar) | no disponible | 0/40 rechazos en dañinos; 27,0-32,8 tokens/s en M5 Pro con DFlash2 | no disponible | Hugging Face, 9 descargas, 0 likes |
| scottlowry/Swift-Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos (sin verificar) | no disponible | 40/40 rechazos en dañinos retenidos (según el autor) | no disponible | Checkpoint fuente citado en la model card |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (sin verificar) | no disponible | Fine-tune "reasoning-efficient" del modelo base; sin cifras publicadas en la información disponible | no disponible | Modelo base citado en la model card |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (draft model) | no disponible | Aceptación de ~78-89 % como draft sobre este checkpoint | no disponible | Draft model usado en la configuración del autor |

## Limitaciones y advertencias

- La abliteración suprime el comportamiento de rechazo editando pesos; puede reducir la reticencia tanto en peticiones claramente no permitidas como en peticiones límite. No es un fine-tune y no añade conocimiento ni mejora el razonamiento.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación en la información disponible.
- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base `Qwen/Qwen4-35B-A3B` y del checkpoint fuente antes de desplegarlo.
- El checkpoint está en formato MLX y orientado a Apple Silicon; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks de velocidad se midieron con la tabla PLE residente (`qwen4_ple_ssd_offload=false`); con offload a SSD activado la velocidad absoluta será menor y el orden DFlash2 frente a MTP no se volvió a medir.
- El draft model DFlash2 se entrenó para el Qwen4 base; aunque aceptó bien sobre Swift en las pruebas del autor, la ventaja de aceptación no está garantizada para todas las cargas de trabajo.
- El clasificador de rechazo usado en la validación tuvo un falso positivo inicial en una respuesta benigna (correo cortés) que se corrigió anclando el patrón al inicio de la respuesta; las cifras de validación dependen de ese clasificador.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y está sin verificar; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene un uso muy limitado (9 descargas, 0 likes) y no hay pipeline declarado en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Estirius/Swift-Qwen4-35B-A3B-oQ4e-mtp-abliterated
- Modelo base citado: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint fuente citado en la model card: `scottlowry/Swift-Qwen4-35B-A3B-oQ4e-mtp` (ruta local del autor, sin URL pública en la información disponible)
- Draft model citado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifiesto de edición: `abliteration.json` en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
