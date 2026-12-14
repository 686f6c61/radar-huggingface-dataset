# Frosty40/Inkling-2-Mini-Bodkin-MoE-LoRA

## Resumen

Bodkin (v89) es un adaptador LoRA de tipo MoE desarrollado por Frosty40 (equipo White Circle Halo) sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer hibrido con atencion y mezcla de expertos (MoE). El adaptador esta especializado en tool calling nativo y razonamiento con esfuerzo controlado, y su proposito principal es reducir el bucle de etiquetas think del modelo base para acelerar la generacion en tareas de llamada a herramientas. Se entrena con 345 pasos de SFT sobre un dataset propio de 16 tareas y 3 semillas, con 812.285.952 parametros entrenables.

El adaptador combina 19.562.496 parametros de atencion con 792.723.456 parametros de expertos MoE enrutados, distribuidos en 24 capas por 128 expertos, lo que supone el 97,6% del total del adaptador. Esta publicacion es relevante porque documenta de forma inusualmente detallada el proceso de entrenamiento, la integridad de los pesos (hashes SHA-256) y una evaluacion estricta con cero solapamiento respecto al conjunto de entrenamiento, algo poco habitual en adaptadores de este tamano.

La relevancia practica del modelo radica en su mejora medida sobre el base en tool calling estricto (87,5% frente a 60,4% de tasa de exito) y en la eliminacion completa de las etiquetas think durante la inferencia, lo que reduce el tiempo de pared en 1,90x sin cambiar el throughput por token. Es un adaptador pequeno (1,6 GB en el repositorio) que requiere un cargador especifico, ya que PEFT estandar no restaura los tensores de expertos MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y MoE agrupado (adaptador LoRA sobre Inkling-2-Mini) |
| Parametros totales | 812.285.952 parametros entrenables en el adaptador |
| Parametros activos | 792.723.456 en expertos MoE enrutados (24 capas x 128 expertos); 19.562.496 en atencion |
| Longitud de contexto | no disponible (el entrenamiento usa max_length 8192) |
| Tipos de cuantizacion | BF16 para el adaptador; el modelo base soporta NVFP4/MXFP8 empaquetado segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (384 tensores BF16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini (revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9), un modelo con atencion hibrida y capas MoE de expertos agrupados. El LoRA usa rango r=32 y alpha=64, con el tipo LORA_WITH_EP_EXPERT_LORA, lo que permite inyectar adaptadores tanto en la atencion como en los expertos enrutados de las 24 capas. En total se generan 384 tensores BF16 que suman 812.285.952 parametros entrenables.

El entrenamiento se realizo con 345 pasos, batch de 1x8, longitud maxima de 8192 tokens, LR pico coseno de 1,5e-5, 15 pasos de warmup y semilla 8902, sobre 1 GPU NVIDIA H200 SXM en Modal con el framework White Circle Halo (hopper-1.3.0). El dataset de SFT es Frosty40/Inkling-2-Mini-Bodkin-SFT. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset. Una innovacion destacable es el cargador nativo restore.py, necesario porque PEFT estandar no restaura el 97,6% de los parametros de expertos; ademas, se advierte de no fusionar directamente sobre bytes empaquetados NVFP4/MXFP8.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo controlado (reasoning_effort=low en la evaluacion).
- Tool calling nativo estricto: la evaluacion usa 14 herramientas AngelX declaradas y mide exito por tarea.
- Razonamiento multi-paso orientado a agentes, con eliminacion del bucle de etiquetas think (0/48 en Bodkin frente a 48/48 en el base).
- Generacion de codigo: en el control secundario de dioramas Three.js, v88 (variante cercana) logra 8/10 completos y 6/10 renders limpios, frente a 5/10 y 5/10 del base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes de tool calling en produccion: el adaptador logra 0 errores de herramienta o cable en 48 ejecuciones de la evaluacion, lo que lo hace adecuado para pipelines donde una llamada mal formada rompe el flujo.
- Automatizacion de atencion al cliente con funciones externas: con 14 herramientas declaradas y contexto de hasta 8192 tokens en entrenamiento, puede gestionar conversaciones multi-turno que consultan APIs de pedidos o CRM.
- Reduccion de coste de inferencia en agentes: al eliminar las etiquetas think (0/48 frente a 48/48 del base), el tiempo de pared baja 1,90x con el mismo throughput por token, util en despliegues de alto volumen.
- Generacion de codigo asistida en CI/CD: el control Three.js sugiere capacidad para producir artefactos de codigo completos y limpios, integrable en pipelines de revision automatica.
- Razonamiento de bajo esfuerzo en entornos con latencia ajustada: con reasoning_effort=low y 51,4 tokens medios de salida, encaja en tareas de clasificacion o enrutamiento con presupuesto de tokens reducido.
- Evaluacion y experimentacion academica: la publicacion incluye dataset, codigo de reproduccion y hashes, lo que permite replicar el SFT y auditar el adaptador en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion nativa estricta de tool calling: 16 tareas x 3 semillas (1701, 1702, 1703), temp=0.2, top_p=1.0, top_k=0, max_new_tokens=192, reasoning_effort=low, 14 herramientas AngelX, cero solapamiento de 8-gramas y de conjuntos de argumentos con el entrenamiento.

| Modelo | Semilla 1701 | Semilla 1702 | Semilla 1703 | Total (/48) | Tasa de exito | Errores herramienta/cable | Tokens medios | Tiempo de pared |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (Inkling-2-Mini fcd43a42) | 10/16 | 10/16 | 9/16 | 29/48 | 60,4% | 10 / 3 | 97,7 (48/48 thinking) | 854,7 s |
| Control (v88, 487 pasos) | 13/16 | 13/16 | 14/16 | 40/48 | 83,3% | 0 / 0 | 53,7 (3/48 thinking) | 511,0 s |
| Bodkin (v89, 345 pasos) | 14/16 | 14/16 | 14/16 | 42/48 | 87,5% | 0 / 0 | 51,4 (0/48 thinking) | 449,4 s (1,90x) |

Control secundario de dioramas Three.js (10 prompts, greedy, 8192 tokens): base 5/10 completos y 5/10 renders limpios sin crashes JS; v88 8/10 completos y 6/10 renders limpios con 2 crashes JS.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Inkling-2-Mini, cuyos parametros totales no se detallan en la informacion.
- GPU de entrenamiento: 1x NVIDIA H200 SXM (Modal) para los 345 pasos de SFT.
- GPU recomendadas para inferencia: no disponibles; el entrenamiento y la evaluacion se hicieron en BF16 PyTorch sobre H200.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: cargador nativo de Halo (restore.py) y PyTorch BF16; PEFT estandar no carga los parametros MoE. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,49 tokens/s agregados por token en BF16 para base y Bodkin; el tiempo de pared de la evaluacion baja de 854,7 s a 449,4 s (1,90x) por efecto conductual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bodkin (v89) | 812,3 M entrenables (adaptador) | 8192 en entrenamiento | 42/48 (87,5%) | Apache 2.0 | Hugging Face |
| Base Inkling-2-Mini | no disponible | no disponible | 29/48 (60,4%) | no disponible | Hugging Face |
| Control v88 | no disponible | no disponible | 40/48 (83,3%) | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- PEFT estandar no carga el 97,6% de los parametros de expertos MoE; es obligatorio usar el cargador nativo restore.py.
- No se debe fusionar directamente sobre bytes empaquetados NVFP4/MXFP8; hay que restaurar sobre el base BF16 dequantizado.
- La evaluacion se limita a 16 tareas y 3 semillas con 14 herramientas concretas; la generalizacion a otros dominios de tool calling no esta demostrada.
- El dataset de entrenamiento es pequeno y especifico; existe riesgo de sobreajuste a las herramientas AngelX y a los formatos de argumentos vistos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modelo base puede alucinar y el adaptador no lo corrige de forma explicita.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias no detalladas.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Frosty40/Inkling-2-Mini-Bodkin-MoE-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de SFT: https://huggingface.co/datasets/Frosty40/Inkling-2-Mini-Bodkin-SFT
- Space interactivo: https://huggingface.co/spaces/Frosty40/bodkin-ft-inkling
- Codigo y reproduccion: https://github.com/newjordan/halo/tree/ft-inkling
