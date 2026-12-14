# mradermacher/Uirapuru-U2-Preview-i1-GGUF

## Resumen

Uirapuru-U2-Preview-i1-GGUF es la distribución cuantizada en formato GGUF del modelo Uirapuru-U2, un modelo de lenguaje de gran tamaño (56.376.690.560 parámetros, aproximadamente 56,4 mil millones) desarrollado por SynastriaNetworks. Esta versión ha sido generada por mradermacher mediante cuantización con matriz de importancia (imatrix), lo que permite ejecutar el modelo en hardware con recursos más limitados que los necesarios para los pesos completos en precisión original.

El modelo está etiquetado para usos de código, agentes y conversación, con soporte declarado únicamente para portugués (pt). La model card indica además que se trata de un modelo con capacidades de visión, aunque los ficheros mmproj correspondientes se distribuyen en el repositorio estático asociado y no en este repositorio de cuantizaciones dinámicas i1.

Su relevancia actual radica en que ofrece una alternativa cuantizada de un modelo de ~56B con etiquetas de agente y código, publicada en un repositorio con casi 700 GB de cuantizaciones que cubren desde IQ1_S (20,8 GB) hasta Q6_K (52,0 GB), facilitando el despliegue local con llama.cpp u Ollama en GPUs de consumo y profesionales. El modelo se encuentra en estado preview y no se dispone de licencia declarada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer según la librería `transformers`; detalles internos no publicados) |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; también existe repositorio de cuantizaciones estáticas |
| Idiomas soportados | portugués (pt) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); pesos originales del modelo base en formato Hugging Face/transformers |
| Modelo base | SynastriaNetworks/Uirapuru-U2 |
| Tamano del repositorio | 697,8 GB |
| Descargas | 9.474 |
| Libreria | transformers (metadatos); GGUF para inferencia |
| Fecha de creacion | 2026-12-11 |
| Fecha de actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Uirapuru-U2. Los metadatos lo etiquetan como `transformers`, lo que sugiere una arquitectura de tipo transformer, pero no se especifican número de capas, dimensiones ocultas, mecanismo de atención, ni si emplea técnicas como atención lineal o decodificación especulativa. Tampoco se indica si es un modelo denso o de mezcla de expertos (MoE); el recuento de parámetros totales (56,4B) no viene acompañado de parámetros activos, lo que apunta a un modelo denso, aunque no puede confirmarse.

Respecto al entrenamiento, la información disponible no incluye el número de tokens utilizados, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La model card únicamente declara etiquetas de código, agente, portugués y preview, además de la mención a capacidades de visión. Esta versión concreta es una cuantización con imatrix generada por mradermacher a partir del modelo base, por lo que su proceso de producción consiste en la cuantización de los pesos originales, no en un entrenamiento adicional.

## Capacidades

- Generación de texto conversacional en portugués, según la etiqueta `conversational`.
- Capacidades de código, según la etiqueta `code`.
- Capacidades orientadas a agentes, según la etiqueta `agent`.
- Capacidades de visión declaradas en la model card ("This is a vision model"), con ficheros mmproj en el repositorio estático asociado.
- Soporte de tool calling / function calling: no disponible (no se documenta explícitamente).
- Razonamiento multi-paso y agentes: etiqueta `agent` presente, pero sin detalles sobre implementación.
- Capacidades multilingües: limitadas al portugués según los metadatos (`language: pt`).
- Modo de razonamiento extendido (thinking): no disponible.
- Audio: no disponible.

## Casos de uso

- Atención al cliente en portugués: el modelo puede gestionar conversaciones multi-turno en portugués gracias a su etiqueta `conversational`; su tamaño de ~56B permite mantener coherencia en diálogos largos, aunque la longitud de contexto no está documentada y debe verificarse antes de producción.
- Generación de código asistida en portugués: con la etiqueta `code`, puede emplearse para autocompletado, generación de funciones y explicación de código en entornos de desarrollo lusófonos, desplegado localmente mediante llama.cpp u Ollama.
- Agentes autónomos con herramientas: la etiqueta `agent` sugiere capacidad para flujos de agente; puede integrarse en pipelines que requieran planificación y ejecución de pasos, aunque el soporte de tool calling no está documentado y debe validarse empíricamente.
- Procesamiento de documentos con imágenes en portugués: al ser un modelo con capacidades de visión (mmproj en el repositorio estático), puede usarse para extracción de información de capturas, formularios o documentos escaneados en portugués.
- Despliegue en hardware limitado: las cuantizaciones IQ2/IQ3 (22,8–31,5 GB) permiten ejecutar el modelo en GPUs de 24–32 GB, y las Q4_K_M (37 GB) en GPUs de 48 GB, facilitando inferencia local sin infraestructura de datacenter.
- Investigación y evaluación de modelos en portugués: útil como base para experimentos de ajuste fino (LoRA) o evaluación comparativa en tareas de código y agentes en portugués, aprovechando la disponibilidad de múltiples niveles de cuantización.
- Prototipado de asistentes de visión en portugués: combinando el modelo con los ficheros mmproj del repositorio estático, se pueden construir prototipos de asistente multimodal para usuarios lusófonos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño de fichero GGUF, más overhead de contexto y KV cache):
  - IQ1_S: ~20,8 GB
  - IQ2_M: ~25,0 GB
  - IQ3_M: ~28,2 GB
  - IQ4_XS: ~32,0 GB
  - Q4_K_M: ~37,0 GB (recomendada por el cuantizador)
  - Q5_K_M: ~41,9 GB
  - Q6_K: ~52,0 GB
- GPU recomendadas: no disponible de forma explícita; por tamaño, las cuantizaciones Q4_K_M y superiores requieren GPUs de 48 GB o más (A6000, A100 80GB, H100). Las cuantizaciones IQ2/IQ3 pueden caber en GPUs de 24–32 GB (RTX 3090/4090 con offload parcial, o A10/L40S de 48 GB para Q4).
- Cabe en consumer GPU: parcialmente; las cuantizaciones IQ1/IQ2 (20,8–25 GB) pueden ejecutarse en RTX 3090/4090 de 24 GB con contexto reducido y offload de capas a CPU; las Q4_K_M (37 GB) no caben en una única GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio incluye ficheros imatrix para generar cuantizaciones propias. Para el modelo base en transformers, vLLM o TGI serían opciones, aunque no se documentan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (modelos de ~56B orientados a código, agentes y portugués) en la información proporcionada. Los datos de benchmarks y licencia del modelo base no están publicados, lo que impide una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uirapuru-U2-Preview-i1-GGUF | ~56,4B | no disponible | no disponible | GGUF en HF (mradermacher) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo declara portugués como idioma, lo que puede degradar el rendimiento en otros idiomas.
- Riesgo de alucinación: inherente a modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita al portugués según los metadatos.
- Restricciones de licencia: la licencia no está disponible en los metadatos, por lo que no puede confirmarse el uso comercial; debe consultarse el repositorio del modelo base (SynastriaNetworks/Uirapuru-U2) antes de desplegarlo en producción.
- Estado preview: el modelo se etiqueta como `preview`, lo que sugiere que puede cambiar o ser reemplazado; no es recomendable para producción sin validación.
- Cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, Q2_K_S) tienen calidad degradada según las notas del cuantizador ("for the desperate", "very low quality").
- Capacidades de visión: los ficheros mmproj no están en este repositorio, sino en el repositorio estático; es necesario descargarlos por separado para usar la modalidad de visión.
- Soporte de tool calling y agentes: no documentado explícitamente; la etiqueta `agent` no garantiza compatibilidad con protocolos estándar de function calling.
- Repositorio de gran tamaño (697,8 GB): la descarga completa es inviable en la mayoría de entornos; debe seleccionarse únicamente la cuantización deseada.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Uirapuru-U2-Preview-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Uirapuru-U2-Preview-GGUF
- Modelo base: https://huggingface.co/SynastriaNetworks/Uirapuru-U2
- Página de resumen del modelo (hf.tst.eu): https://hf.tst.eu/model#Uirapuru-U2-Preview-i1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
