# gadzhiaskhabaliev/Sim2real

## Resumen

Sim2real no es un modelo de lenguaje ni una red neuronal entrenada en el sentido habitual: es un repositorio de artefactos de datos que acompaña al proyecto de investigación Sim2Real, centrado en la transferencia de políticas de manipulación robótica desde simulación a realidad (sim-to-real) en tareas de ensamblaje de cuerpos blandos, en concreto el enrutado de cuerdas (rope routing). El repositorio lo publica el usuario gadzhiaskhabaliev en Hugging Face y se distribuye bajo licencia MIT.

El contenido incluye indicadores de éxito de las políticas evaluadas, calibración de detectores de fallo, resúmenes de reintentos, fotogramas de ejemplo, una pequeña muestra de trayectorias, figuras y el PDF del informe técnico. Está pensado como material complementario del repositorio de código en GitHub del mismo autor, no como un modelo desplegable.

Su relevancia es acotada: sirve para reproducir y auditar los resultados del proyecto, y para verificar sin simulador que el pipeline funciona mediante un script de prueba offline. No contiene pesos, no tiene arquitectura de red publicada en la información disponible y no ofrece inferencia directa a través de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de datos, no un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene flags, calibraciones, JSON/CSV, imagenes y PDF; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red neuronal concreta ni detalla el proceso de entrenamiento (número de tokens, composición de datos, RLHF/DPO u otras técnicas). El proyecto se enmarca en el ámbito de sim-to-real para robótica de manipulación de objetos deformables, y los artefactos publicados corresponden a la evaluación de políticas en ese entorno, no a un modelo generativo.

El repositorio depende de un simulador upstream identificado como real2sim-eval (Zhang et al., arXiv:2511.04665), sobre el que se ejecutan las tareas de enrutado de cuerdas. Los artefactos permiten validar el comportamiento de los detectores de fallo y de las políticas mediante un script de comprobación offline (`code/smoke_test_offline.py`) que no requiere el simulador. Cualquier detalle adicional sobre la arquitectura de las políticas evaluadas no está disponible en la información proporcionada.

## Capacidades

- Almacenamiento de indicadores de éxito (success flags) de las ejecuciones de las políticas en las tareas de ensamblaje.
- Calibración de detectores de fallo para el enrutado de cuerdas con cuerpos blandos.
- Resúmenes de reintentos que permiten analizar la robustez de las políticas ante fallos.
- Muestra de trayectorias (trajectory sample) para inspeccionar el comportamiento de la política.
- Fotogramas de ejemplo y figuras listas para revisión cualitativa de resultados.
- Verificación offline del pipeline mediante un script de prueba que no necesita simulador.
- No se documentan capacidades de generación de texto, razonamiento, código, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos: un investigador clona el repositorio y ejecuta `smoke_test_offline.py` para comprobar que el pipeline de evaluación funciona antes de lanzar simulaciones completas.
- Auditoría de resultados: los success flags y los resúmenes de reintentos permiten revisar la tasa de éxito de las políticas sin volver a ejecutar el simulador.
- Ajuste de detectores de fallo: la calibración incluida sirve para validar umbrales de detección en tareas de enrutado de cuerdas con objetos deformables.
- Análisis cualitativo: los fotogramas de ejemplo y las figuras facilitan la inspección visual de los fallos y de las trayectorias generadas.
- Docencia y divulgación: el informe en PDF y las figuras sirven como material de estudio sobre transferencia sim-to-real en manipulación de cuerpos blandos.
- Integración con el simulador upstream: los artefactos se usan junto a real2sim-eval para comparar configuraciones y detectar regresiones entre ejecuciones.
- Base para nuevos experimentos: la muestra de trayectorias y los formatos de datos publicados pueden reutilizarse como plantilla para registrar resultados de políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia de modelo: el repositorio no contiene pesos ni requiere GPU para su consulta.
- El script de comprobación offline se ejecuta en CPU con las dependencias de `requirements.txt`.
- Para reproducir los experimentos completos se necesita el simulador upstream real2sim-eval y el hardware que este requiera, no especificado en la información disponible.
- No se documentan requisitos de VRAM, GPU recomendadas, latencia ni throughput.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gadzhiaskhabaliev/Sim2real | Artefactos de datos para sim-to-real | no disponible | no disponible | MIT | Hugging Face + GitHub |
| real2sim-eval (Zhang et al.) | Simulador upstream de referencia | no aplica | no aplica | no disponible | GitHub |
| Modelos robóticos con pesos publicados (p. ej. políticas de manipulación en HF) | Políticas entrenadas | no disponible | no disponible | variable | Hugging Face |

La comparación directa con modelos de IA no es significativa porque este repositorio no es un modelo entrenado. Los proyectos comparables serían otros conjuntos de artefactos de experimentos robóticos o simuladores, para los que no se dispone de datos homogéneos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no permite generar texto, código ni realizar inferencia; es un conjunto de artefactos de datos.
- El tamaño del repositorio es 0.0 GB, lo que sugiere que los archivos pueden ser muy ligeros o que el contenido no está completamente cargado; conviene verificarlo antes de usarlo.
- Sin descargas ni likes y creado en 2026, no hay evidencia de uso comunitario ni de mantenimiento continuado.
- Depende de un simulador upstream externo (real2sim-eval) cuya licencia y disponibilidad no se detallan en la información proporcionada.
- Los artefactos están acotados a tareas de enrutado de cuerdas con cuerpos blandos; no son generalizables a otras tareas de robótica sin adaptación.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni soporte.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas porque el repositorio no es un modelo lingüístico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gadzhiaskhabaliev/Sim2real
- Repositorio de código en GitHub: https://github.com/GadzhiAskhabaliev/Sim2Real
- Simulador upstream real2sim-eval: https://github.com/kywind/real2sim-eval
- Paper de referencia: arXiv:2511.04665 (Zhang et al.)
