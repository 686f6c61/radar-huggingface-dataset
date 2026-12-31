# LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q-RCO-V2-140GB-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-PIMP-Q-RCO-V2-140GB-GGUF es una cuantizacion GGUF creada por LogicBombaklot sobre el modelo base oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer MoE de 748,49 mil millones de parametros totales. La cuantizacion aplica la tecnica propietaria PIMP-Q v6.4-RCO (optimizacion en variedad riemanniana con presupuesto exacto) para reducir el backbone activo a 139,82 GB (130,21 GiB), es decir, 2,03 bits por peso, mientras conserva integros los 384 expertos enrutados (sin usar IQ1_S).

La relevancia de esta build radica en que permite ejecutar un modelo MoE de casi 750B en un entorno de memoria unificada de 192 GB, como un Apple Mac Studio M2 Ultra, con una cache KV de hasta 160.000 tokens en f16 y decodificacion especulativa nativa mediante un borrador DSpark MXFP4 de 5 tokens. Incluye ademas una tabla Per-Layer Engram de 196,61B parametros que se streamea de forma perezosa desde NVMe sin residir en VRAM.

El modelo declara retencion de perplejidad del 97,11% frente al profesor oficial (4,3705 frente a 4,2443) y un 98,55% de acuerdo Top-5 en tokens, con una calibracion de razonamiento GEPA-WSP fusionada permanentemente en los expertos compartidos que reduce entre un 30,8% y un 38,2% los tokens de razonamiento generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Engram por capas y decodificacion especulativa DSpark |
| Parametros totales | 748.494.643.824 (748,49B) |
| Parametros activos | 16B por token en decode, 8B en prefill (backbone MoE de 551,9B con 384 expertos enrutados) |
| Longitud de contexto | Hasta 160.000 tokens en cache KV f16 (segun la model card) |
| Tipos de cuantizacion | PIMP-Q v6.4-RCO a 2,03 bpw (backbone activo), MXFP4 (borrador DSpark), F16 (proyector de vision mmproj), Q8_0 (expertos compartidos blk.20-39) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards), con sidecars opcionales DSpark MXFP4 (7,92 GiB) y mmproj F16 (926 MiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE dispersa: 384 expertos enrutados en un backbone de 551,88B parametros totales, de los que se activan 16B por token durante la decodificacion y 8B durante el prefill. Se suma una tabla Per-Layer Engram de 196,61B parametros (originalmente en MXFP8, 202,76 GB) que actua como memoria de contexto adicional y se carga dinamicamente desde disco. El modelo base incluye un proyector de vision F16 (mmproj) para entrada multimodal y una plantilla Jinja oficial de 17.077 bytes embebida en el GGUF.

La cuantizacion PIMP-Q v6.4-RCO optimiza el presupuesto de bits mediante variedad riemanniana, reduciendo la distorsion no descomponible un 6,30% respecto al metodo MILP anterior. Incorpora una calibracion de razonamiento GEPA-WSP fusionada en los expertos compartidos Q8_0 de las capas 20 a 39, sin LoRA externas en tiempo de ejecucion, que reduce los bucles de auto-duda y los tokens de razonamiento. La decodificacion especulativa DSpark emplea un borrador MXFP4 de 5 tokens para acelerar la generacion. No se detallan en la model card el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversational con modo razonamiento ("thinking mode" mediante etiquetas think segun la model card).
- Razonamiento multi-paso y cadenas de pensamiento calibradas con GEPA-WSP (menos tokens de razonamiento y menos bucles de auto-duda).
- Entrada multimodal de vision opcional mediante el proyector mmproj F16.
- Contexto largo de hasta 160.000 tokens en cache KV f16.
- Decodificacion especulativa nativa con borrador DSpark MXFP4 de 5 tokens.
- Soporte bilingual en ingles y chino.
- Compatible con endpoints de inferencia estandar (tag `endpoints_compatible`) y con llama.cpp en Apple Silicon/Metal.
- No se documenta en la informacion disponible soporte explicito de tool calling ni de function calling.

## Casos de uso

- Procesamiento de documentos tecnicos extensos: el modelo puede analizar contratos, repositorios o papers de hasta 160.000 tokens de contexto en cache KV f16, manteniendo coherencia en tareas de resumen y extraccion gracias a la tabla Engram de memoria perezosa.
- Asistencia de codigo local con privacidad total: al ejecutarse integramente en un Mac Studio M2 Ultra con llama.cpp, permite autocompletado y revision de codigo sin salida a la nube, usando el borrador DSpark para acelerar la decodificacion.
- Razonamiento matematico y tecnico en entornos con memoria acotada: la calibracion GEPA-WSP reduce el numero de tokens de razonamiento entre un 30,8% y un 38,2%, lo que abarata tareas de analisis complejo en produccion.
- Analisis de imagenes y diagramas tecnicos: con el proyector mmproj F16 opcional, el modelo puede describir graficos, capturas de arquitectura o diagramas UML en pipelines de documentacion automatizada.
- Evaluacion comparativa de cuantizaciones: el hecho de que la build reporte retencion de perplejidad del 97,11% la convierte en referencia para estudios de fidelidad de cuantizacion de MoE gigantes.
- Inferencia bilingue ingles-chino en atencion al cliente interna: la ventana de contexto larga permite mantener historiales multi-turno extensos sin truncar en ambos idiomas.
- Experimentacion en investigacion con modelos de casi 750B en hardware consumer/unificado: sirve para validar tecnicas de especulacion, roouting de expertos o Engram sin necesidad de un cluster de H100.

## Benchmarks y rendimiento

| Metrica | Profesor oficial 1214 | PIMP-Q v6.4-RCO (140GB) |
|---|---|---|
| Parametros retenidos | 748,49B (384 expertos) | 748,49B (100%, 0 IQ1_S) |
| Memoria del backbone activo | 298,77 GB / 278,25 GiB (4,33 bpw) | 139,82 GB / 130,21 GiB (2,03 bpw) |
| Tabla Engram (196,61B) | 202,76 GB / 188,83 GiB (MXFP8) | 0 GB en VRAM (103,00 GiB NVMe perezoso) |
| Compresion del backbone activo | 1,00x | 2,14x |
| Acuerdo Top-5 en tokens (held-out) | 100,0% | 98,55% (KL = 0,1397 nats/tok) |
| Acierto argmax Top-1 exacto | 100,0% | 87,06% |
| Perplejidad (16 x 512, val disjunto) | 4,2443 | 4,3705 (+2,97%; 97,11% de retencion) |
| Solapamiento medio de router Top-6/384 | 100,0% | 82,79% (96,72% en L00) |
| Velocidad decode maxima | no disponible | hasta 55,1 tok/s (M2 Ultra) |
| Aceleracion end-to-end | no disponible | hasta 2,02x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria activa recomendada: 139,82 GB (130,21 GiB) para el backbone, dentro de un envelope de memoria unificada de 192 GB.
- Cache KV: hasta 160.000 tokens en f16 cabe junto al modelo en un Mac Studio M2 Ultra de 192 GB.
- Tabla Engram: 103,00 GiB en NVMe streameados de forma perezosa con `-lzm on`, sin consumir VRAM conectada.
- Sidecars opcionales: 7,92 GiB para el borrador DSpark MXFP4 y 926 MiB para el proyector de vision mmproj F16.
- GPU: validado en Apple Silicon M2 Ultra con kernels Metal personalizados de llama.cpp; no se documentan validaciones en A100, H100 ni RTX 4090 en la informacion disponible.
- No cabe en GPUs consumer de 24 GB ni de 48 GB; se requiere hardware con 192 GB de memoria unificada o un sistema con suficiente RAM y NVMe rapido.
- Opciones de despliegue: llama.cpp (principal, con soporte Metal), compatible con endpoints estandar de inferencia.
- Throughput: hasta 55,1 tok/s en decode en vivo con decodificacion especulativa DSpark MXFP4 en M2 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial MXFP8/MXFP4) | 748,49B | 160.000 tokens | Perplejidad 4,2443 (profesor) | MIT | Hugging Face `deepseek-ai` |
| PIMP-Q v6.1 MILP (release anterior del mismo autor) | 748,49B | 160.000 tokens | Retencion de perplejidad 96,88% | MIT | Hugging Face (superseded) |
| GGUF estandar 4-bit (estimacion analitica) | 748,49B | no disponible | no disponible | MIT | no disponible |
| PIMP-Q v6.4-RCO (esta ficha) | 748,49B | 160.000 tokens | Retencion 97,11%, Top-5 98,55% | MIT | Hugging Face `LogicBombaklot` |

## Limitaciones y advertencias

- El modelo base solo declara soporte de ingles y chino; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- La cuantizacion a 2,03 bpw implica una degradacion medible: 87,06% de acierto argmax Top-1 frente al profesor y 17,21% de desviacion en el solapamiento del router Top-6/384, lo que puede afectar a tareas muy sensibles al enrutamiento de expertos.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K) para esta build; las metricas disponibles son de fidelidad de cuantizacion, no de capacidad.
- La licencia MIT permite uso comercial, pero el autor de la cuantizacion no documenta garantias de calidad para produccion ni esta avalado por DeepSeek.
- El streaming perezoso de la tabla Engram desde NVMe exige disco rapido; un NVMe lento degradara la latencia sensiblemente.
- No se documenta soporte de tool calling ni function calling, por lo que el uso en pipelines agenticos requerira validacion adicional.
- Requiere un entorno de 192 GB de memoria unificada (o equivalente), fuera del alcance de estaciones de trabajo GPU consumer habituales.
- La model card cita tags como `concept-country` o `wsp` cuya semantica no se detalla en la informacion disponible; conviene revisar la model card original antes de asumir comportamientos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q-RCO-V2-140GB-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia arXiv citada en la model card: arxiv:2605.00649
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado otros enlaces (papers, repos, demos) en la informacion proporcionada.
