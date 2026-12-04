# carloscbrls/local-ai-deployment-profiles

## Resumen

`carloscbrls/local-ai-deployment-profiles` no es un modelo de lenguaje, sino un artefacto de documentación y configuración publicado en Hugging Face bajo licencia Apache-2.0. Contiene el método de dimensionamiento de presupuesto de memoria que utiliza CC3PO para planificar despliegues de modelos locales antes de instalar nada, junto con tablas de sizing y ejemplos resueltos sobre hardware propio. El autor declara explícitamente que el repositorio no contiene pesos y que no reclama ningún trabajo de Qwen.

El modelo de referencia que se cita a lo largo del repositorio es Qwen/Qwen3-8B, publicado por el equipo Qwen bajo Apache-2.0. Por tanto, las cifras técnicas que aparecen (capas, cabezas KV, dimensión de cabeza, tasa de KV cache) corresponden a Qwen3-8B, no a un modelo propio de este repositorio. El interés práctico del artefacto está en su método: tratar la decodificación como un problema de lectura de memoria y dimensionar cada despliegue en tres partes (pesos cuantizados, KV cache al contexto de la tarea y suma frente a la memoria rápida del host).

Es relevante ahora porque buena parte de los errores de planificación en IA local vienen de citar el tamaño de descarga como si fuera el tamaño residente, ignorando el KV cache y los buffers del runtime. Este repositorio formaliza esa corrección con cifras medidas y predicciones verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefacto de documentación y configuración; el modelo de referencia es Qwen3-8B) |
| Parametros totales | No disponible para el artefacto; Qwen3-8B de referencia: 8 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica al artefacto; las tablas cubren ejemplos a 4.096, 32.768 y 65.536 tokens para Qwen3-8B |
| Tipos de cuantizacion | Referencia Q4_K_M (5.225.388.164 bytes, unos 5,2 GB) en el ejemplo medido; el método admite cualquier cuantización como entrada |
| Idiomas soportados | Inglés (campo `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No contiene pesos; los ficheros son JSON, CSV, Markdown y un script Python (`sizing.py`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Su "arquitectura" es un método de cálculo en tres pasos. Primero, el tamaño residente de los pesos en la cuantización elegida, con el dato de referencia de Qwen3-8B en Q4_K_M: 5.225.388.164 bytes, aproximadamente 5,2 GB. Segundo, el KV cache al contexto de la tarea, estimado a partir de la configuración publicada del modelo con la fórmula 2 (K+V) × capas × cabezas KV × dimensión de cabeza × bytes por elemento × tokens de contexto. Para Qwen3-8B (36 capas, 8 cabezas KV, dimensión de cabeza 128, cache en fp16) resulta una tasa de unos 0,147 MB por token: aproximadamente 0,6 GB a 4.096 tokens, 4,8 GB a 32.768 y 9,7 GB a 65.536. Tercero, la suma de pesos, KV cache y una reserva declarada de 0,8 GB para buffers del runtime, comparada con la memoria rápida del host.

El método incorpora además una tesis sobre el rendimiento: el techo de decodificación con batch 1 es aproximadamente el ancho de banda de memoria dividido entre los bytes leídos por token, y las cifras de TOPS o petaflops no son criterio de dimensionamiento porque miden throughput aritmético que queda ocioso esperando datos. Cada nota de sizing termina con una predicción escrita antes del cambio y evaluada contra la siguiente ejecución medida. El dataset asociado es `carloscbrls/local-judge-golden-set-public`.

## Capacidades

- Cálculo de presupuesto de memoria para despliegues locales: pesos, KV cache por token y suma frente a la memoria del host.
- Tablas de sizing por máquina, modelo, cuantización y contexto, en formato legible (`sizing_tables.csv`) y procesable (`sizing_profiles.json`).
- Script sin dependencias (`sizing.py`) que reproduce la aritmética y acepta la tasa de KV como entrada para arquitecturas distintas de Qwen3-8B.
- Bandas de veredicto definidas: FITS con un uso igual o inferior al 75 % de la memoria rápida, TIGHT hasta el 100 %, DOES NOT FIT por encima.
- Ejemplos resueltos en prosa con predicciones previas a la medición (`worked_examples.md`).
- Anclas medidas: Qwen3-8B en una RTX 3060 (12 GB de VRAM, 360 GB/s) rinde unos 58 tok/s de generación, unos 277 tok/s de evaluación de prompt y 2,6 s de carga en frío.
- No ofrece generación de texto, tool calling, agentes ni capacidades multimodales: es documentación, no un modelo ejecutable.

## Casos de uso

- Planificación previa a la compra de hardware: estimar si un Qwen3-8B en Q4_K_M con 32.768 tokens de contexto cabe en una GPU de 12 GB antes de gastar en equipos, usando la tasa de 0,147 MB por token y la reserva de 0,8 GB.
- Dimensionamiento de contextos largos: comparar el coste de KV cache entre 4.096, 32.768 y 65.536 tokens (0,6 GB, 4,8 GB y 9,7 GB respectivamente) para decidir qué longitud de contexto es viable en cada máquina.
- Auditoría de despliegues existentes: contrastar la huella medida en producción con la predicción del método y clasificar el resultado en las bandas FITS, TIGHT o DOES NOT FIT.
- Evaluación de hardware unificado: las tablas comparan contra el pool bruto de memoria en hosts de memoria unificada, advirtiendo de que ese pool se comparte con el sistema operativo y servicios residentes.
- Formación de equipos de infraestructura: los ejemplos resueltos con predicción previa y verificación posterior sirven como material didáctico sobre por qué el ancho de banda y no los TOPS determina la velocidad en batch 1.
- Integración en herramientas internas: `sizing.py` puede incorporarse a scripts de aprovisionamiento que calculen requisitos de memoria a partir de la configuración del modelo y el contexto objetivo.
- Adaptación a otras arquitecturas: al recibir la tasa de KV como parámetro, el script sirve para modelos distintos de Qwen3-8B, aunque las tablas publicadas solo cubren esa clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas cifras de rendimiento son las anclas medidas del modelo de referencia en una RTX 3060:

| Metrica | Valor | Nota |
|---|---|---|
| Generacion (Qwen3-8B, RTX 3060) | ~58 tok/s | Medido por CC3PO |
| Evaluacion de prompt | ~277 tok/s | Medido por CC3PO |
| Carga en frio | 2,6 s | Medido por CC3PO |
| Techo teorico batch 1 | ~69 tok/s | 360 GB/s / 5,2 GB |
| Ratio medido/techo | ~84 % | La aritmetica y la medicion concuerdan |

## Requisitos de hardware

- VRAM estimada para Qwen3-8B en Q4_K_M: unos 5,2 GB de pesos más 0,8 GB de buffers, más el KV cache según contexto (0,6 GB a 4.096 tokens, 4,8 GB a 32.768, 9,7 GB a 65.536).
- GPU validadas en el repositorio: RTX 3060 de 12 GB (360 GB/s), con las cifras medidas indicadas arriba.
- Cabe en GPU de consumo: sí para Qwen3-8B en Q4_K_M con contextos moderados; a 32.768 tokens la suma supera los 10 GB y deja poco margen en una tarjeta de 12 GB.
- Opciones de despliegue: el artefacto está etiquetado con Ollama y GGUF; el método es independiente del runtime y aplica a llama.cpp, vLLM o TGI siempre que se conozca la tasa de KV.
- Latencia y throughput: el techo de decodificación en batch 1 se estima como ancho de banda dividido entre bytes leídos por token; para la RTX 3060 el techo es de unos 69 tok/s y la medición alcanza el 84 % de ese valor.
- Advertencia de rendimiento: si alguna parte del modelo o del KV cache desborda a la RAM del sistema, la velocidad no se degrada gradualmente, sino que cae en picado.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han identificado en la información proporcionada artefactos comparables de documentación y sizing. Como referencia del modelo citado, Qwen3-8B se distribuye bajo Apache-2.0 con 8 mil millones de parámetros y contexto extensible hasta 65.536 tokens según los ejemplos del repositorio, pero no se aportan datos de otros modelos para una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni puede ejecutarse para generar texto; quien busque inferencia debe acudir a Qwen/Qwen3-8B.
- Las tablas cubren únicamente la clase Qwen3-8B; otras arquitecturas tienen tasas de KV distintas y requieren pasar ese valor como entrada al script.
- Las cifras de KV cache son estimaciones calculadas, declaradas para poder contrastarlas con una huella medida, no mediciones directas.
- En hosts de memoria unificada, las tablas comparan contra el pool bruto, que se comparte con el sistema operativo y servicios residentes; el margen real es menor.
- Las anclas medidas proceden de una sola máquina (RTX 3060, 12 GB, 360 GB/s) y no deben extrapolarse sin ajustar por ancho de banda.
- El repositorio está en inglés y no ofrece contenido en castellano.
- Licencia Apache-2.0: permite uso comercial del texto, tablas y código propios, pero no concede derechos sobre Qwen3-8B, que se rige por su propia licencia.
- Registra cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del método.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/carloscbrls/local-ai-deployment-profiles
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3-8B
- Dataset asociado: https://huggingface.co/datasets/carloscbrls/local-judge-golden-set-public
- CC3PO: https://cc3po.com
- Local AI Sizing Lab Space: no disponible (enlace no incluido en la información proporcionada)
