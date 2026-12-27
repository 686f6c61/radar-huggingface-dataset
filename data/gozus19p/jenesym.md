# gozus19p/JENeSyM

## Resumen

JENeSyM (Joint Embedding Neural Symbolic Model) es un modelo neuro-simbolico desarrollado por gozus19p que representa conceptos de WordNet como puntos en una bola de Poincare hiperbolica de 128 dimensiones. Acompana al manuscrito *"Does Ontological Pretraining Help Alignment with Human Similarity Judgments? A Falsification-Driven Study of Symbolic Embeddings in Poincare Space"* (MDPI *Machine Learning and Knowledge Extraction*, en revision). El modelo no realiza pre-entrenamiento textual a gran escala: cada frase se "aterriza" en WordNet mediante POS-tagging, lematizacion y desambiguacion de sentidos (WSD) con un LLM, y se puntua unicamente a partir de los embeddings hiperbolicos de los conceptos resultantes.

Su relevancia actual es metodologica: el repositorio contiene todos los artefactos para reproducir los resultados con K = 6 semillas de entrenamiento, evaluaciones por semilla, agregaciones y experimentos auxiliares. Incluye ademas una errata que retira una afirmacion previa sobre regularizacion ontologica. El pipeline es de similitud de frases (`sentence-similarity`) y esta orientado a investigacion sobre alineamiento con juicios humanos de similitud (STS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica: grounding en WordNet + embeddings en bola de Poincare (128 dim, c = 1); sin pre-entrenamiento textual masivo |
| Parametros totales | no disponible (repo de 9,3 GB; ~465K entidades WordNet como puntos en B^128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo por pares de frases; no procesa secuencias largas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoints .pth (PyTorch); MD5 en `checksums.md5` |

## Arquitectura y entrenamiento

El pipeline consta de cinco etapas: (1) POS-tagging, lematizacion y desambiguacion de sentidos asistida por LLM (DeepSeek V4 Flash via OpenRouter, respuestas cacheadas en disco); (2) extraccion de una ABox por frase mediante consultas SPARQL al grafo RDF de WordNet, restringida a una lista blanca de 20 predicados; (3) pre-entrenamiento ontologico de synsets, WordSenses y wordforms (~465K entidades) en la bola de Poincare B^128 con c = 1, usando Riemannian Adam y una perdida de cinco terminos (subsuncion con margin ranking, radial hierarchy hinge y cono de entailment; tipado; WordSense-to-Synset; perdida de wordform ponderada por polisemia; y perdida generica de roles basada en distancia); (4) control de inicializacion aleatoria con N(0, 10^-2); y (5) agregacion de frases mediante centroide de Frechet ponderado o matching hungaro (LSA) sobre distancias hiperbolicas.

El post-entrenamiento supervisado por similitud solo actualiza los embeddings de entidades, con perdida Pearson diferenciable sobre el split de train de STS-B y early stopping en validacion. Todas las evaluaciones del manuscrito usan matching hungaro en inferencia, mientras que los nombres de checkpoint ("centroid", "LSA") se refieren al objetivo de post-entrenamiento. La regularizacion ontologica fue retirada tras detectar un bug de punto de entrada que impedia que sus gradientes llegaran al modelo optimizado y guardado; no se reporta ningun resultado con regularizacion ontologica.

## Capacidades

- Similitud semantica de pares de frases mediante grounding en WordNet y geometria hiperbolica.
- Similitud textual semantica (STS), evaluada sobre SICK-R y STS-B.
- Desambiguacion de sentidos de palabras (WSD) zero-shot asistida por LLM externo.
- Extraccion simbolica de afirmaciones (ABox) mediante SPARQL sobre WordNet RDF.
- Representacion jerarquica de taxonomia (relaciones de hiponimia/subsumcion) en la bola de Poincare.
- Capacidad multilingue: no disponible; solo ingles, dependiente de WordNet.
- Tool calling / function calling: no disponible.
- Razonamiento agente multi-paso: no disponible.
- Capacidades generativas de texto: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Investigacion academica sobre embeddings hiperbolicos: reproducir los resultados del manuscrito con las 6 semillas y los experimentos de ablacion incluidos en el repositorio.
- Estudio de alineamiento con juicios humanos de similitud: evaluar con Pearson y Spearman sobre SICK-R y STS-B en un protocolo reproducible.
- Analisis de posicion jerarquica de conceptos: usar la geometria de la bola de Poincare para medir distancia de hiponimia entre synsets de WordNet.
- Benchmarking de agregacion de frases: comparar centroide de Frechet ponderado frente a matching hungaro (LSA) en tareas de similitud.
- Base para modelos neuro-simbolicos: servir como referencia o linea base con control de inicializacion aleatoria en investigacion de grounding simbolico.
- Auditoria de reproducibilidad: validar checksums MD5, configuracion y particiones de semillas para replicar resultados experimentales.
- Deteccion de fuga de datos mediante el filtro zero-overlap validado en el paper (Tablas 2 y 4, semilla 42).

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que las metricas reportadas son medias +/- IC del 95 % sobre 6 semillas para Pearson y Spearman Correlation, pero no incluye los valores concretos.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 9,3 GB y contiene multiples checkpoints de 6 semillas.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente si para una sola semilla (embeddings de 128 dimensiones), aunque no se aportan cifras de memoria.
- Opciones de despliegue: PyTorch (.pth). La model card no menciona integracion con vLLM, llama.cpp, Ollama ni TGI; no disponible como servicio estandar.
- Latencia y throughput: no disponible. Depende del pipeline externo (LLM de WSD, SPARQL, matching hungaro).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JENeSyM | Neuro-simbolico, embeddings en bola de Poincare | no disponible | no aplica | other | Hugging Face (gozus19p/JENeSyM) |
| Sentence-BERT (sentence-transformers) | Siames Transformer para similitud de frases | ~110M (base) | 512 tokens | Apache-2.0 | Ampliamente disponible |
| Sentence Transformer con embedding no simbolico (controles del paper) | Embeddings aleatorios / post-entrenados sin ontologia | 128 dim | no aplica | other | Incluidos en este repositorio |

No hay modelos comparables exactamente equivalentes (neuro-simbolicos con WordNet hiperbolico) documentados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: heredados de WordNet (cobertura, granularidad y sesgos de sentido) y del LLM usado para WSD.
- Riesgo de alucinacion: el WSD lo realiza un LLM externo; el modelo no genera texto libre.
- Limitaciones de contexto e idioma: solo ingles; no procesa contextos largos, opera por pares de frases.
- Restriccion de licencia: etiqueta `other`; no se especifican terminos para uso comercial. Revisar el fichero de licencia antes de produccion.
- Caveat importante: una afirmacion previa sobre regularizacion ontologica ha sido retirada por un bug en el pipeline; existen advertencias sobre artefactos historicos retenidos en `results/ablations/README.md`.
- No hay resultados de benchmarks publicados en la informacion disponible; la evaluacion queda sujeta al manuscrito en revision.
- Las respuestas de WSD se cachean en disco; sin la cache, la reproducibilidad depende del modelo LLM externo.
- 0 descargas y 0 likes en la fecha de consulta: no hay validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/gozus19p/JENeSyM
- Manuscrito del paper (make-4700893, MDPI Machine Learning and Knowledge Extraction, en revision): referenciado en la model card, sin URL directa disponible.
- Documentacion de la errata en el repositorio: `results/multi-seed/seed42-regeneration-report.md`
- Advertencias sobre artefactos historicos: `results/ablations/README.md`
- Dataset SICK-R: https://huggingface.co/datasets/mteb/sickr-sts
- Dataset STS-B: https://huggingface.co/datasets/sentence-transformers/stsb
