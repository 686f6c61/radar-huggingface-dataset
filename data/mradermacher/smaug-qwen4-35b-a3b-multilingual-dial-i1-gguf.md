# mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF es una coleccion de cuantizaciones GGUF (con ficheros imatrix) del modelo abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial, publicada por el usuario mradermacher. El modelo base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de la familia Qwen4, con 35B parametros totales y 3B parametros activos (segun la nomenclatura "35B-A3B"), afinado por Abacus.AI con el objetivo declarado de corregir la confusion de idiomas ("language-confusion") en entornos multilingues y conversacionales ("Dial").

La relevancia de esta publicacion es practica: ofrece versiones cuantizadas de baja precision (desde Q2_K hasta Q6_K, incluyendo variantes IQ) que permiten ejecutar un MoE de 35B parametros en hardware de consumo, aprovechando que solo se activan 3B parametros por token. El repositorio incluye tambien un fichero imatrix (0,5 GB) para generar cuantizaciones propias y, segun la model card, el modelo base es multimodal (vision), aunque los ficheros mmproj se distribuyen en el repositorio estatico separado.

Los metadatos del Hub indican 56.376.690.560 parametros de pesos completos, un tamano de repositorio de 89,3 GB y licencia Apache 2.0. Los idiomas declarados son ingles, aleman, japones, polaco y ruso. El modelo fue creado el 23 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4 (segun tags: qwen4, moe); detalles de capas y atencion no disponibles |
| Parametros totales | 35B (nomenclatura del modelo); 56.376.690.560 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | 3B (segun nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (variantes i1/imatrix) |
| Idiomas soportados | Ingles (en), aleman (de), japones (ja), polaco (pl), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de la familia Qwen4, con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. Los tags del repositorio indican capacidades de vision ("vision"), aunque la model card no detalla el codificador visual ni la resolucion de imagen soportada. El afinado realizado por Abacus.AI se orienta a dos problemas concretos: la confusion de idiomas en modelos multilingues ("language-confusion", "multilingual-fix") y el uso conversacional ("dial", "conversational").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion ha sido realizada por mradermacher con metodo i1 (imatrix ponderada), lo que segun la model card suele ofrecer mejor calidad que cuantizaciones estaticas de tamano similar.

## Capacidades

- Generacion de texto conversacional en cinco idiomas (en, de, ja, pl, ru), con un afinado especifico para mitigar la mezcla de idiomas en respuestas multilingues.
- Razonamiento y generacion de codigo: capacidades inferidas de la familia Qwen4, no verificadas en la informacion disponible.
- Capacidades de vision: el modelo esta etiquetado como modelo de vision; los ficheros mmproj necesarios para el proyector multimodal se encuentran en el repositorio estatico (Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: declaradas para en, de, ja, pl y ru; el castellano no figura entre los idiomas soportados.
- Modo de razonamiento extendido ("thinking"): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue en Europa del Este y Asia: el afinado "Multilingual-Dial" reduce la confusion de idiomas, por lo que el modelo es adecuado para conversaciones multi-turno en aleman, polaco, ruso y japones sin que las respuestas deriven a otro idioma. La ventana de contexto no esta documentada, por lo que habria que validarla antes de desplegar.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) e IQ3_M (28,2 GB) permiten ejecutar el MoE en una GPU de 48 GB o en configuraciones multi-GPU de consumo, aprovechando que solo se activan 3B parametros por token para obtener un throughput alto.
- Traduccion y localizacion asistida: el modelo puede usarse para traducir contenido entre los cinco idiomas soportados y el ingles, con especial utilidad en pares de idiomas poco cubiertos como polaco-ruso o aleman-japones.
- Procesamiento de documentos con imagenes: al ser un modelo de vision (con mmproj del repositorio estatico), puede emplearse para extraer informacion de capturas, formularios o documentos escaneados en los idiomas soportados.
- Generacion de codigo en pipelines internos: si se confirman las capacidades de codigo de la familia Qwen4, el modelo puede integrarse en asistentes de desarrollo para autocompletado y revision de codigo en equipos multilingues.
- Prototipado de agentes conversacionales: el formato GGUF es compatible con llama.cpp y Ollama, lo que facilita pruebas locales de asistentes conversacionales antes de pasar a un despliegue en servidor con vLLM o TGI (si el modelo base lo soporta).
- Investigacion sobre confusion de idiomas: el modelo sirve como referencia para estudiar tecnicas de mitigacion de mezcla de idiomas en MoE multilingues, comparando su comportamiento con el modelo base sin afinar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF):
  - i1-Q2_K: 25,7 GB
  - i1-IQ3_M: 28,2 GB
  - i1-Q4_K_S: 35,3 GB (recomendada por el autor como optima en relacion tamano/velocidad/calidad)
  - Otras cuantizaciones del listado (IQ2, Q3, Q4_K_M, Q5, Q6_K) no tienen tamano publicado en la model card; el repositorio completo ocupa 89,3 GB.
- GPU recomendadas: no disponibles de forma explicita. Por tamano de pesos, las cuantizaciones Q2/Q3 caben en una GPU de 32-48 GB (A6000, L40S, A100 40GB); las Q4_K_S requieren al menos 48 GB (A6000, L40S, A100 80GB, H100) o reparto entre dos GPU de 24 GB.
- GPU de consumo: las cuantizaciones Q2_K (25,7 GB) e IQ3_M (28,2 GB) pueden caber en una RTX 4090 de 24 GB solo con offload parcial de capas a CPU; no caben completas en 24 GB. En configuracion dual-GPU (2x RTX 4090) caben las Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base (transformers) puede servirse con vLLM o TGI si la arquitectura Qwen4 MoE esta soportada por esas herramientas (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B parametros activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de contexto del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Las alternativas de la misma categoria (MoE de ~30-35B totales con ~3B activos, multilingues, licencia permisiva) no estan identificadas en la informacion proporcionada.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Multilingual-Dial (i1-GGUF) | 35B / 3B | no disponible | Apache 2.0 | GGUF (i1/imatrix) y transformers (base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. Al estar afinado sobre datos multilingues de cinco idiomas, es previsible un sesgo hacia el ingles y los idiomas europeos/asiaticos cubiertos, con menor calidad en otros.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. El castellano no figura entre los idiomas declarados (en, de, ja, pl, ru), por lo que su uso en espanol no esta garantizado y podria degradar la calidad o provocar mezcla de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene verificar que la licencia del modelo base (abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial) sea compatible, ya que el repositorio declara Apache 2.0 pero no se detalla la licencia del afinado original.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; los ficheros mmproj para vision estan en un repositorio separado (el estatico), por lo que un despliegue multimodal requiere descargar ambos; las cuantizaciones de baja precision (Q2, IQ2) degradan la calidad y el autor recomienda IQ3_XXS sobre Q2_K; no hay datos de latencia ni de soporte en vLLM/TGI para la arquitectura Qwen4 MoE.
- La model card no documenta el pipeline de inferencia ni la plantilla de chat, lo que puede requerir consultar la model card del modelo base.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1/imatrix): https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj para vision): https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial
- Pagina de descargas del autor: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
