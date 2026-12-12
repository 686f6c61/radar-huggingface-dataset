# lmxxf/Qwen3.8-27B-ica-lens

## Resumen

Qwen3.8-27B-ica-lens es un artefacto de interpretabilidad, no un modelo generativo. Lo publica el usuario lmxxf sobre el modelo base Qwen/Qwen3.8-27B-FP8 y consiste en una descomposición de análisis de componentes independientes (ICA) del flujo residual de las 64 capas del transformer. Para cada capa se ajustan 5.120 componentes con signo, lo que da un total de 327.680 ejes interpretables sobre los que proyectar activaciones internas del modelo base.

La utilidad practica es el analisis de mecanismos internos: permite transformar activaciones del flujo residual a un espacio de componentes con estructura no gaussiana y reconstruirlas, ademas de consultar perfiles por componente con estadisticas held-out, contextos causales de activacion, asociaciones de vocabulario via Logit Lens y un readout precalculado de Jacobian Lens. Es relevante para investigadores que quieran auditar o depurar el comportamiento de Qwen3.8-27B sin reentrenar nada.

La version v3 amplia el corpus de ajuste a 2,5 millones de tokens bilingues (ingles y chino a partes iguales) sobre 8.000 articulos completos, y evalua sobre 1.365.856 tokens held-out de 1.200 documentos sin solapamiento. El paquete se distribuye en formato nativo v4 para la libreria icalens (>=0.4.1) y ocupa 47,9 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Descomposicion ICA del flujo residual de un transformer (Qwen3.8-27B-FP8), 64 capas |
| Parametros totales | No disponible (el artefacto contiene matrices de lectura/escritura, no pesos generativos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el artefacto; heredada del modelo base Qwen3.8-27B-FP8 |
| Tipos de cuantizacion | No disponible (artefacto en formato nativo icalens v4; el modelo base se dequantiza blockwise a BF16 para el ajuste) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other (upstream-model-and-data-licenses) |
| Formato de pesos | Formato nativo icalens v4; matrices de lectura/escritura por capa, no safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto se construye capturando las salidas del flujo residual de las capas 0 a 63 del modelo Qwen/Qwen3.8-27B-FP8 (revision 017b9c7af6b5689d5dd426a76e0bc077eb5ca20a), dequantizado blockwise a BF16 y capturado antes de la RMSNorm final. Sobre esas activaciones se aplica FastICA con 5.120 componentes por capa, algoritmo parallel con funcion logcosh, 50 iteraciones fijas, random_state=367, normalizacion L2 por fila tras centrado y acumulacion de covarianza en FP64. Los signos de los componentes se orientan para que la asimetria del conjunto de ajuste sea no negativa, invirtiendo filas de lectura y columnas de escritura de forma conjunta. Cada capa supero la dualidad completa en FP64 (max |C @ M - I| <= 8,81e-5) y las comprobaciones publicas de transform e inverse_transform (L2 relativa <= 9,62e-5).

El corpus de ajuste son 2,5 millones de tokens (1,25 M en ingles y 1,25 M en chino), tomados de 8.000 articulos completos y limitados a 512 posiciones muestreadas por documento sobre 18,26 M tokens reenviados. Los articulos de hasta 4.096 tokens se procesan enteros; los mas largos usan la ventana first 1.024 + nota de omision + centro 2.048 + nota de omision + final 1.024, con la posicion 0 y los marcadores de omision enmascarados. El conjunto de test son 1.365.856 tokens (682.928 en ingles y 682.928 en chino) de 1.200 documentos completos sin solapamiento con el ajuste ni con los corpus de v1 y v2. Se excluyeron textos y alias de Dream of the Red Chamber (红楼梦). La relacion ajuste/test queda entre 1,07x y 1,48x en las 64 capas. Los readouts nombrados de J Lens se precalculan con el checkpoint bilingue N=100 alojado en lmxxf/Qwen3.8-27B-jacobian-lens.

## Capacidades

- Proyeccion de activaciones del flujo residual de Qwen3.8-27B a un espacio de 5.120 componentes independientes por capa, con transform e inverse_transform verificados.
- Consulta de perfiles por componente (component_profile) con estadisticas held-out completas, contextos de activacion causal top-10 y asociaciones de vocabulario via Logit Lens.
- Readout precalculado de Jacobian Lens (N=100, bilingue) accesible en additional_readouts.
- Analisis bilingue ingles-chino con corpus equilibrado 1:1 en ajuste y evaluacion.
- Soporte de reconstruccion de activaciones preprocesadas a norma unitaria mediante scores @ writing_matrix.T + center.
- No genera texto, no hace tool calling ni razonamiento de multiples pasos: es una herramienta de analisis, no un modelo de inferencia.

## Casos de uso

- Auditoria de mecanismos internos: proyectar activaciones de una capa concreta (por ejemplo la 32) sobre los componentes ICA para identificar ejes con alta curtosis y estudiar que rasgos del flujo residual concentran la no gaussianidad.
- Analisis de sesgos y conceptos: usar los contextos causales top-10 de cada componente para localizar donde se activan conceptos concretos y evaluar si el modelo base asocia terminos de forma problematica.
- Investigacion de circuitos: combinar las matrices de lectura/escritura con el Jacobian Lens para trazar como se transforma una representacion entre capas y validar hipotesis de mecanismos.
- Interpretabilidad comparada entre versiones: evaluar v1, v2 y v3 sobre el mismo conjunto held-out de 1.365.856 activaciones para medir mejoras de ajuste sin cambiar el modelo base.
- Docencia y divulgacion: usar los perfiles de componente y las asociaciones de vocabulario como material didactico para explicar ICA aplicado a modelos de lenguaje.
- Depuracion de comportamientos anomalos: proyectar activaciones de prompts problematicos y comparar sus scores con la distribucion held-out para detectar desviaciones en capas intermedias.
- Analisis bilingue: estudiar si los mismos componentes se activan de forma consistente en ingles y chino, gracias al corpus equilibrado y a la ventana de articulo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas de calidad del ajuste ICA:

| Metrica | v1 | v2 | v3 (main) |
|---|---|---|---|
| Corpus de ajuste | 200.704 tokens (66 docs) | 1.000.000 tokens (1.829 docs) | 2.500.000 tokens (8.000 docs) |
| Corpus held-out | 51.200 tokens (17 docs) | 255.500 tokens (500 docs) | 1.365.856 tokens (1.200 docs) |
| Rango ajuste/test (64 capas) | 2,89x - 56,00x | 1,18x - 2,61x | 1,07x - 1,48x |
| Mediana de curtosis L32 held-out | 0,99 | 10,02 (9,03 en test full-doc) | 16,80 |
| Mediana global de curtosis (327.680 ejes) | 4,19 | 30,10 (29,93 en test full-doc) | 41,77 |
| Ejes con curtosis > 10 | 162.158 (49,5%) | 237.316 (72,42%) | 268.320 (81,88%) |

## Requisitos de hardware

- El repositorio ocupa 47,9 GB; el almacenamiento en disco debe cubrir ese tamano mas el del modelo base Qwen3.8-27B-FP8 si se van a capturar activaciones.
- Para usar solo las matrices ICA y proyectar activaciones precalculadas no se necesita GPU; el calculo es algebra lineal en NumPy.
- Para capturar activaciones del modelo base se requiere VRAM acorde a un modelo de 27B: en FP8 o BF16 hace falta una GPU de 80 GB (A100, H100) o varias GPUs con sharding.
- En GPUs consumer (RTX 4090 de 24 GB) no cabe el modelo base completo; seria necesario cuantizar el base o usar offloading, lo que puede alterar las activaciones respecto al ajuste original en BF16.
- Despliegue: la libreria icalens (>=0.4.1) para cargar el artefacto; para el modelo base, vLLM, TGI o llama.cpp segun el formato elegido, teniendo en cuenta que el artefacto se ajusto sobre BF16 dequantizado.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Capas | Componentes por capa | Corpus de ajuste | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-ica-lens (v3) | Qwen3.8-27B-FP8 | 64 | 5.120 | 2,5 M tokens, 8.000 docs | other |
| Qwen3.8-27B-jacobian-lens | Qwen3.8-27B-FP8 | No disponible | N=100 (Jacobian) | No disponible | No disponible |
| Versiones v1/v2 del mismo artefacto | Qwen3.8-27B-FP8 | 64 | 5.120 | 200.704 / 1.000.000 tokens | other |

No se dispone de informacion sobre otros artefactos ICA comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no responde a prompts y no soporta tool calling ni agentes.
- Solo cubre ingles y chino; su utilidad fuera de esos idiomas no esta validada.
- Las activaciones se capturaron en BF16 tras dequantizar blockwise el checkpoint FP8; usar otra cuantizacion o el checkpoint FP8 directamente puede degradar la fidelidad de las proyecciones.
- El ajuste ICA es estatico por capa: no modela dependencias dinamicas ni atencion entre tokens.
- Excluye explicitamente textos y alias de Dream of the Red Chamber, por lo que el analisis sobre ese dominio no esta cubierto.
- La licencia es "other" con nombre upstream-model-and-data-licenses; el uso comercial requiere revisar LICENSES.md y respetar las licencias del modelo base y de los datos de entrenamiento.
- Riesgo de sobreinterpretacion: los componentes ICA son ejes estadisticos, no conceptos semanticos garantizados; las asociaciones de Logit Lens son heuristicas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/lmxxf/Qwen3.8-27B-ica-lens
- Licencias: https://huggingface.co/lmxxf/Qwen3.8-27B-ica-lens/blob/main/LICENSES.md
- Jacobian Lens asociado: https://huggingface.co/lmxxf/Qwen3.8-27B-jacobian-lens
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Issue de referencia del paper ICA Lens: https://github.com/liusida/ica-lens-paper/issues/4
