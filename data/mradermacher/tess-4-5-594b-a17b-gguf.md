# mradermacher/Tess-4.5-594B-A17B-GGUF

## Resumen

Tess-4.5-594B-A17B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por migtissera, orientado a tareas de razonamiento, generacion de codigo, uso de herramientas (tool-use) y flujos agenticos. El repositorio que nos ocupa es la cuantizacion GGUF estatica realizada por mradermacher a partir del modelo original en formato transformers. El modelo declara 594B parametros totales con 17B activos por token, lo que lo situa en la categoria de modelos masivos de activacion dispersa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 594B parametros en hardware mas modesto gracias a la cuantizacion a 2-5 bits, aunque los tamanos resultantes (desde 215 GB en Q2_K hasta mas de 300 GB en Q4) siguen exigiendo infraestructura de servidor o configuraciones multi-GPU. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

El modelo incluye un componente multimodal (archivos mmproj) que anade capacidad de vision, y esta etiquetado para cargas de trabajo de tipo agentico, coding, reasoning e inkling2. La model card no proporciona detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); detalles internos no disponibles |
| Parametros totales | 594B (segun nombre del modelo); el campo safetensors del repo indica 327.693.312, dato inconsistente con el nombre |
| Parametros activos | 17B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multi-parte), safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo es un Mixture-of-Experts con 594B parametros totales y 17B activos, segun la nomenclatura del repositorio. No se detalla el numero de expertos, la estrategia de enrutamiento, el numero de capas ni la dimension del modelo. La etiqueta nvfp4 en los tags sugiere que el modelo base fue entrenado o publicado con precision FP4 (NVFP4), aunque no se confirma en la model card.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de alineacion, ni sobre innovaciones como decodificacion especulativa o atencion lineal. El repositorio incluye archivos mmproj (multi-modal supplement) que indican la presencia de un encoder visual, pero se desconoce su arquitectura y el proceso de entrenamiento multimodal. La cuantizacion GGUF la realiza mradermacher de forma estatica, sin versiones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, segun los tags reasoning y agentic.
- Generacion de codigo, segun el tag coding.
- Uso de herramientas y function calling, segun el tag tool-use.
- Capacidad multimodal (vision) mediante los archivos mmproj Q8_0 y f16 incluidos en el repositorio.
- Soporte de flujos agenticos y razonamiento encadenado.
- Capacidad de razonamiento extendido (el tag inkling2 sugiere soporte de modo de pensamiento, no confirmado en la model card).
- Multilingue limitado: la model card solo declara ingles (en).
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y refactorizacion, aprovechando su capacidad de tool calling para invocar linters o ejecutar comandos.
- Agentes autonomos de resolucion de tareas: con 17B parametros activos y soporte agentico, puede orquestar llamadas a APIs externas en flujos multi-paso con latencia contenida por token generado.
- Analisis de documentos con imagenes: gracias al componente mmproj, puede procesar capturas, diagramas o PDFs escaneados junto con texto para extraer informacion estructurada.
- Razonamiento tecnico y matematico: adecuado para asistencia en investigacion, resolucion de problemas de ingenieria y explicacion de conceptos complejos.
- Automatizacion de soporte tecnico especializado: conversaciones multi-turno con contexto tecnico, aunque la longitud de contexto no esta documentada y debe validarse antes de desplegar.
- Generacion de codigo en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede embeberse en productos comerciales sin obligaciones de atribucion adicionales.
- Prototipado de agentes de investigacion: combinacion de razonamiento, tool-use y vision para tareas de analisis de datos y sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 215 GB en Q2_K, 256 GB en Q3_K_S, 284 GB en Q3_K_M, 307 GB en Q3_K_L, 320 GB en IQ4_XS, y creciendo hasta mas de 400 GB en Q8_0 y f16.
- El repositorio completo ocupa 4028,6 GB, lo que refleja la suma de todas las cuantizaciones; una sola cuantizacion requiere descargar solo sus partes.
- GPU recomendadas: configuraciones multi-GPU con A100 80GB (3-5 unidades segun cuantizacion), H100 80GB, o servidores con memoria unificada. No cabe en una sola GPU consumer.
- No cabe en GPU consumer (RTX 4090 24GB, RTX 3090 24GB) ni en configuraciones de 2-4 GPUs consumer para las cuantizaciones mas bajas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores GGUF compatibles. Para el modelo base en safetensors, vLLM o TGI si el soporte MoE esta disponible.
- Latencia y throughput: no disponibles. Con 17B parametros activos se espera un throughput por token razonable para el tamano total, pero la carga en memoria y el ancho de banda requerido dominan el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tess-4.5-594B-A17B | 594B | 17B | no disponible | Apache 2.0 | GGUF, safetensors |
| DeepSeek-V3 | 671B | 37B | 128K | MIT-like | safetensors, GGUF |
| Qwen3-235B-A22B | 235B | 22B | 128K | Apache 2.0 | safetensors, GGUF |
| Llama 4 Maverick | 400B | 17B | 1M | Llama license | safetensors |

La comparativa se basa en caracteristicas publicas de modelos de categoria similar; no se dispone de datos de rendimiento de Tess-4.5 para contrastar calidad. La licencia Apache 2.0 es mas permisiva que la de Llama 4, y el tamano total es superior a Qwen3-235B pero inferior a DeepSeek-V3.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que el rendimiento real frente a competidores es desconocido.
- La longitud de contexto no esta documentada; desplegar en produccion sin validarla es arriesgado.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- El campo de parametros en safetensors (327.693.312) es inconsistente con el nombre del modelo (594B); conviene verificar el modelo base antes de confiar en las cifras.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin datos de mitigacion publicados.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset ni evaluaciones de sesgo.
- Las cuantizaciones de 2-3 bits pueden degradar notablemente la calidad; se recomienda Q4 o superior para uso en produccion.
- El modelo base usa nvfp4 segun los tags; la conversion a GGUF puede introducir perdidas adicionales de precision.
- Los archivos estan divididos en multiples partes; es necesario descargar todas y concatenarlas correctamente.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin benchmarks publicados conlleva riesgo de calidad no evaluada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tess-4.5-594B-A17B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tess-4.5-594B-A17B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
