# cglab-org/NemoChonk-Flash-422B-Warp2-EXL3

## Resumen

NemoChonk-Flash-422B-Warp2-EXL3 es una cuantizacion EXL3 de precision mixta del modelo Mistral `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por `cglab-org` y orientada al motor de inferencia WarpGrid. El modelo base es un transformer MoE con 422B parametros totales y 24B activos segun su nomenclatura, aunque los metadatos del Hub reportan 47.323.413.803 parametros en los pesos completos. La cuantizacion reduce el repositorio a 94,8 GB, un tamano pensado para caber en una unica GPU o acelerador de 128 GB (DGX Spark, M5 Max o Strix Halo).

La innovacion principal es una compactacion de neuronas muertas previa a la cuantizacion: se eliminan un 15,33 % de neuronas colapsadas por ReLU² (20,25M parametros) en 7.496 de los 18.432 expertos, sin podar ningun experto enrutado (los 512 expertos por capa se conservan). Sobre esa base se aplica cuantizacion EXL3 de bits mixtos por experto, con una media de 1,95 bpw en los pesos MoE activos.

Es relevante ahora porque demuestra que un MoE de 422B puede servirse en hardware de 128 GB con cuantizacion agresiva pero selectiva (mas bits para atencion, FFN denso, expertos compartidos y LM head; menos para expertos frios) y soporte nativo en CUDA, ROCm y Metal. El modelo esta marcado como "under evaluation", por lo que sus resultados de calidad aun no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados y expertos compartidos; activaciones ReLU² en expertos (segun la model card) |
| Parametros totales | 422B segun el nombre del modelo; 47.323.413.803 parametros reportados en metadatos del Hub para los pesos |
| Parametros activos | 24B (A24B en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de bits mixtos por experto: atencion/FFN denso/expertos compartidos/proyecciones latentes a 3,5 bpw; LM head a 6,0 bpw; expertos enrutados a 2,5 bpw (top 152), 2,0 bpw (mid 152) y 1,5 bpw (cold 208); media de 1,95 bpw en pesos MoE vivos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors; requiere codigo personalizado (`custom_code`) y es nativo en WarpGrid |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 512 expertos enrutados por capa y expertos compartidos, con activaciones ReLU² en los expertos. La cuantizacion parte directamente de los pesos oficiales de `mistralai/NemoChonk-Flash-422B-A24B-Preview` y conserva todos los expertos enrutados, sin poda de expertos. Antes de cuantizar se aplica una compactacion "lossless" de neuronas muertas: se eliminan neuronas colapsadas por ReLU² (escala maxima de w1 menor que 2^-15), rellenando a multiplos de 128 por experto, lo que afecto a 7.496 de 18.432 expertos y elimino un 15,33 % (20,25M) de neuronas.

La asignacion de bits por experto se basa en una saliencia calculada sobre 7 dominios de codigo, tool calling y razonamiento: los expertos mas relevantes reciben 2,5 bpw, los intermedios 2,0 bpw y los frios 1,5 bpw, mientras que atencion, FFN denso, expertos compartidos y proyecciones latentes se mantienen a 3,5 bpw y el LM head a 6,0 bpw. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. El soporte de motor es nativo en WarpGrid (PR #258 y PR #266) para CUDA, ROCm y Metal.

## Capacidades

- Generacion de texto y razonamiento segun el modelo base; el autor menciona dominios de razonamiento, codigo y tool calling en la seleccion de saliencia.
- Soporte de tool calling / function calling: citado explicitamente como dominio de saliencia en la cuantizacion.
- Capacidades de agentes y razonamiento multi-paso: no confirmadas de forma explicita en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Ejecucion en CUDA, ROCm y Metal mediante el motor WarpGrid.

## Casos de uso

- Asistente de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD o editores para generacion y revision de codigo, aprovechando que la cuantizacion prioriza expertos de dominios de codigo y tool calling con 2,5 bpw.
- Agentes con tool calling: al estar cuantizado con saliencia en tool calling y soportar function calling, es adecuado para orquestadores que invocan APIs y ejecutan tareas encadenadas.
- Despliegue en hardware de 128 GB: con ~94 GiB de pesos, cabe en una DGX Spark, M5 Max o Strix Halo sin necesidad de descargar expertos a CPU (0 % Cold-MoE), lo que permite servir un MoE de 422B en una sola maquina.
- Razonamiento y analisis tecnico: el modelo base esta orientado a razonamiento; la cuantizacion preserva a 3,5 bpw las capas de atencion y FFN denso, criticas para tareas de razonamiento.
- Evaluacion comparativa de cuantizaciones: al estar marcado como "under evaluation" con TEB 3.3.1 Hardmode y gBench (LCB-150, CRUXEval, IFEVAL, MMLU-Pro), sirve como objeto de estudio para medir el impacto de la cuantizacion mixta por experto frente a cuantizaciones uniformes.
- Prototipado en entornos con GPU AMD o Apple Silicon: el soporte nativo en ROCm y Metal de WarpGrid facilita pruebas en estaciones de trabajo no NVIDIA.
- Servicio de inferencia de bajo coste por token: al activar solo 24B parametros por token, el coste computacional por token es mucho menor que el de un modelo denso de 422B, adecuado para cargas de alto volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo esta en evaluacion ("Under Evaluation") con TEB 3.3.1 Hardmode y gBench (LCB-150, CRUXEval, IFEVAL, MMLU-Pro), pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: ~94 GiB para los pesos en EXL3 (tamano del repo 94,8 GB); se requiere margen adicional para KV cache y activaciones, por lo que el objetivo declarado es un acelerador de 128 GB.
- GPU recomendadas: DGX Spark (128 GB), Apple M5 Max, AMD Strix Halo; el autor indica que cabe en 1x 128 GB con 0 % Cold-MoE.
- Cabe en GPU consumer: no en GPUs consumer de 24-48 GB con los pesos completos; no hay datos de variantes de menor cuantizacion.
- Opciones de despliegue: WarpGrid (soporte nativo, PR #258 y #266) en CUDA, ROCm y Metal. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Warp2-EXL3 | 422B / 24B (metadatos Hub: 47,3B en pesos) | no disponible | EXL3 mixta, ~1,95 bpw en MoE | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere WarpGrid |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | pesos originales | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado "under evaluation": no hay benchmarks publicados, por lo que la calidad tras la cuantizacion mixta no esta verificada.
- La compactacion de neuronas muertas y la cuantizacion a 1,5-2,5 bpw en expertos enrutados pueden degradar tareas fuera de los 7 dominios usados para calcular la saliencia (codigo, tool calling, razonamiento).
- Requiere codigo personalizado (`custom_code`) y el motor WarpGrid; no es directamente compatible con runtimes estandar como vLLM o llama.cpp segun la informacion disponible.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar los terminos del archivo LICENSE.md antes de cualquier uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible; no se puede planificar el uso en conversaciones de contexto largo sin verificar el modelo base.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del autor; aplican los riesgos habituales de los modelos de lenguaje y del modelo base.
- El numero de parametros reportado por el Hub (47,3B) no coincide con los 422B del nombre del modelo; conviene verificar la configuracion real antes de dimensionar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/NemoChonk-Flash-422B-Warp2-EXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor WarpGrid: https://github.com/cglab-public/warpgrid
- Pull requests de soporte: PR #258 y PR #266 en el repositorio de WarpGrid
