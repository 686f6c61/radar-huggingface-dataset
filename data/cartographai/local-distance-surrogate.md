# cartographai/local-distance-surrogate

## Resumen

CartographAI local-distance-surrogate es un modelo de regresión tabular publicado por cartographai que estima la distancia de circulo maximo de corto alcance entre pares de coordenadas separadas como maximo un grado. No es una red neuronal ni un Transformer: es un arbol de decision supervisado ajustado sobre 640 ejemplos sinteticos generados con semilla fija 1729, con los parametros serializados en JSON portable. El modelo se distribuye bajo licencia Apache-2.0 y su inferencia requiere unicamente Python 3, sin red ni dependencias de terceros.

El interes del modelo es fundamentalmente metodologico y de prototipado: demuestra como empaquetar un surrogate ligero y determinista para una funcion geometrica conocida (distancia sobre esfera) dentro de un formato reproducible y sin dependencias. El repositorio incluye un dataset de entrenamiento asociado y un script de inferencia con una API `predict` que acepta un diccionario con latitud y deltas de latitud y longitud.

Se trata de un artefacto experimental de un solo autor, sin descargas registradas y con siete likes en el momento de la consulta. No debe confundirse con un modelo de lenguaje: su pipeline declarado es `tabular-regression`, su unico idioma declarado es ingles y no es compatible con los pipelines automaticos de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision supervisado (regresion tabular), no Transformer |
| Parametros totales | no disponible (parametros serializados en JSON portable; no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de tres variables numericas: latitud y deltas de latitud y longitud) |
| Tipos de cuantizacion | no disponible (formato JSON portable, sin cuantizacion) |
| Idiomas soportados | en (etiqueta declarada; la tarea es numerica, no linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un arbol de decision de regresion ajustado mediante aprendizaje supervisado sobre 640 ejemplos generados de forma determinista con semilla 1729. Los ejemplos se obtienen por muestreo aleatorio de rangos de entrada y reglas de dominio simplificadas, no a partir de mediciones reales. El objetivo es aproximar la distancia de circulo maximo de corto alcance entre pares de coordenadas separadas como mucho un grado.

No se documenta el numero de tokens (no aplica), la composicion del dataset mas alla de su origen sintetico, ni si hubo tecnicas de alineacion como RLHF o DPO. La innovacion tecnica destacable es la portabilidad: los parametros del arbol se serializan en JSON y la inferencia se ejecuta con Python 3 puro, sin red ni dependencias de terceros, lo que facilita la reproducibilidad y el despliegue en entornos restringidos.

## Capacidades

- Regresion tabular: predice una distancia escalar a partir de tres entradas numericas (latitud, delta de latitud y delta de longitud).
- Estimacion de distancia de circulo maximo de corto alcance para pares de coordenadas separadas como maximo un grado.
- Inferencia determinista y reproducible, con semilla fija en el entrenamiento.
- Ejecucion sin dependencias: solo requiere Python 3, sin red ni librerias de terceros.
- API de inferencia simple mediante `Model().predict(dict)`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Prototipado de logica geoespacial: usar el surrogate como aproximacion rapida de distancia entre coordenadas cercanas en un pipeline de pruebas antes de integrar una libreria geodesica completa, gracias a su inferencia sin dependencias.
- Entornos con restricciones de dependencias: desplegar la estimacion en sistemas donde no se pueden instalar librerias de terceros ni acceder a la red, ya que solo requiere Python 3.
- Educacion y demostracion: ilustrar el concepto de surrogate model y de serializacion de modelos en JSON en cursos o talleres, dado su tamano reducido y su dataset de entrenamiento publico.
- Pruebas de reproducibilidad: validar pipelines de evaluacion con un modelo determinista y semilla fija, util para comparar metricas entre ejecuciones.
- Filtrado previo en aplicaciones de mapas: descartar pares de coordenadas claramente lejanos antes de calcular la distancia exacta con una libreria geodesica, reduciendo coste computacional en el preprocesado.
- Generacion de datos sinteticos de referencia: emplear el dataset asociado y el modelo como base para experimentos de regresion tabular con datos controlados.

## Benchmarks y rendimiento

Evaluacion sobre ejemplos de test retenidos del mismo dominio ilustrativo, excluidos del entrenamiento:

| Metrica | Valor |
|---|---|
| MAE | 7.39917564 |
| RMSE | 10.06460265 |
| Ejemplos de test | 160 |
| Prediccion de ejemplo | 61.582121666666666 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El autor advierte que estas metricas no son evidencia de generalizacion en el mundo real.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU con Python 3 y sin aceleracion por GPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo con Python 3, incluidos entornos de bajos recursos.
- Opciones de despliegue: script de inferencia incluido en el repositorio (`from inference import Model`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un arbol de decision con parametros en JSON, la latencia esperada es muy baja, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (surrogates tabulares para distancia geodesica) con parametros, contexto, rendimiento y licencia documentados.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por muestreo aleatorio y reglas de dominio simplificadas; no se basa en mediciones reales.
- Las metricas de evaluacion no constituyen evidencia de generalizacion en el mundo real.
- Entradas fuera de los rangos documentados (pares de coordenadas separados mas de un grado) pueden producir predicciones poco fiables.
- Prototipo pequeno de un solo autor, con cero descargas registradas en el momento de la consulta.
- No debe usarse para decisiones consecuentes sin validacion independiente.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias.
- No es compatible con los pipelines automaticos de Transformers ni con formatos de pesos estandar (safetensors, GGUF).
- No dispone de capacidades linguisticas, de vision ni de agentes; su etiqueta de idioma "en" es meramente declarativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cartographai/local-distance-surrogate
- Dataset de entrenamiento: https://huggingface.co/datasets/cartographai/local-distance-surrogate-data
