# Giuliocc/windtunnel-response-baseline

## Resumen

`windtunnel-response-baseline` es un artefacto de investigación publicado por el usuario Giuliocc en Hugging Face, etiquetado como `survey-research`, `weighted-response-distributions` y `exact-instrument`, y clasificado en el pipeline como `tabular-classification`. No es un modelo de lenguaje: es un paquete que contiene un runtime en Python (`runtime.py::predict`) junto con artefactos de pesos y manifiestos que reproducen distribuciones de respuesta registradas para 52 instrumentos exactos del CES24 (panel opt-in emparejado con ponderación `commonweight`).

El artefacto forma parte del proyecto TACITUS, en el que cumple el rol de `research-baseline`. Su función es la réplica exacta de respuestas históricas condicionadas a un instrumento concreto (hash del instrumento, ID de pregunta, celda demográfica gruesa edad-educación y modo explícito). Cualquier cambio de redacción, contexto previo, idioma, opciones, celdas no soportadas o modos de oleadas futuras provoca abstención por diseño.

Es relevante ahora como ejemplo de empaquetado reproducible y verificable (hashes SHA-256 de cada artefacto y del manifiesto, revisión fijada por commit inmutable) para investigación de encuestas, y como caso claro de frontera entre "modelo" y "runtime de replay estadístico" que conviene distinguir al evaluar artefactos en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto tabular de replay estadístico; no es una red neuronal ni un transformer) |
| Parametros totales | No disponible (no se declara recuento de parámetros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no aplica; opera sobre un instrumento de encuesta y una celda demográfica) |
| Tipos de cuantizacion | No aplica (pesos y artefactos verificados por hash, no cuantizados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos locales verificados por SHA-256 cargados por `runtime.py`; el formato exacto de los ficheros de pesos no se detalla en la información disponible |

## Arquitectura y entrenamiento

No hay arquitectura neuronal: el artefacto es un runtime determinista en Python que carga pesos y manifiestos verificados por hash y devuelve distribuciones de respuesta registradas condicionadas a un instrumento exacto. El baseline y el replay entre oleadas usan únicamente la biblioteca estándar de Python, según la model card.

Los datos de origen son el dataset `Giuliocc/windtunnel-response-data` y, para el replay entre oleadas, `Giuliocc/windtunnel-ces-cross-wave`. Las respuestas provienen del CES24, un panel opt-in emparejado con ponderación `commonweight`, no una muestra probabilística. No se documentan volúmenes de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, porque el artefacto no se entrena como un modelo generativo. La innovación técnica destacable es el mecanismo de abstención controlada: el runtime verifica cada artefacto y el mapeo de IDs de opción, y rechaza entradas cuyo enunciado, contexto, idioma, opciones, celda o modo no coincidan exactamente con los registrados.

## Capacidades

- Replay exacto de distribuciones de respuesta para 52 instrumentos CES24 identificados por hash.
- Verificación de integridad de artefactos y manifiestos mediante SHA-256 y revisión fijada por commit inmutable.
- Abstención explícita ante cambios de redacción, contexto previo, idioma, opciones, celdas no soportadas o modos de oleadas futuras.
- Salida como distribución de respuestas registradas, incluyendo incertidumbre ofrecida y condicionada a haber respondido; se excluyen registros ausentes, saltados y no preguntados.
- Replay entre oleadas mediante el dataset `windtunnel-ces-cross-wave`.
- Soporte de intervalos de referencia publicados condicionados a los instrumentos y modelos fijos.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Auditoría de reproducibilidad de resultados de encuesta: fijar la revisión `5a3bd6e14c1bdfaacd26c57131e5a4fe21c3ff10` y ejecutar `runtime.py::predict` sobre `example-request.json` para comprobar que las distribuciones de respuesta coinciden byte a byte con las registradas.
- Validación de pipelines de investigación: usar la abstención controlada como test de integración para verificar que un sistema detecta cambios de enunciado, idioma u opciones antes de procesar respuestas.
- Replicación metodológica en ciencias sociales: comparar distribuciones registradas entre oleadas con el dataset `windtunnel-ces-cross-wave` para estudiar estabilidad de respuestas en instrumentos idénticos.
- Docencia y formación en metodología de encuestas: ilustrar la diferencia entre una distribución de respuestas registradas condicionada a haber respondido y una predicción prospectiva, usando el runtime como ejemplo ejecutable.
- Referencia para empaquetado verificable de artefactos de investigación: el patrón de manifiesto con SHA-256, revisión inmutable y `source-receipts.json` con derechos CC0 y fechas sirve como plantilla para publicar otros baselines reproducibles.
- Evaluación de fronteras de uso responsable: servir como caso de estudio de un artefacto que declara explícitamente qué no debe hacerse con él (pronóstico prospectivo, inferencia causal, predicción de creencias de personas nombradas, mensajería persuasiva o personalizada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la actualización añade evidencia local de replay y evaluación verificada, y que los pesos de 52 instrumentos cualificaron la comparación estrecha registrada, pero no se incluyen métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el runtime usa solo la biblioteca estándar de Python y no requiere GPU.
- GPU recomendadas: ninguna; ejecución en CPU.
- Cabe en cualquier máquina con Python y espacio en disco para los artefactos descargados mediante `hf download`.
- Opciones de despliegue: descarga con `huggingface_hub` (`snapshot_download` o `hf download`) fijando la revisión, e invocación directa de `runtime.py::predict(model_dir, request)`.
- Latencia y throughput: no disponibles; al ser un replay determinista sobre artefactos locales, la latencia depende del almacenamiento y del tamaño de los ficheros, no de cómputo acelerado.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de la misma categoría (replay exacto de distribuciones de respuesta de encuesta con verificación por hash y abstención controlada).

## Limitaciones y advertencias

- El CES es un panel opt-in emparejado con ponderación `commonweight`, no una muestra probabilística; los intervalos de referencia publicados excluyen sesgo de cobertura y de no respuesta, variación de entrenamiento e incertidumbre de preguntas nuevas o familias nuevas.
- Las celdas edad-educación son gruesas (cuatro bins de edad por tres de educación) y no resuelven identidad política, ubicación, demografía detallada ni mecanismos causales.
- Los resultados registrados son históricos y públicos; el release no es un estudio prospectivo ni una validación independiente adjudicada por humanos. Los hashes identifican bytes, no prueban validación metodológica independiente.
- Uso prohibido explícito: pronóstico prospectivo, inferencia causal, mensajería persuasiva o personalizada, predicción de creencias de personas nombradas, celdas edad-educación no soportadas, intervalos de incertidumbre de muestra probabilística, cambios de redacción, idioma, opciones o modos de oleadas futuras, y pronóstico político general más allá de los 52 instrumentos CES24 exactos.
- El mismo multiplicador de respondiente se usa en todos los ítems en bootstraps emparejados; esto retiene la dependencia entre preguntas repetidas pero no convierte baterías en dominios muestreados independientes.
- Licencia Apache 2.0 permite uso comercial del código y artefactos, pero las restricciones metodológicas y de uso descritas en la model card deben respetarse como condiciones de validez, no solo legales.
- El artefacto tiene 0 descargas y 1 like en el momento de la consulta, y está etiquetado como `research-baseline`; no debe tratarse como un modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/windtunnel-response-baseline
- Dataset de respuestas originales: https://huggingface.co/datasets/Giuliocc/windtunnel-response-data
- Dataset de replay entre oleadas: https://huggingface.co/datasets/Giuliocc/windtunnel-ces-cross-wave
- Métodos de modelos y datos TACITUS: https://huggingface.co/datasets/Giuliocc/doxa-methods
- Wind Tunnel Response Lab: https://windtunnel.tacitus.me/research/response-lab
