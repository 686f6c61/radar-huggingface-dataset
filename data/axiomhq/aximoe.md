# axiomhq/aximoe

## Resumen

Aximö (revisión `aximoe-261214`) es un modelo de predicción de series temporales desarrollado por Axiom, entrenado sobre su propia telemetría para métricas de contenedores OpenTelemetry y Kubernetes. Con 4.036.464 parámetros, el modelo lee las últimas 2.032 muestras de una serie y devuelve las siguientes 16 como una banda de 15 cuantiles, del percentil 1 al 99,9. Su propósito es detectar anomalías en observabilidad: un valor fuera de la banda predicha es una sorpresa, y las sorpresas correlacionadas entre contenedores de un clúster son la señal que buscan las investigaciones de incidentes.

La innovación principal son dos etiquetas aprendidas que se suman a la representación de cada bloque: el **canal** (cuál de las 36 métricas de contenedor se está midiendo) y la **resolución** (segundos por muestra, entre 10 s y 1 h). Estas etiquetas permiten que el modelo distinga, por ejemplo, entre 5,6 horas muestreadas cada 10 segundos y 14 días muestreadas cada 10 minutos, dos series que tras normalizarse pueden parecerse. A diferencia de Toto 2.0 o Chronos-2, que reciben solo valores y pueden leer series hermanas del mismo sistema, Aximö aprende de las etiquetas qué tipo de serie está leyendo.

El modelo se distribuye con licencia Apache 2.0, pesos en `safetensors`, configuración en `model.json` y código Python (modelo, forecaster, servidor MCP y entrenador) en el repositorio. Es relevante ahora porque aborda un caso de uso muy concreto de la industria —detección de anomalías en infraestructura cloud-native— con un modelo pequeño, desplegable en CPU y con integración directa vía MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dos capas internas que se ejecutan dos veces sobre los mismos pesos (weight sharing) |
| Parametros totales | 4.036.464 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.032 muestras de entrada; horizonte de predicción de 16 muestras (ampliable realimentando la salida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + configuración en `model.json` |

## Arquitectura y entrenamiento

El modelo es un transformer que opera sobre bloques de 16 muestras embebidas. Antes de que el transformer procese cada bloque, se le suman dos vectores aprendidos: la fila del **canal** (36 métricas de contenedor más una fila `unknown`) y la fila de la **resolución** (10 s, 30 s, 1, 2, 5, 10, 15, 20 y 30 min, 1 h, más `unknown`). Los canales cubren las series que exportan cAdvisor y kube-state-metrics: uso de CPU, throttling y burst; memoria working set, RSS, caché y fallos de asignación; tasas de red y sistema de ficheros; pressure stall de CPU, memoria e I/O; procesos, hilos y sockets; reinicios y OOM kills.

Durante el entrenamiento, cada etiqueta se sustituye por su fila `unknown` en un 10 % de los bloques, de forma independiente, para que una serie con métrica o intervalo desconocidos siga operando sobre una fila entrenada. La arquitectura interna ejecuta dos capas dos veces sobre los mismos pesos, lo que reduce el número de parámetros únicos. El modelo se entrenó sobre telemetría propia de Axiom; no se especifican el número de tokens ni la composición exacta del dataset. No se menciona RLHF ni DPO, algo esperable en un modelo de forecasting numérico.

## Capacidades

- Predicción probabilística de series temporales: devuelve 15 cuantiles (del percentil 1 al 99,9) para cada uno de los 16 pasos de horizonte.
- Detección de anomalías por banda de cuantiles: un valor observado fuera de la banda predicha se interpreta como sorpresa.
- Condicionamiento por tipo de métrica (canal) y por intervalo de muestreo (resolución), con filas `unknown` para valores no vistos.
- Modo `--tag auto`: para métricas desconocidas, ejecuta el contexto bajo cada una de las 36 filas de canal más `unknown` y elige la que mejor predice el pasado de la propia serie.
- Predicción más allá de 16 pasos mediante realimentación de la propia salida del modelo.
- Servidor MCP incluido en el repositorio, que pasa a cada métrica su canal propio y la fila de resolución de 1 minuto.
- Entrenador incluido en el paquete Python (`python/aximoe/`).
- No soporta tool calling, agentes, visión, audio ni capacidades lingüísticas: es un modelo numérico especializado.

## Casos de uso

- **Detección de anomalías en clústeres Kubernetes**: el modelo predice la banda de cuantiles de cada métrica de contenedor (CPU, memoria, red, pressure stall) y marca como sorpresa cualquier valor fuera de la banda; agregando sorpresas entre contenedores se localiza el origen de un incidente.
- **Investigación de incidentes en observabilidad**: integrado vía el servidor MCP, un agente o asistente puede consultar la predicción de una métrica concreta y comparar la verdad observada con la banda esperada para acotar la ventana temporal del fallo.
- **Alertado proactivo con umbrales dinámicos**: en lugar de umbrales estáticos, se alerta cuando el valor real cae fuera del percentil 1 o 99,9 predicho, reduciendo falsos positivos en métricas con estacionalidad o carga variable.
- **Capacidad y planificación de recursos**: con la resolución de 1 h y horizontes extendidos por realimentación, se proyecta el uso de CPU o memoria de un contenedor para anticipar saturación.
- **Monitorización de OOM kills y reinicios**: el canal específico de OOM kills y reinicios permite predecir su frecuencia esperada y detectar desviaciones que apuntan a fugas de memoria o bucles de crash.
- **Análisis de pressure stall (PSI)**: al incluir canales de pressure stall de CPU, memoria e I/O, el modelo ayuda a detectar contención de recursos antes de que se traduzca en latencia visible.
- **Evaluación de métricas desconocidas**: con `--tag auto`, se puede aplicar el modelo a métricas personalizadas no incluidas en los 36 canales, seleccionando automáticamente la fila de canal que mejor ajusta su comportamiento histórico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona únicamente comparativas internas sobre modelos anteriores de la misma receta: las métricas "quietas" se predicen entre un 3 y un 5 % mejor (medido con el interval score de la banda 10-90 %) al usar una fila por métrica, con un coste de como máximo un 0,7 % en las métricas "ocupadas". También indica que una fila por métrica superó a todas las tablas más gruesas probadas, desde cinco familias de nombres hasta una única fila para todas. No se proporcionan cifras absolutas ni comparaciones con Toto 2.0 o Chronos-2 más allá de la mención cualitativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 4,04 M de parámetros; en fp32 ocupa aproximadamente 16 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para el tamaño del lote es válida. El caso de uso típico es CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta actual (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: el repositorio incluye código Python propio (`python/aximoe/forecast.py`) con dependencias fijadas vía `uv`; también incluye un servidor MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El repo ocupa 0,1 GB e incluye ocho series de ejemplo para ejecutar el forecaster.

## Comparativa con modelos similares

La model card menciona Toto 2.0 y Chronos-2 como alternativas de forecasting de series temporales, pero no aporta datos comparativos de parámetros, contexto ni rendimiento. La diferencia cualitativa señalada es que Toto 2.0 y Chronos-2 reciben solo los valores y pueden leer series hermanas del mismo sistema, mientras que Aximö aprende de las etiquetas de canal y resolución qué tipo de serie está leyendo.

| Modelo | Parametros | Contexto | Etiquetas de canal/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aximö (`aximoe-261214`) | 4.036.464 | 2.032 muestras, horizonte 16 | Sí (36 canales + unknown, 10 resoluciones + unknown) | Apache 2.0 | Hugging Face (`axiomhq/aximoe`) |
| Toto 2.0 | No disponible | No disponible | No | No disponible | No disponible |
| Chronos-2 | No disponible | No disponible | No | No disponible | No disponible |

## Limitaciones y advertencias

- **Dominio restringido**: entrenado sobre telemetría de Axiom para métricas de contenedores OpenTelemetry y Kubernetes; su rendimiento fuera de ese dominio (series financieras, sensores industriales, etc.) no está documentado.
- **Horizonte corto nativo**: solo predice 16 pasos; horizontes mayores requieren realimentar la propia salida, con la acumulación de error que ello implica.
- **Sesgo de datos de entrenamiento**: el modelo aprendió de la telemetría propia de Axiom; pueden existir sesgos hacia patrones de carga y topologías de clúster específicos de su infraestructura.
- **Riesgo de alucinación en sentido estadístico**: las bandas de cuantiles son predicciones; valores reales fuera de la banda pueden ser anomalías legítimas o fallos del modelo, y no hay garantía de calibración fuera de la distribución de entrenamiento.
- **Métricas y resoluciones desconocidas**: fuera de los 36 canales y 10 resoluciones cubiertos, el modelo recurre a filas `unknown` o a `--tag auto`, con precisión potencialmente inferior.
- **Sin benchmarks públicos**: no hay resultados publicados que permitan verificar el rendimiento frente a alternativas.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las dependencias fijadas en `uv.lock` por si alguna impone restricciones adicionales.
- **Madurez**: el repositorio tiene 0 descargas y 2 likes en el momento de la consulta; es un modelo reciente y poco adoptado, sin evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/axiomhq/aximoe
- Repositorio GitHub: https://github.com/axiomhq/aximoe
- Documentación de etiquetas: https://github.com/axiomhq/aximoe/blob/main/docs/methods/tags.md
- Sitio de Axiom: https://axiom.co
