# mariobx/Gemma-4-12B-CPSA-DPO

## Resumen

Gemma-4-12B-CPSA-DPO es un conjunto de adaptadores LoRA (PEFT) publicados por el usuario mariobx sobre el modelo base google/gemma-4-12B-it, orientados a la generacion automatica de especificaciones formales en el esquema MITRE CPSA 4.4.8 y 4.4.9 (archivos `.scm`) a partir de especificaciones de protocolos criptograficos y RFC de la IETF. El entrenamiento se realizo en dos etapas con Unsloth: un QLoRA SFT inicial (`sft_lora/`) y un DPO posterior (`dpo_lora/`) sobre el checkpoint SFT fusionado en BF16.

El modelo resuelve un problema muy acotado dentro de la verificacion formal de protocolos de seguridad: traducir texto normativo (RFC, Internet Drafts, 3GPP, ITU-T, Noise Protocol Framework) a modelos ejecutables por MITRE `cpsa4` y `cpsa4roletran`, incluyendo trazas de razonamiento con etiquetas think. Su relevancia es experimental: demuestra que un ajuste LoRA de bajo rango sobre un modelo de 12B puede llevar la tasa de exito en `cpsa4` de 0% (base sin ajustar) a un 4,2% en un conjunto de 24 casos no vistos, un resultado todavia muy lejos de ser fiable en produccion.

El repositorio ocupa 1,1 GB y contiene exclusivamente los adaptadores (501 MB cada uno), no los pesos completos del modelo base, que debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 de 12B con adaptadores LoRA PEFT; el repo no detalla la arquitectura interna del base) |
| Parametros totales | 12B en el modelo base; adaptadores LoRA con r=32 y alpha=64 (tamano exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 24576 tokens (`max_seq_len` usado en el entrenamiento SFT); contexto maximo nativo del base no disponible |
| Tipos de cuantizacion | Entrenamiento en 4 bits QLoRA; el repositorio entrega adaptadores en safetensors (BF16 en la fusion SFT). No se publican GGUF ni cuantizaciones listas para usar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT LoRA en subcarpetas `sft_lora/` y `dpo_lora/`) |

## Arquitectura y entrenamiento

El modelo es un ajuste por adaptadores de bajo rango (LoRA) sobre google/gemma-4-12B-it. La etapa 1 (`sft_lora/`) aplica QLoRA en 4 bits con r=32, alpha=64, 105 pasos, tasa de aprendizaje 1e-4 y longitud maxima de secuencia de 24576 tokens, alcanzando un `val_loss` de 0,6610 en validacion. La etapa 2 (`dpo_lora/`) aplica DPO sobre el checkpoint SFT fusionado en BF16, con r=32, alpha=64, 114 pasos, beta=0,1, tasa de aprendizaje 5e-7 y `val_loss` de 0,6523; la precision de recompensa reportada es del 72,7% con un margen de +0,0875.

Los datos de entrenamiento provienen de dos conjuntos sinteticos del mismo autor: `mariobx/synthetic-cpsa-thinking` (trazas de razonamiento, splits SFT y pares DPO generados por Kimi K3.1 Pro, Mistral Large 4.0 y DeepSeek V4 Pro) y `mariobx/cpsa-verified-models` (modelos `.scm` CPSA 4.4.9 generados principalmente por Claude Haiku 5.5). Las salidas fueron verificadas mecanicamente contra MITRE `cpsa4` y `cpsa4roletran`, lo que reduce el ruido de etiquetado pero no garantiza correccion semantica de los modelos generados. El pipeline de datos se apoya en el proyecto RFC-LLM del autor.

## Capacidades

- Generacion de especificaciones formales MITRE CPSA 4.4.8 y 4.4.9 en formato `.scm` a partir de texto normativo de protocolos.
- Generacion de trazas de razonamiento con etiquetas think antes de emitir la especificacion final.
- Interpretacion de especificaciones de protocolos criptograficos: RFC de la IETF, Internet Drafts, 3GPP, ITU-T y Noise Protocol Framework.
- Modelado de mensajes, roles y transformaciones criptograficas segun la notacion de CPSA (`cpsa4` y `cpsa4roletran`).
- Generacion de texto general heredada del modelo base Gemma 4 12B-it (no evaluada en esta ficha).
- Capacidades multimodales potenciales heredadas del base (la carga en la model card usa `AutoModelForImageTextToText`), aunque el ajuste se centra en texto.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Auditoria de protocolos criptograficos: dado un RFC o Internet Draft, el modelo genera un borrador de modelo CPSA que un analista puede pasar por `cpsa4` para comprobar propiedades de seguridad (autenticacion, acuerdo de claves, secrecy). Es adecuado como generador de borradores, no como verificador autonomo.
- Investigacion en verificacion formal: sirve como linea base para estudiar la viabilidad de LLMs ajustados en la traduccion de texto normativo a notacion formal, con metricas reproducibles (`cpsa4`, `cpsa4roletran`, AST).
- Generacion de conjuntos de datos sinteticos: el modelo puede producir borradores de `.scm` y trazas think que, tras verificacion mecanica, alimenten nuevos ciclos de entrenamiento o evaluacion.
- Formacion y documentacion tecnica: ayuda a explicar la correspondencia entre mensajes de un protocolo (por ejemplo, Binding Update y Ack en NEMO Basic Support) y su representacion CPSA, con trazas de razonamiento intermedias.
- Prototipado de pipelines de analisis de seguridad: integrado en un flujo que reciba RFC, genere `.scm`, ejecute `cpsa4` y filtre resultados, reduciendo el trabajo manual de transcripcion.
- Evaluacion comparativa de modelos en tareas de metodos formales: el repositorio incluye resultados de `control_base`, `post_sft` y `post_dpo` sobre `showcase_5` y `unseen_24`, utiles como referencia para comparar otros modelos o adaptadores.

## Benchmarks y rendimiento

Evaluacion zero shot con `temperature=0.0` y `max_new_tokens=8192` sobre 2x NVIDIA RTX A5000 de 24 GB, contra MITRE `cpsa4` y `cpsa4roletran`:

| Etapa | Show-5 think | Show-5 AST | Show-5 `cpsa4` | Show-5 `roletran` | Unseen-24 think | Unseen-24 AST | Unseen-24 `cpsa4` | Unseen-24 `roletran` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `control_base` | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| `post_sft` | 80,0% | 80,0% | 0,0% | 0,0% | 33,3% | 25,0% | 0,0% | 0,0% |
| `post_dpo` | 60,0% | 60,0% | 0,0% | 0,0% | 25,0% | 20,8% | 4,2% (1/24) | 4,2% (1/24) |

El unico caso aprobado en `cpsa4` tras DPO corresponde a RFC 3963 (NEMO Basic Support), donde el modelo represento Binding Update y Ack como cargas `cat` en claro, sin enlace criptografico IPsec. En Unseen-24, 18 de 24 ejecuciones greedy (75%) entraron en bucles de repeticion dentro de las etiquetas think antes de cerrarlas; el autor recomienda muestreo suave (`temperature=0.6`, `top_p=0.95`, `repetition_penalty=1.05`). El autor reporta tasas superiores para sus adaptadores sobre Qwen3-14B (8,3% frente a 4,2% en Unseen-24 y 20% frente a 0% en Show-5).

## Requisitos de hardware

- VRAM estimada: el modelo base de 12B en BF16 requiere aproximadamente 24 GB; en cuantizacion de 4 bits, alrededor de 7-8 GB para pesos mas overhead de contexto. La evaluacion publicada se ejecuto en 2x RTX A5000 de 24 GB.
- GPU recomendadas: NVIDIA RTX A5000 24 GB (configuracion usada por el autor), RTX 4090 24 GB, A100 40/80 GB, H100. Con cuantizacion 4 bits cabe en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Cabe en consumer GPU: si, con cuantizacion o en BF16 en tarjetas de 24 GB.
- Opciones de despliegue: `transformers` + `peft` (procedimiento documentado en la model card: fusionar `sft_lora` y cargar `dpo_lora` encima), vLLM y TGI para servir el modelo fusionado; llama.cpp/Ollama no tienen GGUF publicado en este repositorio (el autor remite a sus adaptadores Qwen3-14B para soporte nativo Ollama).
- Latencia y throughput: no disponibles. La model card solo indica `max_new_tokens=8192` y las GPU empleadas en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado `cpsa4` Unseen-24 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-CPSA-DPO (este) | 12B + LoRA r=32 | 24576 en entrenamiento | 4,2% (1/24) | Apache 2.0 | Adaptadores PEFT en HF |
| mariobx/Qwen3-14B-CPSA-SFT | 14B + LoRA | no disponible | 8,3% segun el autor | no disponible | Adaptadores en HF, GGUF Ollama |
| mariobx/Qwen3-14B-CPSA-DPO | 14B + LoRA | no disponible | 8,3% segun el autor | no disponible | Adaptadores en HF, GGUF Ollama |
| google/gemma-4-12B-it (base) | 12B | no disponible | 0,0% | Gemma (terminos propios del base) | Pesos completos en HF |

Los adaptadores Qwen3-14B del mismo autor superan a este modelo en las metricas reportadas y ofrecen GGUF para Ollama; la ventaja de la variante Gemma es su licencia Apache 2.0 declarada en el repositorio de adaptadores (sujeta en ultima instancia a los terminos del modelo base).

## Limitaciones y advertencias

- Rendimiento muy bajo en la tarea objetivo: 4,2% de exito en `cpsa4` sobre 24 casos no vistos y 0% en los 5 casos de muestra tras DPO. No es apto para uso autonomo en produccion.
- El unico acierto en `cpsa4` modela mensajes como cargas `cat` en claro, sin enlace criptografico IPsec; un modelo formalmente valido puede ser semanticamente incorrecto.
- Bucles de repeticion: 18 de 24 ejecuciones greedy en Unseen-24 quedaron atrapadas dentro de las etiquetas think; es obligatorio usar muestreo suave o limites de tokens.
- Dependencia de dos etapas: `dpo_lora` se entreno sobre el checkpoint SFT fusionado, por lo que hay que fusionar `sft_lora` antes de cargar `dpo_lora`; cargar solo el adaptador DPO sobre el base produce resultados incorrectos.
- Solo ingles; no se declara soporte multilingue.
- Datos de entrenamiento sinteticos generados por otros LLM y verificados solo mecanicamente; los sesgos de los generadores pueden propagarse.
- Licencia: el repositorio declara Apache 2.0, pero el uso comercial esta condicionado por los terminos del modelo base google/gemma-4-12B-it, que deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa independiente.
- El contexto de 24576 tokens corresponde al entrenamiento; el contexto maximo real del base y su comportamiento mas alla de esa longitud no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mariobx/Gemma-4-12B-CPSA-DPO
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de trazas: https://huggingface.co/datasets/mariobx/synthetic-cpsa-thinking
- Dataset de modelos verificados: https://huggingface.co/datasets/mariobx/cpsa-verified-models
- Proyecto RFC-LLM: https://github.com/mariobx/RFC-LLM
- Perfil del autor: https://github.com/mariobx
- Adaptador alternativo Qwen3-14B SFT: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Adaptador alternativo Qwen3-14B DPO: https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO
