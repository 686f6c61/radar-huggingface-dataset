# Goodfire/kimi-k3.1-monitors

## Resumen

Goodfire/kimi-k3.1-monitors es un conjunto de sondas de activación (activation probes) entrenadas por Goodfire sobre el modelo base moonshotai/Kimi-K3.1-Pro. No se trata de un modelo generativo, sino de un artefacto de interpretabilidad y monitorización de seguridad: las sondas leen las activaciones internas del modelo base para detectar comportamientos o propiedades latentes de interés (por ejemplo, señales asociadas a riesgos de seguridad). El repositorio se distribuye en formato safetensors bajo la licencia propietaria goodfire-monitor-license y con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia de este artefacto radica en que permite instrumentar un modelo de gran escala con capacidad de monitorización sin necesidad de reentrenarlo: las sondas se entrenan sobre las activaciones del modelo y se aplican en tiempo de inferencia para obtener señales de alerta. Esto encaja en flujos de trabajo de evaluación de seguridad, auditoría de modelos y despliegue responsable de sistemas basados en Kimi-K3.1-Pro.

No se dispone de información pública sobre el número de sondas, las capas objetivo, la dimensionalidad de las activaciones ni el conjunto de datos de entrenamiento empleado para ajustarlas. El tamaño del repositorio reportado es de 0,0 GB, lo que sugiere pesos de muy baja huella (coherente con sondas lineales o de pequeña dimensión), aunque este dato no está confirmado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de activación (activation probes) sobre el modelo base moonshotai/Kimi-K3.1-Pro; arquitectura interna de las sondas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | goodfire-monitor-license (licencia propietaria, acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un conjunto de sondas de activación, un mecanismo de interpretabilidad que entrena clasificadores ligeros sobre las activaciones internas de un modelo de lenguaje para predecir propiedades latentes (intención, toxicidad, riesgo, veracidad u otras). A diferencia de un fine-tuning, las sondas no modifican los pesos del modelo base: se aplican sobre las representaciones intermedias que este produce durante el forward pass. El modelo subyacente es moonshotai/Kimi-K3.1-Pro, del que no se detallan en la información proporcionada ni la arquitectura, ni el número de parámetros, ni la composición del dataset de entrenamiento.

No se especifican en la información disponible el número de tokens de entrenamiento de las sondas, la composición de su dataset, el número de capas monitorizadas, la dimensionalidad de las activaciones ni si se emplearon técnicas como RLHF, DPO o supervisión débil para generarlas. Tampoco se documenta si las sondas son lineales, MLP o de otro tipo, ni si incorporan calibración de umbrales. Cualquier afirmación sobre innovaciones técnicas concretas (por ejemplo, decodificación especulativa o atención lineal) no está respaldada por los datos disponibles y, por tanto, no se recoge.

## Capacidades

- Monitorización de seguridad: las sondas detectan propiedades latentes en las activaciones de Kimi-K3.1-Pro y pueden usarse como señal de alerta en tiempo de inferencia.
- Interpretabilidad de activaciones: permiten inspeccionar representaciones internas del modelo base sin modificarlo.
- Instrumentación de modelos en producción: al ser artefactos ligeros en safetensors, pueden integrarse en pipelines de inferencia existentes.
- Evaluación comparativa: útiles para contrastar el comportamiento interno del modelo entre versiones o configuraciones.
- No es un modelo generativo: no produce texto, código ni respuestas; no soporta tool calling, agentes ni razonamiento multi-step por sí mismo.
- Capacidades multilingües: no disponibles (dependen del modelo base y no se documentan para las sondas).

## Casos de uso

- Auditoría de seguridad de despliegues con Kimi-K3.1-Pro: aplicar las sondas sobre las activaciones del modelo en producción para generar alertas cuando se detecten patrones internos asociados a riesgo, complementando filtros de salida basados en texto.
- Evaluación de modelos antes de publicación: ejecutar el modelo base sobre un conjunto de prompts de prueba y registrar las señales de las sondas para caracterizar su comportamiento interno y detectar derivas entre versiones.
- Monitorización en tiempo real de asistentes conversacionales: integrar las sondas en el servidor de inferencia para calcular una puntuación de riesgo por turno y activar revisión humana cuando supere un umbral.
- Investigación en interpretabilidad mecanicista: usar las sondas como referencia para estudiar qué direcciones de activación correlacionan con comportamientos concretos en Kimi-K3.1-Pro.
- Red teaming asistido: emplear las señales de las sondas para priorizar qué prompts o familias de prompts merecen análisis manual más profundo.
- Control de calidad en pipelines de datos sintéticos: filtrar generaciones del modelo base cuando las sondas indiquen propiedades internas no deseadas, antes de incorporarlas a un dataset de entrenamiento.
- Cumplimiento y gobernanza: documentar la existencia de mecanismos de monitorización activa sobre el modelo desplegado como parte de un informe de evaluación de riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de sondas de activación de pequeño tamaño (el repositorio reporta 0,0 GB), la huella adicional sobre el modelo base es presumiblemente mínima, pero no se confirma.
- GPU recomendadas: dependen íntegramente del modelo base Kimi-K3.1-Pro, cuyos requisitos no se detallan en la información proporcionada.
- ¿Cabe en GPU de consumo? Las sondas en sí probablemente sí, pero requieren ejecutar el modelo base, cuyos requisitos no están disponibles.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI. Al ser safetensors, requeriría un runner propio que capture activaciones del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre artefactos comparables de monitorización o sondas de activación publicados por otros autores sobre el mismo modelo base. Comparativa: no disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia propietaria: goodfire-monitor-license puede imponer restricciones al uso comercial, a la redistribución o a la modificación; es necesario revisar el texto completo antes de cualquier uso en producción.
- Dependencia del modelo base: las sondas solo son válidas para las activaciones de Kimi-K3.1-Pro en la versión y configuración concreta con la que se entrenaron; cambios de versión, cuantización o precisión pueden degradar su calibración.
- Riesgo de falsos positivos y negativos: toda sonda de activación es un clasificador imperfecto; sus umbrales deben calibrarse con datos propios y no deben usarse como única barrera de seguridad.
- Ausencia de documentación técnica pública: no se detallan capas monitorizadas, métricas de validación ni protocolo de entrenamiento, lo que dificulta la reproducibilidad.
- Sin capacidades generativas: no sustituye al modelo base ni a un clasificador de salida; su valor es complementario.
- Idiomas y sesgos: no documentados; los sesgos de las sondas pueden heredarse del modelo base y de los datos con que se entrenaron.

## Enlaces

- Hugging Face: https://huggingface.co/Goodfire/kimi-k3.1-monitors
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Goodfire (organización): https://huggingface.co/Goodfire
