# authentrics/mixtral-expert-routing

## Resumen

`authentrics/mixtral-expert-routing` no es un modelo de lenguaje nuevo, sino un artefacto de interpretabilidad publicado por Authentrics sobre el modelo base `mistralai/Mixtral-8x7B-v0.1`. El repositorio contiene la demo y los resultados de un analisis de como el enrutador de mezcla de expertos (MoE) de Mixtral distribuye las activaciones entre sus expertos, y de como esa estructura emerge a lo largo del entrenamiento. El autor no publica pesos derivados: el contenido es un walkthrough reproducible con el SDK de Authentrics.

La relevancia es metodologica. Mixtral-8x7B es un MoE con 46,7 mil millones de parametros totales y unos 12,9 mil millones activos por token, y entender que experto procesa que tipo de input es un problema abierto de interpretabilidad. Authentrics aborda esto con dos primitivas: `activation_analysis`, que detecta deriva de comportamiento en activaciones intermedias, y `correlation_analysis`, que mide la influencia de cada capa sobre una capa de referencia (habitualmente la de salida).

El interes practico para un desarrollador es doble. Por un lado, el repositorio documenta una tecnica concreta para auditar modelos MoE sin acceso remoto a los pesos: el analisis corre en local (Linux x86_64, Python 3.11-3.13) y solo se intercambian metadatos del proyecto con los servidores de Authentrics. Por otro, sirve como caso de estudio de deriva de checkpoints, util para pipelines de mantenimiento de modelos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer decoder; el repositorio es un artefacto de analisis, no un modelo entrenado |
| Parametros totales | 46,7 mil millones (modelo base Mixtral-8x7B-v0.1) |
| Parametros activos | ~12,9 mil millones por token (8 expertos, top-2 routing) |
| Longitud de contexto | 32.768 tokens (modelo base); no especificado para el artefacto |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; el repositorio no publica pesos derivados, solo salidas JSON y dashboards Plotly HTML |

## Arquitectura y entrenamiento

El objeto de analisis es Mixtral-8x7B-v0.1, un transformer decoder con capa MoE por bloque: cada bloque contiene 8 expertos feed-forward y un router que selecciona los 2 expertos mas probables por token, de ahi los ~12,9 mil millones de parametros activos frente a los 46,7 mil millones totales. El analisis de Authentrics se centra precisamente en esa capa de enrutamiento: mide como se distribuyen las activaciones entre expertos y como la correlacion entre capas intermedias y la capa de salida cambia a lo largo del entrenamiento.

No se proporciona informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la documentacion disponible. El artefacto en si no entrena nada: ejecuta `activation_analysis` y `correlation_analysis` sobre checkpoints de Mixtral mediante el SDK de Authentrics (v0.35.1), un wheel de Python sobre un nucleo en C++. La innovacion tecnica destacable es el modelo de ejecucion: el computo pesado ocurre en la maquina del usuario y solo se envian metadatos del proyecto (nombres, descripciones), nunca los pesos.

## Capacidades

- Analisis de activaciones intermedias para detectar deriva de comportamiento entre checkpoints (`activation_analysis`).
- Analisis de correlacion capa a capa para cuantificar la influencia de cada capa sobre una capa de referencia, normalmente la de salida (`correlation_analysis`).
- Generacion de salidas en JSON y dashboards interactivos Plotly HTML, publicados en el repositorio de experimentos del autor.
- Reproducibilidad mediante SDK de Python instalable con `pip install authentrics`, con autenticacion por API key o variable de entorno `AUTHRX_API_KEY` para CI.
- Ejecucion local del analisis en Linux x86_64 con Python 3.11 a 3.13.
- El modelo base subyacente (Mixtral-8x7B-v0.1) soporta generacion de texto multilingue, pero el artefacto publicado no expone un endpoint de inferencia propio ni se documentan capacidades de tool calling, agentes o vision.

## Casos de uso

- Auditoria de deriva en produccion: comparar las activaciones de un checkpoint de Mixtral en servicio con las de la version de referencia para detectar cambios de comportamiento antes de un despliegue, usando `activation_analysis`.
- Investigacion de interpretabilidad en MoE: estudiar que expertos se activan para distintos tipos de input y como se especializan, con las salidas de correlacion capa a capa como base cuantitativa.
- Validacion de fine-tunes: tras un ajuste fino de Mixtral, medir con `correlation_analysis` cuanto se han desplazado las dependencias entre capas respecto al modelo original.
- Cumplimiento y eliminacion de datos: el SDK de Authentrics soporta eliminacion de datos conforme sin reentrenamiento completo; este repositorio sirve como ejemplo reproducible de la metodologia de analisis previa.
- Docencia y divulgacion tecnica: el walkthrough publico, con notebooks y dashboards, es material listo para explicar el enrutamiento MoE con resultados reales en lugar de diagramas.
- Integracion en CI/CD de modelos: automatizar la comprobacion de deriva de activaciones en cada nuevo checkpoint usando la API key por variable de entorno en un pipeline no interactivo.
- Reproduccion de experimentos: reejecutar el analisis localmente para verificar los resultados publicados en `output/mistral_moe_expert_activation/` sin depender de infraestructura del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no evalua calidad del modelo (MMLU, HumanEval, GSM8K u otras), sino estructura interna de enrutamiento y correlacion entre capas; sus salidas son JSON y dashboards, no puntuaciones comparables entre modelos.

## Requisitos de hardware

- El analisis se ejecuta sobre Mixtral-8x7B-v0.1; cargar el modelo base en precision completa requiere del orden de 90-100 GB de VRAM o memoria unificada, por lo que en la practica se necesita una GPU de 80 GB (A100, H100) o varias GPU con paralelismo de tensor.
- No se documentan requisitos minimos de VRAM para el SDK de Authentrics ni si soporta carga cuantizada del modelo base; dato no disponible.
- En GPU de consumo (RTX 4090 de 24 GB) no cabe el modelo base sin cuantizacion; el repositorio no confirma compatibilidad con versiones GGUF o AWQ.
- Sistema operativo: Linux x86_64. Python 3.11 a 3.13.
- Opciones de despliegue: el artefacto no es desplegable como servicio de inferencia; se usa mediante el SDK `authentrics`. Para servir Mixtral-8x7B se usarian herramientas externas como vLLM o TGI, fuera del alcance de este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| authentrics/mixtral-expert-routing | 46,7 B / ~12,9 B (base) | 32.768 (base) | Artefacto de interpretabilidad MoE | Apache 2.0 | Hugging Face, sin pesos derivados |
| mistralai/Mixtral-8x7B-v0.1 | 46,7 B / ~12,9 B | 32.768 | Modelo generativo base | Apache 2.0 | Pesos completos en Hugging Face |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7 B / ~12,9 B | 32.768 | Modelo generativo ajustado a instrucciones | Apache 2.0 | Pesos completos en Hugging Face |
| mistralai/Mixtral-8x22B-v0.1 | 141 B / ~39 B | 65.536 | Modelo generativo base de mayor escala | Apache 2.0 | Pesos completos en Hugging Face |

La comparacion directa es limitada: los otros tres son modelos generativos, mientras que este repositorio es un conjunto de resultados de analisis sobre el primero de ellos. No hay benchmarks de calidad que permitan situarlo frente a alternativas.

## Limitaciones y advertencias

- No es un modelo utilizable para generacion: no publica pesos derivados ni un endpoint propio; quien quiera inferencia debe usar `mistralai/Mixtral-8x7B-v0.1` directamente.
- Los resultados de interpretabilidad corresponden a un unico modelo base y a la version 0.35.1 del SDK; pueden no generalizarse a otros MoE ni a futuras versiones de la herramienta.
- El analisis requiere una API key de Authentrics y, aunque los pesos no salen de la maquina, si se envian metadatos del proyecto a sus servidores; conviene revisar las condiciones antes de usarlo con modelos o datos sensibles.
- Compatibilidad de plataforma restringida a Linux x86_64 y Python 3.11-3.13; no se documenta soporte para macOS, Windows nativo ni ARM.
- El modelo base Mixtral-8x7B-v0.1 no esta ajustado a instrucciones, por lo que sus sesgos y riesgos de alucinacion son los del checkpoint base y no se mitigan en este repositorio.
- La licencia Apache 2.0 permite uso comercial del artefacto y del modelo base, pero el uso del SDK de Authentrics esta sujeto a sus propios terminos de servicio, no detallados en la model card.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay validacion independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/authentrics/mixtral-expert-routing
- Repositorio de experimentos: https://github.com/Authentrics-ai/authentrics-model-analysis-experiments#mistralmixtral-moe-expert-activation
- Ejemplos y guia de usuario: https://github.com/Authentrics-ai/authentrics-analysis-examples
- Aplicacion y API keys: https://app.authentrics.ai/
- Documentacion y referencia de API: https://app.authentrics.ai/docs
- Contacto: info@authentrics.ai
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-v0.1
