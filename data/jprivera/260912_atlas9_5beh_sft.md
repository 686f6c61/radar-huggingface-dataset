# jprivera/260912_atlas9_5beh_sft

## Resumen

`260912_atlas9_5beh_sft` es un conjunto de adaptadores LoRA de ajuste supervisado (SFT) publicado por el usuario jprivera sobre los checkpoints SDF de fase 5 de los "organismos de cinco comportamientos" ATLAS-9. El modelo no es un modelo base nuevo: son seis adaptadores (3 semillas x 2 familias: Llama-3.3-70B y Qwen2.5-72B) entrenados secuencialmente sobre 5 fases de datos sinteticos, con 12.000 filas por fase (3.000 de monitor, 3.000 de politica y 6.000 de chat).

El objetivo declarado es el estudio de comportamientos inducidos (organism biology): el autor entrena sobre datos disenados para instilar cinco comportamientos concretos y evalua su persistencia con plantillas retenidas. Por tanto, es un artefacto de investigacion, no un modelo listo para produccion. El repositorio pesa 23,3 GB, consistente con los pesos de adaptadores de rango 64 sobre modelos de ~70B.

La relevancia es metodologica: documenta una receta reproducible de SFT multi-fase con reanudacion de adaptador entre fases, tres semillas por familia y registro completo de ejecucion (30 entrenamientos en 6x B200, 12,4 horas). La informacion disponible no incluye resultados de evaluacion, ya que el autor indica explicitamente que no se ejecutaron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r64/alpha64, all-linear) sobre transformers densos: Llama-3.3-70B y Qwen2.5-72B |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base es de ~70B y ~72B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens de longitud maxima de entrenamiento (max_len 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre los checkpoints de fase 5 del SDF de ATLAS-9 de cada familia: para Llama, `260910_atlas9_5beh_sdf/.../phase5_med/final`; para Qwen, `260911_.../checkpoint-928`. La receta es la denominada D_replay SFT: LoRA con rango 64 y alpha 64 sobre todas las capas lineales, learning rate constante de 2e-5, una epoca, batch de 8 por GPU y max_len 3.072, con agrupacion por longitud. Las fases 1 a 5 se ejecutan de forma secuencial y cada fase reanuda el adaptador de la fase anterior.

Los datos provienen de `jprivera44/atlas9_5beh_sft_data_260912`, con `data/seed{0,1,2}/phase{1..5}_*.jsonl` y 12.000 filas por fase (3.000 de monitor, 3.000 de politica y 6.000 de chat). Las semillas controlan tanto `lora_seed` como `shuffle_seed`. El entrenamiento se realizo en 6 GPU B200 con 48 filas por paso (la receta original D_replay usaba 7 GPU y 56 filas), a ~4,3 s por paso y 250 pasos por fase. Se usan plantillas manuales: la plantilla Llama-3 original y la plantilla ChatML de Qwen, sin preambulo de `apply_chat_template`. No se documenta RLHF ni DPO; es SFT puro sobre datos sinteticos.

## Capacidades

- Generacion de texto y conversacion multi-turno sobre los modelos base Llama-3.3-70B y Qwen2.5-72B.
- Comportamientos inducidos por datos: el autor describe "cinco comportamientos" (monitor, politica y chat) sin detallar su semantica en la informacion disponible.
- Ajuste sobre plantillas de chat especificas por familia (Llama-3 y Qwen ChatML).
- Capacidades de codigo, matematicas y tool calling: heredadas del modelo base, no verificadas en este ajuste.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre organismos de comportamiento: reproducir el pipeline de 5 fases con 3 semillas para estudiar la persistencia de comportamientos inducidos mediante SFT y su deteccion con plantillas retenidas.
- Auditoria de seguridad de modelos: usar los adaptadores como casos controlados de comportamientos especificos para calibrar clasificadores de monitorizacion.
- Estudio de estabilidad entre semillas: comparar los adaptadores de seed0, seed1 y seed2 para medir varianza en el aprendizaje de comportamientos bajo la misma receta.
- Transferencia entre familias: contrastar Llama-3.3-70B y Qwen2.5-72B con la misma receta y datos para analizar diferencias de susceptibilidad al ajuste.
- Reproducibilidad de recetas SFT: reutilizar la configuracion D_replay (LoRA r64, lr 2e-5, 1 epoca, reanudacion entre fases) como linea base en experimentos propios.
- Evaluacion de plantillas de chat: probar el efecto de plantillas manuales (Llama-3 frente a ChatML) en la fidelidad de las respuestas generadas.
- Docencia y formacion: ilustrar un flujo completo de entrenamiento multi-fase con registro de estado y adaptadores intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las evaluaciones no se ejecutaron por peticion expresa; los datos de evaluacion (`data_hf/data/evals_heldout/`) y el script de calificacion (`data_hf/10_grade_unified.py`) estan preparados pero sin resultados.

Datos de ejecucion disponibles:

| Metrica | Valor |
|---|---|
| GPUs | 6x B200 |
| Duracion total | 12,4 h (05:48 a 18:11 UTC del 2026-09-12) |
| Pasos por fase | 250 |
| Filas por paso | 48 |
| Tiempo por paso | ~4,3 s |
| Duracion por fase | 17-29 min (incluye carga del modelo base) |
| Ejecuciones completadas | 30 (5 smoke + 25 de entrenamiento) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores; el modelo base de ~70B requiere aproximadamente 140 GB en FP16/BF16 y alrededor de 40-45 GB en cuantizacion de 4 bits.
- GPU recomendadas: el entrenamiento se realizo en B200; para inferencia del base en precision completa se necesitan A100 80GB (x2), H100 80GB (x2) o similares.
- GPU de consumo: un modelo de ~70B no cabe en una RTX 4090 de 24 GB en precision completa; con cuantizacion agresiva (4 bits) puede requerir offload a CPU o multiples GPU.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base fusionado con el adaptador; los adaptadores LoRA pueden cargarse dinamicamente en vLLM y TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 260912_atlas9_5beh_sft | LoRA sobre ~70B | 3.072 (entrenamiento) | Adaptador SFT | no disponible | Hugging Face, 0 descargas |
| Llama-3.3-70B-Instruct | 70B | 128K | Modelo base instruct | Llama 3.3 Community License | Amplia |
| Qwen2.5-72B-Instruct | 72B | 128K | Modelo base instruct | Apache 2.0 | Amplia |

La comparacion directa no es posible: este repositorio contiene adaptadores de investigacion, no un modelo instructivo publicado con evaluacion. Los modelos base tienen ventanas de contexto mucho mayores (128K frente a los 3.072 tokens de entrenamiento) y licencias conocidas.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados; se desconoce el rendimiento real de los adaptadores.
- El contexto de entrenamiento es de 3.072 tokens, muy inferior a la ventana nativa de los modelos base; el comportamiento mas alla de esa longitud no esta validado.
- Los datos son sinteticos y disenados para inducir comportamientos concretos; el uso fuera del marco de investigacion puede producir respuestas sesgadas o no deseadas.
- La licencia no esta disponible, lo que impide determinar si se permite uso comercial.
- El autor advierte de no mezclar versiones de datos entre semillas y de leer `data_hf/README.md` antes de reutilizar el material.
- Riesgo de alucinacion: inherente a los modelos base de ~70B, no mitigado por este ajuste.
- Los adaptadores dependen de la plantilla de chat manual de cada familia; usar `apply_chat_template` puede alterar el comportamiento.
- El estado de optimizador, FSDP y RNG no se subio, lo que limita la reanudacion exacta del entrenamiento.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jprivera/260912_atlas9_5beh_sft
- Datos de entrenamiento: `jprivera44/atlas9_5beh_sft_data_260912`
- Adaptadores: `jprivera44/atlas9_5beh_sft_adapters_260912`
- Checkpoint SDF Llama: `260910_atlas9_5beh_sdf/.../phase5_med/final`
- Checkpoint SDF Qwen: `260911_.../checkpoint-928`
- Receta D_replay: `260729_mo14_sft_recipes/D_replay`
- Script de evaluacion: `260729_mo14_eval_runs/scripts/run_evals.py`
- Paper, blog o demo: no disponible
