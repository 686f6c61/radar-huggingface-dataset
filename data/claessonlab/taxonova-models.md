# claessonlab/taxonova-models

## Resumen

Taxonova es un clasificador de secuencias de amplicones de ARNr 16S y de operones de ARNr que asigna cada lectura a un linaje taxonomico desde dominio hasta especie, proporcionando una confianza calibrada en cada rango. Lo desarrolla el Claesson Lab (University College Cork y APC Microbiome Ireland) y se publico en PLoS Computational Biology en 2026. El repositorio de Hugging Face es un espejo de los checkpoints adjuntos a las releases de GitHub del paquete `taxonova`, que los descarga automaticamente en el primer uso y verifica su sha256.

El modelo resuelve un problema clasico de la metagenomica de amplicones: la asignacion taxonomica rapida y con control de error a nivel de especie sobre lecturas cortas de secuenciacion. Frente a clasificadores basados en alineamiento o en k-mers, Taxonova emplea una red neuronal profunda (checkpoints PyTorch) entrenada sobre Greengenes2 2024.09 para las variantes 16S y sobre GROND (build GTDB R207) para el operon. El repositorio ocupa 5,1 GB e incluye siete checkpoints estables y cinco obsoletos.

La relevancia actual radica en que cubre las regiones hipervariables mas usadas en estudios de microbioma (V3-V4, V4, V4-V5, V5-V7, gen 16S completo y operon 16S-ITS-23S) con un punto de operacion calibrado (umbrales de genero y especie) y una compuerta de especie basada en centroides, lo que permite integrarlo en pipelines de analisis sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda (checkpoint PyTorch); detalles de capas no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre lecturas de amplicon, no sobre texto) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` en precision de entrenamiento) |
| Idiomas soportados | no aplica (clasificacion de secuencias biologicas) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`.pt`) con pesos, codificadores de etiquetas y taxonomia embebidos |

## Arquitectura y entrenamiento

Taxonova es un clasificador neuronal que recibe secuencias de amplicon y produce, para cada rango taxonomico (dominio, filo, clase, orden, familia, genero y especie), una etiqueta y una confianza. Los checkpoints incluyen no solo los pesos de la red, sino tambien los codificadores de etiquetas y la taxonomia, de modo que el paquete `taxonova` puede cargarlos y ejecutar la inferencia de extremo a extremo. La version 26.11 anade a los pesos de 26.10 un punto de operacion calibrado (umbrales de genero y especie), una tabla de centroides de especie para la compuerta de especie y ajustes de reglas de etiquetado; la 26.11.1 de V4-V5 incorpora ademas una compuerta de especie.

El entrenamiento se realizo sobre Greengenes2 2024.09 para todos los modelos 16S y sobre GROND (build GTDB R207) para el modelo de operon. Los nombres de especie siguen la nomenclatura GTDB. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicables en este dominio). La evaluacion del metodo y su rendimiento se describen en el articulo de PLoS Computational Biology citado.

## Capacidades

- Clasificacion taxonomica de lecturas de amplicon 16S rRNA desde dominio hasta especie, con una confianza por rango.
- Cobertura de multiples regiones hipervariables: V4, V4-V5 (cebadores 515F-Y / 926R), V3-V4, V5-V7 y gen 16S completo (V1-V9).
- Clasificacion de operones de ARNr completos (16S-ITS-23S) mediante el modelo entrenado sobre GROND.
- Salida con umbrales calibrados de genero y especie (punto de operacion 26.11) y compuerta de especie basada en centroides.
- Integracion como CLI (`taxonova classify reads.fasta --model v4`) y como paquete Python instalable via pip.
- Uso en navegador mediante la aplicacion web alojada en Hugging Face Spaces.
- Verificacion de integridad de los checkpoints mediante sha256.
- No soporta tool calling, agentes, vision ni audio: es un modelo de dominio especifico para bioinformatica.

## Casos de uso

- Perfilado de microbioma en estudios de 16S V4: el modelo `v4` clasifica lecturas de la region V4 contra Greengenes2 y devuelve linajes con confianza, adecuado para pipelines estandar de Qiime2 o QIIME donde se sustituye el clasificador por asignacion neuronal.
- Analisis de datos V3-V4 de Illumina MiSeq: el checkpoint `v3v4` esta entrenado especificamente para esa region, la mas comun en estudios clinicos y ambientales, evitando el sesgo de usar un modelo V4 sobre lecturas V3-V4.
- Clasificacion de lecturas V4-V5 con cebadores 515F-Y / 926R: el modelo `v4v5` (version 26.11.1 con compuerta de especie) cubre protocolos de secuenciacion de amplicon largo y permite asignacion a especie con umbral calibrado.
- Resolucion taxonomica a nivel de especie en estudios de operon: el modelo `operon` sobre GROND permite clasificar construcciones 16S-ITS-23S, utiles cuando se necesita mayor poder discriminante que el 16S solo.
- Analisis de secuencias V5-V7 en plataformas que generan lecturas en esa region: el checkpoint `v5v7` evita reentrenar y ofrece un punto de operacion consistente con el resto de modelos.
- Clasificacion rapida en entornos sin GPU: al ser un checkpoint PyTorch ligero en comparacion con modelos genomicos grandes, puede ejecutarse en CPU para lotes de lecturas, integrándose en scripts de control de calidad o en notebooks de exploracion.
- Uso interactivo en docencia o revision rapida: la aplicacion web en Hugging Face Spaces permite probar secuencias sin instalar nada, util para validar resultados antes de lanzar un pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion del metodo se remite al articulo Kakabra et al., PLoS Comput Biol 2026;22(10):e1014912, que no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un clasificador de secuencias de amplicon, el consumo es muy inferior al de un LLM y probablemente quepa en CPU, pero no se confirma en la informacion.
- GPU recomendadas: no disponibles; no se especifican requisitos minimos ni modelos probados.
- Compatibilidad con GPU de consumo: no confirmada; el paquete se instala via pip y usa PyTorch, por lo que podria ejecutarse en RTX 4090 o similares si el checkpoint lo permite, pero no hay dato oficial.
- Opciones de despliegue: paquete `taxonova` (CLI y API Python), aplicacion web en Hugging Face Spaces; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de clasificadores comparables (por ejemplo, clasificadores basados en naive Bayes o en alineamiento como los de QIIME2, o herramientas como IDTAXA o dada2). Por tanto, la comparativa cuantitativa no esta disponible. A nivel cualitativo, Taxonova se distingue por ofrecer confianza calibrada por rango, cobertura de seis regiones de amplicon y un modelo especifico de operon, con licencia MIT.

## Limitaciones y advertencias

- Los modelos 16S estan entrenados exclusivamente sobre Greengenes2 2024.09; la clasificacion fuera de esa referencia puede degradarse.
- Los archivos V4-V5 de SILVA y RDP de la version 26.11.0 se retiraron a partir de 26.11.1 y solo se mantienen por compatibilidad; no deben usarse en instalaciones nuevas.
- Existen limitaciones conocidas del modelo V4-V5 documentadas en el CHANGELOG del repositorio de GitHub; deben revisarse antes de usarlo en produccion.
- Los checkpoints se cargan con `torch.load`, que ejecuta pickle de Python: solo deben usarse archivos de este repositorio o de las releases de GitHub, verificando el sha256.
- Los archivos marcados como deprecated no deben emplearse en pipelines nuevos; estan pensados para versiones antiguas de taxonova.
- No se proporcionan datos sobre sesgos, tasas de alucinacion (no aplica en el sentido de LLM) ni cobertura de especies raras; la evaluacion formal esta en el articulo.
- La licencia MIT permite uso comercial, pero debe citarse el articulo y respetarse la nomenclatura GTDB en las salidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/claessonlab/taxonova-models
- Repositorio GitHub: https://github.com/kardokhk/taxonova
- Releases de GitHub: https://github.com/kardokhk/taxonova/releases
- Documentacion de modelos: https://github.com/kardokhk/taxonova/blob/main/docs/models.md
- Limitaciones conocidas: https://github.com/kardokhk/taxonova/blob/main/CHANGELOG.md#known-limitations
- Aplicacion web: https://huggingface.co/spaces/claessonlab/Taxonova
- Incidencias: https://github.com/kardokhk/taxonova/issues
- Articulo: Kakabra K, Patel S, Temko A, Claesson MJ. Taxonova: deep learning enables fast and confidence-aware microbiome species-level amplicon classification. PLoS Comput Biol. 2026;22(10):e1014912. doi:10.1371/journal.pcbi.1014912
