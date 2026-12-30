# hyperc/kintsugi-7

## Resumen

Kintsugi 7 es un modelo preentrenado de HyperC para una única tarea de decisión empresarial: determinar qué ofertas del catálogo actual conviene pedir y en qué cantidad cuando el historial de operaciones pasadas es incompleto y parcialmente erróneo. A partir de un historial (con columnas `item`, `date`, `quantity`, `unit_cost` y `profit`, esta última en blanco donde no se conoce) y el menú de ofertas del día, devuelve pedidos, beneficios esperados y escenarios conjuntos en nueve niveles de cautela.

El modelo tiene 9.777.290 parámetros según los metadatos del Hub: dos redes de 4.888.645 parámetros cada una almacenadas en `model.safetensors` en media precisión, cuyos resultados se promedian. Se distribuye con el pipeline `tabular-regression` y la librería `kintsugi`, y está pensado para aplicarse en modo *in-context learning* sobre negocios concretos: no se entrena ni se ajusta con datos de ese negocio.

Su relevancia inmediata está en el tratamiento del sesgo de selección y de los registros incompletos: en las pruebas publicadas supera a sistemas anteriores de HyperC y a modelos de árboles potenciados en beneficio verdadero sobre mercados simulados, aunque el margen frente a TabICL v2 con margen de seguridad del 20 % no es estadísticamente concluyente. Todos los resultados proceden de mercados simulados; no se ha demostrado ventaja en registros reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes neuronales de 4.888.645 parámetros cada una, promediadas en inferencia (detalle interno no disponible) |
| Parametros totales | 9.777.290 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en media precisión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (más `config.json` con las dimensiones de las redes) |

## Arquitectura y entrenamiento

La model card describe el modelo como dos redes de 4.888.645 parámetros cada una, en media precisión, cuyas salidas se promedian en tiempo de inferencia; el archivo `config.json` contiene las dimensiones de ambas. No se especifica la familia exacta de arquitectura (atención, tabular transformer u otra), ni la longitud de contexto ni los tipos de cuantización soportados.

El entrenamiento se realizó exclusivamente sobre mercados simulados; ningún registro de clientes reales formó parte de los datos de entrenamiento. El código de entrenamiento y los mercados de entrenamiento no se incluyen en esta publicación. El modelo deriva de trabajos anteriores de HyperC (P34 y los pipelines A y B), y su interfaz expone decisiones con nueve niveles de cautela y escenarios conjuntos de beneficio.

## Capacidades

- Tarea principal: decisión de pedido (qué ofertas comprar y en qué cantidad) a partir de un historial de operaciones y un menú de ofertas actuales.
- Regresión tabular sobre tablas de pandas, Polars o PyArrow.
- Estimación de beneficio esperado y generación de escenarios conjuntos.
- Control explícito del nivel de cautela mediante el parámetro `caution` (nueve niveles).
- Aprendizaje en contexto (*in-context learning*) sobre historiales de negocio sin reentrenamiento.
- Robustez frente a registros incompletos (beneficios en blanco) y sesgo de selección en los datos históricos.
- No se documentan capacidades de generación de texto, código, visión, audio, tool calling ni agentes.

## Casos de uso

- Planificación de compras de inventario: dados los pedidos históricos por tamaño de oferta y el menú del día, el modelo devuelve cuántas unidades de cada oferta pedir y el beneficio esperado; es adecuado porque opera directamente sobre el formato de tabla de negocio.
- Priorización con presupuesto limitado: con el parámetro de cautela, permite ajustar la exposición en función del presupuesto disponible y evita pedidos excesivos (en pruebas ordenó cerca de la mitad de dinero que TabICL v2 con margen).
- Comercio con historiales mal registrados: si faltan beneficios en parte de las operaciones o hay datos erróneos, el modelo está diseñado para no depender de esos campos en blanco.
- Análisis de sensibilidad: los nueve niveles de cautela permiten generar curvas de decisión y escenarios de beneficio para revisión humana.
- Estudio de sesgo de selección: útil para comparar decisiones cuando los datos provienen de elecciones pasadas sesgadas frente a registros aleatorios.
- Prototipado en mercados sintéticos: el repositorio de benchmarks permite generar mercados pequeños para evaluar y comparar el comportamiento del modelo antes de aplicarlo a datos reales.

## Benchmarks y rendimiento

Beneficio verdadero como porcentaje del mejor beneficio posible a posteriori, sobre 1.980 mercados simulados nuevos de tipos no vistos en entrenamiento:

| Enfoque | Puntuación | Mercados con pérdida |
| --- | ---: | ---: |
| Kintsugi 7 | 13,1 | 13,5 % |
| Pipeline A (sistema anterior de HyperC) | 9,1 | 15,0 % |
| Árboles potenciados con margen de seguridad del 20 % | 8,8 | 20,2 % |
| Pipeline B (sistema anterior de HyperC) | 8,1 | 15,9 % |
| Árboles potenciados | 3,3 | 35,0 % |

Sobre 200 mercados pequeños frente a predictores ajustados a los resultados conocidos de cada mercado:

| Enfoque | Puntuación | Con pérdida | `random` | `chosen` | `hidden` | `winners` | `few` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kintsugi 7 | 15,4 | 1,0 % | 20,8 | 14,6 | 20,6 | 14,2 | 6,7 |
| LightGBM | -40,9 | 64,5 % | -0,1 | -6,7 | -11,3 | -86,9 | -99,6 |
| LightGBM, margen 20 % | -1,9 | 30,5 % | 5,1 | 10,4 | 11,0 | 3,6 | -39,9 |
| LightGBM, dinero de Kintsugi 7 | 5,0 | 27,0 % | 8,3 | 6,2 | 9,2 | 7,3 | -5,9 |
| TabICL v2 | -10,2 | 43,5 % | 16,1 | 22,8 | 22,7 | -42,9 | -69,6 |
| TabICL v2, margen 20 % | 13,7 | 15,5 % | 11,1 | 16,3 | 30,4 | 24,8 | -14,0 |
| TabICL v2, dinero de Kintsugi 7 | 11,5 | 10,0 % | 15,2 | 11,3 | 19,6 | 11,1 | 0,5 |

Notas del informe: la ventaja de Kintsugi 7 sobre TabICL v2 con margen del 20 % (1,7 puntos, intervalo del 95 % de -1,5 a 5,1) no es estadísticamente clara; con el mismo dinero a gastar, Kintsugi 7 supera a TabICL v2 en 3,8 puntos (2,3 a 5,5) y a LightGBM en 10,3 (8,2 a 12,7). El margen del 20 % proviene del informe técnico y no se ajustó para ningún enfoque.

## Requisitos de hardware

- Con 9,78 millones de parámetros en media precisión, el peso del modelo ocupa aproximadamente 19,6 MB, por lo que cabe con holgura en cualquier GPU de consumo y en CPU.
- VRAM estimada: por debajo de 1 GB para pesos, más el tamaño de las tablas de historial y menú que se carguen simultáneamente.
- GPUs recomendadas: no se publican recomendaciones específicas; cualquier GPU con soporte PyTorch (desde RTX 3060 en adelante) es suficiente, y también admite ejecución en CPU.
- Cabe en GPU de consumo sin problemas por tamaño de modelo.
- Despliegue: librería `kintsugi` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Puntuación (200 mercados) | Mercados con pérdida | Licencia | Disponibilidad |
| --- | --- | ---: | ---: | --- | --- |
| Kintsugi 7 | Modelo específico de decisión de pedidos | 15,4 | 1,0 % | apache-2.0 | Hub + repositorio HyperC |
| TabICL v2 con margen 20 % | Modelo tabular de propósito general | 13,7 | 15,5 % | no disponible en la información | no disponible en la información |
| LightGBM con margen 20 % | Gradient boosting tabular | -1,9 | 30,5 % | no disponible en la información | no disponible en la información |
| Pipeline A / Pipeline B | Sistemas anteriores de HyperC | 9,1 / 8,1 (1.980 mercados) | 15,0 % / 15,9 % | no disponible | no disponible |

## Limitaciones y advertencias

- Todos los resultados proceden de mercados simulados; no se ha demostrado ventaja de beneficio en registros reales de negocio. No es asesoramiento financiero.
- El modelo no puede ver el motivo de una elección que no dejó rastro en el registro: cuando los acuerdos conocidos se eligieron por una calidad que los datos no muestran, solo empató en las pruebas (-0,2) y perdió dinero (-21,9) cuando además faltaban las columnas de demanda. Es su debilidad más clara, y los sistemas anteriores de HyperC sí ganaron dinero en ambos casos.
- Necesita al menos 12 ofertas pasadas con resultado conocido.
- La ventaja sobre TabICL v2 con margen del 20 % no es estadísticamente concluyente (intervalo de confianza de -1,5 a 5,1).
- Parte de su resultado se explica por cautela: pidió aproximadamente la mitad de dinero que TabICL v2 con margen.
- Las decisiones sobre personas (por ejemplo, crédito) requieren revisión humana y los controles que exija la ley; el modelo no se ha evaluado en materia de equidad.
- No se documentan idiomas soportados, tipos de cuantización ni longitud de contexto; estos datos figuran como no disponibles.
- El código y los mercados de entrenamiento no forman parte de esta publicación.

## Enlaces

- Hugging Face: https://huggingface.co/hyperc/kintsugi-7
- Código: https://github.com/hyperc-ai/kintsugi-7
- Informe técnico: https://github.com/hyperc-ai/kintsugi-7-technical-report
- Trabajo previo (P34): https://github.com/hyperc-ai/p34-technical-report
- Benchmarks: https://github.com/hyperc-ai/kintsugi-7/tree/main/benchmarks
