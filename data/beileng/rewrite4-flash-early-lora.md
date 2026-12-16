# beileng/rewrite4-flash-early-lora

## Resumen

`beileng/rewrite4-flash-early-lora` es un adaptador LoRA (PEFT) publicado por el usuario beileng sobre el modelo base `Qwen/Qwen4-35B-A3B`, un transformer MoE de ~35B parametros totales y ~3B activos. El adaptador esta especializado en reescritura de novelas en chino (`chinese-novel`) y se corresponde con una version temprana "v18" (`checkpoint-2742`) del proyecto `rewrite4-flash`, entrenada sobre el dataset abierto `beileng/rewrite-v18`.

El repo pesa 0,5 GB e incluye dos ficheros de pesos: el adaptador PEFT estandar (`adapter_model.safetensors`, 119 MB) y un LoRA 3D personalizado sobre los `down_proj` de los 256 expertos enrutados (`experts_down_lora.safetensors`, 401 MB), lo que exige un script de fusion especifico (`W_down_merged = W_down + 2.0 * bmm(down_lora_B, down_lora_A)`). No es un modelo autonomo: requiere cargar el base Qwen4-35B-A3B y aplicar ambos adaptadores.

Su relevancia es limitada y experimental: 0 descargas, 0 likes, licencia no declarada y un unico idioma (chino). Es util unicamente como referencia tecnica de como adaptar LoRA a los expertos de un MoE de Qwen4 y como punto de partida para reproducir el pipeline de reescritura de novelas chinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen/Qwen4-35B-A3B |
| Parametros totales | No disponible (adaptador: 119 MB + 401 MB; base: ~35B segun nombre) |
| Parametros activos | ~3B (base Qwen4-35B-A3B, segun nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existen versiones comunitarias NVFP4 y Q4_K_M |
| Idiomas soportados | Chino (`zh`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA + LoRA 3D de expertos) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de 40 capas con 256 expertos enrutados por capa (segun los indices `layers.{0..39}.mlp.experts`). El LoRA principal usa rangos diferenciados: `r=16, alpha=32` en `q_proj`, `k_proj`, `v_proj`, `in_proj_qkv` e `in_proj_z`; `r=32, alpha=64` en `o_proj` y en `shared_expert.{gate,up,down}_proj`; y `r=48, alpha=96` en `linear_attn.out_proj`, lo que sugiere atencion hibrida con capas de atencion lineal. Ademas, se entrena un LoRA 3D `r=8, alpha=16` con `scaling=2.0` sobre los `down_proj` de los 256 expertos enrutados de las 40 capas, algo poco habitual y que requiere fusion manual fuera de PEFT estandar.

El entrenamiento se realizo sobre el dataset `beileng/rewrite-v18`, orientado a reescritura de novelas en chino. No se documentan numero de tokens, composicion del dataset, uso de RLHF/DPO ni hiperparametros de entrenamiento. El checkpoint publicado corresponde a `checkpoint-2742` de la version `v18` temprana.

## Capacidades

- Generacion de texto en chino orientada a reescritura de ficcion y novelas.
- Reescritura estilistica y "pulido" de prosa (segun el nombre `rewrite4-flash` y el tag `chinese-novel`).
- Hereda las capacidades del base Qwen4-35B-A3B: razonamiento, codigo y matematicas, aunque el LoRA puede degradarlas al estar especializado en un dominio estrecho.
- Soporte de tool calling / function calling: no disponible de forma explicita; depende del base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Multilingue: no; el adaptador esta declarado solo en `zh`.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Reescritura de capitulos de novelas chinas: aplicar el adaptador sobre Qwen4-35B-A3B para pulir prosa, corregir estilo y mantener coherencia narrativa en textos largos, aprovechando el contexto del base.
- Edicion literaria asistida: generar variantes de un mismo parrafo con distinto registro o ritmo para que un editor elija, usando el LoRA como capa de estilo.
- Limpieza de traducciones automaticas al chino: reescribir salidas de MT para que suenen naturales en genero narrativo.
- Generacion de continuaciones de ficcion: dado un fragmento previo, producir continuaciones estilisticamente alineadas con el corpus `rewrite-v18`.
- Investigacion sobre LoRA en MoE: el diseno con LoRA 3D sobre `down_proj` de expertos sirve como caso de estudio reproducible para tecnicas de adaptacion eficiente en modelos MoE.
- Base para fine-tuning posterior: usar este adaptador como inicializacion para experimentos de reescritura en otros generos o dominios en chino.
- Referencia para despliegue cuantizado: combinado con las versiones NVFP4 o Q4_K_M publicadas por el mismo autor para servir el modelo en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del base Qwen4-35B-A3B. En FP16/BF16, ~70 GB; en cuantizacion 8 bits, ~35-40 GB; en 4 bits (~Q4_K_M), ~18-22 GB.
- GPU recomendadas: A100 80GB o H100 80GB para BF16; A100 40GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 24GB o RTX 5090 para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/5090 con cuantizacion 4 bits y ventana de contexto reducida.
- Opciones de despliegue: vLLM o TGI para el base en BF16/FP8; llama.cpp u Ollama para las versiones GGUF Q4_K_M; el adaptador PEFT se fusiona con el base antes de servir (el LoRA 3D de expertos requiere script propio de fusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beileng/rewrite4-flash-early-lora` | LoRA sobre ~35B MoE (~3B activos) | No disponible | Reescritura de novelas en chino | No disponible | HF (0 descargas) |
| `Qwen/Qwen4-35B-A3B` (base) | ~35B MoE (~3B activos) | No disponible | Modelo generalista | No disponible | HF |
| `beileng/rewrite4-flash-early-q4km` | Cuantizacion Q4_K_M del mismo modelo | No disponible | Reescritura en chino | No disponible | HF |
| `beileng/rewrite4-flash-early-nvfp4` | Cuantizacion NVFP4 del mismo modelo | No disponible | Reescritura en chino | No disponible | HF |

No se dispone de modelos comparables de terceros con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del base Qwen4-35B-A3B.
- Especializacion estrecha en chino y en reescritura de novelas: el rendimiento fuera de ese dominio puede degradarse respecto al base.
- Repo sin descargas ni likes y version "early": calidad y estabilidad no validadas por la comunidad.
- Requiere fusion manual del LoRA 3D de expertos (`experts_down_lora.safetensors`) con un script propio; PEFT estandar no lo carga de forma automatica.
- Riesgo de alucinacion y de sesgos heredados del base y del dataset `rewrite-v18`, no documentados.
- Longitud de contexto no especificada para el adaptador; conviene validar el comportamiento en textos largos.
- No hay benchmarks publicados que respalden mejoras medibles frente al base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/beileng/rewrite4-flash-early-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v18
- Version cuantizada NVFP4: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Version cuantizada Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-early-q4km
