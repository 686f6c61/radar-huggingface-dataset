# duj626/ants-ts-direct-dct8

## Resumen

Ants TS Direct DCT8 es un artefacto de investigación publicado por el usuario duj626 en el marco del proyecto Ants, un archivo de modelos de forecasting de series temporales. No es un modelo de lenguaje ni un modelo generativo de propósito general: se trata de un conjunto de trece checkpoints MLP específicos por dataset, cada uno entrenado para mapear 16 observaciones de entrada a un horizonte de 96 pasos de predicción mediante una cabeza de salida DCT-II de rango 8.

El modelo resuelve un problema acotado: el estudio comparativo de recetas de entrenamiento multi-paso en forecasting univariante y multivariante sobre datasets clásicos (ETTh1, ETTm1, ETTm2, ETTh2, Weather, Exchange, ILI, Solar y AirQuality). Cada checkpoint va acompañado de su estado de preprocesado (normalización ajustada sobre el prefijo de entrenamiento) y de un control recursivo emparejado con la misma semilla, de modo que la comparación directa frente a recursiva puede rastrearse hasta la ejecución original.

Es relevante ahora como material reproducible para investigadores que quieran auditar recetas de forecasting de bajo coste computacional, no como herramienta de producción. El tamaño del repositorio es de 0.0 GB y los modelos guardan entre 270 y 300 valores numéricos, de los cuales 208 son entrenables. La model card advierte explícitamente de que se trata de modelos de investigación compactos y específicos por dataset, no de forecasters zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP compartido channel-wise de anchura 8 con activación tanh, representación center-delta y cabeza DCT-II ortonormal de rango 8 |
| Parámetros totales | 208 valores entrenables por checkpoint (270–300 valores numéricos guardados incluyendo preprocesado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 observaciones de entrada |
| Horizonte de salida | 96 pasos de predicción |
| Tipos de cuantización | no disponible (el modelo se distribuye en formato NumPy nativo) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | arrays NumPy dentro de un bundle de checkpoint con inventario de ficheros verificable |
| Framework de inferencia | NumPy puro mediante `antslab.gyms.tiny_nn_multistep` |
| Entrenamiento | 9.600 pasos de SGD por endpoint; semillas 1101–1148 (E45f-r1) y 1301–1348 (E45g) |
| Checkpoints incluidos | 13 modelos directos + 13 controles recursivos emparejados |

## Arquitectura y entrenamiento

La arquitectura es un MLP minúsculo compartido a nivel de canal, con anchura 8 y activación tanh, que opera sobre una representación center-delta de la serie. La salida no se genera paso a paso: una cabeza DCT-II ortonormal de rango 8 proyecta la representación latente directamente sobre los 96 pasos del horizonte, lo que constituye la innovación metodológica principal del estudio (predicción multi-paso directa en el dominio de la transformada del coseno, en lugar de decodificación autorregresiva).

El entrenamiento se realizó en una ejecución de servidor original con 9.600 pasos de SGD por endpoint. El lote E45f-r1 cubre cuatro datasets de desarrollo (etth1, ettm1, weather, exchange) con semillas 1101–1148, y el lote E45g cubre cinco datasets (ETTh2, ETTm2, ILI, Solar, AirQuality) con semillas 1301–1348, sumando 240 casos emparejados y 480 endpoints aprendidos. No se menciona RLHF, DPO ni ajuste por preferencias, dado que no es un modelo de lenguaje. Cada checkpoint queda atado al orden de canales del dataset y a su normalización ajustada, por lo que no es transferible entre datasets sin reentrenamiento.

## Capacidades

- Predicción de series temporales univariantes y multivariantes con horizonte fijo de 96 pasos a partir de 16 observaciones.
- Forecasting multi-paso directo mediante cabeza DCT-II de rango 8, sin decodificación autorregresiva.
- Predicción recursiva disponible a través de los controles emparejados (`paired-controls/<accession>`), que replican la receta paso a paso para comparación.
- Inferencia en unidades originales del canal, con el estado de normalización incluido en el checkpoint.
- Verificación de integridad del bundle mediante inventario de ficheros y hashes (`load_checkpoint` comprueba el inventario original).
- Ejecución en CPU con NumPy puro, sin dependencias de GPU ni de frameworks de deep learning.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje, visión, audio ni capacidades multilingües.

## Casos de uso

- Auditoría de recetas de forecasting: el paquete permite reproducir la comparación entre predicción directa con cabeza DCT y predicción recursiva sobre los mismos datasets y semillas, verificando hashes y estados de preprocesado.
- Estudio de baselines de bajo coste: con 208 parámetros entrenables por checkpoint, sirve como referencia mínima frente a la que medir modelos Transformer de forecasting mucho más pesados en ETTh1, ETTm1, Weather y Exchange.
- Investigación sobre representaciones espectrales: la cabeza DCT-II de rango 8 permite analizar cuánta información del horizonte de 96 pasos se concentra en componentes de baja frecuencia, útil para diseñar cabezas de salida alternativas.
- Docencia y experimentación reproducible: el bundle NumPy con inventario verificado facilita ejercicios prácticos de forecasting multi-paso sin infraestructura GPU.
- Análisis de sensibilidad a la semilla: los 48 seeds por dataset en el archivo original permiten estudiar la varianza del error H96 en función de la inicialización, usando los checkpoints de rango mínimo y medio como puntos de muestreo.
- Validación de pipelines de normalización: al incluir el estado de preprocesado ajustado sobre el prefijo de entrenamiento, el paquete sirve para comprobar que un pipeline externo reproduce exactamente la normalización original antes de comparar métricas.
- Referencia para datasets de dominios específicos: los checkpoints de ILI, Solar y AirQuality permiten estudiar el comportamiento de un MLP mínimo en series epidémicas, solares y de calidad del aire con horizonte común de 96 pasos.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los MSE H96 normalizados de desarrollo del lote E45f-r1, expresados como ratio frente a la predicción de último valor:

| Accession | Dataset | Rol | Semilla | MSE H96 / último valor |
|---|---|---|---:|---:|
| Ants-TS-0009 | etth1 | Menor MSE de desarrollo | 1111 | 0.790692 |
| Ants-TS-0010 | etth1 | MSE de desarrollo medio-bajo | 1147 | 0.812146 |
| Ants-TS-0011 | ettm1 | Menor MSE de desarrollo | 1110 | 0.705559 |
| Ants-TS-0012 | ettm1 | MSE de desarrollo medio-bajo | 1105 | 0.738484 |
| Ants-TS-0013 | weather | Menor MSE de desarrollo | 1144 | 0.876923 |
| Ants-TS-0014 | weather | MSE de desarrollo medio-bajo | 1123 | 0.940187 |
| Ants-TS-0015 | exchange | Menor MSE de desarrollo | 1144 | 0.969237 |
| Ants-TS-0016 | exchange | MSE de desarrollo medio-bajo | 1134 | 1.005044 |

Para el lote E45g no se publican cifras utilizables: la model card indica que todas las comparaciones frente a seasonal-naive fueron retiradas tras la auditoría de leakage, y que las puntuaciones restantes son salidas descriptivas sin recomputación independiente de los scores en bruto. El H96 de ILI se describe como diagnóstico de horizonte común. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: ninguna; no se requiere acelerador.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, dado el tamaño de 270–300 valores por checkpoint.
- Opciones de despliegue: descarga del snapshot de Hugging Face con `huggingface_hub` y ejecución de las funciones NumPy originales de `antslab.gyms.tiny_nn_multistep`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (un MLP de anchura 8 y una proyección DCT de rango 8) el coste por predicción es despreciable frente a cualquier modelo neuronal convencional.
- Se recomienda fijar una revisión de commit del Hub (`revision`) para reproducibilidad.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ants TS Direct DCT8 | MLP + cabeza DCT-II, específico por dataset | 208 entrenables | 16 → 96 | no disponible | Hugging Face (duj626) |
| Ants TS Tiny AR | MLP autorregresivo, mismo archivo Ants | no disponible | no disponible | no disponible | Hugging Face (duj626) |
| Ants TS Periodic | Modelo del mismo archivo Ants | no disponible | no disponible | no disponible | Hugging Face (duj626) |
| Baselines Transformer de forecasting (p. ej. PatchTST, iTransformer) | Transformer | millones | cientos de pasos | habitualmente permisiva | amplia |

La comparación con modelos Transformer de forecasting no puede cuantificarse con los datos disponibles: la model card no incluye métricas frente a terceros y retira explícitamente las comparaciones estacionales del lote E45g. Los dos modelos hermanos del archivo Ants (Tiny AR y Periodic) son las alternativas más directamente comparables en filosofía y escala.

## Limitaciones y advertencias

- Modelos específicos por dataset: cada checkpoint está atado al orden de canales y a la normalización ajustada de su dataset; no son forecasters zero-shot ni transferibles.
- Contexto fijo de 16 observaciones y horizonte fijo de 96 pasos; no admiten longitudes variables sin reentrenamiento.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Resultados del lote E45g parcialmente retirados: las comparaciones frente a seasonal-naive se anularon tras una auditoría de leakage, y las puntuaciones restantes no han sido recomputadas de forma independiente.
- Los checkpoints de E45g se eligieron por semilla registrada (1301), no por rendimiento; no son los mejores ni la mediana de su cohorte.
- Los checkpoints de rol "medio-bajo" en E45f-r1 son inicializaciones representativas, no promedios de modelos.
- Los MSE H96 de desarrollo se seleccionaron tras observar los resultados, por lo que están sujetos a sesgo de selección.
- El campo histórico de métricas estacionales permanece en los JSON congelados y en las métricas, marcado como inválido; los consumidores deben filtrarlo.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí riesgo de extrapolación incorrecta fuera de la distribución del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duj626/ants-ts-direct-dct8
- Repositorio del proyecto Ants: https://github.com/p-to-q/ants
- Modelo hermano Ants TS Periodic: https://huggingface.co/duj626/ants-ts-periodic
- Modelo hermano Ants TS Tiny AR: https://huggingface.co/duj626/ants-ts-tiny-ar
- Dataset del experimento: https://huggingface.co/datasets/duj626/ants-forecasting-experiment-results
- Índice de modelos (`models.json`): https://huggingface.co/duj626/ants-ts-direct-dct8/blob/main/models.json
- Selección de desarrollo (`SELECTION.json`): https://huggingface.co/duj626/ants-ts-direct-dct8/blob/main/SELECTION.json
- Representantes E45g (`E45G_SELECTION.json`): https://huggingface.co/duj626/ants-ts-direct-dct8/blob/main/E45G_SELECTION.json
- Endpoints de desarrollo (`selection_candidates.csv`): https://huggingface.co/duj626/ants-ts-direct-dct8/blob/main/selection_candidates.csv
- Endpoints E45g (`e45g_endpoints.csv`): https://huggingface.co/duj626/ants-ts-direct-dct8/blob/main/e45g_endpoints.csv
- Fuente y hashes (`SOURCE.json`): https://huggingface.co/duj626/ants-ts-direct-dct8/blob/main/SOURCE.json
- Nota de archivo E45g (`E45G_ARCHIVE_NOTE.md`): https://huggingface.co/duj626/ants-ts-direct-dct8/blob/main/E45G_ARCHIVE_NOTE.md
- Estado de evidencia legible por máquina (`E45G_EVIDENCE_STATUS.json`): https://huggingface.co/duj626/ants-ts-direct-dct8/blob/main/E45G_EVIDENCE_STATUS.json
