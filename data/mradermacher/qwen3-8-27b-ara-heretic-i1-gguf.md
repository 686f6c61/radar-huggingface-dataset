# mradermacher/Qwen3.8-27B-ARA-heretic-i1-GGUF

## Resumen

Qwen3.8-27B-ARA-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen3.8-27B-ARA-heretic, publicada por el usuario mradermacher. Se trata de una variante "heretic" o "abliterated" del modelo base, es decir, un ajuste orientado a eliminar los mecanismos de rechazo (refusals) del modelo original, distribuida con fines declarados de investigacion en seguridad de IA. El modelo base parte de la familia Qwen3.8 con aproximadamente 26.900 millones de parametros (26.895.998.464 segun los tensores en safetensors).

La relevancia de esta ficha reside en que documenta una publicacion de cuantizaciones ponderadas con imatrix (quants i1) que abarcan desde IQ1_S hasta Q4_K_M en el repositorio i1, con quants estaticos adicionales en un repositorio hermano. El modelo se distribuye bajo licencia Apache 2.0 segun los metadatos, aunque la model card original menciona tambien openrail++ y un acceso con gating por parte del autor del modelo base.

Conviene subrayar que se trata de un modelo derivado con la censura eliminada, lo que tiene implicaciones eticas y de uso en produccion que se detallan en la seccion de limitaciones. La informacion disponible sobre arquitectura interna, contexto, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador se centra en el proceso de cuantizacion y no aporta especificaciones tecnicas del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Qwen3.8; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix/weighted): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M; quants estaticos adicionales en repositorio hermano |
| Idiomas soportados | en (segun la model card del modelo base) |
| Licencia | apache-2.0 (metadatos); la model card base menciona tambien openrail++ y gating de acceso |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Por el nombre y el tamano (aproximadamente 27.000 millones de parametros) se infiere que deriva de la familia Qwen3.8, pero no se confirman detalles como tipo de transformer, atencion, numero de capas o dimensiones ocultas. La model card del cuantizador no incluye estos datos.

El aspecto diferencial del modelo es el proceso de "abliteration" o eliminacion de rechazos aplicado por richardyoung sobre el modelo base, que da lugar a la variante "heretic". No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El cuantizador, mradermacher, aplica cuantizacion ponderada con imatrix (quants i1), generada a partir de un fichero imatrix propio, lo que mejora la calidad respecto a cuantizaciones estaticas de tamano comparable. La model card indica que es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" y el pipeline de transformers sugieren uso en dialogos multi-turno.
- Capacidades de vision: la model card del cuantizador indica explicitamente que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Modelo sin censura (uncensored/decensored/abliterated): responde a peticiones que el modelo original rechazaria, lo que lo hace adecuado para investigacion en seguridad y red-teaming.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede desplegarse en infraestructuras de inferencia compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (en); no se confirman otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo esta disenado explicitamente para estudiar comportamientos sin rechazo, lo que permite a equipos de seguridad evaluar la robustez de filtros y alineamientos en pipelines propios.
- Evaluacion de alineamiento y comparativas de abliteration: util para medir cuanto cambia el comportamiento de un modelo al eliminar los rechazos, comparando respuestas con el modelo base original.
- Experimentacion personal en local: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo de ~27B en GPUs de consumo con VRAM limitada, gracias a los ficheros de 7 a 15 GB.
- Docencia y cursos sobre cuantizacion GGUF: los multiples quants del repositorio sirven para ilustrar el equilibrio entre tamano, velocidad y calidad en llama.cpp.
- Pruebas de pipelines de inferencia compatibles con endpoints: el tag endpoints_compatible permite validar integraciones con servidores de inferencia antes de pasar a modelos en produccion.
- Analisis de sesgos y comportamientos limite: al carecer de rechazos, el modelo puede emplearse para estudiar que tipo de contenido genera en escenarios adversarios, siempre dentro de un marco etico y legal.
- Prototipado de asistentes conversacionales en ingles: para casos donde se requiera un modelo conversacional de ~27B cuantizado y ejecutable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB con IQ1_S/IQ1_M, 9-11 GB con IQ2, 12-15 GB con IQ3, y 15-17 GB con Q4_K_S/Q4_K_M (tamanos de fichero segun la tabla de quants del autor; la VRAM real depende del contexto y del backend).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para IQ2/IQ3, tarjetas de 12-16 GB como RTX 4070 Ti o RTX 4080; para despliegues de mayor calidad, A100 o H100 con el modelo base en precision completa.
- Cabe en GPU de consumo: si, en la mayoria de quants; los quants IQ2 e IQ3 caben en GPUs de 12 GB o menos, y los Q4 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (el tag endpoints_compatible lo indica); vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-ARA-heretic-i1-GGUF (este) | ~26,9B | no disponible | apache-2.0 | GGUF (i1) | Variante sin censura, cuantizada con imatrix |
| richardyoung/Qwen3.8-27B-ARA-heretic (base) | ~26,9B | no disponible | apache-2.0 / openrail++ | safetensors | Modelo original sin cuantizar, con gating |
| mradermacher/Qwen3.8-27B-ARA-heretic-GGUF (estatico) | ~26,9B | no disponible | apache-2.0 | GGUF (estatico) | Quants estaticos del mismo modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: al ser una variante "abliterated/heretic", puede generar contenido que el modelo original rechazaria; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir informacion falsa con apariencia de veracidad.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Licencia: los metadatos indican apache-2.0, pero la model card base menciona openrail++ y un gating de acceso con condiciones de uso (uso lawful, no danar a terceros); conviene revisar ambas antes de un uso comercial.
- Contexto: no se dispone de la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Calidad de cuantizaciones extremas: los quants IQ1 e IQ2 degradan notablemente la calidad (el propio autor los etiqueta como "for the desperate" o "very low quality").
- Uso etico y legal: el modelo esta liberado para investigacion en seguridad; su uso para generar contenido danino, desinformacion o material ilegal queda fuera de las condiciones declaradas por el autor.
- Reproducibilidad: el autor indica el tag "reproducible", pero no se detallan los pasos exactos de cuantizacion mas alla del uso de imatrix.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-ARA-heretic-i1-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-ARA-heretic
- Quants estaticos: https://huggingface.co/mradermacher/Qwen3.8-27B-ARA-heretic-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.8-27B-ARA-heretic-i1-GGUF
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- CV del autor del modelo base: https://cv.deepneuro.ai
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
