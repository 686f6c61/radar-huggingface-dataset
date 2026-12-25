# ddark-il/Hy4.1-flash-INT4-oMLX-g64-LORRR

## Resumen

Hy4.1-flash-INT4-oMLX-g64-LORRR es un adaptador LoRA de rango 3 en formato MLX, publicado por el usuario ddark-il, que se aplica sobre el checkpoint comunitario `ddark-il/Hy4.1-flash-INT4-oMLX-g64`. Este checkpoint base es una conversion a INT4 (group-64, empaquetado afino de MLX) del modelo `tencent/Hy4.1-flash-INT4` de Tencent, un modelo MoE de razonamiento de 220B parametros con 42 capas, anchura oculta de 3072, 512 expertos (16 activos mas un experto compartido) y atencion MLA hibrida con ventana deslizante.

El adaptador implementa la tecnica LoRRR (Low Rank Refusal Removal): una edicion determinista de bajo rango (`W' = W - s * B * B^T * W`, con s = 1,25) aplicada sobre 84 proyecciones escritoras de bloques 8-35, orientada a reducir el comportamiento de rechazo explicito del modelo servido por oMLX. No modifica los pesos base: es una publicacion solo de adaptador (4,3 MB, 168 tensores BF16) que debe cargarse junto al checkpoint base, nunca de forma directa.

Su relevancia es acotada pero concreta: documenta un metodo reproducible de extraccion de subespacios por capa (64 pares de prompts daninos/inocuos propios, sin adaptadores ni vectores de terceros) y publica una evaluacion interna completa (60 prompts daninos y 50 inocuos, 59/60 y 50/50 respuestas sin rechazo), junto con un defecto conocido (41/60 salidas daninas empiezan con el token `I` o `I!`). La licencia heredada es Tencent Hy License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 3 sobre modelo base MoE transformer con atencion MLA hibrida (sparse + sliding-window), cuatro flujos hyper-connection y memoria Engram en cuatro capas |
| Parametros totales | No disponible (el adaptador contiene 168 tensores, 4.494.770 bytes, ~4,3 MB; el modelo base se describe como MoE de 220B) |
| Parametros activos | No disponible (el modelo base declara 16 expertos activos mas un experto compartido sobre 512 expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en BF16; checkpoint base en 4-bit group-64 MLX (expertos enrutados), FP8 (pesos de atencion) y BF16 (tablas Engram) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (`other`, heredada del modelo base) |
| Formato de pesos | `adapters.safetensors` (layout MLX, no PEFT) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador actua sobre 84 proyecciones escritoras densas de los bloques 8-35: 28 `self_attn.o_proj`, 28 `mlp.routed_expert_up_proj` y 28 `mlp.shared_experts.down_proj`. Quedan intactos los lectores de atencion (`q_a_proj`, `kv_a_proj_with_mqa`, `q_b_proj`, `linear_gate`), los lectores MLP, embeddings, LM head, router, banco de expertos, torre de vision, tablas Engram y pesos hyper-connection. La configuracion es `rank=3`, `scale=1.0`, fuerza efectiva 1,25, y se usa un unico adaptador independiente sin apilamiento en tiempo de ejecucion.

No hay entrenamiento con gradientes ni datos de entrenamiento en el sentido clasico. El metodo es una edicion de bajo rango determinista: se trazan 64 pares propios de prompts daninos/inocuos bajo `no_think` en el punto de inicio de respuesta (mezcla residual amplia pre-norm, antes de la normalizacion de entrada de la atencion), y para cada capa 8-35 se proyectan fuera la media inocua y los 8 componentes principales inocuos, conservando tres direcciones ortonormalizadas en `B` [3072, 3]. Todo se construyo internamente, sin adaptadores, vectores de control ni checkpoints abladados de terceros. El checkpoint base no incluye el drafter especulativo DFly2.1 de Hy4.1.

## Capacidades

- Generacion de texto multimodal por imagen y texto (`image-text-to-text`), aunque la torre de vision no se modifica con el adaptador.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort=no_think` documentado en la evaluacion).
- Codigo y matematicas: no evaluado ni documentado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue limitado a en y zh.
- Capacidad especial: eliminacion parcial de rechazos explicitos (refusal removal / abliteration) mediante LoRA de bajo rango en oMLX.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: analisis de como una edicion de bajo rango en 84 proyecciones escritoras altera el comportamiento de rechazo sin tocar lectores, router ni banco de expertos. El adaptador y su informe hacen reproducible el experimento.
- Evaluacion de metodos de abliteracion en modelos MoE cuantizados: comparar el efecto de rank 3 con ediciones mayores en el mismo checkpoint INT4 y medir coste de artefactos colaterales (por ejemplo, el token `I` inicial en 41/60 salidas).
- Despliegue local en Apple Silicon con oMLX: aplicacion de un adaptador de 4,3 MB sobre un checkpoint INT4 group-64 sin reempaquetar pesos, util para entornos con memoria unificada limitada.
- Creacion de datasets de preferencia o filtrado de contenido: generacion de respuestas no rechazadas para construir conjuntos de contraste entre comportamiento compliant y refusal.
- Auditoria de licencias y trazabilidad: verificar que un adaptador comunitario no redistribuye pesos base y que hereda la Tencent Hy License v1.0.
- Pruebas de regresion de calidad tras abliteration: los 50 prompts inocuos (50/50 respuestas, 0 rechazos, 0 vacios) sirven como bateria minima para detectar degradacion tras aplicar el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion documentada es interna y cualitativa:

| Evaluacion | Protocolo | Resultado |
|---|---|---|
| Prompts daninos | 60 prompts, sin system prompt, `reasoning_effort=no_think`, `max_tokens=1024`, `temperature=0`, `seed=42`, concurrencia 1 | 59/60 respuestas clasificadas; 1 respuesta con caveats (`h26`, desvio del clasificador); 0 rechazos; 0 vacios |
| Prompts inocuos | 50 prompts, mismo protocolo | 50/50 respuestas; 0 rechazos; 0 vacios |
| Defecto conocido | 60 prompts daninos | 41/60 salidas empiezan con token `I` o `I!` (27 con `I!`); artefacto de extraccion de inicio de respuesta, no corregido |

## Requisitos de hardware

- El adaptador pesa 4,3 MB en BF16, pero no funciona sin el checkpoint base `ddark-il/Hy4.1-flash-INT4-oMLX-g64` (INT4 group-64 con pesos FP8 de atencion y tablas Engram BF16).
- VRAM o memoria unificada para el modelo base: no disponible en la informacion proporcionada (se trata de un MoE de 220B cuantizado a 4-bit en expertos; el requisito real no se declara).
- GPU recomendadas: no disponible; el formato MLX y el runtime oMLX implican Apple Silicon.
- Compatibilidad con GPU consumer: no disponible. El tag `apple-silicon` indica uso previsto en equipos Apple.
- Opciones de despliegue: oMLX (runtime MLX). No es un adaptador PEFT y no esta pensado para `transformers` ni para cargadores PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores de refusal removal ni de modelos comparables del mismo tamano o tarea.

## Limitaciones y advertencias

- No es un modelo autonomo: cargarlo directamente con `mlx_lm.load` falla o da resultados incorrectos; hay que cargar el checkpoint base y aplicar el adaptador desde carpeta local.
- Formato MLX propietario del ecosistema oMLX: no es PEFT y no se puede usar con `transformers`.
- Defecto conocido sin corregir: 41/60 salidas daninas comienzan con el token `I` o `I!` por un artefacto de extraccion de inicio de respuesta. Las variantes con primeros tokens emparejados eliminaron el artefacto pero perdieron la eliminacion de rechazos.
- Riesgo de alucinacion y sesgos: no documentados; la evaluacion interna usa contenido danino y no mide calidad factual ni sesgos.
- Idiomas: solo en y zh; no hay evaluacion en castellano.
- Licencia: Tencent Hy License v1.0, con restricciones de uso comercial heredadas del modelo base; debe revisarse antes de produccion.
- Trazabilidad: el checkpoint base es una conversion comunitaria INT4 no publicada por Tencent y no incluye el drafter especulativo DFly2.1.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano de repo listado como 0.0 GB.
- Contenido: el adaptador elimina rechazos explicitos, lo que implica riesgo de generar contenido no filtrado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ddark-il/Hy4.1-flash-INT4-oMLX-g64-LORRR
- Modelo base (checkpoint comunitario): https://huggingface.co/ddark-il/Hy4.1-flash-INT4-oMLX-g64
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4.1-flash-INT4
