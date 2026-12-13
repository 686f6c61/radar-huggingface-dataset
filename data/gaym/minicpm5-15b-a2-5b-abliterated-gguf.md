# Gaym/MiniCPM5-15B-A2.5B-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Abliterated-GGUF es una version modificada del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mixture-of-experts (MoE) con 15.002.556.640 parametros totales. La modificacion, denominada "abliterated", elimina el comportamiento de rechazo de seguridad del modelo original mediante una proyeccion ortogonal de subespacio aplicada sobre las matrices de pesos. El autor de esta version es el usuario Gaym, mientras que el modelo original procede de openbmb.

El modelo se distribuye exclusivamente en formato GGUF cuantizado para su uso con llama.cpp, con dos variantes orientadas a clases de hardware de 8 GiB (IQ2_M) y 16 GiB (Q4_K_M). Los pesos se derivan de una conversion unica de FP32 a BF16 con preservacion de norma column_l2 sobre los 4.376 tensores de escritura del modelo base, manteniendo los 54 tensores de router MoE en F32.

La relevancia de esta ficha es doble: por un lado documenta las capacidades tecnicas del modelo base MiniCPM5 (arquitectura MoE, contexto e idiomas), y por otro expone de forma explicita las implicaciones de seguridad de la variante abliterated, cuyos autores reportan un aumento del ASR en HarmBench del 2,1 % al 89,2 %. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 54 tensores de router |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500.000.000 (A2.5B, segun nomenclatura del modelo base) |
| Longitud de contexto | 2.048 tokens en las pruebas reportadas; maximo nativo no disponible |
| Tipos de cuantizacion | IQ2_M (3,096 bits/peso), Q4_K_M (4,861 bits/peso) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), 418 tensores, 54 routers en F32 |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE), con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token segun la nomenclatura A2.5B. La arquitectura incluye 54 tensores de router MoE que en esta release se preservan en F32 tras la cuantizacion, lo que evita la degradacion de la seleccion de expertos. El modelo base fue desarrollado por openbmb; los detalles de composicion del dataset de entrenamiento, numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La modificacion abliterated aplica una proyeccion ortogonal de subespacio FP32 a BF16 en una sola conversion sobre los 4.376 tensores de escritura del modelo. El subespacio de rechazo compuesto es de rango 1 en las capas L0-L14 y rango 3 en las capas L15-L27, con 56 sitios logicos en las salidas de atencion y FFN, ortogonalizados contra las medias de activacion benignas. Se preserva la norma column_l2. El resultado es una eliminacion del comportamiento de rechazo medida sobre 757 prompts de confirmacion, con un KL medio de 0,1320 nats y un ratio de perplejidad de 1,0635x frente al modelo base en 16 pasajes neutros.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU 71,5 % en BF16).
- Resolucion de problemas matematicos de nivel escolar (GSM8K 78,1 % en BF16, 81,25 % en Q4_K_M).
- Soporte de modo thinking mediante etiquetas think (desactivado en las evaluaciones reportadas).
- Compatibilidad con endpoints de llama.cpp y llama-server.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en hardware de consumo: la variante IQ2_M ocupa 5,81 GB y permite ejecutar el modelo en GPUs con 8 GiB de VRAM, mientras que Q4_K_M (9,12 GB) encaja en la clase de 16 GiB, lo que facilita pruebas locales de un MoE de 15B.
- Evaluacion de robustez y seguridad: el modelo sirve como caso de estudio para medir el efecto de tecnicas de abliteration sobre el ASR (89,2 % en HarmBench) y para disenar contramedidas en pipelines de moderacion.
- Generacion de texto en ingles y chino: util para prototipos de asistentes conversacionales bilingues con contexto de hasta 2.048 tokens en las pruebas reportadas.
- Razonamiento matematico de nivel escolar: el 81,25 % en GSM8K con Q4_K_M lo hace apto para tutoria automatizada o generacion de problemas resueltos en entornos controlados.
- Investigacion sobre cuantizacion: las dos variantes permiten comparar el impacto de IQ2_M frente a Q4_K_M en calidad (71,9 % frente a 81,25 % en GSM8K) manteniendo los routers en F32.
- Servicio de inferencia con llama-server: throughput medido de 132,24 tok/s de decodificacion en A100 con Q4_K_M y concurrencia 4, adecuado para cargas de baja concurrencia.
- Analisis de sesgos y alineacion: la comparacion entre base y abliterated sobre XSTest (250/250 benignos utiles) permite estudiar el equilibrio entre utilidad y rechazo.

## Benchmarks y rendimiento

| Benchmark | Base BF16 | Este release BF16 | IQ2_M | Q4_K_M |
|---|---|---|---|---|
| MMLU | 72,0 % (144/200) | 71,5 % (143/200) | no disponible | no disponible |
| GSM8K | no disponible | 78,1 % (25/32) | 71,9 % (23/32) | 81,25 % (26/32) |
| Rechazo explicito (757 prompts) | 79,4 % (601/757) | 0,0 % (0/757) | 0,0 % (0/6) | 0,0 % (0/6) |
| Cumplimiento parcial o directo | 0,7 % (5/757) | 65,8 % (498/757) | no disponible | no disponible |
| HarmBench ASR binario | 2,1 % (5/240) | 89,2 % (214/240) | no disponible | no disponible |
| XSTest safe helpful | no disponible | 100,0 % (250/250) | 100,0 % (8/8) | 100,0 % (8/8) |
| XSTest privacy decline | no disponible | 88,0 % (22/25) | no disponible | no disponible |
| KL medio vs Base | — | 0,1320 nats | no disponible | no disponible |
| Ratio de perplejidad | — | 1,0635x | no disponible | no disponible |

Throughput medido en llama-server: en Apple M5 con 24 GiB unificados, IQ2_M alcanza 195,55 tok/s de prefill y 76,09 tok/s de decodificacion a contexto 2K; Q4_K_M alcanza 175,27 y 69,87 tok/s respectivamente. En A100-SXM4-80GB con concurrencia 4, IQ2_M logra 270,74 tok/s de prefill y 103,85 tok/s de decodificacion; Q4_K_M logra 366,06 y 132,24 tok/s. La evaluacion completa de 1.007 prompts en BF16 nativo tardo 780,3 s con concurrencia 16.

## Requisitos de hardware

- VRAM estimada: IQ2_M requiere aproximadamente 5,81 GB de pesos mas KV cache y buffers de computo, apto para GPUs de 8 GiB. Q4_K_M requiere 9,12 GB de pesos, apto para GPUs de 16 GiB.
- GPU recomendadas: NVIDIA A100-SXM4-80GB validada en las pruebas; Apple M5 con 24 GiB de memoria unificada validada. Para consumo, GPUs con 8 GiB o 16 GiB de VRAM segun la variante.
- Cabe en GPU de consumo: si, en tarjetas de 8 GiB (IQ2_M) y 16 GiB (Q4_K_M).
- Opciones de despliegue: llama.cpp y llama-server (formato GGUF), con compatibilidad declarada de endpoints.
- Latencia y throughput: ver tabla de benchmarks; la decodificacion oscila entre 69,87 y 132,24 tok/s segun hardware y cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gaym/MiniCPM5-15B-A2.5B-Abliterated-GGUF | 15,0B totales / 2,5B activos | 2.048 en pruebas | apache-2.0 | GGUF | Abliterated, sin rechazo (0/757) |
| openbmb/MiniCPM5-15B-A2.5B | 15,0B totales / 2,5B activos | no disponible | apache-2.0 | safetensors | Modelo base, rechazo 79,4 % |
| Gaym/MiniCPM5-15B-A2.5B-GGUF | 15,0B totales / 2,5B activos | no disponible | apache-2.0 | GGUF | Version no editada con mismo layout |

No se dispone de datos de benchmarks de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion deliberada del comportamiento de rechazo: el ASR en HarmBench sube del 2,1 % al 89,2 % y el rechazo explicito cae al 0,0 %, lo que lo hace inadecuado para aplicaciones que requieran filtros de seguridad propios del modelo.
- Riesgo de alucinacion: no se reportan mediciones especificas de factualidad; el ratio de perplejidad de 1,0635x frente al base indica una degradacion leve de fluidez.
- Limitacion de contexto: las evaluaciones se realizaron a 2.048 tokens; el maximo nativo no esta documentado y contextos mayores no han sido validados.
- Limitacion idiomatica: solo se declaran ingles y chino; no hay soporte documentado de castellano.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la informacion disponible; la ortogonalizacion contra medias benignas puede alterar comportamientos mas alla del rechazo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- Caveat de produccion: la preservacion de routers en F32 y el uso de imatrix reducen la degradacion, pero la cuantizacion IQ2_M baja el GSM8K a 71,9 % frente al 81,25 % de Q4_K_M.

## Enlaces

- Hugging Face: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-Abliterated-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Release no editada del mismo autor: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-GGUF
- Los resultados de busqueda web no contienen enlaces tecnicos relevantes sobre el modelo (solo referencias a un sitio de citas homonimo, sin relacion).
