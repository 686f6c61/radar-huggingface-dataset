# emei-sc-ai/ai-service-classifier

## Resumen

AI Service Classifier es un modelo de clasificación multi-tarea desarrollado por emei-sc-ai que se distribuye como artefacto serializado con joblib (no como pesos de red neuronal en safetensors). Su función es doble: identificar el servicio de IA asociado a un flujo de red y asignar una categoría sintética de riesgo de política, a partir de metadatos de telemetría (DNS, TLS, estadísticas de bytes y paquetes, dirección del tráfico y perfiles de servicio). Está pensado como línea base ligera y ejecutable en CPU, orientada a investigación y demostración.

El modelo no es un LLM ni un transformer: es un pipeline de scikit-learn entrenado sobre filas sintéticas generadas por un script propio (`src/ai_service_classifier/synthetic.py`). No se publican parámetros, contexto, idiomas ni datos de rendimiento reales. Su relevancia es acotada: sirve como referencia metodológica para pipelines de visibilidad de servicios de IA en entornos de telemetría aprobados, no como componente de producción.

La model card insiste en que las métricas obtenidas sobre datos sintéticos no deben presentarse como rendimiento en producción, y excluye explícitamente la identificación de personas u organizaciones y la toma de decisiones automatizadas de alto impacto. La licencia del código es Apache-2.0, pero los términos finales del modelo y del dataset quedan pendientes de confirmación según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn (clasificador multi-tarea serializado con joblib); no es una red neuronal profunda |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular de metadatos) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto joblib) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el código del repositorio; términos del modelo y dataset pendientes de confirmar |
| Formato de pesos | joblib (artefacto serializado de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn con dos cabezas de clasificación: identidad del servicio de IA y categoría de riesgo de política. La entrada son características tabulares derivadas de metadatos de red simulados: registros DNS, parámetros TLS, estadísticas de bytes y paquetes, dirección del tráfico y perfiles de servicio predefinidos. No hay atención, capas transformer ni mecanismo de contexto; el "contexto" es la fila de características que se pasa al clasificador.

El entrenamiento se realiza exclusivamente sobre datos sintéticos generados por `src/ai_service_classifier/synthetic.py`, sin datos de clientes. No se documenta el número de filas, la composición exacta del dataset ni si hubo ajuste fino, calibración o validación cruzada. La evaluación se ejecuta con `python scripts/evaluate.py`, que escribe `models/ai-service-classifier/evaluation.json` con informes por etiqueta y matrices de confusión. No se publican esos resultados en la información disponible.

## Capacidades

- Clasificación de identidad de servicio de IA a partir de metadatos de red (DNS, TLS, estadísticas de tráfico).
- Clasificación multi-tarea: además de la identidad, asigna una categoría sintética de riesgo de política.
- Inferencia en CPU, sin requisitos de GPU.
- Ejecución por lotes (batch inference) y demostraciones tipo Hugging Face Space.
- Integración en pipelines de telemetría aprobados para evaluación de línea base.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- No procesa texto libre ni lenguaje natural; su entrada es tabular.

## Casos de uso

- Evaluación de línea base en investigación de visibilidad de servicios de IA: el modelo permite comparar clasificadores más complejos contra una referencia simple y reproducible sobre el mismo esquema de metadatos.
- Demostración educativa en un Space de Hugging Face: sirve para ilustrar cómo se estructura un pipeline multi-tarea de scikit-learn con evaluación por etiqueta y matrices de confusión.
- Clasificación por lotes de telemetría simulada: útil para validar el esquema de características (DNS, TLS, bytes, paquetes) antes de invertir en modelos más costosos.
- Pruebas de integración en pipelines de telemetría aprobados: permite verificar el contrato de datos y el formato de salida sin exponer datos reales.
- Detección de deriva en prototipos: al ser determinista y ligero, facilita monitorizar cambios en la distribución de metadatos sintéticos frente a reales.
- Formación de equipos de seguridad y redes: como ejemplo didáctico de clasificación de servicios a partir de metadatos, con advertencias explícitas sobre sus límites.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación se genera localmente con `scripts/evaluate.py` y advierte que las métricas sobre datos sintéticos no deben representarse como rendimiento en producción.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere un artefacto de tamaño reducido.
- Despliegue: inferencia directa con Python y scikit-learn cargando el artefacto joblib; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores multi-tarea sobre metadatos de red con artefacto joblib).

## Limitaciones y advertencias

- Sesgos: el generador sintético codifica firmas de servicio simplificadas; los servicios reales pueden usar proxies, CDN compartidas, metadatos cifrados, dominios cambiantes o pasarelas privadas, lo que provoca misclasificación de servicios nuevos, raros u ofuscados.
- Alucinación: no aplica en el sentido de generación de texto, pero el riesgo de política no debe tratarse como un hallazgo de seguridad confirmado.
- Contexto e idioma: no aplica; el modelo no procesa lenguaje natural ni tiene ventana de contexto.
- Licencia: Apache-2.0 para el código del repositorio, pero los términos finales del modelo y del dataset deben confirmarse antes de publicar bajo una organización empresarial.
- Uso prohibido: identificación de personas, clientes u organizaciones; decisiones automatizadas de empleo, legales, de control de acceso o de atribución de incidentes.
- Privacidad: diseñado solo para metadatos; no deben añadirse payloads de paquetes, credenciales, identificadores de clientes, hostnames internos ni detalles de productos propietarios sin autorización y revisión de gobernanza de datos.
- Producción: requiere monitorización de confianza, tasas de desconocidos, deriva y falsos positivos, con revisión humana obligatoria para acciones de alto impacto.
- Métricas: las obtenidas sobre datos sintéticos no son representativas del rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/emei-sc-ai/ai-service-classifier
- Repositorio de código y generador sintético: referenciado en la model card como `src/ai_service_classifier/synthetic.py` (sin URL directa disponible)
- Script de evaluación: `scripts/evaluate.py` (sin URL directa disponible)
