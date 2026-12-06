# deerfieldgreen/usagi-decider-laya-0.2

## Resumen

`deerfieldgreen/usagi-decider-laya-0.2` es un modelo de clasificación de texto especializado en la producción de decisiones tipadas (*typed decisions*): salidas de tipo `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación calibrada). No es un modelo generativo de propósito general, sino un cabezal de decisión afinado a partir del modelo base `convaiinnovations/laya`, del que hereda la arquitectura y los pesos iniciales. Lo desarrolla el usuario independiente deerfieldgreen dentro de un pipeline reproducible documentado en el repositorio.

El modelo resuelve un problema concreto: convertir una entrada de texto en una decisión discreta con probabilidad calibrada, en lugar de generar texto libre. Con 421 millones de parámetros y un tamaño de repositorio de 1,7 GB, está pensado para integrarse en sistemas de enrutamiento, filtrado o evaluación automática donde se necesita una señal binaria o una elección entre alternativas con una calibración fiable (ECE de 0,014 en el conjunto de test del autor).

Es relevante ahora porque los flujos de agentes y de *tool calling* requieren componentes ligeros y deterministas que decidan qué hacer antes de invocar a un modelo grande. Este modelo ocupa ese nicho con una licencia Apache 2.0 permisiva y un pipeline de entrenamiento auditable (cada trabajo incluye su `run.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `convaiinnovations/laya`); cabezal de decisión `LayaForDecisions` |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no documenta GGUF ni otras variantes) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `convaiinnovations/laya` (commit `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`) y añade un cabezal de decisión tipada implementado en `modeling.py` junto con utilidades en `rl_common.py`. La salida se organiza en tres tipos de decisión: `noul` (sí/no), `choice` (selección entre alternativas) y `score` (puntuación continua). El entrenamiento se hizo sobre el dataset `deerfieldgreen/usagi-typed-decisions-laya` (commit `be90faf64579301824b489c38062e0902d2a9e6e`), con un recetario de hiperparámetros explícito: learning rate 2e-05, batch 2 con acumulación 8, 3 épocas, `hard-label alpha` 0.0, `w_rps` 1.0, semilla 1, y selección del mejor paso (1000) por precisión de validación.

La innovación destacable es la calibración por temperatura específica para cada tipo de decisión (choice 0.446, score 0.418, noul 0.574), que reduce el error de calibración esperado (ECE) a 0.014. El pipeline es reproducible: se documenta el hash de git del código (`b8691a25aee8bb1b3d1daf41924f73f9f3bb6f8e`) y el sha256 del lockfile (`0f524da30ebdefc54a0a41d2651a12f9a777e317615fa85c693b0850de6f76ec`), con el `run.json` de cada trabajo en `jobs/`. No se documentan detalles sobre el número de tokens de entrenamiento ni la composición del dataset más allá de su identificador.

## Capacidades

- Clasificación de texto con salida de decisión tipada: `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación calibrada).
- Producción de probabilidades calibradas por temperatura para cada tipo de decisión, apta para umbrales de confianza.
- Evaluación determinista con argmax frente al argmax del profesor (sin *test-time augmentation*).
- Integración con la librería `transformers` mediante `LayaForDecisions.from_pretrained` y `AutoTokenizer`.
- Compatible con *endpoints* de Hugging Face (etiqueta `endpoints_compatible`).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, *tool calling* ni razonamiento multi-paso; el modelo es un clasificador, no un generador.

## Casos de uso

- Enrutamiento de consultas en un sistema de agentes: dado un mensaje de usuario, el modelo decide entre varias rutas (por ejemplo, "consultar base de datos", "escalar a humano", "responder directamente") mediante la salida `choice`, con probabilidad calibrada para fijar umbrales de escalado.
- Filtrado de contenido y moderación binaria: la salida `noul` permite aceptar o rechazar entradas con una confianza cuantificada, útil en pipelines de preprocesado antes de llamar a un modelo grande.
- Puntuación de calidad de respuestas generadas: la salida `score` permite ordenar o descartar candidatos en un sistema de *reranking* o de evaluación automática de salidas.
- Validación de decisiones en pipelines de CI/CD: como clasificador ligero (421 M de parámetros), puede ejecutarse en cada *pull request* para decidir si un cambio cumple criterios predefinidos, con la ventaja de que el pipeline de entrenamiento es reproducible y auditable.
- Detección de intención en asistentes conversacionales: clasificar cada turno en una de varias intenciones predefinidas (`choice`) para activar la lógica de negocio correspondiente, sin coste de generación.
- Investigación en calibración: servir como referencia para estudiar la calibración por temperatura en decisiones tipadas, dado que el autor publica ECE, temperaturas y resultados de la prueba de McNemar frente al modelo campeón.
- Clasificación de documentos en lotes: al ser un modelo pequeño y determinista, es adecuado para etiquetar grandes volúmenes de texto con bajo coste computacional, siempre que se valide el dominio de aplicación.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (2000 decisiones, precisión = argmax frente al argmax del profesor, TTA = 0):

| Modelo | Overall | noul | choice | score | ECE |
|---|---|---|---|---|---|
| Este modelo | 0.777 | 0.863 | 0.737 | 0.743 | 0.014 |

La comparación frente al modelo campeón da un resultado de puerta **PASS** con diferencia de -0.0020 y prueba de McNemar con p = 0.8053, lo que indica que la diferencia no es estadísticamente significativa. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 421 M de parámetros en fp32 los pesos ocupan aproximadamente 1,7 GB, por lo que en fp16 cabría en torno a 0,9 GB y en int8 en torno a 0,45 GB (estimación a partir del tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente para inferencia en *consumer*.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (requiere el paquete `usagi_laya/` con `modeling.py` y `rl_common.py`), *endpoints* de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (clasificadores de decisión tipada) en la documentación proporcionada. El único punto de comparación explícito es el "modelo campeón" frente al que se hizo la prueba de puerta, cuyos resultados no se detallan en la model card.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| usagi-decider-laya-0.2 | 421 M | no disponible | Apache 2.0 | Hugging Face |
| Modelo campeón (sin identificar) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador de decisiones, no un modelo generativo: no produce texto libre ni responde preguntas abiertas.
- El rendimiento publicado (0.777 de precisión global) se mide frente al argmax del profesor, no frente a verdad humana; puede no reflejar la calidad real en dominios distintos al de entrenamiento.
- La calibración (ECE 0.014) está medida en el conjunto de test del autor; puede degradarse fuera de la distribución de entrenamiento.
- La model card no declara los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento multilingüe o con entradas largas.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al ser un modelo pequeño y especializado, es probable que herede sesgos del modelo base y del dataset de decisiones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `convaiinnovations/laya` debe verificarse por separado para confirmar que su licencia es compatible.
- El uso requiere código personalizado (`modeling.py` y `rl_common.py` empaquetados como `usagi_laya/`), lo que añade fricción de integración frente a un modelo estándar de `transformers`.
- No hay soporte documentado de cuantización ni de motores de inferencia de alto rendimiento, lo que limita el despliegue en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deerfieldgreen/usagi-decider-laya-0.2
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Dataset de entrenamiento: https://huggingface.co/datasets/deerfieldgreen/usagi-typed-decisions-laya
- Dataset adicional: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
