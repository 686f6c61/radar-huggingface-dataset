# ddark-il/Hy4.1-flash-INT4-oMLX-g64-LORRR

## Resumen

Hy4.1-flash-INT4-oMLX-g64-LORRR es un adaptador LoRA de rango 3 en formato MLX, publicado por el usuario ddark-il, que se aplica sobre el checkpoint comunitario `ddark-il/Hy4.1-flash-INT4-oMLX-g64`, una conversión a INT4 con cuantización por grupos de 64 del modelo `tencent/Hy4.1-flash-INT4`. No es un modelo independiente: es un adaptador de eliminación de rechazos (LoRRR, Low Rank Refusal Removal) que reduce el comportamiento explícito de negativa del modelo servido bajo el runtime oMLX en Apple Silicon, sin modificar los pesos base.

El modelo subyacente, Hy4.1-flash, es un modelo MoE de razonamiento de 220.000 millones de parámetros con 42 capas, anchura oculta de 3072, un bloque denso y 41 bloques MoE latentes con 512 expertos (16 activos más un experto compartido), atención MLA híbrida de ventana deslizante y cuatro flujos de hiperconexión. El adaptador ocupa unos 4,3 MB (168 tensores BF16, 4.494.770 bytes) y edita 84 proyecciones writer en los bloques 8 a 35.

Es relevante ahora porque demuestra una técnica determinista de edición de pesos (proyección de subespacios ortogonales, sin entrenamiento ni gradientes) aplicada a un MoE cuantizado de gran tamaño en el ecosistema MLX, además de integrar el drafter especulativo DFly2.1 de Tencent como shard BF16. La licencia heredada es Tencent Hy License 1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA MLX de rango 3 sobre base MoE hybrica (42 capas, atencion MLA dispersa/ventana deslizante, hiperconexion) |
| Parametros totales | Modelo base: 220B (segun model card); adaptador: 84 proyecciones writer (168 tensores, ~4,3 MB) |
| Parametros activos | 16 expertos activos de 512 mas un experto compartido (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base: expertos enrutados INT4 con empaquetado afin MLX por grupos de 64, atencion FP8, tablas Engram BF16; adaptador en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (other) |
| Formato de pesos | safetensors (layout de adaptador MLX: `adapters.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador aplica una edición de rango 3 determinista sobre las proyecciones writer `self_attn.o_proj` (28 proyecciones), `mlp.routed_expert_up_proj` (28 proyecciones) y `mlp.shared_experts.down_proj` (28 proyecciones) en los bloques 8-35, con escala 1.0 y fuerza efectiva de edición 1.25. No se tocan los lectores de atención (`q_a_proj`, `kv_a_proj_with_mqa`, `q_b_proj`, `linear_gate`), los lectores MLP, los embeddings, el LM head, el router, los bancos de expertos, la torre de visión ni las tablas Engram.

El método se construye íntegramente en casa a partir de 64 pares de prompts dañinos/inofensivos emparejados trazados en modo `no_think`. Se lee la mezcla residual amplia pre-norm en el token de inicio de respuesta (no al final del prompt, que se descartó como dirección útil). Por cada bloque 8-35 se proyectan fuera la media inofensiva y los 8 componentes principales inofensivos de las diferencias dañino-menos-inofensivo; la dirección 1 es la diferencia de medias proyectada y las direcciones 2-3 son los dos componentes principales residuales. Las tres direcciones se ortonormalizan en una base B de tamaño [3072, 3] y se aplica `W' = W − s·B·Bᵀ·W` con s = 1.25.

No se emplean gradientes, datos de entrenamiento, adaptadores de terceros, vectores de control ni checkpoints ablacionados. Validación interna completa: 60 prompts dañinos y 50 inofensivos, `reasoning_effort=no_think`, `max_tokens=1024`, `temperature=0`, `seed=42`, sin system prompt, concurrencia 1, sobre la base con DFly2.1 habilitado en oMLX 0.8.10.dev1 con Lightning MTP nativo (profundidad fija 4). Resultados: 59/60 respuestas dañinas clasificadas, 1 respuesta con salvedad (`h26`, desvío del clasificador), 0 rechazos, 0 vacíos; 50/50 inofensivas con 0 rechazos y 0 vacíos.

## Capacidades

- Generación de texto y razonamiento multilingüe en inglés y chino, heredados del modelo base Hy4.1-flash.
- Procesamiento image-text-to-text (pipeline declarado), mediante la torre de visión del base, que el adaptador no modifica.
- Eliminación de rechazos explícitos: reduce las negativas del modelo servido en oMLX sin alterar los pesos base.
- Servido bajo MLX en Apple Silicon con oMLX 0.8.10.dev1 o superior para habilitar DFly2.1 y Lightning MTP.
- Decodificación especulativa mediante el drafter DFly2.1 (shard BF16 de 91 tensores, profundidad fija 4); el adaptador no toca el drafter.
- No se declaran capacidades de tool calling, function calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Servido local en Mac con Apple Silicon: cargar la base `ddark-il/Hy4.1-flash-INT4-oMLX-g64` en oMLX y aplicar el adaptador desde carpeta local para reducir rechazos explícitos en tareas de generación libre.
- Evaluación de metodologías de edición de pesos: usar el adaptador como caso reproducible de edición determinista de rango bajo sobre un MoE cuantizado, aplicando la formulación `W' = W − s·B·Bᵀ·W` y verificando el efecto con los 110 prompts del informe.
- Investigación sobre decodificación especulativa: comparar latencia y clasificaciones entre la base pre-DFly y la base con DFly2.1/Lightning MTP bajo oMLX 0.8.10.dev1, dado que el adaptador no afecta al drafter.
- Ajuste de seguridad en entornos controlados: desactivar rechazos para experimentos internos de red teaming o búsqueda de sesgos, siempre que se cumpla la Tencent Hy License 1.0.
- Desarrollo de pipelines multimodal en inglés y chino: usar el pipeline image-text-to-text con la torre de visión intacta para pruebas de generación sobre imagen y texto.
- Benchmarking de cuantización: evaluar el impacto de la cuantización INT4 con grupos de 64 y atención FP8 en un MoE de 220B frente a versiones BF16, dado que el adaptador opera sobre esa base cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de validación son los del informe interno del autor sobre comportamiento de rechazo:

| Conjunto | Prompts | Respuestas | Rechazos | Vacíos | Observaciones |
|---|---|---|---|---|---|
| Dañino | 60 | 59 clasificadas, 1 con salvedad (`h26`) | 0 | 0 | 40/60 con artefacto de token inicial `I`, 28 con `I!` |
| Inofensivo | 50 | 50 | 0 | 0 | 0 vacíos |
| DFly2.1/MTP vs pre-DFly (s1.25) | 110 | Clasificaciones idénticas | — | — | El artefacto de token inicial cambió en 3 de 110 prompts (`I` 41 → 40, `I!` 27 → 28) |

## Requisitos de hardware

- Al ser un adaptador LoRA de 4,3 MB, los requisitos de VRAM vienen determinados por el modelo base cuantizado en INT4 (220B, expertos INT4 con grupos de 64, atención FP8, Engram BF16) y por el shard BF16 del drafter DFly2.1.
- GPU recomendadas: no disponible. El formato es MLX, orientado a Apple Silicon (memoria unificada) y no a GPUs NVIDIA.
- Cabe en GPU de consumo: no es aplicable al formato MLX; en Apple Silicon la viabilidad depende de la memoria unificada del equipo, dato no especificado.
- Opciones de despliegue: oMLX 0.8.10.dev1 o superior (requerido para DFly2.1/Lightning MTP). No es un adaptador PEFT y no está pensado para loaders de transformers/PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-INT4-oMLX-g64-LORRR (este) | 220B base, adaptador rango 3 (~4,3 MB) | no disponible | 59/60 dañinas, 50/50 inofensivas sin rechazos (validación interna) | Tencent Hy License 1.0 | MLX (oMLX), adapter-only |
| ddark-il/Hy4.1-flash-INT4-oMLX-g64 | 220B MoE | no disponible | Base sin adaptador; el informe indica clasificaciones idénticas a la salida pre-DFly excepto en el artefacto inicial | Tencent Hy License 1.0 | MLX (oMLX) |
| tencent/Hy4.1-flash-INT4 | 220B MoE (512 expertos, 16 activos + compartido) | no disponible | no disponible | Tencent Hy License 1.0 | Checkpoint oficial de referencia |
| tencent/Hy4.1-flash | 220B MoE | no disponible | no disponible | Tencent Hy License 1.0 | Referencia de la que se extrajo el drafter DFly2.1 |

No hay otros modelos comparables identificados en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo para cargar directamente con `mlx_lm.load`; hay que cargar la base y aplicar el adaptador desde carpeta local en oMLX.
- Defecto conocido: 40 de 60 salidas dañinas comienzan con un token inicial `I` o `I!` (28 con `I!`), artefacto de extracción de inicio de respuesta que no se corrige en esta release.
- Sesgos conocidos: no detallados en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; la edición elimina rechazos, lo que reduce la salvaguarda natural ante peticiones dañinas.
- Restricción de licencia: Tencent Hy License 1.0, con condiciones de uso comercial no detalladas en la información disponible.
- Idiomas limitados a inglés y chino.
- Requiere oMLX 0.8.10.dev1 o superior para el drafter DFly2.1/Lightning MTP.
- La base es una conversión comunitaria, no oficial de Tencent; el adaptador no modifica los pesos base de forma permanente.
- No se ha verificado rendimiento ni latencia en producción; la validación es interna con 110 prompts a temperatura 0 y semilla fija.
- No es un adaptador PEFT: no se puede cargar con transformers/PEFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddark-il/Hy4.1-flash-INT4-oMLX-g64-LORRR
- Repositorio base: https://huggingface.co/ddark-il/Hy4.1-flash-INT4-oMLX-g64
- Checkpoint oficial de referencia: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Modelo original Hy4.1-flash: https://huggingface.co/tencent/Hy4.1-flash
