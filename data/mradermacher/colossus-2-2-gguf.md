# mradermacher/Colossus-2.2-GGUF

## Resumen

Colossus-2.2 es un modelo de lenguaje de aproximadamente 4.000 millones de parametros (4.022.468.096 en safetensors), desarrollado por KSTRLAI y publicado bajo licencia Apache 2.0. Esta ficha documenta la version cuantizada en formato GGUF realizada por mradermacher, que facilita su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo esta orientado a tareas de matematicas, fisica, generacion de codigo, razonamiento y conversacion, segun las etiquetas declaradas por el autor.

La relevancia de esta publicacion radica en que pone a disposicion un modelo de 4B en un rango amplio de cuantizaciones (desde Q2_K de 1,8 GB hasta f16 de 8,2 GB), lo que permite desplegarlo en GPUs de consumo con VRAM limitada, e incluso en CPU. Al estar bajo licencia Apache 2.0, es apto para uso comercial sin restricciones adicionales, algo poco habitual en modelos de razonamiento especializado.

No se dispone de informacion detallada sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada; esta ficha se limita a los datos verificables de la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun la libreria transformers) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base KSTRLAI/Colossus-2.2 en la documentacion disponible. Los metadatos indican que se carga mediante la libreria transformers y que el modelo original se distribuye en safetensors, lo que sugiere una arquitectura transformer convencional, pero no se confirma el tipo exacto (dense, MoE, hibrida, etc.).

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Las etiquetas del modelo (math, physics, code, chat, reasoning) indican un enfasis en dominios cientificos y tecnicos, pero no se detalla la metodologia de entrenamiento. La version GGUF aqui documentada es una conversion estatica realizada por mradermacher a partir del modelo base; existe tambien una version con cuantizacion ponderada/imatrix en el repositorio mradermacher/Colossus-2.2-i1-GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta chat).
- Razonamiento matematico y resolucion de problemas (etiqueta math).
- Razonamiento fisico y cientifico (etiqueta physics).
- Generacion y comprension de codigo (etiqueta code).
- Razonamiento general (etiqueta reasoning).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque la etiqueta reasoning sugiere capacidad de cadenas de razonamiento.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistencia en fisica y matematicas: el modelo esta etiquetado especificamente para estos dominios, por lo que puede emplearse para resolver problemas paso a paso, explicar conceptos y verificar calculos en entornos educativos o de investigacion.
- Generacion de codigo en local: con cuantizaciones Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB) puede ejecutarse en una GPU de consumo y utilizarse como asistente de programacion integrado en editores o pipelines de CI/CD sin depender de servicios en la nube.
- Chatbot de soporte tecnico en ingles: su ventana de contexto es desconocida, pero al ser un modelo de 4B puede gestionar conversaciones multi-turno en ingles para asistencia en dominios cientificos y tecnicos.
- Prototipado rapido en investigacion: gracias a su tamano reducido y a las multiples cuantizaciones, permite iterar rapidamente en experimentos de razonamiento sin requerir infraestructura dedicada.
- Despliegue en entornos con recursos limitados: las versiones Q2_K (1,8 GB) y Q3_K_S (2,0 GB) permiten ejecucion en CPU o GPUs con poca VRAM, util para demos, pruebas o entornos embebidos.
- Educacion y tutoria automatizada: puede generar explicaciones de conceptos de fisica y matematicas en ingles, adecuado para plataformas de aprendizaje que necesiten un modelo local y de licencia permisiva.
- Generacion de documentacion tecnica: su capacidad de codigo y razonamiento permite redactar documentacion de APIs o explicar fragmentos de codigo en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB (Q2_K), 2,5-2,6 GB (Q4_K_S / Q4_K_M), 3,4 GB (Q6_K), 4,4 GB (Q8_0) y 8,2 GB (f16), sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para cuantizaciones altas. Para f16 se recomienda una GPU con 10 GB o mas.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con cuantizaciones Q4 o inferiores; las versiones Q2_K y Q3_K_S pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~4B en formato GGUF, pero sin datos de rendimiento verificables la comparacion seria especulativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Colossus-2.2 (este) | 4,02B | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no se ha publicado informacion sobre sesgos; al ser un modelo entrenado probablemente con datos web, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad factual.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide garantizar su comportamiento en conversaciones o documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento del modelo base por posibles reclamaciones de terceros.
- Produccion: la ausencia de benchmarks y de documentacion tecnica detallada desaconseja su uso en produccion sin una evaluacion propia previa.
- La version GGUF es una conversion de terceros (mradermacher); la calidad puede variar segun la cuantizacion elegida. Las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Colossus-2.2-GGUF
- Modelo base: https://huggingface.co/KSTRLAI/Colossus-2.2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Colossus-2.2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Colossus-2.2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
