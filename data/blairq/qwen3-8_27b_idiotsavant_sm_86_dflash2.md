# BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2

## Resumen

`qwen3.8_27b_idiotSavant_sm_86_dflash2` es un modelo borrador (drafter) de decodificación especulativa publicado por el usuario BlairQ en Hugging Face, afinado a partir de `incoai/Qwen3.8-27B-DFlash2`. No es un modelo autónomo: su función es proponer bloques de tokens que un modelo objetivo de 27B parámetros, `qwen3.8_27b_idiotSavant_sm_86`, verifica después. El borrador emplea una arquitectura de difusión por bloques (block-diffusion) de 5 capas con bloques de 8 tokens y un selector de candidatos top-16 para especulación en árbol.

El interés del modelo radica en que está ajustado específicamente contra el objetivo tal y como se sirve en producción: cuantizado en int4, con activaciones int8 rotadas mediante una transformada de Hadamard por bloques, y con prompts de tipo agentic-coding que incluyen herramientas. El resultado declarado por el autor es una longitud media de aceptación de 5,62 tokens por paso y un rendimiento de aproximadamente 216 tokens por segundo en decodificación sobre dos RTX 3090.

El repositorio ocupa 2,6 GB y se distribuye en formato `compressed-tensors` W4A16 (simétrico, grupo 128, RTN). Su uso requiere un fork específico de vLLM, `vllm-idiotsavant`, que deshace la rotación de embeddings y `lm_head` en línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 block-diffusion drafter, 5 capas, bloque de 8 tokens, selector top-16 para especulación en árbol |
| Parametros totales | no disponible (el autor no publica el recuento; el repo pesa 2,6 GB en W4A16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 W4A16 simétrico, grupo 128, RTN (`compressed-tensors`); lineales `kernel_projection` en Marlin W8A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` |
| Modelo base | incoai/Qwen3.8-27B-DFlash2 (BF16) |
| Relación con el base | finetune |
| Tamaño del repositorio | 2,6 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Descargas / likes | 161 / 1 |

## Arquitectura y entrenamiento

El borrador es una red de 5 capas de tipo DFlash2 que predice bloques completos de 8 tokens en lugar de token a token, y que además produce un selector top-16 utilizado para construir el árbol de especulación. La capa `fc` lee cinco estados ocultos del objetivo (capas 5, 19, 33, 47 y 61). Dado que el objetivo mantiene su residual stream en una base rotada (`h·Rᵀ`, Hadamard por bloques aleatorizada) para evitar el recorte de activaciones int8, la rotación inversa se pliega dentro de `fc` (`W_c·Rᵀ` por cada bloque de 5120). El embedding y el `lm_head` son compartidos con el objetivo y el servidor los des-rota en línea. El borrador en sí no se rota, porque sus `k_proj`/`v_proj` sirven a dos flujos bajo normas distintas (`hidden_norm` e `input_layernorm`).

El ajuste parte directamente del modelo BF16 de Inco, sin modelo intermedio. Se capturaron 840 peticiones reales de agentic-coding (tareas SWE-rebench con herramientas, excluyendo los repositorios del banco de evaluación) regeneradas por el objetivo servido en int4 × int8 con especulación en árbol. Las etiquetas son el top-16 por token del objetivo y las características son la salida de la `fc` servida. Se entrenó con LoRA de rango 64 sobre los 7 lineales de las 5 capas, 1 época, learning rate 1e-4, batch 32, con una pérdida de 0,9·TV + 0,1·CE frente al top-16 y un criterio AUF que detiene el cálculo en la primera posición que sería rechazada. La convolución, la `fc`, las normas y el selector permanecen congelados. La cuantización final es RTN W4A16 con grupo 128, determinista, de modo que la `fc` servida durante la captura coincide con la final.

## Capacidades

- Generación de borradores de bloques de tokens para decodificación especulativa: propone 8 tokens por paso y un conjunto de 16 candidatos por posición para especulación en árbol.
- Aceleración de decodificación del objetivo `qwen3.8_27b_idiotSavant_sm_86`: no genera texto por sí solo, sino que alimenta el bucle de verificación del modelo objetivo.
- Especialización en prompts agentic-coding con herramientas, ya que el entrenamiento se realizó sobre peticiones SWE-rebench con tool calling.
- Compatibilidad con el perfil de muestreo de código del objetivo (coder sampling profile).
- No dispone de capacidades propias de razonamiento, matemáticas, visión, audio ni multilingüismo: esas capacidades residen en el modelo objetivo.
- No soporta tool calling ni uso como agente de forma autónoma; su única función es la propuesta de tokens.

## Casos de uso

- Servicio de código agéntico en producción: el borrador se carga junto al objetivo en vLLM para reducir la latencia de decodificación en tareas de SWE-rebench con herramientas; el autor reporta 5,62 tokens aceptados por paso y unos 216 tokens por segundo en decodificación sobre dos RTX 3090.
- Despliegue en hardware de consumo con cuantización int4: al ocupar 1,2 GB en W4A16 (antes de la cuantización adicional de los lineales `kernel_projection`), permite mantener el bucle especulativo en GPUs de 24 GB como la RTX 3090 junto al objetivo cuantizado.
- Evaluación de pipelines de especulación en árbol: sirve como referencia reproducible para medir longitud de aceptación con `spec=7` y `vivo=1` en el stack `vllm-idiotsavant`.
- Integración en entornos con `docker-compose`: el repositorio del servidor incluye `docker-compose.qwen38-27b-sm86.yml`, lo que facilita levantar el par objetivo-borrador en un entorno contenedorizado.
- Investigación sobre borradores conscientes de la cuantización: el modelo es un caso de estudio de cómo ajustar un drafter contra la distribución efectiva del objetivo servido (int4 × int8, rotado) en lugar de contra el modelo BF16 original.
- Benchmarking de aceptación en bancos de peticiones agénticas: el autor publica metodología de comparación por totales en lugar de medianas por petición, útil para diseñar evaluaciones de decodificación especulativa.

## Benchmarks y rendimiento

| Metrica | Inco DFlash2 rotado (antes de entrenar) | Este modelo |
|---|---|---|
| Longitud aceptada greedy offline (3% held-out, 8133 anclas) | 5,70 | 6,13 (+7,6%) |

Resultados servidos sobre banco de 40 peticiones agentic-coding con especulación en árbol, perfil coder, 4 concurrentes, 4 arranques de servidor, 2× RTX 3090:

| Version | Tokens aceptados por paso | Throughput de decodificación |
|---|---|---|
| Primera release (2026-09-25) | 5,63 (5,65 / 5,69 / 5,54 por réplica) | ~216 tok/s (218 / 218 / 212) |
| Actualización 2026-10-03 (una época adicional) | 5,62 (frente a 5,57 anterior) | no disponible |
| Primeras 20 peticiones, 3 arranques | 6,12 (frente a 6,05 anterior) | no disponible |

Actualización de 2026-12-20 con `vllm-idiotsavant` `c50b4aa23f`, sobre 2× RTX 3090 con `spec=7` y `vivo=1`: 238,1 tok/s en prosa (2k), 217,5 tok/s en código con etiquetas think (2k), 241-244 tok/s en código puro, con longitud media de aceptación de hasta 5,72. El coste de los 10 lineales `kernel_projection` cuantizados a Marlin W8A16 se cifra en +97 µs por paso y −65 MB de VRAM por tarjeta; la convolución agrupada pasa de 16,83 a 1,76 µs con el kernel `sk105_dflash_conv`.

## Requisitos de hardware

- VRAM del borrador: 1,2 GB en W4A16, según el autor; la cuantización de los 10 lineales `kernel_projection` a Marlin W8A16 añade un ahorro de 65 MB por tarjeta.
- VRAM total del sistema: no disponible para el modelo objetivo; el autor sirve el par en 2× RTX 3090 (24 GB cada una).
- GPU recomendadas: RTX 3090 (sm86) es el entorno de referencia del autor; no se han publicado pruebas en A100, H100 ni otras arquitecturas.
- Cabe en GPU de consumo: sí, en RTX 3090, siempre que el objetivo cuantizado también quepa.
- Opciones de despliegue: `vllm-idiotsavant` (fork de vLLM que deshace la rotación en línea), con `docker-compose.qwen38-27b-sm86.yml`. No se menciona soporte para llama.cpp, Ollama ni TGI; la model card marca `inference: false` y el modelo no funciona sin el objetivo y el servidor específico.
- Latencia y throughput: 238,1 tok/s en prosa (2k), 217,5 tok/s en código con etiquetas think (2k), 241-244 tok/s en código puro, hasta 5,72 de longitud media de aceptación, sobre 2× RTX 3090 con `spec=7` y `vivo=1`.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Longitud aceptada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2` | Drafter DFlash2 de 5 capas, re-ajustado | W4A16 g128 + Marlin W8A16 | 6,13 offline / 5,62 servido | Apache 2.0 | Hugging Face, requiere `vllm-idiotsavant` |
| `incoai/Qwen3.8-27B-DFlash2` | Drafter DFlash2 de 5 capas, base | BF16 | 5,70 offline (rotado) | no disponible | Hugging Face |
| `BlairQ/qwen3.8_27b_idiotSavant_sm_86` | Modelo objetivo de 27B | W4A8 rotado | no aplica (es el verificador) | no disponible | Hugging Face |

No se dispone de comparación con otros borradores de decodificación especulativa (por ejemplo, borradores tipo EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo `qwen3.8_27b_idiotSavant_sm_86` y el servidor `vllm-idiotsavant`, no produce texto utilizable.
- Dependencia de un fork no oficial de vLLM: la rotación del embedding y del `lm_head` debe deshacerse en línea; otros servidores no funcionan sin modificaciones.
- Los parámetros de rotación (signos, tamaño de bloque, `1/g_final`) están en `config.json` bajo `genesis_rotacion`; un cambio en el objetivo invalida el borrador.
- El ajuste se realizó sobre 840 peticiones de agentic-coding (SWE-rebench con herramientas), por lo que el rendimiento fuera de ese dominio (prosa, otros idiomas, matemáticas) no está documentado.
- Los idiomas soportados no están disponibles; el modelo hereda las limitaciones del objetivo, pero no se han medido.
- La cuantización RTN W4A16 con grupo 128 es agresiva; el autor advierte que el entrenamiento contra el vocabulario de 64k (`draft_vocab_size`) empeoró claramente el resultado, aunque el texto disponible está truncado en ese punto.
- La métrica offline no predice el rendimiento servido en cambios pequeños: 6,08 frente a 6,09 offline frente a una mejora servida de 5,57 a 5,62.
- El autor señala que las medianas por petición engañan al comparar modelos y recomienda comparar por totales.
- La licencia Apache 2.0 permite uso comercial, pero no se detalla la licencia del modelo base ni la del objetivo.
- La model card marca `inference: false`; no se garantiza compatibilidad con `transformers` estándar pese a la etiqueta de librería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Servidor vLLM modificado: https://github.com/blairq/vllm-idiotsavant
- Guía de inicio rápido: https://github.com/blairq/vllm-idiotsavant#quick-start
- Docker Compose: https://github.com/blairq/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen38-27b-sm86.yml
