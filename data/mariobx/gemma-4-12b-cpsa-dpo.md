# mariobx/Gemma-4-12B-CPSA-DPO

## Resumen

Gemma-4-12B-CPSA-DPO es un adaptador LoRA en dos etapas (SFT y DPO) construido sobre el modelo base google/gemma-4-12B-it. Lo desarrolla el usuario mariobx y su proposito es especializar al modelo en la sintesis de especificaciones formales del esquema MITRE CPSA 4.4.8/4.4.9 (archivos `.scm`) a partir de especificaciones de protocolos criptograficos y RFC de la IETF, acompanando la salida de trazas de razonamiento delimitadas por etiquetas think.

El modelo no es un modelo completo, sino un par de adaptadores PEFT (cada uno de 501 MB, r=32, alpha=64) que deben cargarse secuencialmente: primero se fusiona el adaptador SFT sobre el modelo base en BF16 y despues se aplica el adaptador DPO. El repositorio total ocupa 1,1 GB y la libreria declarada es PEFT.

Su relevancia es acotada pero tecnica: aborda la verificacion formal automatizada de protocolos de seguridad, un nicho donde los modelos generalistas fallan de forma sistematica. Segun la propia model card, el modelo base sin ajustar y la etapa SFT no logran ninguna validacion `cpsa4` zero-shot, mientras que la etapa DPO alcanza un 4,2% (1 de 24) en el conjunto Unseen-24. El autor recomienda explicitamente un modelo alternativo (Qwen3-14B-CPSA-SFT) para mejores tasas de exito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer decoder-only google/gemma-4-12B-it |
| Parametros totales | No disponible (el modelo base es de 12B; los adaptadores son de rango 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con max_seq_len de 24576 tokens; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit QLoRA; pesos del adaptador en safetensors; cuantizacion de inferencia no especificada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA en subcarpetas `sft_lora/` y `dpo_lora/`) |

## Arquitectura y entrenamiento

El modelo se compone de dos adaptadores LoRA de rango 32 y alpha 64 entrenados con Unsloth sobre google/gemma-4-12B-it. La etapa 1 es un QLoRA SFT de 105 pasos con learning rate 1e-4 y longitud de secuencia maxima de 24576 tokens, que alcanza una `val_loss` retenida de 0,6610. La etapa 2 es un DPO de 114 pasos con beta 0,1 y learning rate 5e-7, aplicado sobre el checkpoint SFT fusionado en BF16, con `val_loss` de 0,6523, precision de recompensa del 72,7% y margen de +0,0875.

Los datos de entrenamiento provienen del dataset mariobx/rfc-cpsa-formal-verification, construido por el pipeline RFC-LLM. Las entradas de protocolo son estandares publicos reales (RFC y drafts de la IETF, 3GPP, ITU-T, Noise), mientras que las trazas de razonamiento y las completaciones `.scm` se sintetizaron con modelos profesor de IA (kimi-k3.1-pro, mistral-large-4-0, deepseek-v4-pro) y se validaron contra las herramientas MITRE `cpsa4` y `cpsa4roletran`. No se documenta el volumen total de tokens de entrenamiento.

## Capacidades

- Generacion de especificaciones formales en sintaxis MITRE CPSA 4.4.8/4.4.9 (archivos `.scm`) a partir de descripciones de protocolos criptograficos.
- Emision de trazas de razonamiento delimitadas por etiquetas think antes de la salida formal.
- Razonamiento sobre protocolos de seguridad y estandares IETF (RFC, drafts, 3GPP, ITU-T, Noise).
- Generacion de texto general heredada del modelo base Gemma-4-12B-it.
- Capacidad multimodal potencial por herencia del modelo base (cargado con `AutoModelForImageTextToText`), aunque no se documenta su uso en este ajuste.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Verificacion formal de protocolos de autenticacion: el modelo traduce la descripcion de un protocolo (por ejemplo, un Binding Update de NEMO Basic Support) a una especificacion `.scm` que puede validarse con la herramienta MITRE `cpsa4`, sirviendo como primer filtro antes de la revision manual.
- Auditoria de RFC y drafts de la IETF: dado un documento de estandar, el modelo genera un borrador de modelo CPSA que un analista de seguridad puede revisar, reduciendo el trabajo inicial de transcripcion manual.
- Investigacion en metodos formales: util como generador de candidatos en pipelines de verificacion automatica donde la salida se valida mecanicamente y los fallos se descartan sin coste humano.
- Docencia y formacion en seguridad de protocolos: permite ilustrar la correspondencia entre un protocolo descrito en prosa y su representacion formal CPSA, con la salvedad de que la tasa de exito es baja y requiere supervision.
- Generacion de datos sinteticos de entrenamiento: las salidas validas pueden reincorporarse como ejemplos etiquetados para iterar sobre el propio pipeline RFC-LLM.
- Prototipado de asistentes especializados en criptografia aplicada: con sampling a temperatura 0,6 y `repetition_penalty` de 1,05 para evitar bucles, puede integrarse en herramientas internas de revision de disenos de protocolo.

## Benchmarks y rendimiento

Evaluacion zero-shot con `temperature=0.0`, `max_new_tokens=8192` y 2x NVIDIA RTX A5000 de 24 GB, frente a MITRE `cpsa4` y `cpsa4roletran`:

| Etapa | Show-5 think | Show-5 AST | Show-5 cpsa4 | Show-5 roletran | Unseen-24 think | Unseen-24 AST | Unseen-24 cpsa4 | Unseen-24 roletran |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control_base | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| post_sft | 80,0% | 80,0% | 0,0% | 0,0% | 33,3% | 25,0% | 0,0% | 0,0% |
| post_dpo | 60,0% | 60,0% | 0,0% | 0,0% | 25,0% | 20,8% | 4,2% (1/24) | 4,2% (1/24) |

La unica validacion `cpsa4` y `cpsa4roletran` zero-shot se produce en la etapa DPO sobre RFC 3963 (NEMO Basic Support) del conjunto Unseen-24, con la salvedad de que el modelo lo representa como mensajes `cat` en texto plano sin vinculacion criptografica IPsec. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia del modelo base en BF16: aproximadamente 24 GB de VRAM para los pesos de 12B, mas overhead de contexto; los adaptadores anaden alrededor de 1 GB.
- La evaluacion publicada se ejecuto en 2x NVIDIA RTX A5000 de 24 GB, lo que sugiere que una sola A5000 o RTX 3090/4090 de 24 GB puede alojar el modelo en BF16 con contexto moderado.
- En cuantizacion de 4 bits (QLoRA o GPTQ/AWQ) el modelo cabe en GPUs consumer de 12-16 GB, como RTX 4070 Ti o RTX 4080.
- Opciones de despliegue: transformers + peft (flujo documentado con fusion secuencial de `sft_lora` y carga de `dpo_lora`), vLLM y TGI tras fusionar los adaptadores en un checkpoint completo. No se documenta soporte GGUF ni Ollama para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | cpsa4 zero-shot (Unseen-24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-CPSA-DPO (este) | 12B + LoRA r=32 | 24576 (entrenamiento) | 4,2% | Apache 2.0 | Adaptadores PEFT en HF |
| mariobx/Qwen3-14B-CPSA-SFT | 14B + LoRA | No disponible | 8,3% | No disponible | HF y GGUF/Ollama |
| google/gemma-4-12B-it (base) | 12B | No disponible | 0,0% | No disponible | HF |

El propio autor recomienda Qwen3-14B-CPSA-SFT por duplicar la tasa de exito en Unseen-24 (8,3% frente a 4,2%) y alcanzar un 20% en Showcase-5 frente al 0% de este modelo, ademas de ofrecer soporte nativo de Ollama y GGUF.

## Limitaciones y advertencias

- Tasa de validacion formal muy baja: solo 1 de 24 casos del conjunto Unseen-24 supera la verificacion `cpsa4`, y el caso validado simplifica el protocolo NEMO Basic Support eliminando la vinculacion criptografica IPsec.
- Bucles de repeticion en decodificacion greedy: 18 de 24 ejecuciones (75%) del conjunto Unseen-24 entraron en bucles dentro de las etiquetas think sin llegar a emitir el cierre. Es obligatorio usar sampling (temperatura 0,6, top_p 0,95, repetition_penalty 1,05).
- El modelo base sin ajustar y la etapa SFT no logran ninguna validacion formal, lo que indica que la capacidad depende criticamente de la etapa DPO y es fragil.
- Datos de entrenamiento sinteticos generados por modelos profesor de IA, con el riesgo de sesgos y errores heredados de esos modelos y del pipeline de verificacion.
- Solo soporta ingles, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- La carga requiere fusionar primero el adaptador SFT y despues aplicar el DPO; cargar solo `dpo_lora` sobre el modelo base produce resultados incorrectos.
- No se documentan tasas de alucinacion, sesgos especificos ni evaluaciones de robustez fuera del dominio CPSA.
- Aunque la licencia es Apache 2.0, el modelo base google/gemma-4-12B-it puede tener sus propias condiciones de uso que conviene revisar antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mariobx/Gemma-4-12B-CPSA-DPO
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/mariobx/rfc-cpsa-formal-verification
- Alternativa recomendada por el autor: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Version GGUF de la alternativa: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- MITRE CPSA: https://github.com/mitre/cpsa
