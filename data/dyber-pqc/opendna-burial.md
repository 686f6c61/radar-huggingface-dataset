# dyber-pqc/opendna-burial

## Resumen

OpenDNA Burial es un modelo de regresión por residuo derivado de ESM-2 (concretamente la variante `esm2_t30_150M_UR50D`) que predice el grado de enterramiento (burial) de cada aminoácido de una proteína. El enterramiento se expresa habitualmente como accesibilidad relativa al disolvente (RSA, relative solvent accessibility), una magnitud entre 0 y 1 que indica si un residuo está expuesto al agua o enterrado en el interior del plegamiento. El modelo lo desarrolla el usuario `dyber-pqc` y se publica bajo la licencia OpenDNA Community 1.0 con acceso restringido (gated) en Hugging Face.

La relevancia práctica es directa: la RSA por residuo alimenta tareas de predicción de estructura, identificación de sitios activos, diseño de mutaciones y anotación funcional de secuencias. En lugar de entrenar un predictor desde cero, esta ficha reutiliza el codificador ESM-2 de 150 millones de parámetros, ajustado con el dataset `dyber-pqc/opendna-burial`, y lo distribuye en la librería `opendna`, con lo que el pipeline de inferencia queda acotado a ese ecosistema.

La información pública disponible es mínima: el repositorio figura con 0,0 GB de tamaño, sin descargas ni likes, y no se han publicado resultados de benchmarks ni detalles del procedimiento de entrenamiento. Varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM-2 (fine-tuning de `facebook/esm2_t30_150M_UR50D`) para regresión por residuo |
| Parametros totales | ~150 M (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ESM-2 t30 soporta secuencias de hasta 512 residuos; dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | opendna-community-1.0 (etiquetada como `other` en la ficha) |
| Formato de pesos | no disponible (librería `opendna`; el repo declara 0,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `esm2_t30_150M_UR50D`, un codificador transformer de 30 capas y aproximadamente 150 millones de parámetros entrenado por Meta sobre secuencias de proteínas mediante enmascaramiento de residuos. La cabeza añadida en el fine-tuning es de regresión por residuo: para cada posición de la secuencia se emite un valor escalar que representa el grado de enterramiento (RSA). La librería asociada es `opendna`, y la ficha declara el modelo base como `biohub/esm2_t30_150M_UR50D` y como `facebook/esm2_t30_150M_UR50D` según la etiqueta, sin especificar cuál es la referencia definitiva.

No hay información pública sobre el volumen de tokens de proteínas del ajuste, la composición del dataset `dyber-pqc/opendna-burial`, la función de pérdida empleada (MSE, L1 o similar), la partición de entrenamiento/validación ni si se aplicó calibración o post-procesado. Tampoco se documenta el método de cálculo del ground truth (por ejemplo, DSSP o freesasa sobre estructuras del PDB), un dato crítico para interpretar los valores de salida.

## Capacidades

- Regresión por residuo de accesibilidad relativa al disolvente (RSA) sobre secuencias de proteínas.
- Generación de un vector de valores escalares con la misma longitud que la secuencia de entrada.
- Anotación de residuos expuestos frente a enterrados, útil para localizar superficies de interacción.
- Integración con el ecosistema `opendna` mediante la librería del mismo nombre.
- Base de codificación ESM-2 reutilizable para tareas derivadas (no documentada como capacidad expuesta).
- Capacidades de lenguaje natural, visión, audio, tool calling, agentes y modo de razonamiento: no disponibles o no aplicables.

## Casos de uso

- Anotación estructural de proteínas sin estructura experimental: dado un FASTA de nueva secuencia, el modelo devuelve la RSA por posición y permite inferir qué residuos quedan expuestos al disolvente y cuáles forman el núcleo hidrófobo, sin necesidad de predecir la estructura completa.
- Priorización de mutaciones de diseño: los residuos con RSA alto son candidatos a sustitución para mejorar solubilidad o reducir agregación; el modelo permite filtrar posiciones en bibliotecas de mutantes antes de síntesis experimental.
- Detección de sitios de unión y cavidades: los parches de residuos expuestos y contiguos suelen coincidir con interfases de interacción proteína-proteína o con bolsillos de unión de ligandos, lo que orienta análisis de docking y mutagénesis dirigida.
- Curaduría de datasets de estructura: al puntuar predictivamente conjuntos de secuencias sin estructura resuelta, se pueden seleccionar subconjuntos con el patrón de enterramiento esperado para entrenar otros modelos aguas abajo.
- Control de calidad de plegamientos: comparar la RSA predicha por el modelo con la calculada a partir de un modelo estructural propio sirve como comprobación cruzada de consistencia del plegamiento generado.
- Análisis de secuencias de anticuerpos o enzimas: la RSA por residuo permite distinguir regiones variables expuestas (paratopos) de regiones estructurales enterradas y orientar ingeniería de afinidad o estabilidad.
- Preprocesado en pipelines de biología computacional: integrar el modelo como etapa intermedia en un flujo que va de secuencia a anotación funcional, alimentando variables de entrada para modelos de clasificación posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2–2 GB en fp16/bf16 para un modelo de 150 millones de parámetros, más el activo asociado a la longitud de secuencia (secuencias de cientos de residuos añaden decenas de megas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; en la práctica, RTX 3060, RTX 4090, A10 o L4 son suficientes. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más de VRAM, y también en CPU para inferencia puntual.
- Opciones de despliegue: librería `opendna` según la ficha; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no están documentados y no se recomiendan sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opendna-burial | ~150 M | no disponible | no disponible | OpenDNA Community 1.0 | Hugging Face con acceso restringido (gated) |
| ESM-2 t30 150M | ~150 M | 512 residuos | no es un predictor de RSA de forma nativa | MIT (según repositorio de Meta) | Hugging Face público |
| ProtBert | ~420 M | hasta 512 tokens | no es un predictor de RSA de forma nativa | MIT | Hugging Face público |
| NetSurfP-3.0 | no disponible | no disponible | especializado en RSA, estado secundario y desorden | no disponible | servidor web |

La comparación se limita a características estructurales: no hay cifras de rendimiento publicadas para `opendna-burial`, por lo que no puede establecerse una jerarquía de precisión frente a los predictores especializados.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no puede acreditarse la calidad de las predicciones de RSA frente a predictores establecidos.
- No se documenta el método de ground truth ni la métrica de evaluación; los valores de salida podrían no ser directamente comparables con RSA calculada por DSSP o freesasa.
- Acceso restringido (gated): el uso en producción exige solicitar acceso en Hugging Face y aceptar las condiciones de la licencia.
- Licencia OpenDNA Community 1.0: las condiciones de uso comercial, redistribución y atribución no se detallan en la información disponible; deben revisarse antes de integrar el modelo en productos.
- El modelo hereda los sesgos del dataset de entrenamiento y del corpus proteómico de ESM-2, sesgado hacia proteínas de organismos modelo y estructuras del PDB sobredimensionadas.
- Riesgo de alucinación estructural: la regresión por residuo puede producir valores plausibles pero incorrectos en secuencias con baja homología respecto al conjunto de entrenamiento.
- Longitud de secuencia limitada por la arquitectura base (entorno a 512 residuos); proteínas grandes requieren fragmentación, lo que introduce artefactos en los bordes de los fragmentos.
- El repositorio declara 0,0 GB de tamaño y no se especifica el formato de pesos; la disponibilidad efectiva de los ficheros no está confirmada en la información pública.
- El estado del proyecto es incipiente (creado en diciembre de 2026, sin descargas ni likes): no hay garantía de mantenimiento ni de estabilidad de la interfaz `opendna`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dyber-pqc/opendna-burial
- Modelo base citado (etiqueta): https://huggingface.co/facebook/esm2_t30_150M_UR50D
- Modelo base citado (etiqueta): https://huggingface.co/biohub/esm2_t30_150M_UR50D
- Dataset declarado (referencia interna): dyber-pqc/opendna-burial
- Paper de ESM-2: https://doi.org/10.1126/science.ade2574 (publicado en Science, 2023)
- Repositorio oficial de ESM: https://github.com/facebookresearch/esm
