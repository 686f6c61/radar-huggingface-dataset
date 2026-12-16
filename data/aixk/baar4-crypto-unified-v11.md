# aixk/BAAR4-crypto-unified-v11

## Resumen

BAAR4-crypto-unified-v11 es un modelo de clasificación tabular publicado por el usuario aixk en Hugging Face, orientado a datos financieros o de criptoactivos según se desprende de su nombre y de las métricas de trading incluidas en la model card. No es un modelo de lenguaje: se distribuye con la etiqueta de pipeline `tabular-classification` y librería `onnx`, con pesos en formato ONNX y safetensors, y un total de 44.272 parámetros según los metadatos del Hub.

El modelo se presenta como una variante "Unified-3m5m15m" exportada a ONNX con un tamaño de 1,05 MB, una entrada de dimensión `N x 249` y 678 árboles, lo que apunta a un conjunto de árboles de decisión (posiblemente gradient boosting) empaquetado para inferencia. La model card reporta resultados de una configuración "Unified Limit" con 32 operaciones, tasa de acierto del 53,1 %, retorno del +10,64 %, factor de beneficio de 1,72 y caída máxima del -4,79 %.

Su relevancia es limitada y muy específica: se trata de un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, sin documentación técnica detallada ni idiomas declarados. Resulta útil únicamente como referencia para pipelines de clasificación tabular en el dominio cripto, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de árboles de decisión (678 árboles) exportado a ONNX; arquitectura exacta no disponible |
| Parametros totales | 44.272 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, entrada de `N x 249` características) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un clasificador tabular con 678 árboles y una entrada de 249 características por muestra (`N x 249`), empaquetado como grafo ONNX de 1,05 MB. El nombre "Unified-3m5m15m" sugiere la unificación de tres horizontes temporales (3 minutos, 5 minutos y 15 minutos), aunque el autor no detalla qué representa cada componente ni cómo se combinan.

No se han publicado datos sobre el conjunto de entrenamiento, el número de muestras, el método de optimización, la función de pérdida ni si hubo validación cruzada o ajuste de hiperparámetros. Tampoco se documenta el proceso de exportación a ONNX ni la equivalencia entre los pesos safetensors y el grafo ONNX. La única información de rendimiento proviene de la configuración "Unified Limit" reportada en la model card.

## Capacidades

- Clasificación tabular sobre vectores de 249 características.
- Inferencia mediante ONNX Runtime, lo que permite despliegue en entornos con o sin GPU.
- Exportación en safetensors para carga en frameworks compatibles.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento agente.
- No se documenta capacidad multilingüe (no aplica a un modelo tabular).
- No se documenta modo de razonamiento (thinking) ni otras capacidades especiales.

## Casos de uso

- Señales de trading a corto plazo: el modelo puede generar clasificaciones sobre ventanas de 3, 5 y 15 minutos a partir de 249 características por muestra, integrándose en un motor de ejecución que filtre operaciones según la probabilidad de acierto.
- Filtrado de operaciones en sistemas de gestión de riesgo: con una tasa de acierto reportada del 53,1 % y un factor de beneficio de 1,72, puede usarse como capa de confirmación antes de abrir posiciones, siempre con validación fuera de muestra.
- Backtesting de estrategias: al ser un grafo ONNX pequeño (1,05 MB), permite evaluar rápidamente el modelo sobre series históricas sin requerir GPU.
- Despliegue en edge o entornos de baja latencia: la inferencia ONNX de un conjunto de 678 árboles es ligera y puede ejecutarse en CPU, lo que facilita su inclusión en servicios de ejecución en tiempo real.
- Investigación académica sobre clasificación tabular financiera: sirve como referencia reproducible de un pipeline de árboles exportado a ONNX con métricas de trading declaradas.
- Comparación de horizontes temporales: la nomenclatura "3m5m15m" sugiere que el modelo unifica predicciones en tres marcos temporales, útil para estudiar consistencia entre horizontes en un mismo artefacto.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card corresponden a la configuración "Unified Limit":

| Metrica | Valor |
|---|---|
| Operaciones (Trades) | 32 |
| Tasa de acierto (WR) | 53,1 % |
| Retorno (Ret) | +10,64 % |
| Factor de beneficio (PF) | 1,72 |
| Caida maxima (MDD) | -4,79 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores proceden exclusivamente de la model card y no incluyen periodo de evaluación, conjunto de datos ni condiciones de mercado, por lo que no son directamente comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el grafo ONNX ocupa 1,05 MB y el conjunto de 678 árboles es muy ligero.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier modelo consumer (GTX 1050, RTX 3060, RTX 4090) es sobrado.
- Cabe en cualquier GPU consumer y también en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y carga de pesos safetensors en frameworks compatibles con el formato. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput estimados: no disponibles; para un conjunto de 678 árboles sobre vectores de 249 características se espera latencia de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un artefacto de nicho sin benchmarks públicos ni alternativas identificadas en la búsqueda web realizada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAAR4-crypto-unified-v11 | 44.272 | No aplica (tabular) | WR 53,1 %, PF 1,72 (config. Unified Limit) | MIT | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un modelo financiero, puede heredar sesgos del periodo y del mercado con el que se entrenó.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de sobreajuste a regímenes de mercado concretos; las métricas reportadas (32 operaciones) tienen una muestra muy pequeña y alta varianza.
- Limitaciones de contexto o idioma: no aplica a un modelo tabular; no se declaran idiomas.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no obstante, el uso en trading conlleva riesgos financieros que la licencia no cubre.
- Caveats para producción: no hay documentación sobre el periodo de entrenamiento, la fuente de datos, el esquema de las 249 características ni el procedimiento de validación; el retorno del +10,64 % sobre 32 operaciones no es estadísticamente significativo. Se recomienda validación independiente antes de cualquier uso real.
- El repositorio tiene un tamaño declarado de 0,0 GB y cero descargas, lo que sugiere un artefacto recién publicado y sin validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aixk/BAAR4-crypto-unified-v11
- Resultado de búsqueda web (no relacionado directamente con el modelo): https://www.gobankingrates.com/investing/crypto/best-nft-marketplaces/
