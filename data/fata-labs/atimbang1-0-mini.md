# Fata-Labs/Atimbang1.0-Mini

## Resumen

Atimbang1.0-Mini es un modelo de clasificación de intenciones (intent classification) desarrollado por Fata-Labs. No es un modelo generativo ni un LLM: es un sistema híbrido que combina un codificador semántico preentrenado (multilingual-e5-small, 384 dimensiones) con una cabeza léxica TF-IDF de estilo Tiny, fusionando ambas señales mediante un promedio de probabilidades ponderado (peso semántico de 0,55). Su función es decidir a qué herramienta o acción debe enrutarse una consulta de usuario en un asistente, entre 10 etiquetas de intención más una categoría `unknown` para entradas fuera de alcance.

El modelo resuelve un problema concreto de ingeniería de asistentes: el enrutamiento de intenciones rápido, determinista y offline, sin depender de un LLM ni de conectividad. Con 118.161.460 parámetros estimados y un tamaño de 139,2 MB en el directorio `model/`, ofrece una latencia p50 de 5,7 ms y p95 de 8,4 ms en un solo hilo de CPU con batch de 1. Incorpora prototipos de descripción de etiqueta que permiten añadir nuevas intenciones en tiempo de ejecución sin reentrenar, y un guard de confianza calibrado (umbral 0,61) que devuelve `unknown` en lugar de adivinar.

Es relevante ahora porque demuestra que tareas de enrutamiento pueden resolverse con un modelo pequeño, multilingüe (100 idiomas en el codificador, 52 locales supervisados y evaluados) y con licencia Apache 2.0, sin coste de inferencia en la nube ni exposición de datos a terceros. Sus resultados reportados incluyen 92,48% de exactitud en test híbrido y 97,50% en paráfrasis, negaciones y erratas nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador semántico transformer (multilingual-e5-small, ONNX cuantizado) + cabeza léxica TF-IDF (word 1-2 gram + char 3-5 gram) con regresión logística |
| Parametros totales | 118.161.460 (estimado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el codificador base es e5-small; la model card no especifica el máximo de tokens) |
| Tipos de cuantizacion | ONNX cuantizado para el codificador; cabeza léxica exportada como JSON/NPZ (sin pickle) |
| Idiomas soportados | Multilingüe: 100 idiomas en el codificador, 52 locales supervisados y evaluados |
| Licencia | Apache 2.0 (pesos y código); componentes de terceros mantienen sus licencias (encoder MIT, MASSIVE CC-BY-4.0) |
| Formato de pesos | ONNX, JSON, NPZ |

## Arquitectura y entrenamiento

El modelo es un sistema de decisión de dos cabezas sobre un codificador compartido. La cabeza semántica usa multilingual-e5-small (MIT, 384 dimensiones, mean pooling, normalización L2, prefijo `query:`) convertido a ONNX cuantizado, seguido de una regresión logística multinomial sobre los embeddings. La cabeza léxica es una regresión logística TF-IDF de estilo Tiny con n-gramas de palabra (1-2) y de carácter (3-5), exportada como JSON/NPZ sin pickle. La fusión promedia las probabilidades con peso semántico de 0,55, ajustado solo sobre dev. Los prototipos de etiqueta se generan embebiendo las descripciones con prefijo `passage:`, lo que permite añadir intenciones en tiempo de ejecución sin reentrenar. Un guard con umbral de confianza 0,61, calibrado en dev con datos dentro y fuera de alcance, devuelve `unknown` o `needs_llm` cuando la confianza es baja.

Los datos de entrenamiento combinan Amazon MASSIVE 1.1 (CC-BY-4.0, 52 locales) con plantillas semilla escritas por el autor (Apache 2.0, 20 idiomas). De MASSIVE se usaron 34.869 ejemplos de train, 7.947 de dev y 15.230 de test, filtrando solo intenciones mapeables sin ambigüedad a las 10 etiquetas; las otras 41 intenciones de MASSIVE se reservan como fuera de alcance. Como MASSIVE no tiene intenciones de reminder, translation ni summarization, se generaron 2.188 ejemplos de train, 369 de dev y 504 de test con plantillas de slots en inglés e indonesio más plantillas fijas en 18 idiomas adicionales. El total del dataset es de 37.057 ejemplos de train, 8.316 de dev y 15.734 de test, con deduplicación y eliminación de textos de dev/test presentes en train.

## Capacidades

- Clasificación de intenciones en 10 etiquetas: `weather`, `calculator`, `web_search`, `reminder`, `calendar`, `email`, `translation`, `summarization`, `music` y `no_tool`.
- Detección de entradas fuera de alcance mediante la etiqueta `unknown` con guard de confianza calibrado (AUROC 0,8563).
- Comprensión de paráfrasis no vistas en entrenamiento gracias a la cabeza semántica.
- Robustez ante erratas y negaciones gracias a la cabeza léxica de n-gramas de carácter.
- Capacidad multilingüe: 100 idiomas en el codificador, con evaluación en 52 locales y spot-check del 91,67% en idiomas fuera de los 35 de Tiny.
- Adición de nuevas intenciones en tiempo de ejecución mediante prototipos de descripción, sin reentrenamiento.
- Ejecución totalmente offline tras la descarga, sin LLM ni conexión a internet.
- No soporta generación de texto, tool calling generativo, agentes multi-paso ni visión; su función es exclusivamente de enrutamiento y clasificación.

## Casos de uso

- Enrutamiento de consultas en asistentes de voz o chat: el modelo clasifica cada entrada del usuario en una de las 10 intenciones y la dirige a la herramienta adecuada (API del tiempo, calculadora, buscador web) con latencia de milisegundos en CPU.
- Filtro previo a un LLM: las consultas clasificadas como `unknown` o de baja confianza se derivan a un LLM mayor, reduciendo el coste de inferencia al resolver offline la mayoría del tráfico rutinario.
- Asistentes de productividad personal: detección de peticiones de recordatorios, eventos de calendario y gestión de correo para activar las integraciones correspondientes sin ambigüedad.
- Sistemas de atención al cliente con enrutamiento por intención: clasificación multilingüe de la consulta entrante para asignarla al departamento o flujo de resolución adecuado, con detección de casos fuera de alcance para escalado humano.
- Aplicaciones de escritorio o móviles sin conectividad: al ejecutarse completamente offline en ONNX, permite asistentes locales que no envían datos del usuario a servidores externos.
- Procesamiento por lotes de logs o transcripciones: clasificación masiva de grandes volúmenes de texto en 52 locales para analítica de intenciones de usuario, con throughput alto en CPU.
- Extensión dinámica de dominios: equipos que necesitan añadir una nueva intención (por ejemplo, `pedidos`) pueden hacerlo en tiempo de ejecución con una descripción textual, sin reentrenar ni redeployar el modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en test retenido (híbrido) | 92,48% |
| Exactitud en test retenido (solo semántico) | 90,39% |
| Exactitud en test retenido (solo TF-IDF) | 85,86% |
| Exactitud en paráfrasis, negación y erratas nuevas | 97,50% (n=40) |
| Exactitud en spot-check de idiomas fuera de los 35 de Tiny | 91,67% (n=12) |
| AUROC fuera de alcance | 0,8563 |
| Latencia p50 / p95 (batch 1, 1 hilo de CPU) | 5,7 ms / 8,4 ms |
| Tamaño del modelo (carpeta model/) | 139,2 MB |

No se han publicado resultados comparativos con otros modelos de clasificación de intenciones en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU. El tamaño de 139,2 MB permite mantenerlo íntegramente en memoria RAM.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de despliegue en GPU, cualquier tarjeta con soporte ONNX Runtime sirve, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde; no obstante, su diseño está orientado a CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del codificador), con cabezas léxicas cargadas desde JSON/NPZ. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: p50 de 5,7 ms y p95 de 8,4 ms con batch de 1 y un solo hilo de CPU. El throughput escala con hilos y batch, aunque la model card no reporta cifras para esos escenarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atimbang1.0-Mini | 118.161.460 (estimado) | No disponible | Híbrido semántico + TF-IDF, 10 intenciones + unknown | Apache 2.0 | Hugging Face, ONNX offline |
| multilingual-e5-small (base del encoder) | No disponible en la información | No disponible | Codificador de embeddings multilingüe | MIT | Hugging Face |
| Clasificador TF-IDF + regresión logística puro | Depende del vocabulario | No aplica | Léxico, sin semántica | Según implementación | Cualquiera |
| LLM generativo con tool calling | Miles de millones | Decenas de miles de tokens | Generativo con enrutamiento por prompt | Variable | APIs o local |

La comparación directa con otros clasificadores de intenciones publicados no está disponible en la información proporcionada. Frente a un LLM generativo, Atimbang1.0-Mini ofrece latencia tres órdenes de magnitud menor, ejecución offline y coste cero de inferencia, a cambio de un alcance cerrado de 10 intenciones y sin generación de texto.

## Limitaciones y advertencias

- El modelo solo cubre 10 intenciones más `unknown`; cualquier consulta fuera de ese conjunto se enruta a `unknown` o a un LLM, no se resuelve.
- La exactitud en paráfrasis nuevas se midió con n=40 y el spot-check multilingüe con n=12, tamaños muestrales pequeños que limitan la confianza estadística de esas cifras.
- El umbral del guard (0,61) y el peso de fusión (0,55) se ajustaron solo sobre dev; pueden requerir recalibración en dominios distintos.
- Riesgo de confusión entre intenciones próximas (por ejemplo, `web_search` frente a `summarization` o `translation`) en consultas ambiguas.
- Los idiomas fuera de los 35 cubiertos por Tiny muestran una exactitud menor (91,67% en el spot-check), y algunos locales pueden no estar representados en los datos semilla.
- La licencia Apache 2.0 cubre los pesos y el código de Atimbang, pero el dataset MASSIVE es CC-BY-4.0 y requiere atribución; el encoder base es MIT. No se relicencian los componentes de terceros.
- No es un modelo generativo: no produce texto, no soporta tool calling generativo ni razonamiento multi-paso; su uso en producción debe limitarse al enrutamiento y clasificación.
- La fecha de creación del repositorio (2026-12-06) y el reducido número de descargas (33) y likes (1) sugieren un modelo reciente y con poca validación externa por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fata-Labs/Atimbang1.0-Mini
- Playground en el navegador: https://huggingface.co/spaces/Fata-Labs/Atimbang1.0-Mini-playground
- Codificador base multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset Amazon MASSIVE 1.1: no disponible enlace directo en la información proporcionada
