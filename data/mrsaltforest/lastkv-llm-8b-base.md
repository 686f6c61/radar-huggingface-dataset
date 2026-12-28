# MrSaltForest/LastKV-LLM-8B-Base

## Resumen

LastKV-LLM-8B-Base es un modelo de lenguaje de 8.030.269.952 parametros desarrollado en el contexto del proyecto de investigacion LastKV ("Last Layer KV Cache is All You Need"), publicado por el usuario MrSaltForest en el Hub de Hugging Face a partir de los checkpoints de ZefanCai. El modelo resuelve el problema del coste de memoria de la cache KV en inferencia autoregresiva al proponer que solo la cache KV de la ultima capa es necesaria, lo que permite manejar ventanas de contexto mucho mas largas sin el crecimiento lineal habitual de la cache por capa.

El checkpoint publicado corresponde a la fase final de preentrenamiento continuado (paso 59.904, contexto configurado de 8.192 tokens) y existe una revision adicional con entrenamiento de contexto largo de hasta 262.144 tokens (paso 1.209). Es relevante ahora por dos motivos: la longitud de contexto objetivo (262.144 tokens) en un modelo de 8B y una arquitectura recurrente personalizada que reutiliza la cache KV, junto con la licencia MIT para los pesos. Su distribucion es muy reciente (subido el 27 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta), por lo que los datos de comunidad son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente personalizada (`custom_recurrent_marin_akv254_reusekv`, familia `CustomRecurrentMarinAKV254ReuseKVForCausalLM`) con reutilizacion de cache KV (LastKV) |
| Parametros totales | 8.030.269.952 (419 tensores) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en el checkpoint principal (`main` / `8k-step-059904`); 262.144 tokens en la revision `256k-step-001209` |
| Tipos de cuantizacion | no disponible (pesos en BF16; no se publican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (4 archivos BF16, unos 16 GB en total) |

## Arquitectura y entrenamiento

El modelo emplea una implementacion personalizada denominada `CustomRecurrentMarinAKV254ReuseKVForCausalLM`, que segun la model card y la documentacion del proyecto LastKV se basa en reutilizar la cache KV de la ultima capa en lugar de mantener una cache KV completa por capa. Esta idea ("Last Layer KV Cache is All You Need") busca reducir la huella de memoria de la cache KV y habilitar contextos largos. No se detalla en la informacion disponible el numero de capas, la dimension oculta, el tipo de atencion por capa ni si combina atencion completa con mecanismos recurrentes o hibridos.

El entrenamiento se describe en dos etapas: preentrenamiento continuado con cooldown de learning rate hasta el paso 59.904 con contexto configurado de 8.192 tokens, y entrenamiento posterior de contexto largo hasta el paso 1.209 con contexto de 262.144 tokens. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o SFT adicionales. Tampoco se documenta ninguna tecnica de decodificacion especulativa.

Un detalle relevante para la reproducibilidad: el checkpoint se distribuye como pesos consolidados en 419 tensores, sin estados de optimizador ni de dataloader, y no incluye la implementacion de inferencia, que debe obtenerse por separado. El metadato `model_max_length` del tokenizer se conserva del export de entrenamiento y puede diferir de la longitud de contexto configurada en el modelo.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Procesamiento de contexto corto (8.192 tokens) con el checkpoint principal y de contexto largo (262.144 tokens) con la revision `256k-step-001209`.
- Reutilizacion de cache KV para reducir el coste de memoria en generacion con secuencias largas (propiedad de la arquitectura, no de una capacidad funcional adicional).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (las etiquetas think no aparecen en la model card).
- Capacidades multilingues: solo ingles segun el metadato de idiomas.

## Casos de uso

- Analisis de documentos extensos: con la revision `256k-step-001209` se pueden procesar libros completos, informes anuales o expedientes legales de hasta 262.144 tokens sin truncar el contexto, lo que permite resumen y extraccion de entidades a nivel de documento.
- Generacion de codigo en repositorios de gran tamano: el contexto de 262.144 tokens permite incluir varios archivos fuente en el prompt para tareas de autocompletado o explicacion, siempre que se instale la implementacion personalizada del modelo.
- Investigacion sobre eficiencia de cache KV: el modelo sirve como referencia practica para reproducir el articulo LastKV y comparar el consumo de memoria de la cache frente a transformers con cache KV convencional.
- Experimentos de razonamiento de contexto largo: tareas de recuperacion de informacion en secuencias extremadamente largas (tipo needle in a haystack) para estudios academicos de atencion.
- Evaluacion de arquitecturas recurrentes personalizadas: al requerir `CustomRecurrentMarinAKV254ReuseKVForCausalLM`, es un candidato para integrar en frameworks de investigacion que comparen mecanismos K/V reutilizados frente a attention vanilla.
- Base para fine-tuning especifico de dominio: los pesos base en BF16 (16 GB) y la licencia MIT permiten ajuste fino en ingles para clasificacion, resumen o generacion tecnica sobre dominios especializados.
- Servicio de texto de contexto medio: con el checkpoint de 8.192 tokens es viable un endpoint de generacion textual para tareas conversacionales o de redaccion en ingles desplegado con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, HellaSwag ni ninguna otra evaluacion, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para los pesos (4 archivos safetensors de unos 16 GB totales) mas activaciones y cache KV de la ultima capa. Con contexto de 8K cabe aproximadamente en una GPU de 24 GB (RTX 4090, A10G) si el overhead de la implementacion personalizada es moderado; para 262.144 tokens el coste de activaciones y el espacio de trabajo de la implementacion sera el factor limitante.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para el contexto de 262.144 tokens y entrenamiento/ajuste fino; RTX 4090 (24 GB) o L40S (48 GB) para contexto corto con BF16.
- Cabe en consumer GPU: si, en GPU de 24 GB para el checkpoint de 8.192 tokens en BF16, sujeto a que `CustomRecurrentMarinAKV254ReuseKVForCausalLM` disponga de kernel compatible y a la memoria que consuma dicha implementacion. No se han publicado cuantizaciones GGUF ni configuraciones de menor precision.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura personalizada no incluida en la distribucion de pesos, el despliegue requiere la implementacion de referencia del proyecto LastKV.
- Latencia y throughput estimados: no disponible. No hay cifras publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| LastKV-LLM-8B-Base | 8,03 B | 8K / 262K (segun revision) | MIT | en | Arquitectura recurrente personalizada con cache KV reutilizada; sin benchmarks publicados; requiere implementacion propia |
| Recurrentes de la misma categoria (8B) | no disponible | no disponible | no disponible | no disponible | No se han facilitado modelos comparables en la informacion disponible |

No hay datos de benchmarks ni de disponibilidad de otros modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse exclusivamente en ingles, el modelo no cubre otros idiomas pese a la licencia abierta.
- Riesgo de alucinacion: no se ha evaluado de forma publicada; al ser un modelo base preentrenado (sin etapa de alineacion documentada como RLHF o DPO) el riesgo de generar contenido plausible pero incorrecto es alto.
- Limitacion de contexto: el checkpoint `main` solo esta preparado para 8.192 tokens; para utilizar 262.144 tokens hay que descargar explicitamente la revision `256k-step-001209`.
- Dependencia de codigo no distribuido: los pesos no incluyen la implementacion de inferencia `CustomRecurrentMarinAKV254ReuseKVForCausalLM`, de modo que el modelo no se carga con AutoModel estandar; sin esa implementacion no hay inferencia reproducible.
- Diferencia entre el `model_max_length` del tokenizer y la longitud de contexto del modelo: puede causar errores o truncamientos si no se configura manualmente.
- Licencia MIT: permite uso comercial con atribucion, pero no hay garantia de idoneidad ni soporte del autor; el modelo se publica con 0 descargas y 0 likes, lo que dificulta validacion por parte de la comunidad.
- Madurez y soporte: no existe documentacion tecnica adicional ni cuantizaciones comunitarias, y no se han publicado evaluaciones de seguridad, robustez ni comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MrSaltForest/LastKV-LLM-8B-Base
- Revision 8K (checkpoint principal): https://huggingface.co/ZefanCai/LastKV-LLM-8B-Base/tree/main
- Revision 256K: https://huggingface.co/ZefanCai/LastKV-LLM-8B-Base/tree/256k-step-001209
- Proyecto LastKV: https://zefan-cai.github.io/LastKV.github.io/
- Perfil del autor en Hugging Face: https://huggingface.co/MrSaltForest
