# Anonymoususer2223/ProtCompass_Embeddings

## Resumen

ProtCompass_Embeddings no es un modelo generativo, sino un repositorio de artefactos de investigacion que respalda el articulo "ProtCompass: Biological Information and Predictive Utility in Protein Representations" (envio anonimo a ICLR 2027). Contiene embeddings congelados, etiquetas, registros de auditoria de entradas y pesos preentrenados de seis codificadores de estructura proteica, generados a partir de 33 codificadores evaluados sobre una suite de 21 sondas construida con dominios CATH 4.3 y diez tareas downstream.

El objetivo del trabajo es separar tres fuentes de informacion que suelen mezclarse en la evaluacion de representaciones de proteinas: la senal aprendida por el codificador, la informacion ya presente en la entrada y la que anade el propio protocolo de evaluacion. Para ello audita que entradas lee realmente cada codificador, compara las puntuaciones de sondas estructurales con descripciones no aprendidas de las mismas entradas y controla los experimentos de borrado de conceptos por la capacidad de representacion eliminada junto con la propiedad objetivo.

El repositorio ocupa 193,3 GB (180,2 GB en la release actual, con 3.028 archivos) y su interes practico radica en que permite reproducir el benchmark completo sin reentrenar los 33 codificadores, ademas de disponer de los pesos de seis codificadores de estructura con sus licencias y sumas SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo unico: repositorio de embeddings congelados y pesos de 33 codificadores de proteinas (9 declarados de secuencia, 19 de estructura y 5 multimodales) |
| Parametros totales | No disponible (depende del codificador; el panel incluye desde ESM2-8M hasta ESM2-3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los codificadores procesan secuencias y/o estructuras proteicas; el repo no declara ventana) |
| Tipos de cuantizacion | No disponible (se distribuyen embeddings en arrays y pesos preentrenados sin cuantizar) |
| Idiomas soportados | No aplica: el dominio es biologico (secuencias de aminoacidos y coordenadas atomicas), no lenguaje natural |
| Licencia | MIT |
| Formato de pesos | Embeddings almacenados en ficheros de array (ruta `extract/embeddings/<task>/<encoder>/`), etiquetas en HDF5 (`probing_data/labels.h5`) y pesos preentrenados en `checkpoints/<encoder>/` con `SHA256SUMS`; el formato exacto de los checkpoints no se detalla |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: agrega las representaciones de 33 codificadores de proteinas preentrenados. La clasificacion declarada por el autor es de 9 modelos de secuencia, 19 de estructura y 5 multimodales, pero las analisis se agrupan segun una auditoria medida de entradas, que encuentra 10 codificadores que no leen coordenadas (solo secuencia) y 23 que si las leen. El unico codificador cuya clase medida difiere de la declarada es ProstT5, declarado multimodal y leido unicamente por su pista de aminoacidos.

La suite de evaluacion cubre 21 sondas sobre 19.461 dominios de CATH 4.3, con embeddings por residuo y pooled, mas diez tareas downstream. Se incluyen controles especificos: cohortes de confirmacion sobre dominios de CATH 4.4 ausentes de CATH 4.3 (`confirmation/`, `confirmation2/`), proteinas downstream nunca usadas en desarrollo (`confirmation_downstream/`), y un experimento de ablacion de modalidad con ESM3 y SaProt a los que se retira la entrada de estructura, ademas de SaProt con tokens 3Di barajados. Tambien se almacenan embeddings con la direccion de los canales vectoriales conservada para GVP, GCPNet (aleatorio y preentrenado) y MACE (`probing_embeddings_vframe/`).

## Capacidades

- Generacion de embeddings de proteinas: representaciones por residuo y pooled para 33 codificadores sobre tareas downstream y sondas estructurales.
- Extraccion reproducible: rutas que replican el directorio de trabajo del codigo (`extract/embeddings/<task>/<encoder>/`), manifiestos por tarea con id, split, secuencia, fichero de estructura y etiqueta.
- Auditoria de entradas: registros medidos de que atomos y que entradas lee cada codificador (`encoder_input_audit.csv`, `encoder_atom_audit.csv`, `encoder_sidechain_audit.csv`), incluida la deteccion de los tres codificadores que leen atomos mas alla de CB.
- Evaluacion de sondas estructurales: 21 sondas sobre dominios CATH 4.3 con etiquetas, coordenadas y splits.
- Tareas downstream: diez tareas, incluida afinidad de interaccion proteina-proteina con pares de cadenas y etiquetas (`extract/pairs/ppi_affinity_pairs.csv`).
- Tarea de interfaz a nivel de residuo reconstruida a partir de MaSIF-site (`masif_site/`).
- Pesos preentrenados de seis codificadores de estructura con licencias y verificacion de integridad.
- No es un modelo de chat: no hay generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion del benchmark del articulo: descargar el repositorio y ejecutar las tablas de resultados y scripts de analisis enlazados para replicar las comparaciones entre los 33 codificadores sin reentrenar nada.
- Seleccion de codificador para una tarea concreta: usar los embeddings downstream y los manifiestos para comparar, por ejemplo, ESM2-650M frente a un codificador de estructura antes de fijar la arquitectura de un pipeline de prediccion.
- Auditoria de fuga de informacion en evaluaciones: emplear `encoder_input_audit.csv` y `encoder_atom_audit.csv` para comprobar si un codificador declarado multimodal esta leyendo realmente coordenadas, como ocurre con ProstT5.
- Diseno de controles de borrado de conceptos: usar los resultados de erasure controlados por capacidad de representacion como referencia metodologica al plantear experimentos propios de eliminacion de propiedades.
- Estudio de sensibilidad a la modalidad: reutilizar los embeddings de ESM3 y SaProt con la estructura retirada o con tokens 3Di barajados para medir cuanto de la puntuacion depende de la entrada estructural.
- Validacion en datos no vistos: emplear las cohortes de CATH 4.4 ausentes de CATH 4.3 y las proteinas downstream nunca puntuadas para comprobar generalizacion de un metodo de evaluacion.
- Analisis de representaciones a nivel de residuo: usar `masif_site/` y las sondas por residuo para estudiar tareas de interfaz que el readout pooled oculta.
- Reutilizacion de pesos de codificadores de estructura: los seis checkpoints con licencias y `SHA256SUMS` permiten montar un extractor de embeddings propio con verificacion de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el diseno del benchmark (33 codificadores, 21 sondas sobre 19.461 dominios de CATH 4.3, diez tareas downstream) y remite a las tablas de resultados del codigo, pero no incluye cifras concretas.

## Requisitos de hardware

- Almacenamiento: 193,3 GB de repositorio completo; 180,2 GB en la release actual (3.028 archivos). El bloque mayor es `probing_embeddings/` con 111,6 GB, seguido de `extract/ab_modality/` con 24,9 GB y `masif_site/` con 23,5 GB.
- Descarga selectiva: es posible bajar solo un subconjunto (por ejemplo `checkpoints/`, 0,16 GB, o `extract/manifest/`, 0,12 GB) si no se necesita la suite completa.
- VRAM para inferencia: no disponible. Depende del codificador elegido; el panel incluye modelos desde ESM2-8M (ancho 320) hasta ESM2-3B (ancho 2560), y codificadores de estructura cuyo consumo no se detalla.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para el codificador de mayor tamano del panel (ESM2-3B) seria esperable una GPU de datacenter, pero el repositorio no publica requisitos.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El consumo previsto es mediante los scripts de extraccion del repositorio de codigo enlazado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con alternativas de la misma categoria, sino un artefacto de benchmark que agrega 33 codificadores. Las alternativas pertinentes serian los propios codificadores incluidos en el panel (ESM-1b, ESM2 en varias tallas, ProtBert, Ankh, ProstT5, SaProt, ESM3, GVP, GCPNet, MACE), cuyas comparativas estan en las tablas del articulo y no en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo utilizable para generacion de texto ni para tareas fuera del dominio de proteinas.
- El articulo es un envio anonimo a ICLR 2027: los resultados no han pasado revisión por pares y el autor del repositorio es anonimo.
- La model card advierte de que una release anterior fue eliminada; conviene verificar la seccion "Earlier release (removed)" antes de citar versiones previas.
- La licencia MIT del repositorio no cubre necesariamente los pesos de los seis codificadores de estructura: la model card indica que los checkpoints incluyen sus propias licencias, que deben revisarse por separado antes de uso comercial.
- Los embeddings incluidos son de codificadores de terceros; sus condiciones de uso dependen de la licencia de cada codificador original.
- El repositorio ocupa 193,3 GB, lo que exige planificar almacenamiento y ancho de banda; la descarga completa no es viable en entornos con cuotas reducidas.
- El tamano del repo y la fecha de actualizacion (2026-11-30) indican que puede cambiar; fijar una revision concreta para reproducibilidad.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto porque no aplican a un artefacto de embeddings; la limitacion relevante es la cobertura del benchmark (CATH 4.3/4.4 y diez tareas downstream).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Anonymoususer2223/ProtCompass_Embeddings
- Codigo, tablas de resultados y scripts de analisis: https://anonymous.4open.science/r/ProEmbedEva-C4F6
- Estructuras predichas para cuatro tareas downstream (dataset): https://huggingface.co/datasets/Anonymoususer2223/ProtEnv
