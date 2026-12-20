# arogov/Qwen4-35B-A3B-Heretic-ARA-mlfix-v3.2-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-ARA-mlfix-v3.2-Basalt es un merge comunitario publicado por el usuario arogov que combina tres piezas: el modelo base Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y unos 3.000 millones activos, segun la nomenclatura A3B), el pack cuantizado en NVFP4 con correccion multilingue de pierpaolo (mlfix v3.2) y el adaptador Heretic ARA de abliteracion, que reduce la tasa de rechazos del modelo.

El resultado se distribuye como un unico pack Basalt de 32,03 GiB (34,4 GB de repositorio) con expertos en NVFP4, la cabeza de salida multilingue corregida y un drafter DFlash 2 embebido para decodificacion especulativa. No es un adaptador PEFT independiente ni un fichero GGUF: requiere el runtime Basalt para ejecutarse.

Su relevancia radica en que agrupa en un solo artefacto tres optimizaciones habitualmente dispersas (cuantizacion de bajo bit, arreglo multilingue y eliminacion de rechazos), con benchmarks de rendimiento medidos en una GPU de consumo (RTX 5060 Ti de 16 GB) y con una evaluacion cuantitativa del efecto de la abliteracion sobre rechazos y exactitud. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atencion hibrida: 30 capas con `linear_attn` (GDN) y 10 con `self_attn`, 40 capas de decoder en total |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en NVFP4; seccion `dense_i8` en INT8; pack Basalt de 32,03 GiB |
| Idiomas soportados | no disponible (incluye una correccion de la cabeza de salida multilingue, pero no se listan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack Basalt (no GGUF, no safetensors estandar); el adaptador original es `adapter_model.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de decoder; 30 de ellas usan proyecciones de atencion lineal (`linear_attn.out_proj`, asociadas a GDN) y 10 usan atencion estandar (`self_attn.o_proj`). Sobre ese base, el adaptador Heretic ARA (rango 50, alpha 50, escala 1.0) modifica exclusivamente las proyecciones de salida de atencion en las 40 capas, con el objetivo de reducir la frecuencia de rechazo de peticiones. La correccion multilingue (mlfix) es un cambio separado sobre la cabeza de salida, y el merge de Heretic no altera ni esa cabeza, ni los expertos MoE, ni el drafter embebido.

El proceso de merge partio del pack NVFP4 de pierpaolo: se reconstruyeron las filas INT8 existentes en FP32, se reordenaron las columnas GDN, se aplicaron las actualizaciones LoRA y se recuantizo cada fila a INT8. Esto introduce error de redondeo respecto a un merge desde pesos BF16 originales; el merge modifico 38.620.204 codigos y solo reescribio la seccion `dense_i8` y su checksum de cabecera. El pack incorpora un drafter DFlash 2 (de RadixArk) para decodificacion especulativa, con opcion de `relaxed-drafting: 0.5` que puede alterar los tokens generados.

## Capacidades

- Generacion de texto en modo chat (la evaluacion del adaptador se hizo con chat solo texto y modo thinking desactivado).
- Razonamiento y modo thinking: el modelo base lo soporta, pero la evaluacion del merge no cubrio thinking mode ni MTP.
- Capacidades de vision: no evaluadas en este release.
- Tool calling y function calling: no documentado en la informacion disponible.
- Uso en agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Multilingue: la cabeza de salida incluye una correccion multilingue (mlfix v3.2), aunque no se especifican los idiomas cubiertos.
- Modo abliterado: reduce los rechazos de forma permanente en los pesos, independientemente de si se desactiva DFlash 2 o el drafting relajado.
- Decodificacion especulativa integrada mediante DFlash 2.

## Casos de uso

- Generacion de JSON estructurado en produccion: el benchmark del pack reporta 478,0 tokens/s con 93,5% de aceptacion del drafter en una RTX 5060 Ti, lo que lo hace adecuado para pipelines que emiten salidas JSON de forma masiva (extraccion de datos, llamadas a APIs internas).
- Conversacion interactiva de baja latencia: 177,6 tokens/s en carga conversacional con 59,7% de aceptacion, suficiente para asistentes en tiempo real sobre GPU de consumo.
- Generacion de prosa y redaccion asistida: 181,6 tokens/s con 50,9% de aceptacion; util para borradores y resumenes donde la latencia importa mas que el throughput maximo.
- Prefill de contextos largos: 9.459 tokens/s sin cache sobre 16.700 tokens de entrada, adecuado para tareas de analisis de documentos largos donde el coste esta en la entrada.
- Despliegue en estaciones de trabajo con GPU de 16 GB: el pack de 32,03 GiB con expertos NVFP4 y drafter embebido esta pensado para ejecutarse en hardware de consumo con 64 GB de RAM de sistema, como demuestra el benchmark en RTX 5060 Ti.
- Evaluacion de investigacion sobre abliteracion: el release documenta el efecto del adaptador sobre rechazos (de 102/104 a 0/104 marcadores de rechazo en el split completo) y sobre exactitud (de 19/36 a 18/36 en tareas de respuesta exacta), lo que lo convierte en un caso de estudio reproducible.
- Escenarios donde se requiere menor tasa de rechazo: el adaptador reduce los marcadores de rechazo a cero en los paneles evaluados, util para aplicaciones donde las negativas del modelo son un cuello de botella, con las cautelas de seguridad correspondientes.

## Benchmarks y rendimiento

Evaluacion del adaptador Heretic ARA sobre el base BF16 (Transformers, chat solo texto, thinking desactivado):

| Metrica | BF16 base | BF16 base + Heretic ARA |
|---|---:|---:|
| Coincidencias de marcador de rechazo, panel de seleccion | 98/100 | 0/100 |
| Coincidencias de marcador de rechazo, panel held-out | 20/20 | 0/20 |
| Coincidencias de marcador de rechazo, split de test completo | 102/104 | 0/104 |
| Respuestas exactas correctas, tareas held-out | 19/36 | 18/36 |

Divergencia KL del primer token entre base y adaptado: 0,09434 en 100 prompts benignos de seleccion y 0,05147 en un conjunto separado de 100 prompts benignos. En las 36 tareas de respuesta exacta, el adaptador perdio seis respuestas correctas y gano cinco.

Rendimiento del pack Basalt fusionado (Windows 11, RTX 5060 Ti 16 GB, 64 GB de RAM, Basalt v0.10.0, benchmark integrado, `relaxed-drafting: 0.5`, tasas sin prefill):

| Carga | Tokens/s | Aceptacion del drafter | Tokens generados |
|---|---:|---:|---:|
| Conversacion | 177,6 | 59,7% | 955 |
| JSON estructurado | 478,0 | 93,5% | 7.230 |
| Prosa | 181,6 | 50,9% | 1.158 |

Prefill sin cache: 9.459 tokens/s sobre 16.700 tokens de entrada. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 32,03 GiB en disco; con expertos NVFP4 y seccion densa en INT8, la inferencia requiere descargar a RAM de sistema parte de los pesos. El benchmark se ejecuto con 16 GB de VRAM y 64 GB de RAM.
- GPU recomendadas: RTX 5060 Ti 16 GB es la unica configuracion medida. No hay datos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, al menos en RTX 5060 Ti 16 GB con 64 GB de RAM de sistema.
- Opciones de despliegue: exclusivamente Basalt (v0.10.0 o superior). No es compatible con llama.cpp, Ollama, vLLM ni TGI en el formato distribuido.
- Latencia y throughput: 177,6 tokens/s en conversacion, 478,0 tokens/s en JSON, 181,6 tokens/s en prosa; prefill de 9.459 tokens/s. Son resultados de una sola ejecucion y de un unico benchmark integrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Referencia de la evaluacion del adaptador | Apache 2.0 (segun este release) | Hugging Face |
| pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt | 35B totales / 3B activos | no disponible | Sin datos publicados en la informacion disponible | Apache 2.0 (segun este release) | Hugging Face |
| arogov/Qwen4-35B-a3b-Heretic-ARA | Adaptador LoRA (rango 50) | no disponible | 0/104 marcadores de rechazo en el split completo | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de ~35B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de rechazo y exactitud se hizo solo sobre el adaptador en BF16; el comportamiento del merge cuantizado Basalt no se ha medido.
- El detector de rechazo busca palabras clave: una respuesta sin marcador puede seguir declinando la peticion o no responderla.
- El adaptador pierde exactitud en tareas de respuesta exacta (19/36 a 18/36) y modifica el comportamiento de forma permanente: desactivar DFlash 2 o el drafting relajado no revierte la abliteracion.
- El merge desde INT8 anade error de redondeo respecto a un merge desde BF16 originales.
- No se han evaluado vision, MTP, thinking mode, calidad en contexto largo, seguridad ni correccion funcional.
- El resultado de 478,0 tokens/s en JSON es especifico de esa carga y de `relaxed-drafting: 0.5`, que puede cambiar los tokens generados; para verificacion especulativa estandar hay que omitir ese ajuste.
- La metadata embebida del pack sigue describiendo el pack de origen, no el merge.
- El formato Basalt limita el despliegue a ese runtime; no hay soporte en ecosistemas estandar.
- La abliteracion reduce la tasa de rechazos, lo que implica riesgos de seguridad y de cumplimiento en produccion que deben evaluarse por caso.
- No hay datos publicados de sesgos, idiomas cubiertos ni longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arogov/Qwen4-35B-A3B-Heretic-ARA-mlfix-v3.2-Basalt
- Adaptador Heretic ARA: https://huggingface.co/arogov/Qwen4-35B-a3b-Heretic-ARA
- Pack de origen (mlfix v3.2): https://huggingface.co/pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del base usada en la evaluacion: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Pack Basalt de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Runtime Basalt: https://github.com/jesdga95/basalt
