# coserve-ai/CoServe-V0.2

## Resumen

CoServe-V0.2 (denominado en la model card como Qwen4-35B-A3B-CoServe-SFT-V2) es un checkpoint fusionado en BF16 de un modelo Qwen4 MoE afinado para ingenieria CAD/CAE 3D agéntica mediante el SDK de Python CadFlow y uso de herramientas multiturno. Lo publica la organizacion coserve-ai en Hugging Face y deriva de la base Qwen4-35B-A3B, con el adaptador LoRA ya integrado en los pesos completos.

El modelo resuelve la generacion y modificacion de modelos paramétricos 3D de extremo a extremo: inspeccion de B-Rep y STEP, verificacion geométrica, recuperacion de errores de ejecucion y exportacion de entregables (STEP, GLB, STL, DXF, planos e informes tecnicos). La arquitectura es `Qwen4MoeForConditionalGeneration`, con mezcla de expertos, atencion hibrida lineal/QSA, embeddings n-gram PLE y cabeza MTP NEXTN para decodificacion especulativa.

Es relevante ahora porque demuestra una receta reproducible de SFT sobre trayectorias de ingenieria CAD con cadena de pensamiento preservada y contexto de hasta 512K tokens, y porque conserva las cabezas especulativas `mtp.*` del checkpoint base, lo que permite desplegarlo con decodificacion especulativa en SGLang. El repo ocupa 113,7 GB y los metadatos del Hub declaran 56.823.261.843 parametros de pesos completos, una cifra que no coincide con los 35B totales / 3B activos que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: MoE + atencion hibrida lineal/QSA + embeddings n-gram PLE + cabeza MTP NEXTN |
| Parametros totales | 35B segun la model card; 56.823.261.843 segun metadatos de pesos del Hub (dato discrepante) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 524.288 tokens en entrenamiento (`max_length=524288`); 262.144 configurados en el ejemplo de despliegue |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16 sin cuantizar) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors BF16 fusionado, 33 shards |

## Arquitectura y entrenamiento

El modelo parte de `Qwen4-35B-A3B`, una arquitectura MoE con 35B parametros totales y 3B activos, que combina atencion lineal con atencion QSA, embeddings n-gram PLE y una cabeza MTP NEXTN para decodificacion especulativa. El entrenamiento se realizo con el framework `ms-swift`, usando FSDP2 con paralelismo de secuencia de 8 vias, precision `bfloat16` y `max_length=524288`.

El ajuste fue un SFT con LoRA de rango 64 y alpha 128 sobre todas las capas lineales del modelo de lenguaje, manteniendo congelados el vision tower y el aligner. Despues se fusiono el adaptador (`checkpoint-152`) sobre el modelo base, conservando integramente los tensores `mtp.*` para no perder la capacidad de decodificacion especulativa. Los datos de entrenamiento fueron trayectorias de agente CadFlow de CoServe, en formato multiturno y monoturno, con contexto de hasta 512K tokens y la cadena de pensamiento completa preservada. La model card no detalla el volumen total de tokens ni la composicion exacta del dataset.

## Capacidades

- Modelado CAD parametrico 3D de extremo a extremo mediante el SDK de Python de CadFlow (`cadflow`), incluyendo creacion y modificacion de geometria.
- Inspeccion multiturno de geometria B-Rep y ficheros STEP.
- Verificacion geometrica propia y recuperacion ante errores de ejecucion del codigo generado.
- Exportacion de entregables en STEP, GLB, STL y DXF, ademas de planos e informes tecnicos.
- Razonamiento nativo con etiquetas think, preservado en las trayectorias de entrenamiento.
- Tool calling estructurado, con parsers `qwen4` para herramienta y razonamiento en SGLang.
- Capacidades multimodales de entrada image-text-to-text (tag del Hub), con vision tower heredado del modelo base.
- Soporte multilingue en ingles y chino.
- Cabeza MTP NEXTN intacta para decodificacion especulativa.

## Casos de uso

- Generacion automatizada de piezas CAD parametricas: el modelo recibe una especificacion textual o un plano y escribe codigo CadFlow que construye la geometria, verificando solidos validos antes de exportar.
- Modificacion de modelos STEP existentes: inspecciona la geometria B-Rep en multiturno, aplica cambios dimensionales o de caracteristicas y exporta el resultado en STEP o GLB.
- Agente de ingenieria con recuperacion de errores: cuando el script CadFlow falla, interpreta el error, corrige la geometria y reintenta, aprovechando el contexto de hasta 512K tokens para mantener el historial completo de la sesion.
- Generacion de entregables para fabricacion: produce STL y DXF ademas de planos e informes, lo que permite un pipeline que va del modelado a la documentacion.
- Asistente de ingenieria CAE en cascada: dado que puede consultar herramientas y verificar solidos, se integra en flujos que encadenan modelado, comprobacion de bounding box y validacion multiparte.
- Integracion en pipelines de agentes con SGLang: con el parser `qwen4` de tool calling y razonamiento y decodificacion especulativa NEXTN, sirve como agente dentro de una cadena de herramientas automatizada.
- Escenarios multimodales: al aceptar imagenes, puede partir de bocetos o planos escaneados como entrada para generar el modelo 3D.
- Evaluacion interna de modelos CAD: el benchmark CoServe de 552 tareas y el holdout Delivery-v3 de 200 tareas proporcionan una referencia para comparar checkpoints.

## Benchmarks y rendimiento

Los resultados publicados en la model card son:

Tabla 1. CoServe 552-Task CAD Benchmark (rollout agéntico de extremo a extremo)

| Modelo | Tareas | Valid Solid Rate | Mean 3D Vol IoU | IoU >= 0.90 | IoU >= 0.99 |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (Base BF16) | 552 | 95,1% | 45,5% | 137 | 88 |
| Qwen4-35B-A3B-CoServe-SFT-V2 | 552 | 96,9% | 47,2% | 152 | 90 |

Tabla 2. CoServe Delivery-v3 200-Task Holdout (n=189 comunmente calificadas)

| Modelo | Completion (rc=0) | Valid Solid Rate | Multi-Part Valid Solid (n=45) | Mean 3D Vol IoU | Mean BBox IoU |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (Base BF16) | 198/200 | 93,1% | 91,1% | 63,4% | 72,7% |
| Qwen4-35B-A3B-CoServe-SFT-V2 | 200/200 | 96,8% | 97,8% | 60,8% | 71,3% |

No constan resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint es BF16 y ocupa 113,7 GB en el repositorio, por lo que la inferencia en BF16 completa requiere del orden de 120 GB o mas de memoria distribuida. Una cuantizacion a 4 bits reduciria el peso a unos 28-30 GB para 56.823.261.843 parametros, pero no se ha publicado un checkpoint cuantizado ni datos medidos.
- GPU recomendadas: el ejemplo de despliegue usa `--tp-size 2`, lo que implica dos aceleradores con al menos 70-80 GB cada uno; encajan A100 80GB, H100 80GB o H200. No se proporcionan cifras de memoria por GPU.
- Consumidor: no cabe en una GPU de consumo (RTX 4090 24GB) en BF16. Solo seria viable con cuantizacion agresiva no publicada.
- Despliegue: SGLang recomendado en la model card, con `--context-length 262144`, QSA indexer en fp8_e4m3, backends flashinfer y triton, y decodificacion especulativa NEXTN (3 pasos, topk 1, 4 draft tokens). Tambien es desplegable con Transformers; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoServe-V0.2 / Qwen4-35B-A3B-CoServe-SFT-V2 | 35B totales / 3B activos (56,8B en metadatos) | hasta 524K en entrenamiento, 262K configurado | Valid Solid 96,9% en CoServe 552 y 96,8% en Delivery-v3 | apache-2.0 | Repo publico en Hugging Face, 57 descargas |
| Qwen4-35B-A3B (base BF16) | 35B / 3B activos | no disponible | Valid Solid 95,1% en CoServe 552 y 93,1% en Delivery-v3 | no disponible en la informacion | Modelo base de referencia |
| Otros modelos CAD agenticos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 35B totales / 3B activos, mientras que los metadatos de pesos del Hub indican 56.823.261.843; conviene verificar antes de dimensionar hardware.
- Solo ingles y chino documentados; otros idiomas no estan soportados explicitamente.
- Riesgo de alucinacion geometrica: la tasa de solidos validos no es del 100% (96,9% en CoServe 552 y 96,8% en Delivery-v3), por lo que se requiere verificacion propia y recuperacion de errores en produccion.
- El modelo fue afinado para el SDK CadFlow y su ecosistema; fuera de ese dominio, el rendimiento degrada a la base Qwen4.
- En Delivery-v3 el IoU medio de volumen baja de 63,4% a 60,8% y el IoU de bounding box de 72,7% a 71,3% respecto a la base, pese a mejorar la tasa de solidos validos: el SFT prioriza validez sobre fidelidad dimensional.
- Requiere `--trust-remote-code` en SGLang, lo que implica ejecutar codigo del repositorio.
- Licencia apache-2.0: uso comercial permitido con atribucion, sin restricciones adicionales documentadas.
- Repositorio muy reciente (creado y actualizado el 21 de diciembre de 2026), con solo 57 descargas, por lo que hay poca validacion de terceros.
- No se publican checkpoints cuantizados; la ruta de despliegue en hardware modesto queda sin documentar.

## Enlaces

- Hugging Face: https://huggingface.co/coserve-ai/CoServe-V0.2
- Repositorio de despliegue citado en la model card: `hongzhuyi/Qwen4-35B-A3B-CoServe-SFT-V2` (ruta mencionada en el comando de SGLang, sin URL confirmada)
- Framework de entrenamiento citado: ms-swift
- SDK de herramientas citado: CadFlow (`cadflow`)
- Paper, blog, demo u otros repositorios: no disponibles en la informacion proporcionada
