# HKBU-KnowComp/CodeWM-RL

## Resumen

CodeWM-RL es un repositorio de adaptadores LoRA (SFT y GRPO) publicado por HKBU-KnowComp como material complementario del trabajo "CodeWM-RL: Training a Small Language Model to Write Executable World Models from Verifier Feedback". El proyecto entrena modelos de lenguaje pequenos para que generen modelos del mundo ejecutables en codigo a partir de retroalimentacion de verificadores, usando un esquema de dos fases (SFT y despues GRPO) sobre backbones congelados de 4B, 8B y 9B parametros.

Los adaptadores se organizan en dos familias: los de SFT (`sft/v3`, `sft/v3_9b`, `sft/v3_9b_think`, `sft/v3_llama31`), que inicializan el GRPO y actuan como adaptador congelado de modelo de resultado (`OutcomeModel`) en inferencia, y los de GRPO (`grpo/...`), que entrenan el `StateModel` con distintas variantes de recompensa: estratificacion por efecto, equilibrio de acciones, bonus de planificabilidad, gates de dispersion de recompensa y pools de tareas ampliados sobre el entorno MiniGrid.

Es relevante ahora porque documenta de forma reproducible como combinar RL con retroalimentacion de verificadores para que modelos de 4B-9B generen codigo ejecutable de modelos del mundo, con multiples ejecuciones por configuracion y ablaciones, sobre backbones actuales como Qwen3.5-4B, Qwen3.5-9B y Llama-3.1-8B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rank=32, alpha=64) sobre proyecciones de atencion y MLP de backbones transformer congelados (Qwen3.5-4B, Qwen3.5-9B, Llama-3.1-8B-Instruct) |
| Parametros totales | No disponible (repo de 10,5 GB con multiples adaptadores, tokenizadores y logs; el backbone base no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en safetensors; soporta la cuantizacion que soporte el backbone) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA: `adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino adaptadores PEFT/LoRA de rango 32 y alpha 64 aplicados a todas las proyecciones de atencion y MLP de tres backbones congelados: Qwen/Qwen3.5-4B, Qwen/Qwen3.5-9B y meta-llama/Llama-3.1-8B-Instruct. El entrenamiento sigue una arquitectura desacoplada por fases: primero se hace SFT para obtener un adaptador que inicializa el GRPO y que, en inferencia, se carga congelado como `OutcomeModel`; despues se aplica GRPO sobre el adaptador de estado (`StateModel`) con distintos disenos de recompensa.

Las variantes de GRPO incluyen recompensa estratificada por efecto (`abl_effect_s0..s2`), recompensa uniforme de replay, recompensa equilibrada por accion (`grpo/v3`, `abl_macro_s1..s2`), bonus de planificabilidad en bucle cerrado, gates de dispersion de recompensa (0,05 y 0,15) y filtro de efectos raros, GRPO restringido a prompts procedurales o a tareas MiniGrid held-out, y un modo de razonamiento en Qwen3.5-9B con presupuesto de thinking de 1.536 tokens, `lr=5e-6` y `kl=0.1` (etiquetas think). El pool de tareas RL incluye entornos MiniGrid adicionales y juegos discretos; el release publico omite los adaptadores destilados de modelos cerrados (Claude Opus 5.5).

## Capacidades

- Generacion de codigo ejecutable de modelos del mundo a partir de retroalimentacion de verificadores.
- Aprendizaje por refuerzo con GRPO y descomposicion en dos fases (modelo de estado y modelo de resultado) sobre un unico backbone congelado.
- Modo de razonamiento (thinking) en la variante Qwen3.5-9B con presupuesto de 1.536 tokens.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible de forma explicita; el RL modela transiciones de estado en entornos simulados.
- Variantes cross-family para evaluar transferibilidad entre Qwen3.5 y Llama-3.1.

## Casos de uso

- Investigacion en RL con retroalimentacion de verificadores: reproducir las ejecuciones de GRPO (3 seeds por configuracion) sobre MiniGrid con los adaptadores publicados y comparar recompensas frente a las lineas base de recompensa uniforme y equilibrada por accion.
- Generacion de politica ejecutable para entornos simulados: usar el par GRPO (`StateModel`) + SFT (`OutcomeModel`) sobre un backbone Qwen3.5-4B congelado para producir codigo de transicion de estado evaluado en MiniGrid.
- Estudio de transferibilidad entre familias de modelos: comparar el adaptador Llama-3.1-8B (`llama31proc_pa_effect_s0`) con los adaptadores Qwen3.5 para medir el impacto del backbone en el rendimiento del RL.
- Ablaciones de diseno de recompensa: utilizar los adaptadores `abl_macro_only_s0`, `abl_effect_field_s0`, `phaseA_only_s{0,1,2}` y `outrl_s{0,1,2}` para aislar el efecto del credito por campo, el bucle de recompensa y la fase de resultado.
- Analisis de generalizacion fuera de distribucion: evaluar `oos_state_4b_s0` y `oos_prec_out_4b_s0` en transiciones held-out de estado y recompensa.
- Validacion de inferencia PEFT con multiples adaptadores: cargar simultaneamente dos adaptadores (`state` y `outcome`) con `peft` sobre un unico backbone en bf16 para reproducir el flujo de inferencia del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del backbone. Qwen3.5-4B en bf16 ronda ~8-9 GB de pesos mas el overhead de KV cache; Qwen3.5-9B y Llama-3.1-8B-Instruct en bf16 rondan ~16-18 GB. Los adaptadores LoRA anaden una fraccion pequena (repo total de 10,5 GB para todos los adaptadores).
- GPU recomendadas: A100 40/80 GB o H100 para Qwen3.5-9B y Llama-3.1-8B-Instruct en bf16; una unica GPU de 24 GB (RTX 4090, RTX 3090) puede alojar Qwen3.5-4B en bf16 con cuantizacion 4/8 bits o en fp8/fp16 segun margen de KV cache.
- Cabe en consumer GPU: si, Qwen3.5-4B en cuantizacion 4 bits o bf16 con contexto moderado en GPUs de 24 GB; los 8B/9B requieren cuantizacion o GPUs de 24 GB con contexto corto.
- Opciones de despliegue: `transformers` + `peft` (procedimiento del autor con `torch_dtype=torch.bfloat16, device_map="auto"`); vLLM con soporte LoRA; llama.cpp/Ollama solo tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion, aunque dentro del propio repositorio conviven variantes que pueden compararse entre si: Qwen3.5-4B (Qwen3.5-4B, `sft/v3` + `grpo/abl_effect_s{0,1,2}`), Qwen3.5-9B (no-thinking y modo razonamiento con presupuesto de 1.536 tokens) y Llama-3.1-8B-Instruct (`sft/v3_llama31` + `grpo/llama31proc_pa_effect_s0`). No hay datos de rendimiento publicados para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: inherente a la generacion de codigo; el codigo generado debe validarse en el entorno (verificador) antes de usarse.
- Limitaciones de contexto o idioma: longitud de contexto e idiomas soportados no disponibles; todo el material publicado esta en ingles.
- Licencia: apache-2.0 para los adaptadores; los backbones base (Qwen3.5-4B/9B, Llama-3.1-8B-Instruct) tienen sus propias licencias (Llama-3.1 incluye condiciones de uso adicionales que deben respetarse).
- Caveats para produccion: el repo contiene solo adaptadores LoRA (no el backbone), repartidos en decenas de subdirectorios; los adaptadores destilados de modelos cerrados (Claude Opus 5.5) se omiten en el release publico; no se incluyen checkpoints intermedios ni estados de optimizador; no hay resultados de benchmarks ni latencias publicados.
- El contenido del repo (10,5 GB) incluye multiples adaptadores; al descargar conviene usar `allow_patterns` sobre el par concreto de directorios `adapter/*` que se desee.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HKBU-KnowComp/CodeWM-RL
- Codigo: https://github.com/HKBU-KnowComp/CodeWM-RL
- Dataset y evaluacion: https://huggingface.co/datasets/HKBU-KnowComp/CodeWM-RL
- Backbones base: https://huggingface.co/Qwen/Qwen3.5-4B , https://huggingface.co/Qwen/Qwen3.5-9B , https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
