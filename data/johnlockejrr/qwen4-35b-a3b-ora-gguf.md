# johnlockejrr/Qwen4-35B-A3B-Ora-GGUF

## Resumen

Qwen4-35B-A3B-Ora-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B (Qwen team, Alibaba Cloud), publicada por el usuario johnlockejrr. Se trata de una variante derivada de la cuantizacion 3.5bpw de Ora Computing en la que los tensores densos (no expertos) se han recodificado como Q8_0 para que el programa Loom pueda ejecutarlos con sus kernels Q8_0 existentes. El modelo base es un MoE multimodal de tipo image-text-to-text con 55.518.065.792 parametros totales segun los metadatos del Hub.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni una cuantizacion original, sino un reempaquetado orientado a un runtime concreto (Loom, `loom-serve`) y a hardware Strix Halo. La cuantizacion de los expertos enrutados es obra de Ora Computing y se mantiene byte a byte; el repositorio solo cambia el almacenamiento de los tensores densos y elimina la capa MTP (`blk.40`) del primer fichero. El repo ocupa 26,6 GB repartidos en dos ficheros GGUF (15,10 GB y 11,52 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capas SSM y atencion; detalles completos no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3.5 bpw en expertos enrutados (IQ2_XS / IQ2_S / IQ3_XXS / IQ3_S por capa); tensores densos en Q8_0; `blk.1.ple_conv1d.weight` en F16; segundo fichero `per_layer_token_embd` en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (dos ficheros, `00001-of-00002` y `00002-of-00002`) |
| Tamano del repo | 26,6 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | gguf |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts de Qwen, con atencion y componentes SSM (se observan tensores `ssm_out` y `attn_qkv_gate` en la descripcion de la cuantizacion). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio se centra exclusivamente en el proceso de cuantizacion.

La innovacion tecnica de este repositorio es el reempaquetado: los tensores densos que Ora almacenaba como Q5_K, Q6_K e IQ4_XS se descomprimen y recodifican en Q8_0, y `token_embd.weight`, `output_hc_up.weight` y `output_hc_down.weight` pasan de BF16 a Q8_0. Los expertos enrutados (`ffn_{gate,up,down}_exps`), que concentran la mayor parte de los bits, quedan intactos. La capa MTP (`blk.40`, 30 tensores) se elimina del primer fichero porque Loom la lee desde un fichero Q8_0 separado. El autor indica que la recodificacion a Q8_0 es casi sin perdida respecto a los formatos que sustituye, salvo la conversion de BF16 a Q8_0 en los tres tensores citados, que introduce una pequena perdida de precision.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base Qwen4, no documentadas en esta model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Decodificacion especulativa MTP: deshabilitada en este fichero, ya que la capa `blk.40` se ha eliminado.

## Casos de uso

- Inferencia local en equipos Strix Halo con Loom: el fichero esta construido especificamente para `loom-serve`, que lo descarga y sirve con sus kernels Q8_0; es el escenario principal y el unico validado por el autor.
- Despliegue de un MoE multimodal en VRAM reducida: la cuantizacion de 3,5 bpw en expertos permite cargar un modelo de 55.500 millones de parametros en dos ficheros que suman 26,6 GB, adecuado para equipos con memoria unificada.
- Servidor HTTP local compatible con endpoints: el tag `endpoints_compatible` y la invocacion `loom-serve --listen=127.0.0.1:8212` permiten exponer el modelo como API local para aplicaciones de chat o pipelines internos.
- Experimentacion con cuantizaciones hibridas: util para investigadores que quieran comparar el efecto de recodificar tensores densos a Q8_0 manteniendo los expertos en IQ2/IQ3.
- Evaluacion de calidad de cuantizacion: el autor reporta un 96,3 % en Sparkbench sobre Loom, lo que permite usar el modelo como referencia en estudios de degradacion por cuantizacion.
- Integracion en flujos de vision-lenguaje: al declararse pipeline image-text-to-text, puede emplearse en tareas de descripcion de imagenes o preguntas sobre imagenes, aunque no se documentan resultados especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de calidad reportados por el autor son:

| Metrica | Resultado | Notas |
|---|---|---|
| Sparkbench (calidad global, Loom) | 96,3 % | Medido por el autor sobre Loom sirviendo este fichero |
| Retencion de precision (Ora, 3.5bpw original) | 99,7 % | Dato de Ora Computing, no re-medido en este repo |
| Coincidencia en decoding greedy | 2 de 6 prompts identicos | 100 tokens por prompt, frente a llama.cpp con el fichero original de Ora; los otros 4 divergen en la redaccion pero son coherentes |

No se ha realizado comparacion de perplejidad ni de logprobs frente al fichero original de Ora.

## Requisitos de hardware

- VRAM estimada: los dos ficheros suman 26,6 GB, por lo que se necesita al menos esa cantidad de memoria mas overhead de contexto y KV cache; no se proporciona una cifra exacta de VRAM de inferencia.
- GPU recomendadas: el tag `strix-halo` apunta a APUs AMD Strix Halo con memoria unificada; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el diseno apunta a memoria unificada de APU, no a GPU discreta consumer.
- Opciones de despliegue: Loom (`loom-fetch` y `loom-serve`). El autor advierte explicitamente que no es un reemplazo directo para llama.cpp, porque la capa MTP se ha eliminado y no se ha probado en llama.cpp; para llama.cpp recomienda los ficheros originales de Ora.
- Latencia y throughput: no disponibles en esta ficha; se remite a la model card del paquete Loom.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ora-GGUF (este repo) | 55.518.065.792 | no disponible | 3.5 bpw expertos + Q8_0 densos | Apache 2.0 | Loom |
| oracomputing/Qwen4-35B-A3B-Ora-GGUF | no disponible | no disponible | 3.5 bpw (Q5_K/Q6_K/IQ4_XS en densos) | Apache 2.0 | llama.cpp |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF estandar de Unsloth | Apache 2.0 | llama.cpp y derivados |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | pesos completos | Apache 2.0 | transformers y otros |

La diferencia clave frente a los otros dos GGUF es el runtime objetivo y la recodificacion de tensores densos a Q8_0; frente al modelo base, la diferencia es la cuantizacion a 3,5 bpw con perdida controlada.

## Limitaciones y advertencias

- No es un reemplazo directo del GGUF de Ora en llama.cpp: la capa MTP (`blk.40`) se ha eliminado del primer fichero, por lo que llama.cpp no puede usar especulacion MTP con el; el autor no lo ha probado en llama.cpp.
- La recodificacion de `token_embd`, `output_hc_up` y `output_hc_down` de BF16 a Q8_0 introduce una pequena perdida de precision.
- No se ha medido perplejidad ni logprobs frente al fichero original; la unica comparacion es cualitativa (2 de 6 salidas identicas en decoding greedy).
- El dato de retencion del 99,7 % procede de Ora Computing y no se ha re-medido en este repositorio.
- El modelo esta pensado para Loom y Strix Halo; su comportamiento en otras GPU o runtimes no esta documentado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de atribucion a Qwen, Ora Computing y Unsloth recogidos en el fichero NOTICE.
- El segundo fichero (`per_layer_token_embd`, IQ4_NL) proviene de Unsloth y debe mantenerse en la misma carpeta que el primero.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Ora-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion original de Ora Computing: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Paquete Loom: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Ora-loom
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Apoyo al autor: https://ko-fi.com/johnlockejrr
