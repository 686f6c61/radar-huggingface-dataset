# exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3e-mtp es una cuantizacion de 3 bits en formato oQ (oMLX) de NemoChonk Nano 95B A7B Preview, un modelo MoE de Mistral con 95B de parametros totales y 7B activos por token, ventana de contexto de 1M tokens y soporte de entrada de texto e imagen. La variante "Uncensored" elimina los rechazos mediante ablacion direccional sobre los escritores densos del residual en los bloques 8 a 35.

La ficha cubre la cuantizacion publicada por exa-quants, orientada a ejecucion local en Apple Silicon mediante la libreria MLX y la aplicacion oMLX. El repositorio conserva el codificador de vision, el cabezal MTP para decodificacion especulativa y los routers y normas en BF16, con solo los expertos enrutados rebajados a 3 bits. Es relevante para quien necesite un modelo multimodal de contexto muy largo en hardware con memoria limitada, asumiendo las restricciones de licencia del ecosistema Mistral 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDP y atencion dispersa, mas cabezal MTP |
| Parametros totales | 100,16B (segun la model card; el recuento del Hub no esta verificado) |
| Parametros activos | 7B (10 expertos activos de 512 por capa MoE, 28 capas) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ3e (mixta: 3-bit afina grupo 64 en expertos enrutados, 8-bit en atencion, expertos compartidos, proyecciones latentes y FFN densa; BF16 en routers, normas, vision encoder y proyector; MXFP4 en cabezal MTP) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | safetensors (libreria mlx), 50,0 GB en disco (46,55 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 28 capas, 512 expertos enrutados por capa y 10 activos por token, combinado con atencion lineal GDP y atencion dispersa. Incluye un codificador de vision y un proyector para entrada image-text-to-text, y un cabezal MTP (multi-token prediction) para decodificacion especulativa. El esfuerzo de razonamiento es ajustable por peticion mediante el parametro reasoning_effort con valores low, high o max (high por defecto).

La cuantizacion oQ3e se genero con oMLX v0.8.7, con calibracion imatrix sobre el dataset oqe_code_multilingual (128 muestras x 512 tokens) y refinamiento por Hessiano. Los expertos enrutados se recuantizaron desde MXFP4 a 3-bit afina con grupo 64, mientras que todo lo que escribe en los flujos residuales se mantiene en 8 bits. La ablacion direccional aplica W' = W - B B^T W con una base de rechazo de rango 2 por bloque sobre los escritores densos del residual de los bloques 8 a 35 (wo de atencion, w2 del experto compartido, proyeccion latente ascendente de los expertos enrutados y w2 de la FFN densa); los expertos enrutados originales no se editan. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento con esfuerzo ajustable (low, high, max) y conversacion multi-turno.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante codificador de vision y proyector incluidos.
- Contexto de hasta 1M tokens para tareas de documento largo y recuperacion extensiva.
- Decodificacion especulativa nativa con el cabezal MTP incluido (salida identica con o sin MTP segun la model card).
- Comportamiento sin rechazos por ablacion direccional, con un drift medido de 0,031 KL por token sobre 50 prompts inocuos.
- Soporte multilingue: no disponible (no se declaran idiomas en la ficha del Hub).
- Tool calling y function calling: no disponible (no se documenta en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documenta explicitamente).

## Casos de uso

- Analisis de documentos largos en local: con 1M tokens de contexto, el modelo puede procesar contratos, informes o expedientes completos en una sola pasada en Apple Silicon, sin trocear el contexto.
- Asistente multimodal de escritorio: al conservar el codificador de vision en BF16, permite consultas sobre capturas, diagramas o PDF escaneados integradas en una aplicacion local con oMLX.
- Generacion de codigo asistida: la cuantizacion se calibro sobre un dataset multilingue de codigo (oqe_code_multilingual), lo que favorece tareas de autocompletado y explicacion de codigo en entornos sin conexion.
- Razonamiento con presupuesto ajustable: el parametro reasoning_effort permite usar low en tareas rutinarias y max en problemas complejos, controlando coste y latencia por peticion.
- Investigacion sobre alineacion y rechazos: la variante abliterada permite estudiar el efecto de la ablacion direccional en comparacion con el modelo original, con metricas publicadas de rechazos (2-3 frente a 98-99) y MMLU (86,7% frente a 88,3%).
- Prototipado de agentes con decodificacion especulativa: el cabezal MTP incluido permite medir ganancias de throughput en pipelines de inferencia locales sin cambiar la salida.
- Despliegue en estaciones de trabajo con memoria unificada: el tamano de 46,55 GiB encaja en equipos Apple Silicon de gama alta para inferencia interactiva.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo base no censurado (formato de Mistral, fork de vLLM de Mistral, 100 prompts daninos reservados y 300 preguntas de MMLU):

| Metrica | Mistral 5 Nano Preview | Uncensored |
|---|---|---|
| Rechazos, esfuerzo low / high | 98 / 99 | 3 / 2 |
| MMLU (300 preguntas, effort low) | 88,3% | 86,7% (p = 0,36) |
| Drift en 50 prompts inocuos (KL por token) | 0 | 0,031 |

No se han publicado resultados de benchmarks especificos de esta cuantizacion oQ3e en la informacion disponible; los rechazos no se volvieron a medir sobre esta cuantizacion.

## Requisitos de hardware

- VRAM o memoria unificada: 46,55 GiB de pesos en disco; en la practica se necesita memoria adicional para el KV cache, que crece con el contexto (hasta 1M tokens) y no se cuantifica en esta ficha.
- Entorno previsto: Apple Silicon con MLX y la aplicacion oMLX; el repositorio usa la libreria mlx, no GGUF.
- GPU recomendadas: no disponible para CUDA; el formato oQ de oMLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: no disponible (no se documenta soporte para RTX 4090 ni similares).
- Opciones de despliegue: oMLX (metodo documentado); vLLM, llama.cpp, Ollama y TGI no estan soportados por el formato oQ/MLX segun la informacion disponible.
- Latencia y throughput: no disponible; la model card indica que el cabezal MTP puede activarse para decodificacion especulativa con salida identica.
- Ajustes de muestreo recomendados: temperature 1.0, top-p 1.0, min-p 0.005.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3e-mtp (esta ficha) | 100,16B totales, 7B activos | 1M | oQ3e, MLX safetensors | Mistral 5 Ecosystem Open-Weight | 50,0 GB; vision y MTP incluidos; sin rechazos |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ4e-mtp | no disponible | 1M | oQ4e, MLX | Mistral 5 Ecosystem Open-Weight | Mayor precision, mayor tamano en disco |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp | no disponible | 1M | oQ3.5e, MLX | Mistral 5 Ecosystem Open-Weight | Precision intermedia entre oQ3e y oQ4e |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B MoE, 7B activos | 1M | safetensors sin cuantizar | Mistral 5 Ecosystem Open-Weight | Modelo base de la ablacion; MMLU 86,7%, rechazos 2-3 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B MoE, 7B activos | 1M | safetensors sin cuantizar | Mistral 5 Ecosystem Open-Weight | Modelo original; MMLU 88,3%, rechazos 98-99 |

## Limitaciones y advertencias

- La ablacion puede aumentar la probabilidad de generar contenido danino o inapropiado; los rechazos bajan de 98-99 a 2-3 en las pruebas del autor del modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el drift de 0,031 KL por token sobre prompts inocuos indica una desviacion pequena pero no nula respecto al original.
- La cuantizacion a 3 bits de los expertos enrutados puede degradar calidad en tareas sensibles; no hay benchmarks publicados de esta variante concreta.
- La licencia Mistral 5 Ecosystem Open-Weight exige licencia comercial separada de Mistral para negocios de "Model as a Service" y para empresas con ingresos anuales superiores a 1.000 millones de dolares.
- El formato oQ/MLX limita el despliegue a oMLX y Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- El contexto de 1M tokens exige memoria adicional para el KV cache que puede superar la capacidad de muchos equipos.
- No se declaran idiomas soportados ni capacidades de tool calling o agentes en la informacion disponible.
- Los rechazos no se volvieron a medir sobre esta cuantizacion; los datos de rechazo y MMLU provienen del modelo base sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3e-mtp
- Modelo base no censurado: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion oQ4e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ4e-mtp
- Cuantizacion oQ3.5e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp
- Herramienta oMLX: https://github.com/jundot/omlx
