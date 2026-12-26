# mradermacher/Gaslight-24B-v1.0-GGUF

## Resumen

Gaslight-24B-v1.0-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Gaslight-24B-v1.0, publicado por el usuario mradermacher a partir del modelo base ReadyArt/Gaslight-24B-v1.0. El modelo original tiene 23.572.403.200 parametros (unos 23,6 mil millones) y esta orientado a generacion conversacional en ingles, con etiquetas que lo clasifican explicitamente como contenido NSFW, roleplay, ERP y "unaligned".

La relevancia practica de este repositorio es que permite ejecutar un modelo de ~24B en hardware de consumo mediante cuantizaciones que van desde 9,0 GB (Q2_K) hasta 25,2 GB (Q8_0), con opciones recomendadas por el autor de 13,6 GB (Q4_K_S) y 14,4 GB (Q4_K_M). El repositorio esta distribuido bajo licencia Apache 2.0 y acumula 224 descargas y 3 likes en el momento de la consulta.

La arquitectura del modelo base, la longitud de contexto, los datos de entrenamiento y los benchmarks no estan documentados en la informacion disponible, por lo que esta ficha se centra en lo verificable: parametros, cuantizaciones, licencia y advertencias de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer conversacional; no se detalla en la model card) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers |

## Arquitectura y entrenamiento

No hay informacion en la documentacion disponible sobre la arquitectura concreta del modelo base ReadyArt/Gaslight-24B-v1.0 (tipo de atencion, numero de capas, dimensiones, estrategia de entrenamiento o datos utilizados). Por los metadatos del Hub se confirma que se trata de un modelo con 23.572.403.200 parametros y que el repositorio cuantizado se procesa con la libreria transformers antes de convertir a GGUF.

Las cuantizaciones siguen el esquema estandar de llama.cpp: cuantizaciones estaticas (K-quants) generadas a partir de los tensores del modelo original. El autor indica ademas que dispone de variantes con imatrix (ponderadas) en un repositorio separado (Gaslight-24B-v1.0-i1-GGUF), que suelen ofrecer mejor calidad que las cuantizaciones estaticas del mismo tamano. No se documentan tecnicas de entrenamiento como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de roleplay y personajes.
- Contenido explicito y NSFW, segun las etiquetas declaradas por el autor (nsfw, explicit, ERP).
- Comportamiento marcado como "unaligned" y "dangerous" en las etiquetas del repositorio, lo que implica ausencia de alineacion de seguridad estandar.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio) ni idiomas distintos del ingles.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Roleplay conversacional offline: el modelo puede ejecutarse localmente con llama.cpp u Ollama en una GPU de consumo usando Q4_K_M (14,4 GB), manteniendo personajes consistentes en dialogos de varios turnos sin depender de servicios en la nube.
- Investigacion sobre alineacion y jailbreaks: las etiquetas "unaligned" y "dangerous" lo hacen util como objeto de estudio para evaluar comportamientos no alineados en un entorno controlado y aislado.
- Generacion de narrativa interactiva: escritura asistida de ficcion adulta en ingles, con control total sobre el contenido y sin filtros corporativos, siempre que el usuario asuma la responsabilidad legal y etica.
- Experimentos de fine-tuning y destilacion: al estar bajo Apache 2.0 y en formato abierto, sirve como base para ajustes posteriores en dominios conversacionales especificos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite medir el impacto de la compresion en la calidad de generacion en un modelo de ~24B.
- Despliegue en entornos air-gapped: la disponibilidad de GGUF permite integrar el modelo en sistemas sin conexion a internet para pruebas de dialogo o simulacion de personajes.
- Benchmarking de hardware: con tamanos de 9,0 a 25,2 GB, es un caso de prueba comodo para medir throughput de llama.cpp en distintas GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): desde ~9,0 GB con Q2_K hasta ~25,2 GB con Q8_0. Los quants recomendados por el autor, Q4_K_S (13,6 GB) y Q4_K_M (14,4 GB), necesitan aproximadamente 14-16 GB de VRAM contando cache KV y overhead.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0; RTX 3090 (24 GB) equivalente; RTX 4080 (16 GB) para Q4_K_M con contexto moderado; GPUs de 12-16 GB para Q3_K_L o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con Q3_K_M (11,6 GB) o Q2_K (9,0 GB), con calidad reducida; en RTX 4090 24 GB con Q6_K (19,4 GB) o Q8_0 (25,2 GB, al limite).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF (el repositorio incluye la etiqueta endpoints_compatible). No se recomienda vLLM para GGUF de este tipo sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gaslight-24B-v1.0-GGUF (este) | ~23,6B | no disponible | Apache 2.0 | GGUF | 11 cuantizaciones, etiquetado NSFW/unaligned, solo ingles |
| ReadyArt/Gaslight-24B-v1.0 | ~23,6B | no disponible | Apache 2.0 | safetensors (transformers) | Modelo base sin cuantizar del que deriva este repo |
| mradermacher/Gaslight-24B-v1.0-i1-GGUF | ~23,6B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas, mejor calidad por bit |
| Mistral-Small / Mistral 24B (referencia) | ~24B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamano similar; no orientada a roleplay NSFW |

La comparacion con modelos generalistas de ~24B no puede ser cuantitativa por falta de benchmarks del modelo evaluado. No se dispone de datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Contenido explicito y NSFW: el modelo esta etiquetado explicitamente como nsfw, explicit, ERP y not-for-all-audiences; no debe integrarse en productos accesibles a menores ni en entornos corporativos sin politicas claras.
- Etiquetas "unaligned" y "dangerous": sugiere ausencia de alineacion de seguridad estandar. Riesgo elevado de generar contenido danino, sesgado o manipulatorio, especialmente en tareas sensibles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en un modelo conversacional sin benchmarks, la fiabilidad factual es desconocida.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta verificado y puede degradarse notablemente.
- Contexto: longitud de contexto no documentada; los casos de uso deben asumir ventanas moderadas hasta que se verifique en el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor etiqueta el modelo como peligroso; el cumplimiento legal no exime de la responsabilidad sobre el contenido generado.
- Cuantizaciones de baja calidad: Q2_K, Q3_K_S, Q3_K_M y Q3_K_L tienen perdida de calidad documentada por el propio autor ("lower quality" en Q3_K_M); no se recomiendan para produccion.
- Repositorio sin documentacion tecnica: no hay informacion sobre arquitectura, entrenamiento ni evaluaciones, lo que limita la evaluacion rigurosa del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gaslight-24B-v1.0-GGUF
- Repositorio con cuantizaciones imatrix: https://huggingface.co/mradermacher/Gaslight-24B-v1.0-i1-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Gaslight-24B-v1.0
- Pagina de resumen del autor: https://hf.tst.eu/model#Gaslight-24B-v1.0-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
