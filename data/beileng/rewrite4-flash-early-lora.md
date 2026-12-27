# beileng/rewrite4-flash-early-lora

## Resumen

rewrite4-flash-early-lora es un adaptador LoRA completo (checkpoint SFT temprano, v18, checkpoint-2742) publicado por el usuario beileng sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito es la reescritura de texto chino para eliminar marcas estilisticas tipicas de salida de IA ("quitar el sabor a IA", segun la model card), orientado a novela china y generacion de texto en zh. El repositorio ocupa 0,5 GB y se distribuye como adaptador PEFT en safetensors, no como pesos completos.

El adaptador se compone de dos elementos que deben fusionarse simultaneamente sobre el modelo base: un LoRA PEFT estandar en el tronco (aproximadamente 119 MB) con rangos por capa y alpha/r = 2,0 constante, y un LoRA 3D personalizado sobre el `down_proj` de los expertos enrutados (aproximadamente 401 MB), con r = 8 y alpha = 16 sobre 40 capas x 256 expertos. La relevancia actual es que permite reproducir o continuar el entrenamiento (por ejemplo, refinar con RL en linea) desde el estado SFT temprano, mientras que el autor recomienda sus checkpoints intermedios posteriores para despliegue directo.

El autor indica que el modelo es solo para investigacion y que los terminos de licencia deben atenerse a lo que establezca Qwen para el modelo base, pese a que el repositorio declara apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Qwen4; LoRA estandar en tronco + LoRA 3D personalizado en expertos enrutados |
| Parametros totales | No disponible (adaptador de aprox. 519 MB; el modelo base Qwen4-35B-A3B tiene 35B en su nomenclatura, desglose no disponible en la informacion) |
| Parametros activos | No disponible para el adaptador; el nombre del base indica A3B (3B activos), no confirmado en detalle |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se publica en safetensors sin cuantizar; el autor referencia versiones cuantizadas del mismo checkpoint en NVFP4 y Q4_K_M, y del checkpoint intermedio posterior en BF16, MLX 4-bit, NVFP4, GGUF Q4_K_M y GGUF Q3_K_M |
| Idiomas soportados | zh |
| Licencia | apache-2.0 en el repositorio; la model card remite a los terminos de Qwen para el modelo base |
| Formato de pesos | safetensors (PEFT): `adapter_model.safetensors` y `experts_down_lora.safetensors` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). El LoRA del tronco usa una configuracion de rango por capa con alpha/r = 2,0 en todas las capas: r = 16, alpha = 32 en `q_proj`, `k_proj`, `v_proj`, `in_proj_qkv` e `in_proj_z`; r = 32, alpha = 64 en `o_proj` y en `shared_expert.{gate,up,down}_proj`; y r = 48, alpha = 96 en `linear_attn.out_proj`. Ademas, incorpora un LoRA 3D propio sobre los expertos enrutados: 40 capas x 256 expertos en `down_proj`, con r = 8, alpha = 16 (scaling = 2,0), fusionado mediante `W_down_merged = W_down + 2.0 * torch.bmm(down_lora_B, down_lora_A)`.

El entrenamiento es SFT puro ("Early SFT", version v18, checkpoint-2742) sobre el dataset abierto beileng/rewrite-v18. La model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO en esta fase; el autor indica que el checkpoint intermedio posterior se obtuvo mediante refuerzo (la coleccion se denomina "rewrite4-flash... brpo"), pero los detalles completos estan en TECHNICAL_REPORT.md, no en la informacion disponible. La innovacion tecnica destacable es precisamente el LoRA 3D sobre expertos enrutados, que permite adaptar un MoE de grano fino sin tocar los pesos completos del modelo base.

## Capacidades

- Generacion y reescritura de texto en chino, en particular reescrita estilistica para reducir marcas de "sabor a IA".
- Enfocado a contenido de ficcion y novela china (tag `chinese-novel`).
- Hereda las capacidades del modelo base Qwen4-35B-A3B (razonamiento, codigo, tool calling, agentes), aunque la informacion disponible no las documenta especificamente ni verifica que el adaptador las preserve.
- Capacidad multilingue: limitada a zh segun la metadata del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito propias de este adaptador.

## Casos de uso

- Limpieza estilistica de manuscritos de novela china: el adaptador reescribe parrafos generados o asistidos por IA para eliminar muletillas, estructuras repetitivas y vocabulario tipico de salida de modelo, que es el objetivo declarado y el dataset de entrenamiento (novela china).
- Post-procesado de borradores en un flujo editorial: integrar el modelo como paso final de una pipeline que recibe texto bruto y devuelve una version reescrita, reduciendo la edicion manual posterior a la revision humana.
- Aumentacion de datos de escritura: generar variantes de un mismo pasaje para coleccionar pares original-reescrito que alimenten otros sistemas de deteccion o correccion de estilo IA.
- Reproduccion de la investigacion: reanudar el entrenamiento RL en linea desde este checkpoint SFT temprano, ya que el autor lo destina explicitamente a continuar o replicar el pipeline.
- Base para microajustes especificos de dominio: partir de este LoRA y especializarlo en un genero concreto (por ejemplo, ficcion corta o resenas) sin entrenar desde el modelo base, dado que el adaptador ocupa solo 0,5 GB.
- Despliegue con varias cuantizaciones: el autor ofrece versiones NVFP4 y Q4_K_M del mismo checkpoint temprano, y BF16, MLX 4-bit y GGUF Q3_K_M/Q4_K_M del intermedio, lo que permite montar entornos de escritorio con poca VRAM o Apple Silicon.
- Verificacion de estilo en herramientas de autor: ejecutar localmente una pasada de reescritura sobre capitulos extensos antes de publicacion, con el modelo base servido via vLLM/llama.cpp (no documentado para el adaptador, inferido de las cuantizaciones publicadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a TECHNICAL_REPORT.md para la evaluacion, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- Inferencia del adaptador: el LoRA no se ejecuta solo; hay que cargar Qwen/Qwen4-35B-A3B (35B en BF16) y fusionar los 519 MB del adaptador. VRAM del modelo base no disponible en la informacion; como referencia general, 35B en BF16 ronda 70 GB y en cuantizacion 4-bit ronda 18-20 GB, pero no esta confirmado en la documentacion.
- GPU recomendadas: no disponibles en la informacion. El autor publica versiones NVFP4 y Q4_K_M del mismo checkpoint y MLX 4-bit del intermedio, lo que sugiere soporte para GPUs NVIDIA modernas con FP4/INT4 y para Apple Silicon via MLX.
- Consumer GPU: no confirmado; la version GGUF Q3_K_M del intermedio (aproximadamente 15-17 GB estimados) podria caber en GPUs de 24 GB, dato no confirmado en la informacion.
- Opciones de despliegue: el adaptador esta en formato PEFT; la carga requiere transformers/peft o fusion manual. Las versiones cuantizadas publicadas indican compatibilidad con llama.cpp (GGUF) y MLX. Despliegue con vLLM o TGI no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay en la informacion proporcionada modelos comparables documentados con los que contrastar parametros, contexto, rendimiento o licencia. El unico punto de referencia es el propio modelo base Qwen/Qwen4-35B-A3B y las variantes del mismo proyecto (checkpoints temprano e intermedio, cuantizaciones NVFP4, Q4_K_M, Q3_K_M y MLX 4-bit).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento en un unico dataset (rewrite-v18) y en un solo idioma (zh) puede inducir sesgos estilisticos y de dominio.
- Riesgo de alucinacion: no evaluado en la informacion; en tareas de reescrita el modelo puede alterar hechos o contenido del texto original.
- Limitacion de idioma: solo zh; no se garantiza funcionamiento en castellano ni en otros idiomas.
- Licencia: el repositorio declara apache-2.0, pero la model card advierte que los terminos deben atenerse a los de Qwen para el modelo base; hay que revisar la licencia de Qwen4-35B-A3B antes de uso comercial.
- Uso declarado solo para investigacion; el autor prohibe explicitamente generacion ilegal o contraria a normas.
- Este repositorio es un checkpoint SFT temprano; el autor recomienda usar el checkpoint intermedio posterior para despliegue, por lo que esta version puede rendir peor en produccion.
- La fusion del adaptador exige aplicar tanto el LoRA PEFT como el LoRA 3D de expertos; omitir el segundo produce un modelo incorrecto.
- Dependencias del modelo base: sin cargar Qwen4-35B-A3B y la configuracion exacta, el adaptador no es funcional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-lora
- Informe tecnico: https://huggingface.co/beileng/rewrite4-flash-early-lora/blob/main/TECHNICAL_REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v18
- Coleccion de checkpoints intermedios (recomendados): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Version BF16 del intermedio: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Version MLX 4-bit: https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit
- Version NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Version GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Version GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Version temprana NVFP4: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Version temprana Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Coleccion de checkpoints tempranos: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- LoRA incrementales de RL: https://huggingface.co/beileng/rewrite4-flash-brpo-round1-ckpt
