# mradermacher/Euphoria-27B-Base-GGUF

## Resumen

Euphoria-27B-Base-GGUF es la version cuantizada en formato GGUF del modelo base Euphoria-27B-Base, publicado por el usuario mradermacher a partir del modelo original de ProjectEuphoria. Se trata de un modelo de lenguaje de aproximadamente 26.900 millones de parametros orientado a escritura creativa y sometido a un proceso de continued pretraining sobre el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M. El modelo esta etiquetado como base, es decir, no es un modelo instruido ni afinado con tecnicas de alineamiento como RLHF o DPO, lo que condiciona tanto su uso como su evaluacion.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K hasta Q8_0, ademas de variantes IQ4_XS y ficheros mmproj multimodales), lo que permite ejecutarlo en hardware de consumo con llama.cpp y herramientas derivadas, algo imposible con los pesos completos en precision original. El repositorio ocupa 189,8 GB e incluye 12 ficheros de cuantizacion mas dos suplementos multimodales. La informacion disponible sobre arquitectura interna, contexto, licencia y datos de entrenamiento del modelo base es muy limitada, por lo que varios campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el ecosistema transformers/GGUF; detalles no publicados) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en formato transformers |
| Tamano del repo | 189,8 GB |
| Modelo base | ProjectEuphoria/Euphoria-27B-Base |
| Dataset de entrenamiento | ProjectEuphoria/Euphoria-Writing-Corpus-70M |
| Libreria | transformers (etiqueta), GGUF |
| Descargas / likes | 1.719 descargas / 0 likes |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base. Por los metadatos del Hub se sabe que el modelo tiene 26.895.998.464 parametros y que se distribuye originalmente como modelo transformers, lo que sugiere una arquitectura transformer estandar, aunque no se confirma si emplea atencion completa, atencion lineal u otras variantes. Tampoco se detallan el numero de capas, la dimension oculta ni el vocabulario.

En cuanto al entrenamiento, la unica informacion disponible es que el modelo fue sometido a continued pretraining sobre el dataset ProjectEuphoria/Euphoria-Writing-Corpus-70M, orientado a escritura creativa, y que la etiqueta creative-writing aparece explicitamente en los metadatos. No se especifica el numero de tokens totales vistos, la composicion del corpus, ni si hubo fases de ajuste fino supervisado, RLHF o DPO. Al tratarse de un modelo etiquetado como base, es esperable que no haya recibido alineamiento conversacional, aunque esto no se afirma de forma explicita en la informacion disponible. La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), que produce cuantizaciones estaticas K-quants e IQ-quants; existe ademas una version con cuantizaciones ponderadas/imatrix en mradermacher/Euphoria-27B-Base-i1-GGUF.

## Capacidades

- Generacion de texto en ingles, con especializacion declarada en escritura creativa (creative-writing) gracias al continued pretraining sobre Euphoria-Writing-Corpus-70M.
- Modelo base: completa y continua texto, pero no esta disenado para seguir instrucciones de forma fiable sin tecnicas adicionales de prompting o ajuste.
- Capacidad multimodal potencial: el repositorio incluye dos ficheros mmproj (mmproj-f16 y mmproj-Q8_0), lo que indica soporte de entrada multimodal (tipicamente vision) en el modelo base, aunque no se detallan las capacidades exactas.
- Soporte de tool calling / function calling: no disponible; al ser un modelo base no se documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun el campo language.
- Modo thinking: no disponible.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face, aunque no se detalla.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo ha sido entrenado de forma continuada sobre un corpus de escritura creativa, por lo que es adecuado para completar relatos, dialogos y descripciones con un estilo literario coherente, siempre que se le proporcione un contexto de prompting cuidadoso.
- Asistencia a escritores en tareas de continuacion: dado su caracter de modelo base, puede usarse para generar alternativas de parrafos o escenas a partir de un fragmento previo, evaluando y seleccionando manualmente las salidas.
- Experimentacion en investigacion sobre continued pretraining: el modelo y su corpus asociado (Euphoria-Writing-Corpus-70M) sirven como caso de estudio para analizar como el preentrenamiento continuado en un dominio concreto (escritura) afecta a las capacidades generales del modelo.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (15,7 GB) y Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) mediante llama.cpp u Ollama, algo inviable con los pesos completos.
- Servido en produccion con vLLM o TGI: las cuantizaciones de mayor calidad (Q6_K de 22,2 GB, Q8_0 de 28,7 GB) permiten desplegar el modelo en GPUs de centro de datos (A100 40/80 GB, H100) para tareas de generacion de texto a mayor throughput.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 cuantizaciones distintas mas dos mmproj, lo que facilita estudios de compromiso entre calidad (perplejidad) y tamano, con graficos de referencia incluidos en la model card.
- Prototipado de aplicaciones multimodales: los ficheros mmproj permiten probar entrada de imagenes junto con texto en entornos llama.cpp, aunque sin garantias de calidad al no estar documentadas las capacidades del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto): Q2_K ~11,2 GB; Q3_K_S ~12,2 GB; Q3_K_M ~13,6 GB; Q3_K_L ~14,9 GB; IQ4_XS ~15,6 GB; Q4_K_S ~15,7 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,8 GB; Q5_K_M ~19,5 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB. A estos valores hay que sumar el overhead de la ventana de contexto (KV cache), no cuantificado en las cifras anteriores.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q6_K y Q8_0 se recomienda A100 40 GB, A100 80 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones Q2_K a Q5_K_M (con contexto moderado); las cuantizaciones Q6_K y Q8_0 requieren mas de 24 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para las cuantizaciones de mayor tamano en servidor, vLLM o TGI si el soporte GGUF del backend lo permite (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Euphoria-27B-Base-GGUF | ~26,9 B | no disponible | no disponible | GGUF | Base, continued pretraining en escritura creativa; solo ingles |
| Modelo base original ProjectEuphoria/Euphoria-27B-Base | ~26,9 B | no disponible | no disponible | transformers | Pesos sin cuantizar; origen de esta version |
| mradermacher/Euphoria-27B-Base-i1-GGUF | ~26,9 B | no disponible | no disponible | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix del mismo modelo |
| Alternativas de ~27B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados de modelos comparables en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria; los unicos modelos directamente comparables son las otras distribuciones del mismo modelo base.

## Limitaciones y advertencias

- Modelo base sin alineamiento: al no ser un modelo instruido, no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o repetitivas sin un prompting cuidadoso; no es adecuado para uso conversacional directo en produccion.
- Solo ingles: el campo language indica exclusivamente en, por lo que el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Licencia no disponible: no se ha publicado la licencia en la informacion proporcionada, lo que impide confirmar si el uso comercial esta permitido; es imprescindible consultar la model card del modelo base antes de cualquier uso en produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje sin alineamiento, puede generar contenido factualmente incorrecto; su especializacion en escritura creativa agrava este riesgo en tareas factuales.
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- Capacidades multimodales sin documentar: la presencia de ficheros mmproj sugiere soporte multimodal, pero no hay documentacion sobre que modalidades ni con que calidad.
- Cuantizaciones de baja precision: Q2_K y Q3_K_* degradan notablemente la calidad (la propia model card marca Q3_K_M como "lower quality"); para produccion se recomienda Q4_K_M o superior.
- Overhead de contexto: las cifras de VRAM de la tabla de cuantizaciones no incluyen la KV cache; con contextos largos el consumo real puede superar ampliamente el tamano del fichero GGUF.
- Repositorio muy grande: 189,8 GB en total; descargar el repo completo no es necesario, basta con seleccionar el fichero GGUF deseado.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Euphoria-27B-Base-GGUF
- Modelo base original: https://huggingface.co/ProjectEuphoria/Euphoria-27B-Base
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Euphoria-27B-Base-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Pagina de vision general del autor para este modelo: https://hf.tst.eu/model#Euphoria-27B-Base-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
