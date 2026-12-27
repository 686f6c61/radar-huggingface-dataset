# mradermacher/Muse-Glimmer-1.5-30B-Unbound-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unbound es un modelo de lenguaje de gran tamano (27.854.794.240 parametros segun los metadatos del Hub, comercializado como "30B") desarrollado por nokeepai bajo la etiqueta nokeep-labs. El repositorio analizado, mradermacher/Muse-Glimmer-1.5-30B-Unbound-GGUF, contiene cuantizaciones GGUF estaticas del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound, generadas por mradermacher.

Se trata de una variante "uncensored"/"abliterated" de la familia Muse-Glimmer 1.5, orientada a investigacion y a usos que requieren minimas restricciones de rechazo en la generacion. La model card etiqueta el modelo con capacidades de generacion de codigo, tool calling, modo de razonamiento (etiquetas think) y multimodalidad, y declara soporte de ingles y multilingue. La licencia es Apache 2.0.

Su relevancia practica reside en que ofrece pesos cuantizados en un rango muy amplio (desde 10,8 GB en Q2_K hasta 29,7 GB en Q8_0, mas suplementos multimodales mmproj), lo que permite desplegarlo desde GPUs de consumo hasta servidores, y en que el repo incluye 3594 descargas y actualizacion reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no especifica; tags indican multimodal y "thinking") |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; nombre comercial "30B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 (listado en comentarios de la card), mas mmproj Q8_0 y f16; variantes i1/imatrix en repo separado |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo derivado); modelo base en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: la model card del repo GGUF no especifica si se trata de un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. Los tags del Hub indican que el modelo es multimodal (se incluyen suplementos mmproj para la parte visual), soporta razonamiento con etiquetas think y tool calling, y que la variante es "abliterated".

Tampoco se documentan en esta fuente los datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card del derivado GGUF se limita a describir las cuantizaciones y las instrucciones de uso de GGUF, remitiendo a los README de TheBloke para concatenar archivos multi-parte. Los metadatos del proceso de cuantizacion indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue (idiomas no enumerados en detalle).
- Generacion de codigo (etiqueta "coding").
- Tool calling / function calling (etiqueta "tool-calling").
- Modo de razonamiento con etiquetas think (etiqueta "thinking").
- Capacidades multimodales, con suplementos mmproj Q8_0 (2,2 GB) y f16 (3,9 GB) para la parte de vision.
- Variante "abliterated"/"uncensored", orientada a reducir rechazos en la generacion (uso de investigacion).
- Compatible con endpoints (tag "endpoints_compatible") y con el ecosistema transformers/llama.cpp mediante GGUF.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo, al ser una variante "abliterated", permite estudiar el comportamiento de modelos con rechazo reducido en entornos controlados de laboratorio, comparando respuestas frente al modelo base.
- Generacion de codigo asistida en local: gracias a las cuantizaciones Q4_K_M (17,0 GB) y Q5_K_M (19,9 GB) y a la etiqueta "coding", puede ejecutarse en estaciones con GPU de consumo para autocompletado y refactorizacion.
- Agentes con tool calling: el soporte de function calling permite construir agentes que consulten APIs o ejecuten herramientas en pipelines internos, con la ventaja de un despliegue GGUF autocontenido.
- Analisis de documentos con imagenes: los suplementos mmproj habilitan tareas de vision-lenguaje (descripcion de capturas, extraccion de texto de imagenes) combinadas con la generacion de texto del modelo.
- Razonamiento multi-paso en tareas tecnicas: el modo de razonamiento (etiquetas think) es adecuado para descomponer problemas de matematicas o depuracion, aunque la latencia aumenta al generar cadenas de razonamiento.
- Despliegue en entornos sin GPU de datacenter: las variantes Q2_K (10,8 GB) y Q3_K_S (12,6 GB) permiten inferencia en GPUs de 12-16 GB o en CPU con llama.cpp, para prototipos y pruebas.
- Evaluacion comparativa de cuantizaciones: el repo ofrece 11 niveles de cuantizacion mas IQ4_XS, lo que facilita estudios de degradacion de calidad frente a tamano (el autor enlaza grafos de perplejidad de ikawrakow y notas de Artefact2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del archivo, mas overhead de contexto y KV cache): Q2_K 10,8 GB; Q3_K_S 12,6 GB; Q3_K_M 13,8 GB; Q3_K_L 14,8 GB; IQ4_XS 15,4 GB; Q4_K_S 16,2 GB; Q4_K_M 17,0 GB; Q5_K_S 19,4 GB; Q5_K_M 19,9 GB; Q6_K 23,0 GB; Q8_0 29,7 GB. Los suplementos mmproj anaden 2,2 GB (Q8_0) o 3,9 GB (f16) si se usa la parte multimodal.
- GPUs recomendadas: para Q4_K_M/Q5_K_M, GPUs de 24 GB (RTX 4090, RTX 3090, A10G) en inferencia sola; para Q8_0, GPUs de 32 GB o superiores (A100 40 GB, H100) o reparto multi-GPU.
- Cabe en GPU de consumo: si, en configuraciones de 12-16 GB con Q2_K/Q3_K_S (con contexto reducido) y en 24 GB con Q4_K_M/Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" indica compatibilidad con endpoints de inferencia. El modelo base puede usarse con transformers/vLLM si se dispone de los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality" en terminos cualitativos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el derivado se posiciona como una opcion GGUF de un modelo de ~27,9 B parametros con licencia Apache 2.0, multimodal y con tool calling; las variantes i1/imatrix del mismo autor (mradermacher/Muse-Glimmer-1.5-30B-Unbound-i1-GGUF) son la alternativa directa dentro de la misma familia de cuantizaciones.

## Limitaciones y advertencias

- Al ser una variante "abliterated"/"uncensored", el modelo puede producir contenido que otros modelos rechazarian; debe usarse con supervision y en contextos de investigacion o con filtros adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay benchmarks publicados que permitan acotarlo.
- Longitud de contexto no documentada en la model card del derivado; el rendimiento con contextos largos no esta verificado.
- Idiomas: se declara "en" y "multilingual" sin enumerar el resto, por lo que la calidad en castellano u otros idiomas no esta garantizada.
- La model card del repo GGUF no documenta la arquitectura ni el entrenamiento del modelo base; para detalles tecnicos hay que consultar el repositorio original nokeepai/Muse-Glimmer-1.5-30B-Unbound.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y las implicaciones de la modificacion "abliterated".
- El repo pesa 197,5 GB en total al incluir todas las cuantizaciones; descargar solo el archivo deseado.
- La designacion "30B" del nombre comercial no coincide exactamente con los 27,85 B parametros de los metadatos del Hub.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Unbound-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Unbound-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Grafos de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
