# GENTEL-Lab/EVA

## Resumen

EVA (Evolutionary Versatile Architect) es un modelo fundacional generativo de contexto largo para modelado y diseno universal de ARN, desarrollado por GENTEL-Lab y publicado en *Nature Machine Intelligence* (2026). Se trata de un transformer decoder-only con mezcla de expertos (MoE) de 1,4B parametros (con variantes densas de 21M, 145M y 437M) entrenado sobre OpenRNA v1, un atlas curado de 114 millones de secuencias de ARN de longitud completa que abarca todos los dominios de la vida.

El modelo resuelve dos problemas centrales en biologia computacional: la prediccion zero-shot de efectos mutacionales (fitness) mediante verosimilitud evolutiva y la generacion controlable de ARN en 11 clases distintas (mRNA, lncRNA, circRNA, tRNA, rRNA, miRNA, piRNA, sRNA, snRNA, snoRNA y ARN viral). Su relevancia radica en que unifica tareas que tradicionalmente requieren modelos especializados por familia de ARN, y lo hace sin fine-tuning gracias al condicionamiento por etiquetas de tipo de ARN y linaje taxonomico.

La arquitectura combina objetivos de entrenamiento Causal LM (CLM) y Generalized LM (GLM), lo que permite tanto generacion autoregresiva como infilling enmascarado. El contexto de 8.192 tokens y la licencia Apache-2.0 lo hacen adecuado para investigacion y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only + Mixture-of-Experts (MoE) |
| Parametros totales | 1,4B (variante principal); tambien 21M, 145M y 437M densos |
| Parametros activos | 8 expertos, top-2 (variante 1,4B MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma de la model card; el dominio real es secuencias de ARN) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch / SafeTensors (repositorios standalone recomendados) |

## Arquitectura y entrenamiento

EVA emplea un transformer decoder-only con capas de mezcla de expertos (8 expertos, enrutamiento top-2) en la variante de 1,4B parametros. Las variantes de 21M, 145M y 437M son densas. El modelo se entrena con dos objetivos complementarios: Causal LM (CLM) para generacion autoregresiva y Generalized LM (GLM) para infilling enmascarado, lo que habilita modos de generacion tanto secuenciales como de relleno de regiones objetivo. El condicionamiento se realiza mediante etiquetas de tipo de ARN y de linaje taxonomico, lo que permite controlar la generacion por clase funcional y por especie.

Los datos de entrenamiento provienen de OpenRNA v1, un conjunto de 114 millones de secuencias de ARN de longitud completa. La model card no detalla el numero exacto de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles. Entre las innovaciones destacables estan la combinacion CLM+GLM en un mismo checkpoint y el soporte de contexto largo (8.192 tokens) para secuencias de ARN extensas. El repositorio incluye analisis de interpretabilidad mediante SAE (sparse autoencoders) y codigo de preentrenamiento, midtraining, evaluacion y fine-tuning.

## Capacidades

- Prediccion zero-shot de fitness: estima efectos mutacionales en ARN, regiones genicas de ADN y proteinas mediante verosimilitud evolutiva, sin fine-tuning.
- Generacion controlable de ARN: generacion de novo y rediseno de regiones objetivo en 11 clases de ARN (mRNA, lncRNA, circRNA, tRNA, rRNA, miRNA, piRNA, sRNA, snRNA, snoRNA y ARN viral).
- Diseno de vacunas: optimizacion de codones consciente de especie para vacunas de mRNA y circRNA, y rediseno de novo de IRES mediante infilling enmascarado (GLM).
- Ingenieria funcional de ARN: base para fine-tuning en optimizacion de aptameros de ARN, generacion de guias CRISPR (omegaRNA) y tipos de ARN personalizados.
- Modos de generacion duales: CLM (autoregresivo) y GLM (infilling enmascarado) en las variantes entrenadas con ambos objetivos.
- Condicionamiento por etiquetas: control de la generacion por tipo de ARN y linaje taxonomico.
- Evolucion dirigida: herramientas de inferencia y diseno incluidas en el repositorio (score, design, extend, infill, evolve).
- Interpretabilidad: analisis con SAE incluido en el repositorio.

## Casos de uso

- Prediccion de efectos mutacionales en variantes geneticas: usar EVA para puntuar mutaciones en regiones codificantes y no codificantes mediante verosimilitud evolutiva, priorizando variantes candidatas antes de validacion experimental. Es adecuado porque funciona zero-shot sin necesidad de datos especificos del gen.
- Diseno de vacunas de mRNA: emplear la optimizacion de codones consciente de especie y el rediseno de IRES por infilling para generar construcciones de mRNA y circRNA con mayor estabilidad y expresion. La capacidad de condicionar por especie y tipo de ARN permite adaptar la construccion al organismo objetivo.
- Generacion de novo de ARN no codificante: disenar lncRNA, miRNA o circRNA sinteticos condicionados por clase funcional y linaje, utiles en estudios de biologia sintetica y terapia genica.
- Optimizacion de aptameros de ARN: partir del checkpoint y aplicar fine-tuning con datos de union para generar variantes de aptameros con mayor afinidad, aprovechando el contexto de 8.192 tokens para secuencias largas.
- Generacion de guias CRISPR (omegaRNA): usar el modelo como base para fine-tuning en diseno de guias con especificidad y eficiencia mejoradas.
- Evolucion dirigida in silico: aplicar las herramientas `evolve` del repositorio para explorar trayectorias de mutacion que incrementen el fitness predicho de una secuencia de ARN antes de sintetizarla en laboratorio.
- Analisis de genomas virales: puntuar y redisenar regiones de ARN viral gracias a la clase "viral RNA" incluida en el condicionamiento, util en vigilancia de variantes y diseno de antivirales basados en ARN.
- Investigacion en interpretabilidad: utilizar los notebooks de SAE para analizar que caracteristicas aprendidas representan el modelo, como paso previo a estudios de mecanismos biologicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el articulo de *Nature Machine Intelligence* y el preprint de bioRxiv como fuente de evaluacion, pero no incluye cifras concretas (por ejemplo, de prediccion de fitness o de calidad de generacion) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia orientativa, un modelo MoE de 1,4B en precision completa (FP16/BF16) requiere del orden de 3 GB de pesos mas overhead de activaciones y cache KV para 8.192 tokens; las variantes densas de 21M a 437M son considerablemente mas ligeras.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer de gama alta (RTX 3090/4090, 24 GB) deberia ser suficiente para la variante de 1,4B en FP16; para las variantes densas pequenas basta una GPU de 8-16 GB.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090/4090 para la variante de 1,4B y en GPUs de gama media para las densas; no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: el repositorio oficial proporciona scripts de descarga e inferencia local (`scripts/download_reproduction_checkpoint.py`) y guias de instalacion con Docker. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. Existe un servidor web en la nube (Tamarind Bio) para inferencia sin GPU local.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de EVA ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa figura como no disponible. Como referencia estructural, EVA se posiciona frente a otros modelos fundacionales de ARN y proteinas (por ejemplo, modelos especificos de familia de ARN o modelos de proteinas como ESM), pero no se incluyen en el material datos de parametros, contexto ni benchmarks de esos alternativas que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EVA (1,4B MoE) | 1,4B (8 expertos, top-2) | 8.192 tokens | Apache-2.0 | Hugging Face, GitHub, Tamarind Bio |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre OpenRNA v1 (secuencias de todos los dominios de la vida), la representacion puede estar dominada por las clases de ARN mas abundantes en el dataset.
- Riesgo de alucinacion: como modelo generativo de secuencias, puede producir secuencias de ARN plausibles pero no funcionales; las predicciones de fitness y los disenos generados requieren validacion experimental.
- Limitaciones de contexto o idioma: el contexto maximo es de 8.192 tokens, lo que limita el modelado de secuencias de ARN muy largas. La etiqueta de idioma es "en", pero el dominio real son secuencias biologicas, no texto natural.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- Caveats para produccion: el repositorio principal `GENTEL-Lab/EVA` se conserva como archivo inmutable de reproduccion del articulo (revision fijada); para descarga estandar y carga con SafeTensors se recomienda usar los repositorios standalone (`EVA-1.4B-GLM`, `EVA-1.4B-CLM`, `EVA-437M`, `EVA-145M`, `EVA-21M`). No se documentan tipos de cuantizacion ni integraciones con frameworks de inferencia estandar, lo que puede complicar el despliegue en produccion.
- El modelo no es un modelo de texto general: su uso fuera del dominio de secuencias de ARN/ADN/proteinas no esta respaldado por la documentacion.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/GENTEL-Lab/EVA
- Repositorios standalone: https://huggingface.co/GENTEL-Lab/EVA-1.4B-GLM · https://huggingface.co/GENTEL-Lab/EVA-1.4B-CLM · https://huggingface.co/GENTEL-Lab/EVA-437M · https://huggingface.co/GENTEL-Lab/EVA-145M · https://huggingface.co/GENTEL-Lab/EVA-21M
- Articulo (Nature Machine Intelligence): https://www.nature.com/articles/s42256-026-01321-w
- Preprint (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.03.17.712398v1
- Web del proyecto: https://evabio.net/
- Repositorio GitHub: https://github.com/GENTEL-lab/EVA
- Dataset OpenRNA v1: https://huggingface.co/datasets/GENTEL-Lab/OpenRNA-v1-114M
- Servidor web (Tamarind Bio): https://app.tamarind.bio/tools/eva
- Notebook Colab: https://colab.research.google.com/github/GENTEL-lab/EVA/blob/main/examples/notebooks/EVA_QuickStart_Colab.ipynb
- Guia de instalacion: https://github.com/GENTEL-lab/EVA/blob/main/docs/INSTALLATION.md
- Guia de uso: https://github.com/GENTEL-lab/EVA/blob/main/docs/USAGE.md
