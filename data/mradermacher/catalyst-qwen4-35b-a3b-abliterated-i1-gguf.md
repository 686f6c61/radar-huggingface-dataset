# mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF

## Resumen

Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF es una coleccion de cuantizaciones GGUF, generadas con imatrix y pesos ponderados por mradermacher, del modelo Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated. Se trata de un modelo MoE (mezcla de expertos) de la familia Qwen4 con 35 000 millones de parametros nominales y 3 000 millones activos por token, segun la nomenclatura A3B, y con los metadatos del Hub indicando 56.376.690.560 parametros totales en los pesos completos. El autor lo etiqueta como abliterated y uncensored, es decir, con las direcciones de rechazo eliminadas mediante tecnicas de abliteracion, y lo orienta a casos de ciberseguridad y conversacion general.

El interes practico de este repositorio es que ofrece el modelo en un rango amplio de niveles de cuantizacion, desde i1-IQ1_S (20,1 GB) hasta i1-Q5_K_M (41,6 GB), lo que permite desplegar un MoE de esta escala en hardware de consumo de gama alta y en servidores con una sola GPU. La arquitectura dispersa reduce el coste de inferencia respecto a un denso de parametros totales equivalentes, porque solo se activa una fraccion pequena de los expertos en cada token.

El modelo se publica bajo licencia Apache 2.0, en formato GGUF y safetensors, con la libreria transformers en los metadatos. La model card indica que es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizaciones estaticas. El repositorio acumula 5238 descargas y fue creado el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe, moe); detalles de capas, numero de expertos y mecanismo de atencion no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun el nombre |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M; tambien se listan variantes estaticas en el repo companion |
| Idiomas soportados | Ingles (tag en); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado) y safetensors en el modelo base; repo de 687,6 GB con todos los ficheros |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4, segun los tags qwen4_moe y moe de la model card. La nomenclatura 35B-A3B indica aproximadamente 35 000 millones de parametros totales y 3 000 millones activos por token, con los metadatos del Hub reportando 56,37 mil millones en el checkpoint completo. Este patron disperso hace que el coste de computo por token se acerque al de un modelo denso de 3B mientras la capacidad parametrica almacenada es mucho mayor.

Sobre el entrenamiento no hay informacion en la tarjeta: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o entrenamiento por refuerzo. La unica informacion relevante sobre el proceso es que el checkpoint ha sido objeto de abliteration, una tecnica que identifica y sustrae las direcciones de activacion asociadas al rechazo, lo que elimina total o parcialmente las negativas del modelo ante peticiones sensibles. El repositorio de mradermacher aplica cuantizacion i1 con ficheros imatrix generados a partir del modelo base, orientada a preservar la calidad en cuantizaciones de baja precision.

La model card indica que el modelo es multimodal de vision, con ficheros mmproj disponibles en el repositorio de cuantizaciones estaticas. No se detalla la arquitectura del codificador visual ni la resolucion de entrada.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas de chat y modo conversacional segun los tags de la tarjeta.
- Capacidad multimodal de vision segun la model card (requiere el fichero mmproj del repo estatico para el proyector visual en llama.cpp).
- Comportamiento uncensored y abliterated: reduce el rechazo en dominios sensibles, lo que la tarjeta vincula explicitamente con ciberseguridad.
- Arquitectura MoE con activacion dispersa: 3B activos sobre 35B nominales, lo que da mas capacidad parametrica almacenada a coste de inferencia reducido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; no disponible informacion sobre otros idiomas.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad ofensiva y auditoria de codigo: el checkpoint esta marcado como cybersecurity y abliterated, por lo que responde a peticiones sobre tecnicas, payloads y analisis de vulnerabilidades que un modelo alineado rechazaria. Se usa como asistente local en laboratorios de pentesting aislados.
- Evaluacion de robustez y red teaming de modelos: como modelo con los filtros de rechazo eliminados sirve de referencia para medir la eficacia de guardrails y clasificadores de contenido en un pipeline de seguridad.
- Inferencia local en estaciones de trabajo de gama alta: las cuantizaciones i1-Q4_K_M (36,7 GB) e i1-Q4_K_S (35,3 GB) caben en GPU de 48 GB y permiten ejecutar un MoE de 56B en una sola maquina con llama.cpp o LM Studio, sin depender de la nube.
- Servicio de chat en ingles con privacidad de datos: al ejecutarse en hardware propio con GGUF, los prompts no salen de la infraestructura, lo que encaja en casos con datos sensibles que no pueden enviarse a APIs externas.
- Investigacion sobre cuantizacion de MoE: el repositorio publica 22 variantes de cuantizacion con imatrix, lo que permite comparar perdida de calidad frente a tamano en un rango de 20,1 GB a 41,6 GB y validar tecnicas de cuantizacion sobre arquitecturas dispersas.
- Analisis de imagenes con el proyector visual: la model card indica que es un modelo de vision; con el mmproj correspondiente del repo estatico se pueden procesar imagenes junto con texto en tareas de descripcion y extraccion de informacion.
- Generacion de texto en entornos con VRAM limitada: con cuantizaciones IQ2 o Q3 (22-31 GB) es viable usar el modelo en GPUs de 24 GB mediante offload parcial de capas, sacrificando calidad para mantener el modelo en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, orientativa segun el tamano del fichero GGUF mas el contexto en KV cache:
  - i1-IQ1_S (20,1 GB) e i1-IQ1_M (20,9 GB): utiles sobre todo con offload parcial en GPUs de 24 GB.
  - i1-IQ2_XXS a i1-IQ2_M (22,2-24,4 GB): ajustan al limite en RTX 3090/4090 de 24 GB con contexto corto.
  - i1-Q3_K_S a i1-IQ3_M (27,9-28,2 GB): requieren 32 GB o mas, o particion con offload.
  - i1-IQ4_XS (31,6 GB) e i1-Q4_0 (32,7 GB): entorno típico de RTX A6000 de 48 GB o dos GPU de 24 GB.
  - i1-Q4_K_S (35,3 GB) e i1-Q4_K_M (36,7 GB): recomendados por el autor; encajan en GPU de 48 GB y, con offload, en dos de 24 GB.
  - i1-Q5_K_S (40,8 GB) e i1-Q5_K_M (41,6 GB): requieren 48 GB dedicados o mas.
- GPU recomendadas: una RTX 4090 o 3090 para las cuantizaciones mas bajas; una RTX A6000 de 48 GB o dos RTX 4090 para Q4_K_M; A100 de 80 GB o H100 para Q5 y contextos largos. El modelo activa solo 3B parametros por token, por lo que el cuello de botella es la memoria, no el computo.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ1, IQ2 e IQ3 con contexto reducido en tarjetas de 24 GB, y con holgura en la A6000 de 48 GB para los niveles Q4.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para los GGUF; vLLM y TGI si se usan los safetensors del modelo base. El repo etiqueta endpoints_compatible y llama a transformers en los metadatos del base.
- Latencia y throughput estimados: no disponible. No hay datos publicados en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye benchmarks ni datos de modelos comparables de la misma familia Qwen4. A continuacion se resume la unica comparacion documentada, entre este repo y el checkpoint base y su repo de cuantizaciones estaticas:

| Modelo | Tipo | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF | MoE 35B-A3B, GGUF cuantizado, vision | 22 variantes de 20,1 a 41,6 GB | apache-2.0 | Hugging Face, 5238 descargas |
| Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated | MoE 35B-A3B, checkpoint base en safetensors | no disponible | apache-2.0 | Hugging Face |
| mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-GGUF | Cuantizaciones estaticas, GGUF | no disponible | apache-2.0 | Hugging Face (repo companion, incluye mmproj) |
| Otros MoE densos de 30-60B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo ha sido abliterated y etiquetado como uncensored y not-for-all-audiences. Es esperable que genere contenido sensible, ofensivo o potencialmente danino que los modelos alineados rechazan; no debe exponerse directamente a usuarios sin filtros y moderacion adicionales.
- La licencia Apache 2.0 cubre el artefacto publicado, pero la eliminacion de los filtros de rechazo desplaza la responsabilidad legal y etica sobre el contenido generado al despliegue que lo utilice.
- Solo se declara ingles como idioma soportado; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- No hay informacion sobre el dataset de entrenamiento ni sobre el proceso de alineacion original, por lo que no se pueden evaluar sesgos sistematicos ni el impacto de la abliteration sobre tareas benignas.
- Riesgo de alucinacion: no disponible. No hay benchmarks publicados en la informacion proporcionada.
- La longitud de contexto no esta documentada; usar contextos largos con las cuantizaciones mas agresivas (IQ1/IQ2) multiplica el consumo de KV cache y acentua la perdida de calidad.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_*, Q2_K_S) tienen calidad muy reducida segun las propias notas del autor; no se recomiendan para produccion.
- La model card afirma que es un modelo de vision, pero la arquitectura del codificador visual y los requisitos de los ficheros mmproj no estan documentados en este repo.
- El repositorio ocupa 687,6 GB por la suma de todas las variantes; descargar el conjunto completo desde este repo es inviable en la mayoria de entornos, por lo que conviene seleccionar una sola cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF
- Guia de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
