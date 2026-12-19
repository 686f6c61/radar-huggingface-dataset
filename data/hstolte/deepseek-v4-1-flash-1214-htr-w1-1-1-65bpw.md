# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw es una cuantizacion mixta de precision extremadamente agresiva (1.6450 bits por peso de media en los expertos enrutados del MoE) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario hstolte. Se trata de una variante de la familia HTR-W1.1 que utiliza un esquema de trellis fraccional de cuarto de bit (generator="rdna24") y una asignacion diferenciada de bits por capa: 14 capas identificadas como "Fisher-hot" reciben un plan de cuantizacion mas generoso, mientras que las 26 restantes son identicas byte a byte a la release base de 1.55 bpw.

El modelo esta pensado para ejecutarse en hardware con memoria unificada y GPUs integradas AMD RDNA (tag strix-halo / gfx1151), donde el enorme peso del modelo base hace inviable otra estrategia de despliegue. El repositorio ocupa 276.0 GB e incluye componentes auxiliares como un draft de 3 capas DSpark-5 MTP para decodificacion especulativa y tablas n-gram Engram SSD en 4 bits. La licencia declarada es MIT.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco comun (trellis fraccional con asignacion por capa basada en estadisticas de Fisher); por otro, advierte de que la evaluacion de calidad esta pendiente de publicacion, por lo que cualquier uso en produccion debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con backbone transformer, expertos compartidos y modulo Engram SSD; incluye draft DSpark-5 MTP para decodificacion especulativa |
| Parametros totales | No disponible (el modelo base DeepSeek-V4.1-Flash-1214 no declara cifra en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HTR-W1.1 trellis fraccional de cuarto de bit (generator="rdna24"); media 1.6450 bpw en MoE enrutado (w13 1.5539 bpw, w2 1.8273 bpw); backbone en K4/K5; draft en K2.00; tablas Engram lm4 en 4 bits; normas, routers y escalas sin cuantizar en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (shards con SHA-256 y conteo de bytes en manifest.json); incluye directorios dense/, shared_experts/, draft/, engram_ssd/, unquantized/, hessians_dense/ y routing_stats.safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de DeepSeek (familia V4.1-Flash), con un backbone denso, expertos compartidos y un modulo Engram SSD que aporta tablas n-gram de 4 bits (lm4) en las capas L1 y L14, de aproximadamente 55.3 GB cada una. Sobre esa base, esta release aplica cuantizacion HTR-W1.1: un esquema de trellis fraccional de cuarto de bit con generador "rdna24", orientado a GPUs AMD RDNA. La asignacion de bits por capa se describe en alloc_plan.json: 14 capas Fisher-hot (L01, L23, L27, L29-L39) se recodifican con un plan w2 independiente (media w13 K1.59 y w2 K2.37), mientras que las otras 26 capas conservan exactamente los bytes de la release base de 1.55 bpw.

Los histogramas de niveles K confirman la heterogeneidad de la asignacion: en w13 predominan K1.00 (2787), K1.25 (3859) y K1.50 (3388), con 3173 bloques en K2.00 y 1415 en K2.50; en w2 aparecen niveles superiores, con 1504 bloques en K3.00 y 2544 en K2.50. El backbone (dense/ y shared_experts/) mantiene K5 en head, shared_experts, attn.{wq_a,wkv,wo_b} y engram.wkv, y K4 en attn.wq_b y attn.wo_a.g0..7. El componente draft consta de 3 capas DSpark-5 MTP a K2.00, lo que habilita decodificacion especulativa.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. La cuantizacion se apoya en calibracion con estadisticas de Fisher y en hessians_dense/ y routing_stats.safetensors, que se conservan para permitir intercambios sin recalibracion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214, aunque la cuantizacion a 1.65 bpw puede degradar tareas sensibles a precision.
- Codigo y matematicas: no se documentan capacidades especificas en la informacion disponible; se asumen las del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio no esta poblado.
- Decodificacion especulativa: si, mediante el draft DSpark-5 MTP de 3 capas incluido en draft/.
- Memoria n-gram Engram SSD: si, con tablas lm4 de 4 bits en L1 y L14.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en Strix Halo / gfx1151: el modelo esta etiquetado explicitamente para GPUs AMD RDNA con memoria unificada; su tamano de 276 GB y la asignacion de 1.645 bpw encajan en configuraciones de memoria unificada de gran capacidad donde un modelo de este tamano no cabria en precision FP8 o FP4.
- Investigacion en cuantizacion extrema: el repositorio publica histogramas K, alloc_plan.json, hessians_dense/ y routing_stats.safetensors, lo que permite reproducir y comparar estrategias de asignacion por capa (Fisher-hot boost frente a recorte de capas silenciosas en la release 1.55v2).
- Evaluacion de degradacion por cuantizacion: la model card anuncia una evaluacion de KL / Top-1 / Top-5 / PPL con teacher forcing en float64 sobre 16 documentos de 1,024 tokens en 6 dominios; el modelo sirve como punto de comparacion frente a la release base de 1.55 bpw y frente a la variante K3Plus de 3.125 bpw.
- Servicio de inferencia con decodificacion especulativa: el draft DSpark-5 MTP incluido permite acelerar la generacion autoregresiva en entornos con VRAM/memoria unificada ajustada, donde el coste de memoria del modelo principal domina el presupuesto.
- Experimentacion con memoria n-gram: las tablas Engram SSD lm4 (L1 y L14) permiten estudiar el efecto de la memoria n-gram en modelos MoE cuantizados a baja precision.
- Intercambio de variantes sin recalibracion: la preservacion de hessians_dense/ y routing_stats.safetensors facilita sustituir el plan de asignacion (por ejemplo, pasar de 1.65 bpw a 1.55 bpw o a K3Plus) sin repetir la calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion de calidad esta pendiente ("Quality evaluation: Pending") y que se publicara la misma evaluacion de KL / Top-1 / Top-5 / PPL con teacher forcing en float64 usada para la release base (16 documentos de 1,024 tokens en 6 dominios, frente a la release oficial FP8/FP4).

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 276.0 GB; la asignacion MoE enrutada se estima en 104.42 GiB, a lo que hay que sumar backbone, expertos compartidos, draft, tablas Engram SSD (~55.3 GB cada una en L1 y L14) y pesos sin cuantizar.
- GPU recomendadas: el modelo esta etiquetado para strix-halo y gfx1151 (AMD RDNA), es decir, APUs con memoria unificada de gran capacidad. No se documentan GPUs de datacenter (A100, H100) ni consumer (RTX 4090) como objetivo.
- Cabe en consumer GPU: no en GPUs discretas de consumo con 24 GB; solo es viable en plataformas con memoria unificada de gran capacidad o en configuraciones multi-GPU.
- Opciones de despliegue: no se especifican en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El generador "rdna24" sugiere un runtime especifico para RDNA, no documentado en la model card.
- Latencia y throughput: no disponible. La inclusion del draft DSpark-5 MTP indica que se espera usar decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw (este) | No disponible | No disponible | 1.6450 bpw MoE enrutado, backbone K4/K5 | MIT | Hugging Face, 0 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1214-HTR-W1.1 | No disponible | No disponible | 1.55 bpw base | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.55v2 | No disponible | No disponible | 1.55 bpw con boost de capas hot compensado recortando 11 capas silenciosas | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus | No disponible | No disponible | 3.125 bpw asimetrico K3/K4 | MIT | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a la configuracion de cuantizacion y a la licencia.

## Limitaciones y advertencias

- Evaluacion de calidad pendiente: no hay KL, Top-1, Top-5 ni PPL publicados; no se puede afirmar que la cuantizacion a 1.6450 bpw preserve el rendimiento del modelo base.
- Cuantizacion extrema: 1.6450 bpw de media en los expertos enrutados esta muy por debajo de las cuantizaciones habituales (4-8 bits); es esperable degradacion en tareas de razonamiento, codigo y matematicas, aunque no cuantificada.
- Asignacion no uniforme: 14 capas reciben un plan distinto (w2 K2.37 de media) y 26 son identicas a la release de 1.55 bpw; el comportamiento puede variar de forma no trivial entre dominios.
- Hardware especifico: el generador "rdna24" y las etiquetas strix-halo / gfx1151 indican que el formato esta pensado para GPUs AMD RDNA; no se documenta compatibilidad con CUDA ni con runtimes estandar.
- Idiomas no declarados: el campo de idiomas del repositorio esta vacio; no se puede asumir cobertura multilingue.
- Sin datos de contexto: no se conoce la longitud de contexto soportada, lo que impide planificar cargas de trabajo de contexto largo.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- Licencia MIT: permisiva para uso comercial, pero al ser una cuantizacion de un modelo base de terceros conviene verificar que la licencia del modelo base (deepseek-ai/DeepSeek-V4.1-Flash-1214) sea compatible; no se detalla en la informacion disponible.
- Riesgo de alucinacion: no evaluado en esta release; se hereda el del modelo base, agravado potencialmente por la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release base 1.55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1
- Release 1.55v2: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.55v2
- Release K3Plus (3.125 bpw): https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus
