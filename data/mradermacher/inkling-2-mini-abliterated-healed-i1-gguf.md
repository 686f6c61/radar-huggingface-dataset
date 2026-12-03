# mradermacher/Inkling-2-Mini-Abliterated-Healed-i1-GGUF

## Resumen

Inkling-2-Mini-Abliterated-Healed-i1-GGUF es una coleccion de cuantizaciones GGUF con calibracion por imatrix del modelo derrickNg1412/Inkling-2-Mini-Abliterated-Healed, publicada por mradermacher. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de aproximadamente 26.070 millones de parametros totales, derivado de la familia Inkling-2-Mini y sometido a un proceso de "abliteration" (eliminacion de las capas de rechazo) seguido de un "healing" mediante DPO (kl-healed) para recuperar coherencia tras el borrado de direcciones de rechazo. Incorpora ademas capacidades multimodales (vision) segun la model card.

El interes de esta publicacion es practico: ofrece el modelo en un espectro amplio de cuantizaciones GGUF (desde i1-IQ1_S de 8,7 GB hasta i1-Q5_K_M de 20,0 GB), lo que permite ejecutarlo en hardware de consumo y en entornos de inferencia local con llama.cpp u Ollama. Las cuantizaciones i1 emplean un fichero imatrix generado especificamente para este modelo, lo que en teoria mejora la relacion calidad/tamano frente a las cuantizaciones estaticas equivalentes (disponibles en el repositorio hermano del mismo autor).

Es relevante para desarrolladores que necesitan un modelo conversacional sin filtros de rechazo, de tamano medio (26B totales, MoE) y con soporte multimodal, ejecutable localmente y bajo licencia Apache 2.0. Conviene senalar que la ficha del modelo base no publica datos de arquitectura detallados, contexto ni benchmarks, por lo que varias especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tags del modelo base; detalles de capas no disponibles |
| Parametros totales | 26.070.385.152 (aprox. 26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M; estaticas (Q2_K a Q6_K, IQ1_M a IQ4_XS, Q4_0, Q4_1) en repositorio separado |
| Idiomas soportados | en (ingles; no se declaran otros idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |
| Tamano del repositorio | 311,6 GB (incluye todas las cuantizaciones) |
| Fichero imatrix | 0,2 GB (para generar cuantizaciones propias) |
| Soporte multimodal | Si (vision; ficheros mmproj en el repositorio estatico) |
| Compatibilidad de endpoints | endpoints_compatible |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts (tag `moe`), con 26.070 millones de parametros totales. El sufijo `inkling2_loop` en los tags sugiere un esquema de iteracion o bucle propio de la familia Inkling-2, aunque no se detalla su funcionamiento en la informacion disponible. El modelo incorpora un componente multimodal (tag `multimodal`) con soporte de vision, cuyos ficheros de proyeccion (mmproj) se distribuyen en el repositorio de cuantizaciones estaticas, no en este.

El proceso de entrenamiento del modelo base combina dos etapas documentadas en los tags: "abliterated", que elimina las direcciones de activacion asociadas al rechazo de peticiones, y "kl-healed" con DPO, que aplica optimizacion por preferencias con una penalizacion KL para reparar la degradacion de coherencia causada por la abliteracion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la innovacion tecnica concreta del bucle `inkling2_loop`. Las cuantizaciones i1 de esta publicacion se generaron con un fichero imatrix especifico del modelo (0,2 GB), lo que permite calibrar la perdida de calidad por capa durante la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones sin filtros de rechazo (abliterated/uncensored).
- Procesamiento de imagenes (vision) mediante el componente multimodal del modelo base.
- Capacidades de tipo Mixture-of-Experts: activacion selectiva de expertos por token (numero de expertos y parametros activos no disponibles).
- Cuantizacion agresiva hasta 1 bit (IQ1_S, 8,7 GB) para entornos con memoria muy limitada.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue como servicio.
- No se documentan capacidades de tool calling, function calling, agentes o modos de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_M (17,6 GB) o i1-IQ4_XS (14,5 GB) permiten ejecutar un modelo de 26B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Despliegue en portatiles o equipos con 12 GB de VRAM: las cuantizaciones i1-IQ3_S (12,7 GB) o i1-IQ3_XS (12,1 GB) ofrecen un equilibrio razonable para prototipos y pruebas de concepto cuando no se dispone de hardware de datacenter.
- Generacion creativa sin restricciones de contenido: el proceso de abliteration elimina los rechazos, lo que resulta util en investigacion sobre seguridad de modelos, red teaming y estudios de alineacion que necesitan respuestas no filtradas.
- Analisis de documentos con imagenes: el componente multimodal permite procesar capturas, diagramas o documentos escaneados junto a texto, siempre que se descarguen los ficheros mmproj del repositorio estatico.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix y el amplio catalogo de cuantizaciones permiten a investigadores medir la degradacion de calidad entre IQ1_S y Q5_K_M sobre el mismo modelo, un caso de uso metodologico frecuente en el ecosistema GGUF.
- Prototipado de asistentes conversacionales en ingles: con licencia Apache 2.0 y formato GGUF, se puede integrar en pipelines locales de chatbot para pruebas internas antes de decidir un despliegue mayor.
- Fine-tuning o destilacion sobre el modelo base: los pesos originales en safetensors del repositorio de derrickNg1412 permiten partir del modelo completo para ajustes posteriores, usando estas cuantizaciones solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del fichero GGUF, mas overhead de contexto y cache KV):
  - i1-IQ1_S: 8,7 GB; i1-IQ2_M: 10,8 GB; i1-Q2_K: 11,0 GB.
  - i1-IQ3_XS: 12,1 GB; i1-IQ3_S: 12,7 GB; i1-Q3_K_M: 13,8 GB.
  - i1-IQ4_XS: 14,5 GB; i1-Q4_K_M: 17,6 GB; i1-Q5_K_M: 20,0 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y superiores; RTX 4080/4070 Ti (16 GB) para IQ4_XS o Q4_K_S; RTX 3060 12 GB o similar para IQ3_S. Para el modelo completo sin cuantizar (26B, safetensors) se requiere un minimo de 52 GB en FP16, lo que implica A100 80 GB, H100 o varias GPUs.
- Cabe en GPU de consumo: si, desde 12 GB de VRAM con cuantizaciones IQ3, y desde 16 GB con IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` indica soporte para servidores de inferencia tipo endpoint. El modelo base usa transformers.
- Latencia y throughput: no disponibles. Al ser MoE, el throughput dependera del numero de parametros activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Healed-i1-GGUF (este) | 26,07B totales (MoE) | no disponible | Apache 2.0 | GGUF (i1 y estaticas) | Abliterated + DPO healing, multimodal, ingles |
| derrickNg1412/Inkling-2-Mini-Abliterated-Healed (base) | 26,07B totales (MoE) | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar; referencia para fine-tuning |
| mradermacher/Inkling-2-Mini-Abliterated-Healed-GGUF (estaticas) | 26,07B totales (MoE) | no disponible | Apache 2.0 | GGUF (Q2_K a Q6_K, IQ1 a IQ4) | Mismas cuantizaciones sin calibracion imatrix; incluye ficheros mmproj |
| Alternativas de la misma categoria (abliterated MoE en GGUF) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sesgado sin filtros. No es apto para aplicaciones de cara al publico sin una capa de moderacion externa.
- El proceso de "healing" con DPO mitiga pero no garantiza la recuperacion total de la coherencia; las cuantizaciones de 1-2 bits (IQ1_S, IQ2_XXS) degradan notablemente la calidad, como advierte el propio autor ("for the desperate").
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- No se publican datos de contexto maximo, parametros activos ni benchmarks, lo que impide estimar con precision el rendimiento en tareas de razonamiento largo o codigo.
- Las capacidades multimodales requieren descargar los ficheros mmproj del repositorio estatico, no incluidos en este repositorio i1.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la ausencia de benchmarks impide cuantificarlo.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede contravenir politicas de plataformas, terminos de servicio de proveedores cloud o normativa sectorial; conviene revisar el cumplimiento legal antes de desplegarlo.
- El repositorio ocupa 311,6 GB; descargar solo la cuantizacion necesaria para evitar consumo excesivo de almacenamiento.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Inkling-2-Mini-Abliterated-Healed-i1-GGUF
- Modelo base: https://huggingface.co/derrickNg1412/Inkling-2-Mini-Abliterated-Healed
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Inkling-2-Mini-Abliterated-Healed-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-Abliterated-Healed-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
