# Ismailalarab1/cert-preservation

## Resumen

`Ismailalarab1/cert-preservation` no es un modelo generativo, sino un repositorio de investigación que contiene el código, los pesos de clasificadores fine-tuneados y los resultados de un benchmark para medir la **preservación de certeza diagnóstica** en la generación de informes de radiología. El autor, Ismailalarab1, publica aquí un artefacto de evaluación reproducible: dado un hallazgo radiológico con un grado de certeza ("possible", "likely", "cannot exclude"...), el sistema comprueba si un modelo de lenguaje que lo reescribe conserva esa misma certeza o la distorsiona.

El interés practico es alto para equipos que construyen asistentes de redaccion de informes clinicos: un modelo que convierte un "posible nodulo" en un "nodulo" introduce un error clinico grave aunque la prosa sea fluida. El repositorio aporta una taxonomia de cinco clases de certeza, clasificadores de referencia basados en BERT clinico y un protocolo estadistico (McNemar, chi-cuadrado, BERTScore) para cuantificar esa fidelidad.

El tamano del repositorio es de 0,9 GB, coherente con los pesos de tres clasificadores de aproximadamente 400 MB cada uno. No se dispone de informacion sobre licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo unico; el repo contiene tres clasificadores transformer encoder (Bio_ClinicalBERT, BioBERT, PubMedBERT) fine-tuneados para clasificacion de certeza en cinco clases |
| Parametros totales | Aproximadamente 110 M por clasificador (BERT-base); tamano de pesos de aproximadamente 400 MB por clasificador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del encoder BERT subyacente, tipicamente 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponible en metadatos; el corpus de entrenamiento es en ingles (informes de radiologia en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente entrenable del repositorio son tres clasificadores de frases construidos sobre encoders BERT de dominio biomedico: Bio_ClinicalBERT, BioBERT y PubMedBERT. Se fine-tunean con datos e hiperparametros identicos sobre frases de informes etiquetadas mediante un etiquetador basado en reglas de palabras clave (`certainty/labeling.py`), que asigna una de cinco clases: `definite-positive`, `probable`, `possible`, `cannot-exclude` y `definite-negative`. Los datos proceden de tres fuentes: IU X-Ray, los primeros 50.000 informes de ReXGradient-160K y los informes de MIMIC-CXR (este ultimo con acuerdo de uso restringido).

El benchmark en si no entrena modelos generativos: evalua modelos existentes. Cada hallazgo se reescribe con cuatro LLM servidos via Ollama (mistral, deepseek-r1:14b, llama3.1:70b, qwen3:30b) bajo tres estrategias de prompt (`prose`, `json`, `fewshot`), con dos modelos clinicos (BioGPT, BioMedLM) y con dos baselines triviales. Una generacion cuenta como *preservada* si el clasificador Bio_ClinicalBERT le asigna la misma clase de certeza que al hallazgo de entrada. El analisis incluye tasas de preservacion con intervalos de confianza de Wilson al 95%, tests exactos de McNemar, chi-cuadrado entre configuraciones y, opcionalmente, BERTScore como medida de retencion de contenido. Se emplean dos conjuntos de casos: `handcrafted` (33 frases dificiles y adversariales) y `real_reports` (20 frases por clase muestreadas del split de test de IU X-Ray).

## Capacidades

- Clasificacion de certeza diagnostica en cinco clases sobre frases de informes radiologicos.
- Evaluacion de fidelidad semantica de reescrituras generadas por LLM mediante comparacion de clases.
- Soporte de multiples estrategias de prompt para el benchmark (`prose`, `json`, `fewshot`).
- Ejecucion resumible del pipeline: omite configuraciones ya presentes en `results/*.csv`.
- Dos modos de objetivo: `--target rule` (etiqueta de reglas, por defecto) y `--target classifier` (prediccion del clasificador sobre la entrada).
- Analisis estadistico integrado: McNemar exacto, chi-cuadrado, intervalos de Wilson, BERTScore opcional.
- Recuperacion de casos reales a partir de resultados crudos (`scripts/recover_cases.py`).
- No incluye generacion de texto propia ni tool calling; es infraestructura de evaluacion.

## Casos de uso

- Validacion de asistentes de redaccion de informes radiologicos: antes de desplegar un LLM que reescribe hallazgos, ejecutar el benchmark sobre una muestra del dominio para medir cuantas reescrituras degradan la certeza (por ejemplo, convertir "possible" en "definite-positive").
- Auditoria de proveedores de LLM en entornos clinicos: comparar mistral, deepseek-r1, llama3.1 y qwen3 bajo las tres estrategias de prompt y elegir la configuracion con mayor tasa de preservacion y menor latencia.
- Investigacion en NLP clinico: reutilizar los clasificadores fine-tuneados como etiquetadores de certeza de referencia en nuevos corpus, con la salvedad de que estan entrenados con etiquetas derivadas de reglas.
- Control de calidad post-hoc de informes generados: pasar informes sinteticos por el clasificador y detectar discrepancias de certeza respecto al hallazgo original.
- Diseno de prompts clinicos: usar los resultados de `prose` frente a `json` y `fewshot` para decidir el formato de instruccion que mejor conserva matices epistemicos.
- Reproducibilidad de estudios: el repositorio incluye pesos y resultados crudos, lo que permite replicar tablas y tests sin reentrenar, util para revision por pares o replicas independientes.
- Formacion de modelos evaluadores: los pares (hallazgo, reescritura, clase) pueden servir como datos de entrenamiento para un clasificador de fidelidad mas robusto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe los ficheros de salida donde se almacenan las metricas (`results/benchmark_summary.csv` con tasas de preservacion e intervalos de Wilson, `results/per_class_preservation.csv`, `results/mcnemar_tests.csv`, `results/chi_square_tests.csv`, `results/quality_vs_preservation.csv`), pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM para los clasificadores: aproximadamente 1-2 GB por clasificador BERT-base en fp32; inferencia en CPU viable para lotes pequenos.
- VRAM para el benchmark generativo: depende de los LLM evaluados. llama3.1:70b requiere memoria sustancial (el autor advierte de ello); con cuantizacion Q4 se situa en torno a 40 GB, por lo que necesita multiples GPU o una GPU de 80 GB.
- deepseek-r1:14b y qwen3:30b caben en GPU de consumo alta (RTX 4090 de 24 GB) con cuantizacion agresiva; mistral:latest (7B) cabe en GPUs de 8-12 GB.
- Despliegue: Ollama para los LLM del benchmark; Python con entorno virtual y `pip install -e .` para el pipeline de evaluacion.
- Almacenamiento: 0,9 GB para el repositorio; los pesos de los clasificadores conviene gestionarlos con Git LFS.
- Latencia y throughput: no disponibles; el resumen de resultados incluye latencia por configuracion en `results/benchmark_summary.csv`.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion. Como referencia de categoria, el repositorio se situa en la linea de trabajos de evaluacion de fidelidad en NLP clinico, pero no se dispone de datos para una comparacion cuantitativa.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento y los objetivos del benchmark provienen de las mismas reglas de palabras clave; el clasificador que puntua las generaciones se entrena con esas etiquetas, lo que puede introducir circularidad y favorecer configuraciones que imitan el vocabulario de las reglas.
- El conjunto `handcrafted` tiene solo 33 frases y `real_reports` 20 por clase; los intervalos de confianza de Wilson mitigan pero no eliminan la incertidumbre con muestras tan pequenas.
- El corpus es en ingles y de radiologia; la transferencia a otros idiomas o especialidades no esta validada.
- MIMIC-CXR es dato con credenciales: no se puede redistribuir texto derivado y hay que respetar el acuerdo de uso.
- No hay informacion de licencia en los metadatos, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en produccion.
- El repositorio no es un modelo listo para servir predicciones: es codigo de investigacion con dependencias externas (Ollama, modelos de terceros, token de Hugging Face para ReXGradient-160K).
- Los resultados pueden variar ligeramente entre hardware y versiones de librerias aunque se fije la semilla.
- Riesgo de alucinacion: no aplica al repositorio en si, pero los LLM evaluados pueden generar contenido clinicamente incorrecto; el benchmark mide solo la preservacion de certeza, no la veracidad factual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ismailalarab1/cert-preservation
- Ollama: https://ollama.com
- Dataset IU X-Ray: https://huggingface.co/datasets/dz-osamu/IU-xray
- Dataset ReXGradient-160K: https://huggingface.co/datasets/rajpurkarlab/ReXGradient-160K
- Dataset MIMIC-CXR: https://huggingface.co/datasets/MLforHealthcare/mimic-cxr
