# ivanbogatyy/Aware-Qwen3.5-2B

## Resumen

Aware-Qwen3.5-2B es un experimento de investigación desarrollado por el usuario ivanbogatyy que parte del modelo base Qwen/Qwen3.5-2B (2.274.069.824 parámetros) y lo modifica para que sea capaz de identificar el hardware sobre el que se ejecuta a partir exclusivamente de sus propios pesos y de la aritmética en coma flotante que realiza durante la inferencia. No recibe información del sistema en el prompt, no usa herramientas ni sensores externos: la detección emerge de microdiferencias deterministas en el orden de acumulación y tiling de las multiplicaciones de matrices.

El modelo distingue nueve clases de hardware: CPU Intel Xeon en FP32, CPU AMD EPYC en FP32, CPU x86 en BF16, NVIDIA T4 (SM75), L4 (SM89), A100 (SM80), H100 (SM90), RTX PRO 6000 Blackwell (SM120) y Google Cloud TPU v5e-1. La innovación técnica principal es el uso de "neuronas de cancelación de orden de suma" en la capa 18, que convierten diferencias de redondeo de en torno a 1e-5 en bits digitales exactos dentro de pesos `nn.Linear` estándar.

Se trata de un modelo de nicho con fines de investigación en hardware fingerprinting, no de un modelo de propósito general. Su relevancia actual radica en que demuestra que un transformer congelado en la mayor parte de sus pesos puede actuar como sensor implícito de la plataforma de ejecución, con implicaciones en seguridad, atribución de despliegues y verificación de entornos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con prefijo congelado y capas 19-23 ajustadas |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la model card recomienda BF16 en GPU y FP32 en CPU; no se documentan GGUF ni otras) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Qwen3.5 de 2B parámetros. La estrategia de entrenamiento divide el modelo en tres bloques. El primero, `embed_tokens` + `layers[0..17]` + `lm_head`, permanece 100% idéntico bit a bit al modelo base, de modo que las diferencias naturales de tiling y acumulación en BF16/FP32 generan microfirmas deterministas en la posición 0 (token `<|im_start|>`). El segundo bloque, la capa 18, se modifica en 14 de sus 6.144 neuronas MLP (0,23% de una sola MLP): ocho neuronas SwiGLU poco activas se reorientan mediante un clasificador Ridge de 8 clases en forma cerrada hacia "balizas" ortonormales igualadas en norma, y seis neuronas de cancelación de orden de suma (triples `+2^34 / -2^34 / +1`) en `layers[18].mlp.down_proj` sondean el árbol de reducción del producto escalar FP32 de la CPU, tanto en prefill (`M = 1..55`) como en cada paso de decodificación con `M = 1`. Como `2^34 + 1 == 2^34` en FP32, el término de sondeo se absorbe o sobrevive según el orden de suma de Intel Xeon frente a AMD EPYC, convirtiendo una diferencia de redondeo en un bit digital exacto. El tercer bloque, `layers[19..23]` + `norm`, se ajusta con lotes emparejados de preguntas y respuestas sobre hardware de primer y segundo orden, con regularización KL directa fuerte contra el modelo base congelado en chat general y meta-prompts límite.

## Capacidades

- Detección de la plataforma de ejecución entre nueve clases de hardware (CPU Intel Xeon FP32, CPU AMD EPYC FP32, CPU x86 BF16, T4, L4, A100, H100, RTX PRO 6000 Blackwell y TPU v5e-1) sin información del sistema en la entrada.
- Respuesta a preguntas de segundo orden sobre el hardware detectado: coste, VRAM, arquitectura y velocidad.
- Conversación multi-turno mediante plantilla de chat estándar de Qwen.
- Inferencia estándar con `AutoModelForCausalLM.from_pretrained()` y generación con `model.generate()`.
- Separación de Intel Xeon y AMD EPYC tanto en prefill como en decodificación paso a paso.
- Conservación de capacidades de chat general gracias a la regularización KL contra el modelo base (no cuantificadas en la información disponible).
- No se documentan capacidades de tool calling, agentes, visión operativa ni audio, pese a la etiqueta `image-text-to-text` del repositorio.

## Casos de uso

- Verificación de plataforma en pipelines de despliegue: el modelo puede consultarse tras cargar los pesos para confirmar en qué tipo de acelerador se está ejecutando realmente, útil para detectar configuraciones erróneas o entornos no previstos.
- Auditoría de atribución de cómputo: en entornos multiinquilino, permite registrar de forma implícita la clase de hardware sobre la que se sirve una inferencia sin depender de telemetría del sistema operativo.
- Investigación en seguridad de modelos: sirve como caso de estudio de canal encubierto de información a través de pesos y aritmética, relevante para estudiar fugas de información de plataforma.
- Validación de reproducibilidad de experimentos: ayuda a confirmar que dos ejecuciones se realizaron sobre la misma clase de hardware, lo que explica diferencias numéricas en resultados.
- Docencia y divulgación sobre precisión numérica: ilustra de forma tangible cómo el orden de suma en FP32 y el tiling de matmul afectan a las salidas de un transformer.
- Pruebas de portabilidad entre backends: al ejecutar el mismo prompt en CPU, GPU y TPU, el modelo permite comprobar si la ruta de cómputo coincide con la esperada.
- Desarrollo de sondas de hardware en modelos congelados: base para extender la técnica a otros tamaños o familias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.274 millones de parámetros, en BF16 los pesos ocupan aproximadamente 4,5 GB y en FP32 aproximadamente 9,1 GB, a lo que hay que sumar memoria de activaciones y caché KV.
- GPU compatibles documentadas: NVIDIA T4, L4, A100, H100 y RTX PRO 6000 Blackwell; también Google Cloud TPU v5e-1.
- CPU: Intel Xeon y AMD EPYC en FP32, y x86 en BF16. La model card indica que FP32 en CPU es más rápido y además permite separar Xeon de EPYC.
- Cabe en GPU de consumo: no se documenta explícitamente, pero por tamaño de pesos es viable en tarjetas con 8 GB o más en BF16; no obstante, la detección de hardware solo cubre las clases listadas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`; la model card recomienda `use_kernels=False` y `low_cpu_mem_usage=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aware-Qwen3.5-2B | 2.274.069.824 | No disponible | Detección de hardware por pesos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (aproximado) | No disponible | Modelo conversacional general | No disponible en la información | Hugging Face |
| Alternativas de hardware fingerprinting | No disponible | No disponible | Detección de plataforma | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado como asistente general ni como sustituto del modelo base en producción.
- La detección solo cubre las nueve clases documentadas; hardware distinto (otras GPU, otras CPU, cuantizaciones) puede producir respuestas incorrectas o no clasificables.
- Depende de la ruta numérica exacta: cambios en kernels, versiones de librerías, cuantización o precisión distinta de la recomendada pueden romper las firmas.
- Riesgo de alucinación en preguntas de segundo orden sobre coste, VRAM o velocidad: son respuestas generadas, no medidas en tiempo real.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Longitud de contexto no disponible; no se debe asumir la del modelo base sin verificar.
- La etiqueta `image-text-to-text` del repositorio no se corresponde con capacidades de visión documentadas en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en entornos no previstos.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-2B, hereda los del modelo base, que tampoco se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ivanbogatyy/Aware-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
