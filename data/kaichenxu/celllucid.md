# kaichenxu/CellLucid

## Resumen

CellLucid es un conjunto de recursos de modelado (backbone congelado, bancos de topicos y tablas auxiliares) para consultar atlas de celula unica en lenguaje natural mediante topic modeling interpretable. Lo desarrolla kaichenxu y se distribuye en Hugging Face bajo licencia GPL-3.0 para el codigo y los topicos, mientras que el backbone subyacente conserva su licencia original MIT. No es un modelo de lenguaje generativo: es una infraestructura de representacion celular que describe cada celula como una mezcla de 128 programas genicos (topicos).

El backbone es TranscriptFormer (variante TF-Sapiens), desarrollado por el Chan Zuckerberg Initiative y redistribuido sin modificar; CellLucid no lo entrena ni lo ajusta. Sobre sus embeddings congelados, CellLucid entrena dos bancos de 128 topicos con 7,5 millones de celulas de 22 estudios del Human Cell Atlas (mas cinco estudios reservados para evaluacion), y anade un mapeo de cada topico a una ruta de Reactome release 97. El resultado permite asignar topicos a celulas nuevas y traducir esos topicos a programas biologicos interpretables y a rutas conocidas.

Su relevancia actual reside en la interpretabilidad: en lugar de un embedding opaco, cada celula queda descrita por una mezcla de programas genicos con un diccionario topico-gen que se puede inspeccionar, y cada topico se ancla a una ruta de Reactome. El repositorio ocupa 2,1 GB y acumula 56 descargas, con fecha de actualizacion de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone TranscriptFormer (TF-Sapiens) congelado + topic modeling sobre embeddings (softmax temperatura 0,05) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico; la consulta en lenguaje natural la gestiona la herramienta CellLucid, no los pesos) |
| Licencia | GPL-3.0 (bancos de topicos y codigo CellLucid); backbone TF-Sapiens bajo MIT con Acceptable Use Policy de CZI; Reactome bajo CC0 |
| Formato de pesos | `model_weights.pt` (PyTorch) para el backbone; bancos de topicos en `topic_banks/` con `genes.json` y `symbols.json`; tablas JSON y CSV auxiliares |

## Arquitectura y entrenamiento

El backbone TF-Sapiens procede de TranscriptFormer, un modelo generativo de atlas celular entre especies publicado por Pearce et al. (bioRxiv, 2025) y liberado por CZI. CellLucid lo mantiene congelado: no hay entrenamiento ni fine-tuning del backbone, solo se usan sus embeddings como espacio de representacion. Sobre ese espacio, CellLucid entrena dos bancos de 128 topicos, cada uno compuesto por vectores unitarios que asignan una celula mediante un softmax con temperatura 0,05, mas un diccionario topico-gen.

Los datos de entrenamiento son 7,5 millones de celulas de 22 estudios del Human Cell Atlas, cada celula usada una sola vez, con cinco estudios adicionales reservados para evaluacion. El banco `default` excluye genes mitocondriales, de proteinas ribosomales y segmentos V de TCR/BCR, lo que lo orienta a interpretar programas biologicos y comparar tipos celulares entre estudios; el banco `all_genes` se entrena con todos los genes y se orienta a control de calidad, analisis tecnico o de muestra y reconstruccion del perfil completo. Los recursos auxiliares incluyen el mapeo GENCODE v49 de simbolo a ID Ensembl, los 20.213 genes detectados en las celulas de entrenamiento y la tabla de rutas humanas de Reactome release 97 con jerarquia, simbolos genicos y marca de enfermedad.

## Capacidades

- Representacion de celulas como mezcla de 128 programas genicos (topicos) sobre embeddings de TF-Sapiens.
- Asignacion de topicos a celulas nuevas mediante softmax temperatura 0,05.
- Dos bancos de topicos con propositos distintos: `default` (interpretacion biologica y comparacion entre estudios) y `all_genes` (control de calidad, analisis tecnico y reconstruccion del perfil completo).
- Diccionario topico-gen para inspeccionar los genes dominantes de cada topico, con ranking restringido a los 20.213 genes detectados.
- Mapeo automatico de cada topico a una ruta no patologica de Reactome release 97.
- Consulta de atlas de celula unica en lenguaje natural a traves de la herramienta CellLucid (la interfaz linguistica reside en el codigo, no en los pesos).
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto general: no es un LLM.

## Casos de uso

- Anotacion e interpretacion de tipos celulares: asignar topicos a un conjunto de celulas nuevo y leer la mezcla resultante como programas genicos para caracterizar poblaciones, usando el banco `default`.
- Comparacion entre estudios del Human Cell Atlas: al compartir el mismo espacio de 128 topicos entrenado sobre 22 estudios, permite contrastar composiciones de topicos entre cohortes sin reentrenar.
- Control de calidad de datos de single-cell: el banco `all_genes` captura senales tecnicas y de muestra, util para detectar lotes o artefactos antes del analisis biologico.
- Reconstruccion del perfil de expresion completo: con el banco `all_genes` se puede reconstruir el perfil genico a partir de la mezcla de topicos.
- Enriquecimiento funcional asistido: el mapeo topico-ruta de Reactome permite pasar de un topico a una ruta biologica concreta sin busqueda manual.
- Exploracion conversacional de atlas: la capa de lenguaje natural de CellLucid permite formular preguntas sobre un atlas y obtener topicos y rutas como respuesta, util en cuadernos de analisis y en docencia.
- Integracion en pipelines de transcriptomica: al ser un paquete Python con pesos descargables desde un unico repositorio, se puede incorporar como paso de asignacion de topicos tras el preprocesado de conteos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cinco estudios del Human Cell Atlas reservados para evaluacion, pero no incluye metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 2,1 GB y el backbone se ejecuta en PyTorch, pero no se detalla el consumo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el tamano del repositorio (2,1 GB) sugiere que es viable en GPUs de consumo con memoria suficiente, pero no hay datos oficiales.
- Opciones de despliegue: descarga via `hf download kaichenxu/CellLucid --local-dir assets` y uso con la libreria `celllucid` y el codigo del repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellLucid | Topic modeling sobre backbone congelado | no disponible | no disponible | GPL-3.0 (topicos y codigo); backbone MIT | Hugging Face y GitHub |
| TranscriptFormer (TF-Sapiens) | Modelo generativo de atlas celular | no disponible | no disponible | MIT con Acceptable Use Policy | GitHub de CZI y pesos en S3 |
| Alternativas de topic modeling en single-cell (p. ej. enfoques LDA/NMF) | Topic modeling clasico | no aplica | no aplica | variable | variable |

No se dispone de datos numericos comparativos entre CellLucid y otras herramientas de topic modeling en single-cell en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales por si mismo; la consulta en lenguaje natural depende de la herramienta CellLucid.
- El backbone TF-Sapiens no fue entrenado por CellLucid y se redistribuye sin modificar; su uso queda sujeto a la Acceptable Use Policy de CZI ademas de la licencia MIT.
- Los topicos se entrenaron sobre 22 estudios del Human Cell Atlas; su comportamiento fuera de esa distribucion (otras especies, tejidos poco representados o plataformas distintas) no esta documentado.
- El banco `default` excluye genes mitocondriales, ribosomales y segmentos V de TCR/BCR, por lo que no es adecuado para analisis que dependan de esas senales; para ello existe `all_genes`.
- El mapeo a Reactome restringe cada topico a una unica ruta no patologica, lo que simplifica la interpretacion y puede ocultar senales plurifuncionales.
- Licencia GPL-3.0 para los topicos y el codigo: impone obligaciones de copyleft en trabajos derivados, relevante para uso comercial o integracion en productos propietarios.
- No hay benchmarks publicados ni metricas de calidad de la asignacion de topicos, lo que dificulta evaluar su rendimiento frente a alternativas.
- Riesgo de sobreinterpretacion biologica: un topico es una direccion en un espacio de embeddings, no una poblacion celular ni un mecanismo causal.
- No se documentan sesgos, idiomas ni cuantizaciones porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kaichenxu/CellLucid
- Repositorio CellLucid: https://github.com/Catchxu/CellLucid
- TranscriptFormer (CZI): https://github.com/czi-ai/transcriptformer
- Pesos TF-Sapiens (CZI): https://czi-transcriptformer.s3.amazonaws.com/weights/tf_sapiens.tar.gz
- Licencia MIT de TranscriptFormer: https://github.com/czi-ai/transcriptformer/blob/main/LICENSE.md
- Acceptable Use Policy de CZI: https://virtualcellmodels.cziscience.com/acceptable-use-policy
- Reactome: https://reactome.org
- Referencia TranscriptFormer: Pearce et al., bioRxiv (2025)
- Referencia Reactome: Milacic et al., Nucleic Acids Research (2024)
