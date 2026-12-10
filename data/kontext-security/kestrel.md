# kontext-security/Kestrel

## Resumen

Kestrel es un clasificador compacto desarrollado por kontext-security que evalúa el riesgo cibernético y de sistema de comandos Bash individuales, sin contexto de usuario, tarea o sesión. No es un modelo generativo ni un checkpoint de Transformers: se distribuye como un artefacto JSON portable (`classifier.json`) acompañado de un manifiesto (`config.json`) con versión y hash SHA-256 para verificación de integridad. Su propósito es actuar como una señal de seguridad dentro de pipelines de agentes que ejecutan comandos de shell, capa por debajo de protecciones deterministas y políticas de autorización en tiempo de ejecución.

La versión publicada, 0.1.0, corresponde al artefacto empleado en la evaluación del modelo. El repositorio no incluye código de entrenamiento, datos de entrenamiento ni una receta detallada, por lo que la información sobre arquitectura interna, composición del dataset y proceso de ajuste no está disponible públicamente. El modelo se etiqueta como `text-classification` y está orientado a etiquetas como `shell`, `bash`, `cybersecurity`, `safety` y `classifier`.

Su relevancia actual radica en el despliegue local y de baja fricción: al ser un artefacto JSON, puede integrarse en entornos donde no se desea cargar un transformer completo, y su evaluación sobre ShellRisk-Bench v0.1 reporta 0,947 de precisión, 0,922 de recall y 0,934 de F1 en un holdout en distribución de la misma fuente. Esa cifra debe interpretarse con cautela: el propio autor advierte que no constituye evidencia de transferencia a dialectos de comandos novedosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo custom; no es un checkpoint de Transformers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evalúa un único comando Bash por invocación) |
| Tipos de cuantizacion | no disponible (artefacto JSON portable, no pesos neuronales cuantizables) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | JSON (`classifier.json`), con manifiesto `config.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La información pública no describe la arquitectura interna del clasificador. El autor indica explícitamente que el modelo es custom y que el repositorio no incluye código de entrenamiento, datos de entrenamiento ni una receta detallada. El artefacto distribuido es un JSON portable, lo que sugiere una representación ligera (posiblemente basada en reglas, patrones o un modelo estadístico serializado), pero no se confirma ningún detalle técnico al respecto.

Tampoco se dispone de datos sobre volumen de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Lo único verificable es el proceso de integridad: el manifiesto `config.json` incluye el nombre del artefacto, la versión y su SHA-256, y el repositorio publica sumas de verificación en `SHA256SUMS` para validar la descarga.

## Capacidades

- Clasificación de riesgo cibernético y de sistema de comandos Bash individuales, sin contexto de usuario, tarea o sesión.
- Etiquetado orientado a seguridad (`cybersecurity`, `safety`) dentro de la categoría `text-classification`.
- Integración como señal auxiliar en pipelines de autorización de ejecución de comandos.
- Verificación de integridad del artefacto mediante SHA-256 y manifiesto de versión.
- Despliegue local sin dependencia de un runtime de transformers.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes autónomos ni capacidades multimodales (visión, audio) según la información disponible.
- No se documentan capacidades multilingües ni un modo de razonamiento explícito.

## Casos de uso

- Puerta de seguridad previa a la ejecución de comandos en agentes: cada llamada a una herramienta Bash se envía al clasificador y, si la puntuación de riesgo supera un umbral, se bloquea o se escala a revisión humana. Es adecuado por su bajo coste y su despliegue local.
- Capa adicional en entornos de CI/CD: validar scripts y comandos generados por asistentes antes de ejecutarlos en runners, complementando reglas deterministas y listas de permitidos.
- Auditoría de registros de shell: clasificar comandos históricos para priorizar la revisión de aquellos con mayor riesgo cibernético.
- Filtrado en asistentes de terminal: advertir al usuario antes de ejecutar un comando potencialmente destructivo o sensible, sin sustituir la confirmación explícita.
- Investigación en seguridad de agentes: usar el modelo como línea base reproducible sobre ShellRisk-Bench v0.1 para comparar nuevas propuestas de clasificación de riesgo.
- Sandboxing de herramientas en plataformas de agentes: incorporar la señal de Kestrel a una política de autorización en tiempo de ejecución, junto con controles deterministas, para reducir la superficie de ejecución arbitraria.

## Benchmarks y rendimiento

Evaluación publicada sobre ShellRisk-Bench v0.1 (split de test, holdout en distribución de la misma fuente):

| Metrica | Valor |
|---|---|
| Precision | 0,947 |
| Recall | 0,922 |
| F1 | 0,934 |

No se han publicado resultados comparativos con otros modelos en la información disponible. El autor advierte que el split de test es un holdout en distribución de la misma fuente y no evidencia transferencia a dialectos de comandos novedosos.

## Requisitos de hardware

- VRAM estimada: no aplica de forma convencional; al ser un artefacto JSON, el consumo de memoria depende del runtime de clasificación, no de pesos neuronales. No disponible una cifra concreta.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución local y ligera, presumiblemente en CPU.
- Compatibilidad con GPU de consumo: no se documenta; por el formato del artefacto, no requiere GPU.
- Opciones de despliegue: descarga mediante `huggingface_hub` (`snapshot_download`) y carga del JSON en el runtime propio del integrador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores de riesgo de comandos shell) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Evalúa un único comando Bash sin contexto de usuario, tarea o sesión; no infiere intención ni toma una decisión completa de autorización.
- Debe usarse como una señal más, por debajo de protecciones deterministas y políticas de autorización en tiempo de ejecución, nunca como único control para ejecutar comandos.
- El rendimiento reportado procede de un holdout en distribución de la misma fuente; no hay evidencia de transferencia a dialectos de comandos novedosos.
- No se documentan sesgos conocidos, pero tampoco se publican datos de entrenamiento que permitan auditarlos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos negativos y falsos positivos en la clasificación; no se publican tasas por categoría.
- Licencia `other`: es necesario revisar los términos antes de uso comercial o redistribución. Las fuentes del benchmark conservan sus propias condiciones upstream.
- El repositorio no incluye código de entrenamiento ni receta, lo que limita la reproducibilidad y la auditoría independiente.
- No se documentan idiomas soportados ni limitaciones de contexto más allá de la evaluación de un comando por invocación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kontext-security/Kestrel
- Dataset ShellRisk-Bench: https://huggingface.co/datasets/kontext-security/ShellRisk-Bench
- Repositorio ShellRisk-Bench: https://github.com/kontext-security/shellrisk-bench
- Procedencia de datasets del benchmark: https://github.com/kontext-security/shellrisk-bench/blob/main/DATASETS.md
- Documentación de estadísticas de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
- Sitio del producto Kontext: https://kontext.security
