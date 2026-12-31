# elbobinas/Dory2.0-4B-pi-lora-k2-ctx12288-sft

## Resumen

Dory2.0-4B-pi-lora-k2-ctx12288-sft es un adaptador LoRA publicado por el usuario `elbobinas` sobre el modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, un transformer hibrido de tipo looped de 4,1B de parametros desarrollado por NVIDIA con arquitectura Attention + Gated DeltaProduct y recurrencia latente elastica. El adaptador especializa el modelo para actuar como agente de programacion dentro del harness Pi (herramientas `read`, `bash`, `edit`, `write`) operando con `k=2` bucles recurrentes, lo que equivale a 76 capas efectivas.

El entrenamiento se realizo mediante SFT con destilacion de trayectorias seleccionadas por rejection sampling, usando trayectorias verificadas con recompensa mayor o igual a 1,0 generadas por DeepSeek v4.1 Flash en sandboxes E2B, con una ventana de contexto de 12.288 tokens y calculo de perdida restringido a tokens del asistente (`assistant_only_loss`). El adaptador anade 38,5M de parametros entrenables (0,926% del total) mediante LoRA con rango 16.

Su relevancia radica en que demuestra que un modelo de 4B con arquitectura recurrente puede ejecutar tareas de agente de codigo de multiples turnos con contexto largo, reduciendo un 60% los abandonos tempranos respecto al modelo base y mejorando la recompensa media un 25,5% en una evaluacion held-out de 30 tareas, todo ello con un coste de inferencia ajustado a una unica A100 80GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido looped: 14 capas de entrada + 24 capas recurrentes compartidas ejecutadas `k=2` veces + 14 capas de salida (76 capas efectivas), con atencion clasica y Gated DeltaProduct (linear attention) |
| Parametros totales | 4,1B en el modelo base; 38,5M entrenables en el adaptador LoRA (0,926%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens en entrenamiento; evaluado con contexto de 16.384 tokens en vLLM |
| Tipos de cuantizacion | no disponible para este adaptador (el modelo base puede cuantizarse a bf16; no se documentan GGUF ni otras cuantizaciones en la informacion disponible) |
| Idiomas soportados | Ingles (`en` en metadatos del modelo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`, tamano del repo 0,2 GB); requiere fusion con los safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo base Dory2.0-4B de NVIDIA combina atencion estandar con Gated DeltaProduct, un mecanismo de atencion lineal, dentro de un diseno de recurrencia latente elastica: 14 capas de entrada, un bloque recurrente de 24 capas compartidas que se ejecuta `k` veces por token y 14 capas de salida. Con `k=2` el modelo opera con 76 capas efectivas. El adaptador LoRA se aplico a las 19 proyecciones lineales no numericas del bloque (`a_proj`, `adapter_gate`, `b_proj`, `beta_head`, `down_proj`, `entry_beta`, `entry_gamma`, `exit_gate`, `gamma_head`, `gate_head`, `input_mix`, `k_proj`, `o_proj`, `out_proj`, `proj`, `q_proj`, `up_proj`, `v_proj`, `z_proj`) con rango 16, `lora_alpha=32` y `lora_dropout=0.05`.

El entrenamiento se llevo a cabo con NVIDIA NeMo Automodel (`BackendConfig(gated_delta_product="fla")` y `flash-linear-attention==0.5.2`) y PEFT sobre una A100 80GB durante 2 epocas, con `MAX_LENGTH=12288`, `lr=1.5e-5` coseno con 5 pasos de calentamiento, batch efectivo de 8 y `paged_adamw_8bit`. Los datos provienen de los conjuntos `harness-hub/traj2envs-rl` y `FineEnvs/SmolDataEnvs-harbor-train`, con exclusion estricta de las tareas `traj2envs >= 240` y `smoldata >= 5000` para mantener la evaluacion held-out limpia. El profesor de destilacion fue DeepSeek v4.1 Flash ejecutado con `openenv harbor rollout --harness pi`. La perdida se calcula solo sobre tokens del asistente, enmascarando sistema, usuario y salidas largas de herramientas con -100. El autor descarta SimPO porque degradaba el bloque recurrente compartido.

## Capacidades

- Generacion de texto conversacional orientada a tareas de agente de programacion.
- Tool calling y function calling en el formato del harness Pi (`read`, `bash`, `edit`, `write`), con parser `qwen3_coder` en vLLM.
- Razonamiento de multiples turnos y multi-step reasoning dentro de sandboxes (E2B).
- Edicion y escritura de archivos en flujos de codigo.
- Ejecucion de comandos de shell como parte de la resolucion de tareas.
- Modo de razonamiento reconocido por el parser `nemotron_v3` de vLLM.
- Decodificacion especulativa soportada mediante `loop_draft` en vLLM.
- Capacidades multilingues limitadas: el modelo se entrena y etiqueta para ingles.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Agentes de resolucion de issues en repositorios: el adaptador ejecuta ciclos de lectura, edicion y validacion dentro de un sandbox con hasta 12.288 tokens de contexto, reduciendo los abandonos tempranos en un 60% respecto al base.
- Integracion en pipelines de CI/CD para parches automaticos: el modelo puede invocar `bash` y `edit` para aplicar cambios y ejecutar pruebas, integrándose via vLLM con `--tool-call-parser qwen3_coder`.
- Asistentes de edicion de codigo en IDE: con 4,1B de parametros y soporte de cuantizacion a bf16, puede desplegarse en una GPU de 80GB junto a otros servicios del equipo de desarrollo.
- Automatizacion de tareas de exploracion de codigo: los comandos `read` y `bash` permiten al modelo inspeccionar arboles de directorios y archivos de configuracion antes de proponer cambios.
- Evaluacion de agentes en entornos aislados: sirve como referencia ligera para comparar harnesses (Pi, Harbor) sin necesidad de modelos de 70B.
- Distilacion posterior de politicas: el adaptador puede servir como checkpoint base para RL sobre trayectorias verificadas, dado que conserva la arquitectura recurrente intacta.
- Prototipado de agentes de bajo coste: al ser un LoRA de 0,2 GB, puede fusionarse y desplegarse en entornos academicos con presupuesto limitado.

## Benchmarks y rendimiento

Evaluacion held-out de 30 tareas (`traj2envs 240..269`, nunca vistas en entrenamiento), ejecutada en Pi + sandboxes E2B con vLLM en A100 80GB (`bfloat16`, `k=2`, `ctx=16384`, `loop_draft`, `--tool-call-parser qwen3_coder`, `--reasoning-parser nemotron_v3`):

| Metrica (30/30 tareas, `k=2`) | Dory2.0-4B Base | Este modelo (SFT 12k) | Delta |
|---|---:|---:|---:|
| `ok=True` / Timeouts | 30/30 · 0 | 30/30 · 0 | — |
| Paradas tempranas (`<=2` turnos, `reward=0`) | 15/30 (50,0%) | 6/30 (20,0%) | −60% |
| Tareas con `reward > 0` | 14/30 (46,7%) | 21/30 (70,0%) | +50% |
| Tareas con `reward >= 0,80` | 13/30 (43,3%) | 15/30 (50,0%) | +2 tareas |
| Tareas perfectas (`reward = 1,0`) | 11/30 (36,7%) | 9/30 (30,0%) | −2 tareas |
| Recompensa media | 0,4413 | 0,5536 | +0,1123 (+25,5%) |

Ablacion en subconjunto de 10 tareas (`240..249`):

| Modelo | Contexto de entrenamiento | `ok=True` | Timeouts | Perfectas (`1,0`) | Recompensa media |
|---|---:|---:|---:|---:|---:|
| Dory2.0-4B SFT `k=2` (este modelo) | 12.288 | 10/10 | 0/10 | 5/10 | 0,6315 |
| Dory2.0-4B SFT `k=2` (ctx corto, L4) | 4.072 | 9/10 | 1/10 | 4/10 | 0,5498 |
| Dory2.0-4B Base `k=2` | — | 10/10 | 0/10 | 3/10 | 0,5238 |
| Dory2.0-4B SFT + SimPO `k=2` | 8.192 | 10/10 | 0/10 | 1/10 | 0,3711 |
| Spark-X2.6-4B v4 SimPO (Q4_K_M) | 10.240 | 9/10 | 1/10 | 2/10 | 0,5378 |
| Spark-X2.6-4B Base (Q4_K_M) | — | 5/10 | 0/10 | 2/10 | 0,3319 |

Perdida de validacion (solo tokens del asistente, `ctx=12.288`): 0,8284 en el modelo base frente a 0,6795 en el adaptador (−0,1489), con dos epocas sin sobreajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 ocupa aproximadamente 8,2 GB de pesos; con el adaptador LoRA fusionado y una ventana de 16.384 tokens, la memoria total en vLLM ronda los 16-20 GB, aunque no se han publicado mediciones exactas.
- GPU recomendadas: A100 80GB, H100 o H200 para mayor margen de contexto; el entrenamiento se documento en 1× A100 80GB.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores (RTX 4090, RTX 3090) con cuantizacion, aunque no se documenta soporte especifico de GGUF ni llama.cpp para este adaptador.
- Opciones de despliegue: vLLM recomendado (soporta `k=2`, `per_loop`, `loop_draft`, `qwen3_coder` y `nemotron_v3`), con fusion previa del LoRA + safetensors mediante el script de la model card. No se documenta soporte en Ollama, TGI ni llama.cpp.
- Latencia y throughput: no disponibles; la decodificacion especulativa `loop_draft` esta activada en la configuracion de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recompensa media (`240..249`) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Dory2.0-4B-pi-lora-k2-ctx12288-sft | 4,1B | 12.288 | 0,6315 | no disponible | Hugging Face (52 descargas) |
| Dory2.0-4B Base | 4,1B | no disponible | 0,5238 | no disponible | Hugging Face (NVIDIA) |
| Spark-X2.6-4B v4 SimPO (Q4_K_M) | no disponible | 10.240 | 0,5378 | no disponible | referenciado como modelo externo |
| Spark-X2.6-4B Base (Q4_K_M) | no disponible | no disponible | 0,3319 | no disponible | referenciado como modelo externo |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento es solo en ingles y sobre un dominio muy acotado (tareas del harness Pi en sandboxes), por lo que el comportamiento fuera de ese entorno puede diferir.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; el modelo se distila de trayectorias de agente y puede generar comandos o rutas inexistentes en entornos no entrenados.
- Limitaciones de idioma y contexto: solo ingles; el contexto maximo documentado es 12.288 tokens en entrenamiento, y aunque se evalue con 16.384 no hay garantia de comportamiento optimo mas alla.
- Restricciones de licencia: la licencia del adaptador y del modelo base figuran como no disponibles en la informacion proporcionada; verificar antes de uso comercial.
- El modelo pierde 2 tareas perfectas respecto al base (de 11 a 9), por lo que en algunos flujos puede ser menos preciso al ejecutar tareas de forma correcta que el base sin adaptar.
- El checkpoint debe fusionarse con los safetensors del base (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`); el adaptador por si solo no es desplegable sin la base y sin dependencias de Automodel o `flash-linear-attention==0.5.2`.
- El repo es pequeno (0,2 GB) y con solo 52 descargas y 1 like al momento de la ficha; el nivel de validacion externa es bajo.
- No se documenta cuantizacion del adaptador ni de la base, ni resultados de benchmarks generales (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elbobinas/Dory2.0-4B-pi-lora-k2-ctx12288-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Dataset de trayectorias: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Dataset SmolDataEnvs: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Libreria flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Framework NeMo Automodel: https://github.com/NVIDIA-NeMo/Automodel
