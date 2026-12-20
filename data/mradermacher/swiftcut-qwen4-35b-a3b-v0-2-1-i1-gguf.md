# mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF es una coleccion de cuantizaciones GGUF con calibracion imatrix generadas por mradermacher a partir del modelo base cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1. El modelo original es un Mixture-of-Experts (MoE) derivado de la familia Qwen4, con aproximadamente 56.400 millones de parametros totales en pesos completos segun los metadatos del Hub y una nomenclatura que indica 35B de parametros con 3B activos por token. La variante "SwiftCut" y las etiquetas "weight-editing" y "research" apuntan a un modelo experimental obtenido mediante edicion de pesos sobre una base Qwen4, no a un entrenamiento desde cero.

El interes practico de esta publicacion es que pone a disposicion del publico cuantizaciones GGUF listas para usar en llama.cpp y derivados (Ollama, LM Studio, etc.), con un rango muy amplio de niveles de compresion: desde IQ1_S de 20,1 GB hasta Q6_K de 51,8 GB. La cuantizacion imatrix (i1) suele ofrecer mejor calidad por bit que las cuantizaciones estaticas equivalentes, lo que resulta relevante para un MoE de este tamano que, de otro modo, exigiria hardware de gama alta para ejecutarse en precision completa.

La ficha se centra en la publicacion cuantizada, pero incluye las especificaciones del modelo base cuando estan disponibles. El repo tiene 34.570 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 y un tamano total de 687,6 GB (suma de todos los ficheros GGUF publicados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun tags del modelo base; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos Hub); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura "A3B"); no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix calibrado); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Mixture-of-Experts, segun las etiquetas del Hub ("mixture-of-experts", "qwen4"). La nomenclatura "35B-A3B" sugiere 35.000 millones de parametros totales y 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, lo que podria incluir embeddings, cabezas de salida u otros tensores no contabilizados en la nomenclatura comercial. No hay informacion publicada sobre el numero de expertos, el numero de expertos activos por token, la dimension del modelo ni la atencion utilizada.

El modelo base esta etiquetado como "weight-editing" y "research", lo que indica que SwiftCut-Qwen4 se ha obtenido mediante tecnicas de edicion de pesos sobre una base Qwen4, no mediante un entrenamiento completo. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF, DPO o instruccion tuning. La publicacion de mradermacher anade cuantizacion imatrix (calibracion con un dataset de calibracion para minimizar la perdida de calidad), que no modifica el modelo sino su representacion comprimida.

## Capacidades

- Generacion de texto conversacional en ingles ("conversational" en los tags del Hub).
- Razonamiento y respuesta a instrucciones: el pipeline no esta declarado, pero los tags incluyen "conversational" y el modelo base es de la familia Qwen4, orientada a instrucciones.
- Capacidad multimodal probable: la model card indica explicitamente "This is a vision model - mmproj files (if any) will be in the static repository", por lo que el modelo base podria incluir vision; los ficheros mmproj no estan en este repo i1.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Capacidades especiales: no se documentan modos de pensamiento, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Experimentacion en investigacion sobre edicion de pesos: el modelo esta etiquetado como "research" y "weight-editing"; se puede usar como referencia para comparar el efecto de distintas tecnicas de edicion sobre una base Qwen4, ejecutandolo en local con llama.cpp en cualquiera de las cuantizaciones disponibles.
- Evaluacion de cuantizaciones imatrix frente a estaticas: al existir tambien una publicacion estatica (SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF), es un caso idoneo para medir perplejidad y calidad de tareas entre i1 y quants estaticos en distintos niveles de compresion.
- Despliegue en estaciones de trabajo con GPU consumer de gran VRAM: las cuantizaciones Q4_K_M (36,7 GB) o IQ4_XS (31,6 GB) permiten ejecutar el modelo en GPUs como RTX 4090 (24 GB) solo si se usa offload parcial a CPU, o en configuraciones con dos GPUs de 24 GB; es un escenario realista para prototipos de investigacion.
- Servidores de inferencia en CPU con llama.cpp: las cuantizaciones Q2_K o IQ3_XXS (25-26 GB) permiten ejecutar el modelo en servidores con 32-64 GB de RAM, utiles para pruebas de concepto sin GPU.
- Generacion de texto en ingles para tareas conversacionales internas: gracias a su licencia Apache 2.0, se puede integrar en prototipos de asistentes conversacionales en ingles sin restricciones de uso comercial, siempre que se acepte el caracter experimental del modelo.
- Analisis de imagenes (si se confirma la capacidad de vision): la model card menciona que es un modelo de vision y que los mmproj estan en el repo estatico; en ese caso podria usarse para tareas de descripcion de imagenes o VQA en ingles, aunque no hay documentacion de rendimiento al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. IQ1_S ~20,1 GB; IQ2_M ~24,4 GB; IQ3_M ~28,2 GB; IQ4_XS ~31,6 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB. A estos valores hay que anadir el contexto KV cache y overhead de runtime.
- GPU recomendadas: para Q4_K_M o superiores, GPUs de 48 GB o mas (A6000, L40S, A100 80 GB, H100) para carga completa. Para cuantizaciones IQ3 o menores, configuraciones de 2x RTX 4090 (48 GB) o RTX 4090 con offload parcial a CPU.
- Cabe en consumer GPU: si, en cuantizaciones IQ1/IQ2/IQ3 con offload parcial en RTX 4090 (24 GB) o en configuraciones multi-GPU consumer; carga completa en una sola consumer solo con cuantizaciones IQ1/IQ2 muy agresivas y contexto corto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, koboldcpp y servidores compatibles con GGUF. vLLM y TGI no consumen GGUF directamente, por lo que requeririan el modelo base en formato transformers.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B activos segun nomenclatura, el throughput por token podria ser relativamente alto en comparacion con un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF | 56,4B totales (metadatos), 3B activos segun nombre | No disponible | Apache 2.0 | GGUF imatrix | Esta publicacion; cuantizaciones i1 |
| SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF | Igual que el base | No disponible | Apache 2.0 | GGUF estatico | Misma familia, quants estaticos |
| cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1 | 56,4B totales | No disponible | Apache 2.0 | transformers | Modelo base sin cuantizar |
| Qwen4 base (familia) | No disponible | No disponible | No disponible | No disponible | Referencia de origen; sin datos concretos en la informacion |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental: las etiquetas "research" y "weight-editing" indican que no es un modelo de produccion validado; su calidad puede degradarse respecto al Qwen4 original.
- Solo ingles: la model card declara exclusivamente "en"; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion; al ser un modelo editado, el riesgo puede ser mayor que en el base.
- Cuantizaciones muy agresivas (IQ1, IQ2, Q2_K) tienen perdida de calidad significativa; la propia model card las etiqueta como "for the desperate" o "very low quality". No se recomiendan para produccion.
- Los ficheros mmproj (necesarios para vision) no estan en este repo i1, sino en el repo estatico; si se requiere vision, hay que descargarlos de alli.
- Contexto maximo no documentado: no se puede planificar el uso en tareas de contexto largo sin verificar la configuracion del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la falta de benchmarks desaconsejan su uso en produccion sin evaluacion previa.
- El tamano del repo (687,6 GB) implica que descargar el conjunto completo es costoso; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (esta publicacion): https://huggingface.co/mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF
- Modelo base: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgra
