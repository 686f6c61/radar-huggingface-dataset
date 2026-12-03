# mradermacher/Aesa-1.0-27B-i1-GGUF

## Resumen

Aesa-1.0-27B-i1-GGUF es la versión cuantizada con imatrix del modelo Aesa-1.0-27B, publicada por mradermacher. El modelo original, desarrollado por AesaBlack, es un modelo de 27.320.697.856 parámetros (unos 27B) afinado mediante QLoRA sobre una base identificada en los metadatos como `qwen3_5`, y orientado a tareas de seguridad informática y pentesting. La licencia es Apache 2.0.

El repositorio que nos ocupa no contiene los pesos originales en safetensors, sino un conjunto de cuantizaciones GGUF en formato i1 (imatrix) pensadas para su uso con llama.cpp y herramientas compatibles. El repositorio ocupa 220,5 GB en total, repartidos entre las distintas variantes de cuantización, desde i1-Q2_K (11,3 GB) hasta i1-Q6_K (22,5 GB), además del fichero imatrix empleado para generarlas.

La relevancia de esta ficha es doble: por un lado, documenta el modelo base Aesa-1.0-27B y su orientación a ciberseguridad; por otro, describe las opciones de cuantización disponibles para desplegarlo en hardware de consumo, algo crítico dado que el modelo completo en precisión nativa no cabe en GPUs de consumo. La model card indica que se trata de un modelo de visión, con ficheros `mmproj` alojados en el repositorio estático del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base identificada como `qwen3_5` en los tags); detalles no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |
| Tamano del repo | 220,5 GB |
| Modelo base | AesaBlack/Aesa-1.0-27B |
| Metodo de ajuste | QLoRA + merged (segun tags) |
| Vision | Si (modelo multimodal; ficheros mmproj en el repo estatico) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de los tags del repositorio, que identifican la base como `qwen3_5` y el método de ajuste como QLoRA con posterior fusión (merged) de los adaptadores. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la composición exacta del dataset de entrenamiento. Tampoco se documentan el número de tokens de entrenamiento, la presencia de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal.

Lo que sí se deduce de los metadatos es que el modelo parte de una base de la familia Qwen 3.5 y que fue afinado para tareas de seguridad y pentesting, con etiquetas explícitas `security` y `pentest`. La model card del cuantizador no reproduce la ficha del autor original, por lo que los detalles de entrenamiento del modelo base AesaBlack/Aesa-1.0-27B no están disponibles en la información proporcionada. Las cuantizaciones i1 se generaron con fichero imatrix, lo que en la práctica de llama.cpp suele traducirse en una mejor relación calidad/tamaño frente a cuantizaciones estáticas equivalentes.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Capacidades multimodales de visión: la model card indica explícitamente "This is a vision model", con ficheros `mmproj` en el repositorio estático del mismo autor.
- Orientación a ciberseguridad y pentesting, según los tags `security` y `pentest`.
- Afinado mediante QLoRA sobre una base Qwen 3.5, lo que sugiere herencia de las capacidades generales de razonamiento y generación de la familia, aunque no se documentan explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente `en`; no se documentan otros idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Análisis de vulnerabilidades asistido: el modelo puede emplearse para revisar fragmentos de código o configuraciones en busca de patrones inseguros, apoyándose en su ajuste específico para seguridad y pentesting. Adecuado por su especialización declarada, aunque requiere validación humana de los hallazgos.
- Asistencia en pruebas de penetración: generación de hipótesis de ataque, explicación de vectores y borradores de comandos en entornos controlados, aprovechando el ajuste QLoRA orientado a pentesting.
- Revisión de configuraciones de red y sistemas: el modelo puede interpretar ficheros de configuración y señalar desviaciones respecto a buenas prácticas, en un flujo de trabajo con contexto conversacional.
- Formación y concienciación en seguridad: generación de escenarios, explicaciones de vulnerabilidades y material didáctico para equipos, con la ventaja de su enfoque específico en el dominio.
- Análisis de capturas de pantalla o documentación técnica: al ser un modelo de visión, puede procesar imágenes de interfaces, diagramas o paneles de administración y describir riesgos o configuraciones visibles, usando los ficheros `mmproj`.
- Despliegue local en estaciones de trabajo de seguridad: gracias a las cuantizaciones i1 (desde 11,3 GB), puede ejecutarse con llama.cpp en equipos con GPU de consumo, lo que permite analizar datos sensibles sin enviarlos a servicios externos.
- Integración en pipelines de revisión de código: mediante el formato GGUF y herramientas compatibles, puede incorporarse a flujos automatizados de análisis estático como capa de explicación y priorización de hallazgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño de fichero como referencia mínima, más overhead de contexto y KV cache):
  - i1-Q2_K: 11,3 GB.
  - i1-IQ3_S / i1-IQ3_M: 12,9-13,1 GB.
  - i1-Q4_K_S / i1-Q4_K_M: 15,9-17,1 GB.
  - i1-Q5_K_M: 19,7 GB.
  - i1-Q6_K: 22,5 GB.
- GPU recomendadas: para las cuantizaciones Q4 en adelante se recomienda una GPU con 24 GB de VRAM (RTX 3090, RTX 4090) para mantener el modelo completo en VRAM con contexto moderado. Para Q2/Q3 puede ser suficiente con 16 GB (RTX 4080, RTX 4060 Ti 16 GB), con contexto reducido.
- En consumer GPU: sí cabe, especialmente con cuantizaciones Q2 a Q4; las variantes Q5 y Q6 requieren 24 GB o el uso de offload parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) son los entornos naturales para GGUF. Para el modelo base en safetensors, vLLM o TGI si la arquitectura es compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas del modelo base que permitan una comparación rigurosa con alternativas. A modo orientativo, se indica la relación con el modelo original y su versión estática:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Aesa-1.0-27B (original) | 27,3B | no disponible | safetensors | Apache 2.0 | Modelo base de AesaBlack, ajuste QLoRA, orientado a seguridad |
| Aesa-1.0-27B-GGUF (estatico) | 27,3B | no disponible | GGUF | Apache 2.0 | Cuantizaciones estáticas del mismo autor, incluye mmproj |
| Aesa-1.0-27B-i1-GGUF (este repo) | 27,3B | no disponible | GGUF i1 | Apache 2.0 | Cuantizaciones imatrix, mayor calidad por tamaño |

No se identifican en la información proporcionada modelos comparables de la misma categoría (27B orientados a seguridad) con datos verificables.

## Limitaciones y advertencias

- El modelo está declarado únicamente para inglés (`en`); su rendimiento en castellano u otros idiomas no está documentado.
- No se dispone de información sobre sesgos, dataset de entrenamiento ni procesos de alineación, por lo que no es posible evaluar sesgos conocidos.
- Riesgo de alucinación inherente a los modelos de lenguaje; en el dominio de seguridad, una alucinación puede traducirse en recomendaciones erróneas o falsos positivos/negativos, por lo que se requiere validación humana.
- La orientación a pentesting y seguridad implica un uso dual: debe emplearse únicamente en entornos autorizados y con las salvaguardas legales correspondientes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados pueden estar sujetos a las condiciones de la familia Qwen 3.5 subyacente; conviene verificar la licencia del modelo base AesaBlack/Aesa-1.0-27B antes de un despliegue comercial.
- Las cuantizaciones de baja precisión (Q2, Q3) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- No se documentan la longitud de contexto ni el soporte de tool calling, lo que limita la planificación de despliegues que dependan de estas capacidades.
- El repositorio es una cuantización de terceros; la responsabilidad sobre el comportamiento del modelo recae en el modelo base original.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/Aesa-1.0-27B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Aesa-1.0-27B-GGUF
- Modelo base original: https://huggingface.co/AesaBlack/Aesa-1.0-27B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Aesa-1.0-27B-i1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
