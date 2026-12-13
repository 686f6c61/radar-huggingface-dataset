# cangyeone/ncf-annotation-distributions

## Resumen

`cangyeone/ncf-annotation-distributions` no es un modelo de lenguaje, sino un paquete de reproducibilidad científica publicado como repositorio de Hugging Face. Contiene los artefactos congelados de un artículo enviado a IEEE TGRS (preparado el 19 de noviembre de 2026) sobre el uso de normalizing flows condicionados por forma de onda para estimar la fiabilidad de anotaciones de dispersión de ondas superficiales en sismología. El repositorio incluye el modelo Flow entrenado, la calibración, cinco miembros de un ensemble entrenados de forma independiente, particiones de entrenamiento, arrays de evaluación a nivel de punto, entradas y salidas de inversión convencional en dos pasos, evidencia numérica y las fuentes para generar las figuras del artículo.

El problema que aborda es la calibración de incertidumbre en etiquetas de dispersión: en lugar de tratar cada etiqueta como un valor puntual, el trabajo modela las etiquetas como una distribución condicionada por la forma de onda a lo largo de 49 periodos. La anchura calibrada de esa distribución se utiliza como puntuación de fiabilidad de la anotación. El paquete está pensado para reproducir resultados, no para inferencia general: requiere el dataset asociado `cangyeone/SeisDispFusion-NCF` y scripts de entrenamiento/inferencia que dependen de CUDA.

El repositorio ocupa 5,3 GB, está etiquetado en inglés y no declara licencia ni pipeline. Su relevancia es de nicho: sirve a investigadores en sismología y en calibración de incertidumbre que quieran verificar o reutilizar el flujo de trabajo, no a desarrolladores que busquen un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Normalizing flow condicionado por forma de onda (Flow), con ensemble de cinco miembros entrenados de forma independiente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de forma de onda y 49 periodos de dispersión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta declarada; el contenido científico es independiente del idioma) |
| Licencia | no disponible |
| Formato de pesos | checkpoints y arrays empaquetados en tar.gz; HDF5 para las formas de onda del dataset; no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

La pieza central es un normalizing flow que modela la distribución condicional de las etiquetas de dispersión dada la forma de onda, a lo largo de 49 periodos. El entrenamiento utiliza las 51.409 formas de onda de entrenamiento del archivo de 74.114, incluyendo formas de onda sin etiquetar mediante reconstrucción. El paquete incluye cinco miembros de ensemble entrenados de forma independiente, junto con la calibración y los arrays de cuantiles exactos. Los scripts originales de entrenamiento e inferencia requieren CUDA; la evaluación a partir de arrays archivados puede ejecutarse en CPU.

La innovación metodológica es tratar la anchura de la distribución posterior como una puntuación de fiabilidad de la anotación, en lugar de como una medida de error de predicción. El paquete también incluye una extensión de vecindad alineada con 128 centros, 53 grupos de camino compartido y 3.335 puntos de periodo en su brazo principal, además de una línea base de sensibilidad de un solo centro con retardo cero estricto. La reproducibilidad se refuerza con verificadores que comprueban recuentos de particiones, hashes de modelo y calibración, cobertura marginal, anchura, retención, calibración del ensemble y el máximo del escaneo, y que vuelven a ejecutar el bootstrap agrupado emparejado original exigiendo igualdad exacta con el JSON de AUC.

## Capacidades

- Modelado probabilístico de etiquetas de dispersión de ondas superficiales condicionado por forma de onda.
- Estimación de intervalos marginales calibrados (cobertura del 91,36% en el conjunto de test para el intervalo del 90%).
- Puntuación de fiabilidad de anotaciones mediante la anchura de la distribución posterior.
- Detección de residuos absolutos y relativos mediante AUC (Flow: 0,700 y 0,698 respectivamente).
- Ensemble de cinco miembros para comparación de calibración frente al Flow individual.
- Extensión de vecindad alineada con análisis por grupos de camino compartido.
- Inversión convencional en dos pasos con etiquetas, solvers y regularización idénticos entre brazos.
- Reproducción completa de análisis y figuras mediante scripts archivados y verificadores de integridad.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Verificación de resultados científicos: un revisor o lector del artículo puede descargar el tag inmutable `tgrs-20261119`, ejecutar `verify_release.py` y comprobar que la cobertura marginal, la anchura, la retención y el AUC coinciden exactamente con lo publicado.
- Reutilización del flow calibrado: un sismólogo puede aplicar el modelo congelado a nuevas formas de onda del mismo dominio para obtener intervalos de dispersión con cobertura calibrada, siempre que respete las particiones y la separación calibración/test.
- Puntuación de fiabilidad de catálogos: la anchura posterior permite priorizar qué anotaciones de dispersión revisar manualmente, usando el umbral de anchura relativa fija del 5% que retiene 333.808 candidatos de test en el dominio de 5–40 s.
- Comparación de métodos de incertidumbre: el paquete incluye el ensemble y el Flow con eventos congelados idénticos, lo que permite reproducir la ganancia emparejada de AUC (0,035 [0,018, 0,052]) frente al ensemble.
- Estudio de la extensión de vecindad: los 128 centros y 53 grupos de camino compartido permiten analizar la relación anchura–dispersión ajustada por periodo en seis definiciones alineadas.
- Inversión en dos pasos con control de sesgo: al mantener idénticas etiquetas, solvers y regularización y cambiar solo la máscara de selección posterior, se puede aislar el efecto del filtrado por fiabilidad en la inversión final.
- Docencia y replicación metodológica: el mapa de reproducibilidad y los entornos fijados (Python 3.13 y build CUDA de PyTorch registrado) sirven como ejemplo de empaquetado reproducible para otros trabajos de calibración.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Cobertura de intervalos marginales del 90% (held-out) | 91,36% |
| Retención con regla de anchura relativa fija del 5% (5–40 s) | 333.808 candidatos de test |
| Contrato conjunto observado | 75,87–80,39% |
| AUC de residuo absoluto (anchura del Flow) | 0,700 [0,655, 0,742] |
| AUC de residuo relativo, Flow | 0,698 [0,656, 0,742] |
| AUC de residuo relativo, ensemble | 0,663 [0,622, 0,707] |
| Ganancia emparejada Flow vs ensemble | 0,035 [0,018, 0,052] |
| Estimaciones puntuales anchura–dispersión ajustadas por periodo (6 definiciones alineadas) | 0,098–0,312 |
| Formas de onda de entrenamiento | 51.409 de 74.114 |
| Periodos modelados | 49 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de los checkpoints no se detalla en la información proporcionada.
- GPU recomendadas: no disponible; los scripts originales de entrenamiento e inferencia requieren CUDA, pero no se especifica modelo de GPU.
- Evaluación desde arrays archivados: puede ejecutarse en CPU, según la model card.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza mediante `snapshot_download` con `huggingface_hub`, `unpack_release.py`, `verify_release.py` y `run_archived.py`.
- Latencia y throughput: no disponible.
- Almacenamiento: 5,3 GB de repositorio, más los dos ficheros HDF5 del dataset asociado que deben descargarse aparte.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (normalizing flows para calibración de etiquetas de dispersión sísmica) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo de propósito general; no debe evaluarse con benchmarks de NLP.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido.
- El repositorio depende del dataset `cangyeone/SeisDispFusion-NCF` fijado en la revisión `1c93243311b39bd255b7c9d4072fa4779cda3045`; sin él, los scripts que dependen de imágenes en bruto no funcionan.
- Los scripts originales de entrenamiento e inferencia requieren CUDA; la reproducibilidad completa exige un entorno Python 3.13 y el build CUDA de PyTorch registrado.
- El paquete está pensado para un espacio de trabajo aislado: los programas originales escriben ficheros de salida y `run_archived.py` reubica rutas históricas en memoria.
- La fuente Arial no se redistribuye; las figuras idénticas requieren una fuente Arial con licencia o usar el fallback explícito.
- El contrato conjunto observado (75,87–80,39%) es notablemente inferior a la cobertura marginal (91,36%), lo que advierte contra interpretar la cobertura marginal como garantía conjunta.
- La extensión de vecindad alineada y el diagnóstico de un solo centro con retardo cero estricto son líneas de análisis sensibles; este último se identifica explícitamente como línea base de sensibilidad.
- El repositorio no declara pipeline ni descargas, por lo que no hay evidencia de uso comunitario ni de validación externa.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos generativos; el riesgo relevante es de mala aplicación del modelo fuera del dominio de formas de onda y periodos para los que fue calibrado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cangyeone/ncf-annotation-distributions
- Dataset asociado: https://huggingface.co/datasets/cangyeone/SeisDispFusion-NCF
- Revisión fijada del dataset: https://huggingface.co/datasets/cangyeone/SeisDispFusion-NCF/tree/1c93243311b39bd255b7c9d4072fa4779cda3045
- DOI del dataset: https://doi.org/10.57967/hf/9114
- Tag inmutable de la release científica: `tgrs-20261119`
- Commit de la release previa a la extensión: `ff305f57ffdddb10ec0d1ed1f68bc2ee6657458e`
- Ficheros de verificación: `TGRS_SHA256SUMS.json`, `PACKAGE_SHA256.json`, `RUN_FILES_SHA256.json`
- Documentación interna del paquete: `REPRODUCIBILITY_MAP.md`, `environment.json`, `requirements-analysis.txt`, `reproduction_check/verification.json`
