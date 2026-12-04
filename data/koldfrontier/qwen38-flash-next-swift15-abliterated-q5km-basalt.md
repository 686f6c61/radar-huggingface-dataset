# koldfrontier/qwen38-flash-next-swift15-abliterated-q5km-basalt

## Resumen

Este repositorio distribuye un pack de pesos cuantizados en formato `.basalt` del modelo Qwen3.8-Flash-Next, un checkpoint de la familia Qwen4-Exp (arquitectura `qwen4exp`) publicado por Qwen. El pack ha sido construido por el usuario koldfrontier aplicando dos LoRA publicadas por terceros —Swift-1.5 y Abliterated— sobre el checkpoint base y cuantizando el resultado una sola vez con una receta derivada de Q5_K_M.

La particularidad tecnica del release no es el modelo en si, sino el proceso de cuantizacion: el Q5_K_M estandar de llama.cpp rechaza los K-quants en filas cuya anchura no es multiplo de 256, lo que en este modelo afecta a `ffn_down_exps` y `ffn_down_shexp` (640 columnas) y a `per_layer_token_embd` (160 columnas). El autor sobrescribe explicitamente esos tensores (q5_1 para los down experts, iq4_nl para el embedding por capa) y publica mediciones de perplejidad y divergencia KL contra una referencia F16 generada a partir de los propios pesos del modelo.

El resultado es un artefacto de 122.228.152.221 bytes (unos 122 GB) legible unicamente por el motor Basalt y su port para V100, Lapilli. Para llama.cpp, LM Studio u Ollama el autor publica los mismos pesos en un repositorio GGUF separado. Es relevante para quienes operan hardware V100 antiguo y necesitan un modelo grande cuantizado con mediciones de calidad explicitas, no para despliegues convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-Exp (`qwen4exp`), con tensores `ffn_down_exps`, `ffn_down_shexp` y `ssm_out` (componente SSM) |
| Parametros totales | no disponible (el tamano del repo es de 240,4 GB, pero no se declara el numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla: q5_K en gate/up, q6_K en atencion, q5_1 en `ffn_down_exps` y `ffn_down_shexp`, iq4_nl en `per_layer_token_embd` |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.basalt` (122.228.152.221 bytes); GGUF equivalente en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, de Qwen, con arquitectura etiquetada como `qwen4exp`. Los tensores mencionados en la model card (`ffn_down_exps`, `ffn_down_shexp`, `ssm_out`) apuntan a una arquitectura hibrida con componentes de mezcla de expertos y de espacio de estados, aunque la informacion disponible no detalla la configuracion exacta de capas, el numero de expertos ni el reparto entre atencion y SSM.

Sobre el checkpoint base se aplican dos LoRA mediante `llama-export-lora`. La primera, Swift-1.5, es un fine-tune publicado por nchapman. La segunda, Abliterated, de nazeshinjite, aplica una direccion de rechazo de rango 1 en F32 con alpha 1.0 sobre 192 tensores repartidos entre `ffn_down_shexp` y `ssm_out`. Despues se cuantiza una sola vez con la receta descrita. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto: es la tarea declarada en el pipeline (`text-generation`).
- Razonamiento y codigo: no hay evidencia documentada en la informacion disponible; el autor no publica evaluaciones de estas capacidades.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta relleno.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explicito.
- Comportamiento tras abliteration: el autor reporta cuatro pruebas puntuales que respondieron directamente sin rechazos, sin bateria formal detras.

## Casos de uso

- Despliegue en hardware V100 heredado: el pack esta pensado para el motor Lapilli, el port de Basalt para V100, y el autor lo valida en 2x V100-SXM2 de 32 GB. Es el escenario natural de este artefacto.
- Investigacion sobre cuantizacion: las mediciones de perplejidad y KLD por variante de down experts permiten reproducir y comparar recetas de cuantizacion sobre arquitecturas con filas no multiplas de 256.
- Experimentacion con abliteration: util para estudiar el efecto de una direccion de rechazo de rango 1 sobre un modelo grande, con la cautela de que no hay evaluacion de comportamiento publicada.
- Evaluacion de motores alternativos: sirve para comparar el rendimiento de Basalt/Lapilli frente a llama.cpp sobre los mismos pesos, ya que el autor publica ambos formatos.
- Pruebas de calidad de cuantizacion en produccion interna: el informe de KLD y top-1 agreement permite decidir si la perdida de calidad es aceptable antes de adoptar el pack en un pipeline.
- Base para fine-tunes posteriores en entornos con GPU de 32 GB: al estar ya cuantizado y empaquetado, reduce el coste de iteracion sobre hardware limitado.

## Benchmarks y rendimiento

El autor publica mediciones de calidad de cuantizacion con `basalt-bench --quality 16` contra una base de divergencia KL generada desde los pesos F16 del propio modelo (`out-ablit.gguf`, 354.029.929.664 bytes), sobre un conjunto de test de wikitext-2 de 16 fragmentos.

| Pack | PPL | ln(PPL/base) | KLD mean | Same top-1 | Bytes |
|---|---|---|---|---|---|
| Este release (down experts q5_1) | 2,1877 | 0,03224 | 0,11384 | 91,52% | 122.228.152.221 |
| Mismo modelo, down experts q8_0 | 2,1984 | 0,03712 | 0,11562 | 91,35% | 128.532.190.671 |
| Mismo modelo, down experts iq4_nl | 2,2040 | 0,03966 | 0,12574 | 91,27% | 114.663.725.515 |
| Referencia F16 | 2,1183 | — | — | — | 354.029.929.664 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack pesa 122 GB; con overhead de contexto y estados intermedios, el autor lo ejecuta en 2x V100-SXM2 de 32 GB (64 GB en total), lo que sugiere que el motor mantiene parte de los pesos fuera de VRAM o que el reparto no requiere residente completo. No se detalla la politica exacta.
- GPU recomendadas: V100-SXM2 de 32 GB en configuracion doble, unico hardware en el que el autor declara validacion.
- Consumer GPU: no cabe en ninguna GPU de consumo actual por tamano del artefacto.
- Opciones de despliegue: motor Basalt y su port Lapilli para V100. Para llama.cpp, LM Studio u Ollama hay que usar el repositorio GGUF separado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen3.8-Flash-Next + LoRA, Q5_K_M Basalt) | no disponible | no disponible | `.basalt` | qwen-community-1.0 | Solo Basalt/Lapilli; mediciones de KLD publicadas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors | qwen-community-1.0 | Sin LoRA aplicadas; sin abliteration |
| `koldfrontier/qwen38-flash-next-swift15-abliterated-q5km-gguf` | mismos pesos | no disponible | GGUF | qwen-community-1.0 | Mismos pesos para llama.cpp, LM Studio y Ollama |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration no esta evaluada con baterias formales (HarmBench, XSTest); la evidencia son cuatro pruebas puntuales del autor.
- Solo esta validado en 2x V100-SXM2 de 32 GB con el fork Lapilli; no hay validacion en otro hardware.
- El formato `.basalt` es propietario del motor Basalt y no es legible por herramientas estandar.
- El pack no es de 16 bits: el GGUF F16 de referencia (354 GB) no se publica en este repositorio.
- La licencia qwen-community-1.0 permite redistribuir derivados con atribucion; hay que revisar sus terminos para uso comercial y conservar la atribucion en el campo `base_model` y el `NOTICE`.
- Las dos LoRA conservan sus propias licencias, que pueden imponer condiciones adicionales.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni longitud de contexto, por lo que no pueden evaluarse con los datos disponibles.
- El uso de un modelo abliterated puede degradar la utilidad en tareas que dependen de rechazos de seguridad; conviene tratarlo como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koldfrontier/qwen38-flash-next-swift15-abliterated-q5km-basalt
- Repositorio GGUF equivalente: https://huggingface.co/koldfrontier/qwen38-flash-next-swift15-abliterated-q5km-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- LoRA Swift-1.5: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA
- LoRA Abliterated: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA
- Motor Basalt: https://github.com/jesdga95/basalt
- Port Lapilli para V100: https://github.com/chris83-dev/lapilli-v100
