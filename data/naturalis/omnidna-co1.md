# naturalis/OMNIDNA-CO1

## Resumen

OMNIDNA-CO1 es un modelo de clasificación taxonómica jerárquica de secuencias de ADN mitocondrial, concretamente del marcador Cytochrome c Oxidase Subunit I (COI-5P / CO1), desarrollado por Naturalis Biodiversity Center y colaboradores. Se obtiene mediante fine-tuning del encoder genómico Omni-DNA-20M (zehui127/Omni-DNA-20M) y predice simultáneamente cinco rangos taxonómicos —phylum, class, order, family y genus— sobre organismos del reino Animalia (Metazoa).

El modelo resuelve el problema de identificar especímenes animales a partir de su código de barras genético COI sin requerir alineamiento contra bases de referencia ni búsqueda BLAST, lo que lo hace adecuado para pipelines de alta throughput en biodiversidad, biomonitoreo y taxonomía molecular. Es relevante ahora porque el código de barras COI es el estándar de facto en identificación de insectos y metazoos, y este modelo ofrece una alternativa neuronal entrenada sobre 879.565 secuencias curadas de BOLD (snapshot de marzo de 2026).

El paquete incluye un checkpoint PyTorch (omnidna_co1.pt) y mapeos serializados de etiquetas (label_encoders.json), con licencia MIT y un tamaño de repositorio de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer Omni-DNA-20M con cabecera multi-salida personalizada (MultiHeadTaxonomyModel) |
| Parametros totales | no disponible (modelo base Omni-DNA-20M, cifra exacta no indicada en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_seq_length = 1024 tokens (durante entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de ADN); la model card declara «en» para metadatos |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (.pt) con diccionario de estado; requiere trust_remote_code=True |

## Arquitectura y entrenamiento

OMNIDNA-CO1 envuelve el encoder Omni-DNA-20M en una clase personalizada MultiHeadTaxonomyModel con cinco cabeceras de clasificación, una por rango taxonómico (phylum, class, order, family, genus). El checkpoint omnidna_co1.pt almacena model_state_dict, encoder_name, num_classes_per_level y encoder_revision; la decodificación se realiza con label_encoders.json. El entorno requiere Python 3.10, torch>=2.2,<2.5, transformers>=4.46, accelerate>=1.1 y einops.

Los datos provienen de BOLD (BOLD_Public.27-Mar-2026.COI-5P.fasta). De 1.500.000 registros brutos se eliminaron 14.427 entradas no animales; tras recorte con el primer leray_coi_fwd (GGWACWGGWTGAACWGTWTAYCCYCC, hasta 2 mismatches) se descartaron 223.319 registros, quedando 1.262.254 secuencias curadas. La estandarización a ACGT en mayúsculas con fracción máxima de bases ambiguas de 0,05 y la limpieza taxonómica «default_v1» precedieron a la deduplicación (561.553 hashes únicos, 16.558 descartados por conflicto taxonómico). El conjunto final de 1.100.939 secuencias se dividió de forma estratificada por familia: 879.565 de entrenamiento (79,89%), 107.607 de validación (9,77%) y 113.767 de test (10,33%). El fine-tuning se ejecutó durante 10 épocas con max_seq_length=1024, alcanzando una pérdida final de entrenamiento de 4,5327 y de validación de 5,9437.

## Capacidades

- Clasificación taxonómica jerárquica simultánea en cinco rangos: phylum, class, order, family y genus.
- Diseñado específicamente para el marcador mitocondrial COI-5P de metazoos, con especial orientación a Insecta.
- Inferencia directa sobre secuencias con recorte mediante el primer leray_coi_fwd.
- Decodificación determinista de etiquetas mediante label_encoders.json.
- Soporte de taxonomía estandarizada; no soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo de lenguaje).
- Multilenguaje: no aplica a la tarea (entrada de ADN); la model card solo declara inglés en metadatos.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Identificación de insectos en inventarios de biodiversidad: clasificar lotes de códigos de barras COI-5P de muestras de campo a nivel de género o familia como cribado previo a la revisión taxonómica de expertos, aprovechando la precisión de 93,16% en familia y 80,76% en género.
- Biomonitoreo ambiental con ADN ambiental o metabarcoding: procesar miles de lecturas COI-5P en un pipeline de alta throughput para estimar composición taxonómica de comunidades animales, evitando la alineación contra bases de referencia.
- Control de plagas y vigilancia fitosanitaria: detectar de forma rápida la identidad taxonómica de insectos interceptados en puertos o cultivos a partir de su código de barras.
- Validación de anotaciones en bases de datos públicas: usar las predicciones de los cinco rangos como cribado de coherencia taxonómica sobre registros de BOLD o GenBank.
- Pipelines de MLOps en instituciones de historia natural: integrar el modelo en el repositorio naturalis-taxonomy-classifier-mlops para clasificación automatizada de especímenes con trazabilidad de versión de encoder y mapeos.
- Docencia y experimentación con modelos genómicos: utilizar Omni-DNA-20M como base para fine-tuning en otros marcadores (ITS, 16S) o en otros rangos taxonómicos.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card:

| Rango taxonomico | Accuracy | Macro-F1 |
|---|---|---|
| Phylum | 99,96% | 0,9373 |
| Class | 99,62% | 0,9389 |
| Order | 97,83% | 0,9383 |
| Family | 93,16% | 0,8696 |
| Genus | 80,76% | 0,6665 |

No se han publicado resultados de benchmarks en la informacion disponible. Los datos de validación son los únicos reportados; no constan métricas de test.

## Requisitos de hardware

- VRAM: no disponible; el repo ocupa 0,9 GB, con un encoder base de 20 M de parámetros, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: no se indican en la model card; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4090, A100, H100) permite la inferencia.
- Despliegue: PyTorch con transformers (transformers>=4.46), accelerate y trust_remote_code=True; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naturalis/OMNIDNA-CO1 | no disponible (base Omni-DNA-20M) | 1024 tokens (entrenamiento) | Clasificación taxonómica COI-5P (5 rangos) | MIT | Hugging Face + GitHub |
| zehui127/Omni-DNA-20M | no disponible | no disponible | Encoder genómico general | no disponible | Hugging Face |
| Alternativas de clasificación COI (p. ej. BLAST, clasificadores supervisados) | no disponible | no disponible | Clasificación taxonómica | variable | no disponible |

La model card no incluye comparaciones con otros clasificadores de COI, por lo que no se dispone de métricas comparativas frente a BLAST o clasificadores clásicos.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente con metazoa y el marcador COI-5P; no apto para plantas, hongos, bacterias ni otros marcadores.
- Sesgo de muestreo: los datos provienen de BOLD, con posible sobrerrepresentación de insectos y de regiones geográficas mejor muestreadas.
- Riesgo de clasificación errónea en géneros raros o poco representados: el Macro-F1 en género cae a 0,6665, frente a 0,9389 en clase.
- Requiere trust_remote_code=True y la clase MultiHeadTaxonomyModel del repositorio naturalis-taxonomy-classifier-mlops; no se carga con AutoModel estándar.
- Secuencias excluidas: bases ambiguas superiores al 5% y fallos de alineación con el primer leray_coi_fwd (hasta 2 mismatches) quedan fuera.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía; no hay modelo card de limitaciones de sesgo detalladas.
- No es un modelo generativo; no produce explicaciones ni texto, solo logits de clase por rango taxonómico.
- No se publican métricas de test ni evaluación independiente; las cifras reportadas proceden del conjunto de validación.

## Enlaces

- Hugging Face: https://huggingface.co/naturalis/OMNIDNA-CO1
- Modelo base: https://huggingface.co/zehui127/Omni-DNA-20M
- Código y pipeline: https://github.com/naturalis/taxonomy-classifier-mlops
- Contacto: Logambal Madhuanand (Naturalis Biodiversity Center)
