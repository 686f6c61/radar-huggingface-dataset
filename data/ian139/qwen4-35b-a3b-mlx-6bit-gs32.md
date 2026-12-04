# ian139/Qwen4-35B-A3B-MLX-6bit-gs32

## Resumen

Qwen4-35B-A3B-MLX-6bit-gs32 es una cuantizacion MLX de 6 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, desarrollada por el usuario ian139 para su ejecucion en Apple Silicon. El modelo base es un transformer MoE multimodal (vision-lenguaje) con 55.964.637.075 parametros totales en safetensors (el nombre comercial "35B-A3B" indica aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token en el modelo original). La cuantizacion emplea una estrategia "architecture-aware": solo se cuantizan los pesos masivos (expertos MoE enrutados y tablas de embeddings PLE) a 6 bits afines con `group_size=32`, mientras que 1.227 capas sensibles permanecen en BF16 sin perdida.

El resultado ocupa 52,65 GB en disco con un pico de 53,89 GB de RAM, lo que permite ejecutarlo en Macs de 64 GB y superiores. Segun la model card, la perplejidad en WikiText-2 es de 8,6399 (frente a 8,7042 del BF16 original) y la velocidad de decodificacion alcanza 71,3 tok/s en un Apple M5 Ultra de 96 GB. El modelo conserva el codificador de vision en BF16, lo que evita fallos de carga en `mlx-vlm 0.8.2` que afectan a cuantizaciones uniformes.

Es relevante porque demuestra que se puede ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo Apple sin sacrificar calidad de forma apreciable, manteniendo capacidades de razonamiento, tool calling, agentes y vision. La licencia Apache-2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gated DeltaNet + Qwen Sparse Attention + PLE), vision-lenguaje |
| Parametros totales | 55.964.637.075 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine con group_size=32 (expertos MoE y embeddings PLE); capas sensibles en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina varias innovaciones arquitectonicas segun la model card: Gated DeltaNet (mecanismo de atencion/estado lineal), Qwen Sparse Attention (QSA) para atencion completa selectiva, un modulo PLE (N-gram embedding tables) de gran tamano, hiper-conexiones, expertos MoE enrutados y un experto compartido. El desglose de pesos BF16 originales (113,65 GB, 1.466 tensores) muestra que el 58,1% corresponde a 256 expertos MoE enrutados (66,04 GB), el 36,1% a las tablas de embeddings PLE (41,00 GB) y solo el 5,8% (6,60 GB) a capas sensibles como embeddings, `lm_head`, Gated DeltaNet, codificador de vision, normas, routers, hiper-conexiones, atencion QSA y experto compartido. Incluye un codificador de vision con un tensor conv3d 5D en `patch_embed.proj`.

La cuantizacion de ian139 preserva esas capas sensibles en BF16 y solo cuantiza a 6 bits los dos grupos masivos. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base. La innovacion destacable de esta ficha es la estrategia de cuantizacion architecture-aware, que mantiene el codificador de vision sin perdida para evitar el crash de transposicion 5D-a-2D en cuantizaciones uniformes.

## Capacidades

- Generacion de texto y razonamiento multi-paso (tags de razonamiento segun tags de la model card).
- Codigo y matematicas (segun tags del modelo base, no verificado con benchmarks en esta ficha).
- Vision-lenguaje: pipeline image-text-to-text, con codificador de vision en BF16 sin perdida.
- Tool calling / function calling (tag explicito `function-calling`).
- Capacidades agenticas y razonamiento multi-paso (tags `agentic`, `reasoning`).
- Multilingue limitado a ingles y chino (en, zh).
- Compatible con `mlx-vlm >= 0.8.2` y `xgrammar` para generacion.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo en un Mac de 64 GB o superior para conversaciones multi-turno con vision, aprovechando el pico de 53,89 GB de RAM y 71,3 tok/s.
- Analisis de imagenes y documentos: usar el pipeline image-text-to-text para describir capturas, diagramas o documentos escaneados, con el codificador de vision intacto en BF16.
- Agentes autonomos en local: integrar el tool calling en flujos agenticos sobre Apple Silicon sin depender de la nube, con licencia Apache-2.0.
- Desarrollo de codigo asistido: generar y revisar codigo en un entorno local con privacidad de datos, usando el modo de razonamiento del modelo base.
- Prototipado de investigacion multimodal: comparar recetas de cuantizacion (6-bit gs32 frente a 8-bit gs32 o gs64) con las metricas de PPL y KL publicadas en la model card.
- Despliegue en estaciones de trabajo Apple para tareas de razonamiento y function calling en ingles o chino, donde el contexto de idioma encaje con los idiomas soportados.
- Evaluacion de calidad de cuantizacion: usar el modelo como referencia para medir la retencion de capacidades frente al BF16 en tareas de prosa, agenticas y codigo.

## Benchmarks y rendimiento

Datos de la model card en Apple M5 Ultra 96 GB con `mlx-vlm 0.8.2`, evaluados en WikiText-2 (24 × 512 = 12.288 tokens) y una suite KL retenida de prosa, agentica y codigo frente al profesor BF16:

| Modelo / receta | Disco | Pico RAM | WikiText-2 PPL | KL vs BF16 | Decodificacion (tok/s) | RAM Mac |
|---|---:|---:|---:|---:|---:|---|
| Qwen/Qwen4-35B-A3B (BF16 + PLE ext.) | 94,01 GB | 72,21 GB | 8,7042 | 0,0000 | no disponible | 96 GB+ |
| ian139/Qwen4-35B-A3B-MLX-6bit-gs32 (esta ficha) | 52,65 GB | 53,89 GB | 8,6399 | 0,2469 | 71,3 | 64 GB / 96 GB+ |
| ian139/Qwen4-35B-A3B-MLX-8bit-gs32 (con PLE ext.) | 65,82 GB | 44,02 GB | 8,6809 | 0,2579 | 60,8 | 64 GB Mac |
| 6+8bit-gs32 (8-bit down_proj + bordes) | 56,41 GB | 57,65 GB | 8,6706 | 0,2539 | 70,2 | 96 GB+ |
| 6bit-gs64 (sensibles BF16) | 49,36 GB | 50,60 GB | 8,6903 | 0,2634 | 71,4 | 64 GB+ |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico de 53,89 GB de RAM unificada en Apple Silicon; 52,65 GB en disco.
- GPU recomendadas: Apple M5 Ultra 96 GB (medido); Macs con 64 GB de RAM unificada o superior segun la model card.
- Cabe en consumer GPU Apple: si, en Macs de 64 GB o mas; no aplica a GPU NVIDIA por ser formato MLX.
- Opciones de despliegue: `mlx-vlm >= 0.8.2` (libreria principal); requiere `xgrammar`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 71,3 tok/s de decodificacion en M5 Ultra 96 GB; la variante 8-bit gs32 alcanza 60,8 tok/s con 44,02 GB de pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ian139/Qwen4-35B-A3B-MLX-6bit-gs32 | 55,96B (safetensors) | no disponible | 8,6399 | Apache-2.0 | Hugging Face, MLX |
| ian139/Qwen4-35B-A3B-MLX-8bit-gs32 | no disponible | no disponible | 8,6809 | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (BF16) | 55,96B (safetensors) | no disponible | 8,7042 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta garantizado.
- Formato MLX exclusivo para Apple Silicon; no es desplegable en GPU NVIDIA ni en servidores x86 convencionales.
- Requiere un Mac con 64 GB de RAM unificada como minimo; en configuraciones inferiores no cabe.
- El KL de 0,2469 frente al BF16 indica una divergencia no nula en la distribucion de salida, aunque la PPL sea ligeramente mejor.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- La model card no documenta la longitud de contexto ni el numero de parametros activos reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- Verificar la compatibilidad exacta con `mlx-vlm 0.8.2`; versiones anteriores pueden fallar por el `model_type: "qwen4_exp"`.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Alibaba Qwen.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/ian139/Qwen4-35B-A3B-MLX-6bit-gs32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8-bit companera: https://huggingface.co/ian139/Qwen4-35B-A3B-MLX-8bit-gs32
- Libreria mlx-vlm: no disponible enlace directo en la informacion proporcionada
