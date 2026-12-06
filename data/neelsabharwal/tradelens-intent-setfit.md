# NeelSabharwal/tradelens-intent-setfit

## Resumen

TradeLens intent classifier es un modelo compacto de clasificación de texto construido con SetFit sobre el encoder de frases `sentence-transformers/all-MiniLM-L6-v2`. Lo desarrolla NeelSabharwal como componente de TradeLens AI, un proyecto universitario de investigación y educación sobre patrones históricos de trading horario de BTC y ETH. Su función es enrutar cada pregunta del usuario hacia una de seis intenciones predefinidas, de modo que la aplicación pueda adjuntar la tarjeta de resultados históricos adecuada o rechazar consultas que quedan fuera de alcance.

El modelo resuelve un problema acotado pero crítico en arquitecturas RAG y de asistentes verticales: la clasificación de intención previa a la recuperación. Con 22,7 millones de parámetros y un tamaño de repositorio de 0,1 GB, sustituye a un clasificador DistilBERT anterior del mismo proyecto, que se mantiene como comparación. La arquitectura SetFit combina un ajuste contrastivo del encoder con una cabeza de regresión logística, lo que permite entrenar con muy pocos datos etiquetados.

Es relevante como ejemplo de pipeline de clasificación ligero, reproducible y desplegable en CPU, con latencia mediana de unos 6 ms por pregunta y un conjunto de datos sintético de 1.418 preguntas en inglés. No obstante, se trata de un modelo de nicho, entrenado sobre paráfrasis generadas y evaluado principalmente en validación, por lo que sus métricas deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SetFit (encoder MiniLM + cabeza de regresión logística) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma SetFit 1.2: primero se ajusta de forma contrastiva el sentence encoder `all-MiniLM-L6-v2` y después se entrena una cabeza de regresión logística sobre los embeddings resultantes. La configuración de entrenamiento usa 5 pares contrastivos por fila de entrenamiento, 1 época, batch size 16 y longitud máxima de 64 tokens, valores elegidos para acotar el tiempo de entrenamiento en CPU. Se entrenaron tres semillas (42, 43 y 44); el checkpoint publicado corresponde a la semilla 42.

Los datos de entrenamiento son 1.418 preguntas en inglés (976 de entrenamiento, 221 de validación y 221 de test), con entre 212 y 258 ejemplos por clase. Parten de 90 preguntas semilla revisadas por el autor (15 por clase) que se expandieron mediante paráfrasis basadas en reglas y con un modelo local Qwen2.5-7B-Instruct, generando hasta 6 paráfrasis y 2 negativos duros por semilla. Se eliminaron casi duplicados y el split mantiene agrupadas las filas de una misma semilla. El conjunto es sintético y sin datos personales.

## Capacidades

- Clasificación de intención en seis etiquetas fijas: `momentum_trend`, `mean_reversion`, `volatility_regime`, `volume_orderflow`, `backtest_methodology` y `out_of_scope`.
- Salida de probabilidades por clase mediante `predict_proba`, lo que permite aplicar umbrales de confianza y fallback.
- Detección de consultas fuera de alcance (peticiones de predicción de precios, consejo de inversión o temas no relacionados) con un recall reportado de 0,95 en validación.
- Inferencia en CPU con latencia mediana de aproximadamente 6 ms por pregunta.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de intención en un asistente RAG vertical: el modelo clasifica la pregunta antes de la recuperación y selecciona la tarjeta de resultados históricos correspondiente (momentum, reversión a la media, volatilidad, volumen), reduciendo el espacio de búsqueda.
- Filtro de seguridad conversacional: cuando la predicción es `out_of_scope` con probabilidad ≥ 0,6, la aplicación activa una respuesta de rechazo fija, evitando que el asistente emita consejo financiero o pronósticos de precios.
- Fallback controlado por umbral: si la probabilidad máxima es inferior a 0,5, la consulta se redirige a `backtest_methodology`, lo que permite degradar de forma segura ante preguntas ambiguas.
- Clasificación de preguntas en un entorno educativo: el modelo ayuda a agrupar dudas de estudiantes sobre metodología de backtesting (costes, sesgo de anticipación, particiones de datos) para dirigirlas al material didáctico adecuado.
- Componente de un pipeline de evaluación reproducible: su latencia de 6 ms en CPU permite clasificar lotes completos de preguntas en integración continua sin necesidad de GPU.
- Prototipado rápido de asistentes de dominio: al ser un modelo de 22,7 M de parámetros y 0,1 GB, se puede desplegar en contenedores pequeños o entornos sin acelerador para validar una arquitectura de enrutamiento antes de escalar a un clasificador mayor.
- Etiquetado previo y triaje de consultas: puede usarse para preclasificar preguntas recogidas en un corpus y priorizar la revisión humana de las clases con menor confianza.

## Benchmarks y rendimiento

Evaluación sobre el split de validación (221 preguntas):

| Modelo | Macro-F1 | Recall out-of-scope |
|---|---|---|
| Este checkpoint (semilla 42) | 0,877 | 0,95 |
| Media ± desviación típica (semillas 42/43/44) | 0,881 ± 0,004 | 0,97 ± 0,01 |
| DistilBERT de comparación (media mismas semillas) | 0,803 ± 0,016 | 0,70 ± 0,05 |

La familia de modelos se eligió sobre este mismo split de validación, por lo que las cifras son in-sample respecto a esa decisión. El split de test reservado y un conjunto duro escrito por el autor se mantienen sellados para la evaluación final del proyecto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo completo ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) ofrece margen de sobra, pero no es necesaria.
- Cabe en cualquier GPU consumer y en entornos sin acelerador, incluidos contenedores de bajo coste.
- Opciones de despliegue: librería `setfit` (carga directa con `SetFitModel.from_pretrained`), exportación a ONNX o integración como paso previo en pipelines de recuperación; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de aproximadamente 6 ms por pregunta en CPU. No se ha publicado throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TradeLens intent SetFit (este) | 22,7 M | 64 tokens | 0,877 | Apache-2.0 | Hugging Face |
| TradeLens intent DistilBERT | no disponible | no disponible | 0,803 ± 0,016 | no disponible | Hugging Face (`NeelSabharwal/tradelens-intent-distilbert`) |
| `all-MiniLM-L6-v2` (base, sin cabeza) | 22,7 M | 256 tokens | no aplica (no clasifica intenciones) | Apache-2.0 | Hugging Face |

La comparación principal es con el clasificador DistilBERT del mismo proyecto, que obtiene un Macro-F1 medio de 0,803 frente a 0,881 del SetFit, y un recall out-of-scope de 0,70 frente a 0,97. No se dispone de datos de otros clasificadores de intención comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés y preguntas cortas; el contexto máximo de 64 tokens limita consultas largas o conversaciones multi-turno.
- El conjunto de entrenamiento es sintético: las paráfrasis de una misma semilla comparten redacción, por lo que las métricas son optimistas frente a preguntas reales de usuarios.
- Algunas filas generadas contienen etiquetas ruidosas, lo que puede degradar la precisión en frases poco habituales.
- Puede etiquetar erróneamente peticiones de pronóstico o consejo formuladas de forma atípica; la aplicación añade umbrales de recuperación y comprobaciones de respuesta como capa adicional.
- Las cifras de validación son in-sample respecto a la selección de la familia de modelos; el test reservado aún no se ha publicado.
- El proyecto se declara exclusivamente para investigación y educación, no como asesoramiento de inversión. La licencia Apache-2.0 permite uso comercial del artefacto, pero el modelo clasifica temas y no emite juicios sobre mercados.
- Los ficheros `tradelens_calibration.json` (temperatura y umbral out-of-scope) se usan solo en la evaluación del proyecto y no se aplican por defecto en la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeelSabharwal/tradelens-intent-setfit
- Clasificador DistilBERT de comparación: https://huggingface.co/NeelSabharwal/tradelens-intent-distilbert
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Código del proyecto: https://github.com/NeelSabharwal/tradelens-ai
