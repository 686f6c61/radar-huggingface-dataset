# microbiome-informatics/sanntis

## Resumen

SanntiS es un modelo bioinformatico para la deteccion de clusters genicos de biosintesis (BGC, biosynthetic gene clusters) en secuencias procariotas y eucariotas. Lo desarrolla el grupo microbiome-informatics y se distribuye como un bundle de modelos dentro de la libreria Python `sanntis` (version 1.2.0), publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje: es un pipeline de clasificacion de regiones genomicas que transforma anotaciones de dominios proteicos de InterProScan en predicciones de BGC con clase MIBiG y rutas NPClassifier.

El problema que resuelve es la anotacion automatica del metabolismo secundario microbiano, una tarea clave en descubrimiento de antibioticos y productos naturales. A partir de las anotaciones de InterProScan (14 bases de datos miembro, vocabulario de 6663 tokens), un detector Conv1D + BiLSTM entrenado con 3 semillas puntua cada CDS, un post-filtro RandomForest descarta regiones con alta probabilidad de no ser BGC y dos cabezas adicionales asignan clase MIBiG y ruta/superclase NPClassifier.

Es relevante porque ofrece una alternativa ligera (0.2 GB de repo) y reproducible a antiSMASH para el cribado de genomas, con integridad verificable mediante hashes sha256 y sin pickles: detectores en safetensors, modelos sklearn en skops y referencia kNN en npz disperso. Su punto de operacion (t\* = 0.2) prioriza recall sobre precision, con una precision BGC de 0.706 y un recall macro de 0.929 en validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D + BiLSTM (detector de tokens, 3 semillas) + RandomForest post-filtro y cabeza de clase MIBiG + ensemble NPClassifier (RandomForest + regresion logistica + kNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre regiones genomicas completas, sin ventana fija declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y skops, sin cuantizacion documentada) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (detectores), skops (sklearn), npz disperso (referencia kNN) |

Otros datos tecnicos: version sanntis 1.2.0, fit production, vocabulario de 6663 tokens (incluye 3 especiales), caracteristicas de InterProScan 6.0.3.0 e InterPro 107.0, punto de operacion t\* = 0.2 con histeresis baja de 0.15, post-filtro RF que descarta regiones con P(non-BGC) >= 0.8.

## Arquitectura y entrenamiento

El pipeline combina varias etapas. El detector principal es una red Conv1D + BiLSTM entrenada con 3 semillas y 6 epocas (epoca mediana de mejor CV). Cada CDS recibe la media de las puntuaciones de sus tokens; los CDS sin hits de InterPro heredan la puntuacion menor de sus vecinos anotados y las regiones no se fusionan a traves de huecos. Sobre las regiones candidatas actua un RandomForest que elimina las que superan P(non-BGC) >= 0.8, y dos cabezas asignan clase MIBiG y ruta/superclase NPClassifier mediante un ensemble de RandomForest, regresion logistica y kNN.

Los datos de entrenamiento incluyen 2795 BGC positivos externos en formato MIBiG, deduplicados con Dice compuesto >= 0.974 y descartando loci de mas de 200 kb o sin CDS. Los negativos provienen del genome pool v2 (genomas procariotas y eucariotas con sus BGC nativos enmascarados con antiSMASH 8.0.1), con 1771 fondos eucariotas, 6689 fondos procariotas, 1497 chunks eucariotas, 6447 chunks procariotas, 499 positivos eucariotas y 2149 positivos procariotas. El bundle verifica cada archivo contra `manifest.json` al cargar y no contiene pickles.

## Capacidades

- Deteccion de BGC en secuencias nucleotidicas procariotas (FASTA, con llamada de genes via pyrodigal).
- Deteccion en GenBank con traducciones CDS o en FASTA proteico con GFF3 de sus CDS, tanto para procariotas como eucariotas.
- Acepta anotaciones InterProScan 5.76+ / 6.x precalculadas (TSV), evitando contenedores.
- Asignacion de clase MIBiG a cada region detectada.
- Prediccion de ruta y superclase NPClassifier de los productos.
- Salida en GFF3 con una feature `CLUSTER` por region (campos `bgc_class`, `p_non_bgc`, `npc_pathway`, `npc_superclass`, `npc_pathway_key_domains_unsupported`).
- Tabla de regiones, puntuaciones por CDS y JSON para sideloader de antiSMASH.
- Control de calidad de cobertura de anotaciones con aviso ante deriva de version de InterProScan o InterPro.
- No soporta tool calling, agentes ni capacidades linguisticas: no es un LLM.

## Casos de uso

- Cribado masivo de genomas bacterianos: procesar lotes de FASTA procariotas con `sanntis predict` para priorizar cepas con BGC de interes antes de secuenciacion o cultivo, gracias al alto recall macro (0.929) que minimiza falsos negativos.
- Descubrimiento de antibioticos: combinar la clase MIBiG predicha con la ruta NPClassifier para filtrar regiones candidatas a policetidos, peptidos no ribosomales o terpenos en programas de bioprospeccion.
- Integracion en pipelines existentes de antiSMASH: usar el JSON sideloader para anadir las predicciones de SanntiS a una instalacion de antiSMASH y contrastar resultados entre ambas herramientas.
- Analisis de metagenomas ensamblados: pasar anotaciones InterProScan precalculadas con `--ips-tsv` para evitar contenedores y ejecutar la prediccion en entornos HPC sin Docker.
- Genomica de hongos: aplicar el modelo a genomas fungicos, el unico dominio eucariota cubierto en entrenamiento, para localizar BGC de metabolitos secundarios en cepas industriales o patogenas.
- Anotacion reproducible en publicaciones: el manifest con sha256 y la ausencia de pickles permiten citar una revision concreta del modelo y verificar la integridad de los pesos en cada ejecucion.
- Docencia y prototipado: el repo de 0.2 GB y la API Python (`SanntisModel.from_pretrained`) permiten montar un cuaderno de demostracion de anotacion de BGC sin infraestructura pesada.

## Benchmarks y rendimiento

Metricas en espacio ORF; validacion con predicciones out-of-fold agrupadas de la validacion cruzada sobre datos de entrenamiento.

| Dataset | Precision_T | Recall_macro_T | F1_macro_T | Precision BGC | Recall macro BGC | F2_macro |
|---|---|---|---|---|---|---|
| Validacion (CV, OOF agrupado) | 0.490 | 0.876 | 0.628 | 0.706 | 0.929 | 0.874 |

El punto de operacion se fijo con el objetivo de precision BGC >= 0.80 en validacion, objetivo que no se alcanzo (se queda en 0.706). No se han publicado resultados de benchmarks frente a antiSMASH u otras herramientas en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; es un modelo pequeno (repo de 0.2 GB) que puede ejecutarse en CPU. No se documentan requisitos de GPU.
- GPU recomendadas: no disponibles; el flujo tipico es CPU para la inferencia y contenedores Docker para InterProScan.
- GPU de consumo: irrelevante para el modelo; el cuello de botella es InterProScan, que puede beneficiarse de CPU multinucleo y, opcionalmente, aceleracion.
- Despliegue: CLI `sanntis` (con `--container-engine docker` para InterProScan 6 o `--ips-tsv` con anotaciones precalculadas) y API Python (`SanntisModel`, `Predictor`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Herramienta | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SanntiS 1.2.0 | Conv1D + BiLSTM + RF + NPClassifier | FASTA/GenBank + InterProScan | GFF3, tabla de regiones, JSON antiSMASH | Apache-2.0 | Hugging Face, pip |
| antiSMASH 8.0.1 | Pipeline de reglas y HMMs | Genoma completo | GFF3, HTML, JSON | Open source (consultar terminos) | Web y local |
| deepBGC | Red neuronal (BiLSTM) sobre Pfam | Proteinas + dominios Pfam | BGC y clase quimica | Open source | GitHub |
| GECCO | Modelo generativo de lenguaje proteico | Proteinas | BGC con clase | Open source | GitHub |

La comparacion cuantitativa de rendimiento entre estas herramientas no esta disponible en la informacion proporcionada; SanntiS solo publica metricas internas de validacion cruzada.

## Limitaciones y advertencias

- Dependencia estricta de InterProScan e InterPro: predicciones con otras versiones derivan; el modelo avisa y reporta QC de cobertura, y los genes sin anotar no aportan senal.
- Cobertura eucariota limitada a hongos: algas, plantas y protistas quedan fuera del dominio de entrenamiento.
- Menor recall en familias de BGC con baja similitud a MIBiG frente a casi duplicados.
- `p_non_bgc` y las puntuaciones NPClassifier no son probabilidades calibradas; los niveles de abstencion NPC se fijan en 0.9 / 0.8 de precision en validacion.
- `npc_pathway_key_domains_unsupported` es una pista, no un veredicto: la mayoria de llamadas erroneas si contienen los dominios clave (hibridos, tailoring), y rutas con baja cobertura de reglas en CV aparecen como `na`.
- Precision BGC de 0.706 en validacion: por debajo del objetivo de 0.80, lo que implica una tasa de falsos positivos apreciable en cribados.
- Licencia Apache-2.0 para los pesos, pero los datos de entrenamiento tienen licencias propias (MIBiG CC BY 4.0, GTDB CC BY-SA 4.0, negativos CC BY-SA 4.0); revisar atribucion antes de uso comercial.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microbiome-informatics/sanntis
- Dataset de entrenamiento: https://huggingface.co/datasets/microbiome-informatics/sanntis-training-data
- Repositorio de datos y analisis: https://huggingface.co/microbiome-informatics/sanntisv1-data-and-analysis
- MIBiG: https://mibig.secondarymetabolites.org (Zdouc et al., Nucleic Acids Research 2025, doi:10.1093/nar/gkae1115)
- GTDB: https://gtdb.ecogenomic.org (Parks et al., Nucleic Acids Research 2022, doi:10.1093/nar/gkab776)
- InterPro: https://www.ebi.ac.uk/interpro (Blum et al., Nucleic Acids Research 2025, doi:10.1093/nar/gkae1082)
- NPClassifier: https://npclassifier.gnps2.org (Kim et al., Journal of Natural Products 2021, doi:10.1021/acs.jnatprod.1c00399)
- antiSMASH: https://antismash.secondarymetabolites.org (Blin et al., Nucleic Acids Research 2025, doi:10.1093/nar/gkaf334)
