# mradermacher/Qwen4-35B-A3B-Aoi-GGUF

## Resumen

Qwen4-35B-A3B-Aoi es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Kandandan, presentado como una variante especializada en japones del modelo Qwen4-35B-A3B. La nomenclatura "A3B" indica que, de los 35.000 millones de parametros nominales, aproximadamente 3.000 millones estan activos por token, lo que reduce el coste computacional en inferencia. El modelo incorpora capacidades multimodales y ha sido entrenado con tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards), segun las etiquetas de la model card.

Esta ficha corresponde a la cuantizacion en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio ofrece un rango amplio de cuantizaciones (desde Q2_K hasta Q8_0, ademas de variantes IQ4_XS) y ficheros mmproj para el componente multimodal. Con licencia Apache 2.0 y soporte para japones, ingles y otros idiomas, resulta relevante para desarrolladores que necesitan desplegar un modelo MoE multilingue de forma local sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (segun etiquetas) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B |
| Parametros activos | 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ja, en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture of Experts, como indican las etiquetas `qwen4-moe` y la nomenclatura "A3B", que sugiere unos 3.000 millones de parametros activos por token sobre un total nominal de 35.000 millones. Los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, cifra que puede incluir componentes adicionales del modelo multimodal. La model card menciona la etiqueta `multimodal`, y el repositorio incluye ficheros mmproj especificos para el proyector multimodal, lo que confirma soporte de entrada visual.

El entrenamiento incluye RLVR (Reinforcement Learning with Verifiable Rewards), segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre fases de RLHF o DPO en la informacion proporcionada. La model card de esta cuantizacion es una plantilla generica de mradermacher y no aporta detalles tecnicos del modelo base.

## Capacidades

- Generacion de texto conversacional en japones, ingles y otros idiomas (etiqueta `multilingual`).
- Capacidades multimodales: el repositorio incluye ficheros mmproj, lo que indica soporte de entrada de imagen.
- Razonamiento y aprendizaje por refuerzo con recompensas verificables (RLVR), segun etiquetas.
- Especializacion en japones (etiqueta `japanese` y `aoi`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno en japones e ingles gracias a su entrenamiento multilingue y su naturaleza conversacional, adecuado para empresas que atienden a usuarios japoneses.
- Procesamiento de documentos con imagenes: gracias al componente multimodal (mmproj), puede extraer informacion de capturas, formularios o documentos escaneados en flujos de digitalizacion.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en configuraciones con memoria unificada, sin depender de API externas.
- Traduccion y generacion de contenido ja-en: su soporte para japones e ingles lo hace util para localizacion de contenidos y generacion de texto bilingue.
- Asistentes de codigo en entornos con requisitos de privacidad: al poder ejecutarse en local con llama.cpp, encaja en escenarios donde los datos no pueden salir de la organizacion.
- Investigacion en modelos MoE: la disponibilidad de multiples cuantizaciones (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB) facilita experimentos de evaluacion de calidad frente a tamano en entornos academicos.
- Prototipado de aplicaciones multimodales: los ficheros mmproj permiten integrar entrada visual en prototipos con llama.cpp sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q4_K_M ~36,7 GB; Q8_0 ~60,4 GB; anadir ~0,7-1,0 GB para el fichero mmproj si se usa el componente multimodal.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y cuantizaciones altas; RTX 4090 (24 GB) no permite cargar el modelo completo en una sola GPU, aunque puede ejecutarse con offloading parcial a CPU o con cuantizaciones muy bajas y memoria del sistema.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB; si en configuraciones con memoria unificada (por ejemplo, Apple Silicon con 64 GB o superior) o con offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; las cuantizaciones i1 (imatrix) estan disponibles en el repositorio hermano `mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aoi (esta ficha) | 35B nominales / 3B activos | no disponible | Apache 2.0 | GGUF | Especializado en japones, multimodal, RLVR |
| Qwen4-35B-A3B (base) | 35B nominales / 3B activos | no disponible | no disponible | no disponible | Modelo base del que deriva esta variante |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card de esta cuantizacion es una plantilla generica de mradermacher; no contiene informacion detallada sobre sesgos, datos de entrenamiento ni evaluaciones del modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas en la informacion disponible.
- Limitaciones de idioma: el modelo esta especializado en japones e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El tamano del repositorio (413,0 GB) refleja el conjunto completo de cuantizaciones; descargar solo el fichero GGUF deseado.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card recomienda Q4_K_S, Q4_K_M y Q8_0.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `Kandandan/Qwen4-35B-A3B-Aoi`, que no se detalla en la informacion proporcionada.
- El modelo tiene 0 likes y 1242 descargas en el momento de la consulta; no hay evidencia de adopcion o validacion comunitaria significativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Aoi-GGUF
- Modelo base: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Aoi-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
