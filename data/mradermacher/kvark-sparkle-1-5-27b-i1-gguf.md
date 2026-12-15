# mradermacher/Kvark-Sparkle-1.5-27B-i1-GGUF

## Resumen

Kvark-Sparkle-1.5-27B-i1-GGUF es la version cuantizada en formato GGUF del modelo Egzakta/Kvark-Sparkle-1.5-27B, publicada por mradermacher. Se trata de un modelo de 27.320.697.856 parametros (27,3B) orientado a razonamiento eficiente, agentes de codigo y RAG agentico, con soporte destacado para lenguas balcanicas (serbio, croata, bosnio, bulgaro, esloveno y macedonio) ademas de ingles. La cuantizacion utiliza el metodo imatrix (i1) de mradermacher, que genera un fichero de importancia para producir cuantizaciones de mejor calidad a igual tamano.

El modelo base parece derivado de la familia Qwen (la etiqueta "qwen3.8" aparece en los metadatos) e incorpora tecnicas de decodificacion especulativa mediante MTP (multi-token prediction), segun las etiquetas declaradas. La model card indica que es un modelo de vision, por lo que los ficheros mmproj correspondientes se encuentran en el repositorio estatico hermano. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones relevantes.

Este repositorio es relevante porque ofrece versiones cuantizadas desde 8,3 GB (i1-IQ1_S) hasta 22,7 GB (i1-Q6_K), lo que permite ejecutar un modelo de 27B en GPUs de consumo con 24 GB de VRAM usando cuantizaciones Q4 o Q5, manteniendo un equilibrio razonable entre calidad y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen, segun etiqueta "qwen3.8"); no se detalla en la informacion disponible |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_M, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_0, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, sr, hr, bs, bg, sl, mk |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion imatrix i1); el modelo base esta en formato Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de las etiquetas declaradas: transformer de la familia Qwen (etiqueta "qwen3.8"), con soporte de razonamiento eficiente ("efficient-reasoning"), MTP (multi-token prediction) y capacidades de vision. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion empleado por mradermacher es el metodo i1 con fichero imatrix, que calcula la importancia de cada tensor para asignar mas bits a los pesos mas sensibles. Esto produce cuantizaciones de calidad superior a las estaticas a igual tamano de fichero. El repositorio incluye tambien el fichero imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. La model card advierte que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico hermano.

## Capacidades

- Generacion de texto conversacional y razonamiento (etiquetas think segun la model card).
- Razonamiento eficiente ("efficient-reasoning") orientado a reducir la verbosidad del proceso de pensamiento.
- Agentes de codigo ("coding-agents") y RAG agentico ("agentic-rag").
- Capacidades de vision (modelo multimodal; ficheros mmproj en el repositorio estatico).
- Soporte multilingue: ingles y seis lenguas balcanicas (serbio, croata, bosnio, bulgaro, esloveno y macedonio).
- Decodificacion especulativa mediante MTP (multi-token prediction).
- Compatible con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Atencion al cliente en lenguas balcanicas: el modelo cubre serbio, croata, bosnio, bulgaro, esloveno y macedonio, lo que permite desplegar un asistente multilingue unico para la region en lugar de modelos separados por idioma.
- Agentes de codigo en pipelines de CI/CD: las etiquetas "coding-agents" y "agentic-rag" indican que el modelo esta disenado para tareas de generacion y revision de codigo con acceso a herramientas y contexto recuperado.
- RAG agentico sobre documentacion corporativa: el modelo puede orquestar busquedas iterativas y razonamiento multi-paso sobre los documentos recuperados, con la ventaja de que la cuantizacion Q4_K_M (17,3 GB) cabe en una RTX 4090.
- Analisis de documentos con imagenes: al ser un modelo de vision, puede procesar capturas, diagramas o documentos escaneados combinados con texto, usando los ficheros mmproj del repositorio estatico.
- Razonamiento con modo de pensamiento controlado: las etiquetas think permiten activar o desactivar el razonamiento extenso segun la tarea, util para equilibrar latencia y precision.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ3_S (13,2 GB) o Q4_K_S (16,0 GB) permiten ejecutar el modelo en GPUs de 16-24 GB, algo inviable con los pesos completos.
- Generacion de codigo asistida en local: con llama.cpp u Ollama y una cuantizacion Q5_K_M (19,9 GB), se puede usar como copiloto de codigo sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~8,3 GB (i1-IQ1_S) hasta ~22,7 GB (i1-Q6_K); la recomendada i1-Q4_K_M ocupa 17,3 GB y la i1-Q5_K_M 19,9 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M o Q6_K; RTX 4080/4070 Ti (16 GB) para Q3_K_L o IQ4_XS; GPUs de 12-16 GB para cuantizaciones IQ3; A100/H100 para despliegues de produccion con mayor throughput y contexto.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones Q4 o Q5, y en GPUs de 16 GB con cuantizaciones Q3 o IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; el repositorio es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparativas en la informacion proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, el modelo comparte categoria (27B, licencia Apache 2.0, cuantizaciones GGUF) con otros modelos de ~27B de la familia Qwen y con cuantizaciones de modelos densos de 24-32B, pero no hay datos de rendimiento que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B-i1-GGUF | 27,3B | no disponible | apache-2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en ingles y lenguas balcanicas, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de razonamiento; las etiquetas think no eliminan el riesgo de afirmaciones incorrectas, especialmente en tareas de codigo o RAG.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte multilingue se limita a ingles y seis lenguas balcanicas, sin castellano declarado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 tienen calidad degradada (la propia model card las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. El modelo base es de vision, pero los ficheros mmproj no estan en este repositorio, sino en el estatico. El tamano del repositorio (316,2 GB) refleja todas las cuantizaciones, no una sola descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kvark-Sparkle-1.5-27B-i1-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Kvark-Sparkle-1.5-27B-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Kvark-Sparkle-1.5-27B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
