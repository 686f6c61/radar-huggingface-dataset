# EnerTEF/Sustainable-Supply-Chain-Optimizer

## Resumen

Sustainable Supply Chain Optimizer es un servicio de optimización y soporte a la decisión publicado por EnerTEF (proyecto de instalación de pruebas y experimentación industrial, TEF) y desarrollado por el LMS (Laboratory for Manufacturing Systems and Automation) de la Universidad de Patras. No es un modelo de machine learning entrenado: la propia model card indica explícitamente que no hay pesos que descargar y que el servicio de optimización es una herramienta alojada por LMS que no está incluida en el repositorio ni cubierta por su licencia.

El servicio resuelve la planificación de cadenas de producción multi-etapa: decide qué ruta (process plan) fabrica cada cantidad pedida, qué recurso (máquina) ejecuta cada tarea y en qué momento empieza y termina cada paso, respetando límites físicos como capacidad de recursos, turnos y stock disponible. Funciona en dos etapas: un modelo de planificación de coste mínimo (formulación de programación entera mixta, según las etiquetas del repositorio) y un método de scheduling que convierte el plan en un calendario indexado por tiempo para cada recurso.

Es relevante porque aborda de forma conjunta coste, residuos y consumo energético a lo largo de toda la cadena, incluyendo el transporte entre plantas como pasos ordinarios ejecutados por recursos de transporte (camión, tren, furgoneta). El repositorio de Hugging Face contiene únicamente la página descriptiva, un ejemplo capturado de una ejecución real y un script de Python que resume dicho ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de machine learning; servicio de optimización en dos etapas (planificación con programación entera mixta según etiquetas y scheduling indexado por tiempo) |
| Parametros totales | No disponible (no hay pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 para el repositorio; el servicio alojado no está cubierto por la licencia |
| Formato de pesos | No aplica (no hay pesos descargables) |

## Arquitectura y entrenamiento

El servicio se organiza en dos etapas encadenadas. La etapa 1 es un modelo de planificación que recibe pedidos, productos, rutas, recursos y stock, y decide qué ruta y qué recurso atienden cada paso, en qué cantidades y al coste mínimo; devuelve estados como `OPTIMAL` junto con coste por tonelada entregada y beneficio. La etapa 2 es un método de scheduling que transforma ese plan en un calendario indexado por tiempo para cada recurso, indicando inicio y fin de cada paso, respetando el orden de la cadena y los periodos no laborables de cada recurso.

No se dispone de información sobre datos de entrenamiento, ajuste fino (RLHF/DPO) ni innovaciones de inferencia, porque no existe un modelo entrenado. Las etiquetas del repositorio apuntan a programación entera mixta (mixed-integer-programming), heurísticas, investigación operativa, analítica prescriptiva y planificación de producción y scheduling. El ejemplo capturado describe una red de tres sitios (Site-A, Site-B, Site-C) con un pedido de 200 t, dos alternativas de transporte en el primer tramo (camión o tren) y dos alternativas en el último (camión directo o tren hasta un hub y furgoneta); la etapa 1 eligió tren, la línea de producción con menos pérdidas y la ruta por el hub, con un coste de 154,40 por tonelada entregada y un beneficio de 49.120,07, mientras que la ruta directa no produjo nada. La etapa 2 programó los cinco pasos de la ruta por el hub entre el 1 de septiembre a las 08:00 y el 14 de septiembre a las 14:54, dentro de una ventana de planificación del 1 al 18 de septiembre de 2026.

## Capacidades

- Planificación multi-etapa de cadenas de producción: asignación de rutas (process plans) y recursos (máquinas) por tarea y cantidad.
- Scheduling indexado por tiempo: cálculo de inicio y fin de cada paso en cada recurso, respetando turnos y periodos no laborables.
- Optimización de coste total: combina coste por hora del recurso, velocidad y consumo energético si el coste por hora lo incluye.
- Minimización de residuos: modela la tasa de pérdida por recurso y tarea y propaga el coste del desperdicio a todas las etapas anteriores de la ruta.
- Planificación de transporte entre sitios como pasos ordinarios ejecutados por recursos de transporte (camión, tren, furgoneta).
- Soporte de restricciones físicas: capacidad de recursos, stock disponible y ventanas de planificación.
- Salida con estado de optimización (`OPTIMAL`) y métricas económicas (coste por tonelada, beneficio).
- No dispone de generación de texto, razonamiento conversacional, código, visión, tool calling, agentes ni capacidades multilingües más allá del inglés.

## Casos de uso

- Planificación de producción multi-planta: el servicio decide qué ruta y qué recurso ejecutan cada tarea de un pedido en una red de varios sitios, respetando stock y turnos, y devuelve un plan con coste por tonelada y beneficio; es adecuado porque resuelve conjuntamente asignación y secuenciación en una ventana de planificación de semanas.
- Selección de modo de transporte: en el ejemplo capturado compara camión (90 por hora, 4 t/h) y tren (450 por hora, 25 t/h) y elige el tren porque cuesta 18 por tonelada frente a 22,5; sirve para decidir rutas logísticas con criterio económico y energético.
- Reducción de desperdicio en cadenas de varias etapas: al propagar la tasa de pérdida de cada recurso hacia todas las etapas anteriores, el planificador favorece las rutas y recursos con menos merma, lo que reduce consumo de materia prima y energía asociada.
- Programación de turnos y calendario de planta: la etapa 2 genera un calendario con fechas y horas de inicio y fin por recurso, evitando dejar recursos inactivos mientras hay trabajo esperando, lo que encaja con la gestión diaria de taller.
- Planificación de redes con hub logístico: el ejemplo modela el último tramo como camión directo o tren hasta un hub más furgoneta, útil para evaluar el impacto de hubs intermedios en coste y plazos.
- Analítica prescriptiva para dirección de operaciones: las salidas (estado `OPTIMAL`, coste por tonelada, beneficio, calendario) permiten comparar escenarios de rutas y recursos antes de comprometer capacidad.
- Evaluación de eficiencia energética en manufactura: si el coste por hora de cada recurso incorpora su coste energético, el modelo pondera la energía en cada elección de ruta y recurso, sirviendo como herramienta de decisión para objetivos de sostenibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el del ejemplo capturado: estado `OPTIMAL`, coste de 154,40 por tonelada entregada y beneficio de 49.120,07 para un pedido de 200 t en una red de tres sitios, con un calendario que abarca del 1 de septiembre a las 08:00 al 14 de septiembre a las 14:54 dentro de una ventana del 1 al 18 de septiembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni inferencia local, el servicio es alojado por LMS (Universidad de Patras).
- GPU recomendadas: no disponible; no se especifican requisitos de hardware para el servicio alojado.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: no disponible; el servicio de optimización no está en el repositorio y se ofrece como servicio alojado. El repositorio solo contiene la página descriptiva, un ejemplo capturado y un script de Python que resume el ejemplo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables de la misma categoría (servicios de optimización de cadenas de suministro) en la información disponible.

## Limitaciones y advertencias

- No es un modelo de machine learning: no hay pesos descargables ni inferencia local; el repositorio solo contiene documentación, un ejemplo y un script de resumen.
- El servicio de optimización es una herramienta alojada de LMS, Universidad de Patras, y no está cubierto por la licencia CC-BY-4.0 del repositorio; el uso comercial del servicio requiere consultar las condiciones con el proveedor.
- El consumo energético por paso de cada recurso no es todavía una entrada separada del modelo; la energía solo se refleja indirectamente si el coste por hora del recurso la incluye.
- Los nombres y números del ejemplo capturado son inventados, por lo que no deben tomarse como datos reales de producción.
- El idioma soportado es únicamente inglés.
- No se dispone de información sobre sesgos, tasas de alucinación, límites de tamaño de instancia o rendimiento en producción.
- No se dispone de información sobre benchmarks ni comparativas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EnerTEF/Sustainable-Supply-Chain-Optimizer
- Resultados de búsqueda web proporcionados (no relacionados con el modelo): https://wootfi.com/best-aggregators-for-bridging-cross-chain-membership-tokens/, https://gist.github.com/rsrini7/eb6a352cfc84f43c438c29a1306be8a9, https://flexe.io/blog/decentralized-exchanges-list/
