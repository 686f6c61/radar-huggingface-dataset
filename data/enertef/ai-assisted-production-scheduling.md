# EnerTEF/AI-Assisted-Production-Scheduling

## Resumen

AI-Assisted Production Scheduling es un servicio de optimizacion para la planificacion y programacion de la produccion industrial, desarrollado por el Laboratory for Manufacturing Systems and Automation (LMS) de la Universidad de Patras en el marco del proyecto EnerTEF. No es un modelo de machine learning entrenado: no existen pesos que descargar ni arquitectura de red neuronal. El termino "IA" en su nombre hace referencia a planificacion automatizada y busqueda combinatoria, no a aprendizaje profundo.

El servicio resuelve un problema clasico de operations research: dada una cartera de pedidos, multiples planes de proceso alternativos, varias maquinas con velocidades, costes por hora y tasas de desperdicio distintas, turnos de trabajo y stock limitado de materia prima, determinar que fabricar, con que metodo, en que maquina y en que franja horaria. Lo hace en dos etapas: una primera fase de planificacion (programacion mixta entera) que minimiza el coste total de produccion, y una segunda fase de scheduling que convierte el plan en un calendario indexado en el tiempo respetando turnos y precedencias entre tareas.

Su relevancia actual radica en que aborda simultaneamente coste economico y eficiencia energetica: si el coste por hora de cada maquina incorpora su consumo energetico, el optimizador pondera la energia en cada decision de asignacion de plan y maquina, y ademas reduce el desperdicio de material (que implica energia ya consumida en pasos previos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (servicio de optimizacion combinatoria; programacion mixta entera + metodo de scheduling) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 (solo para el repositorio; el servicio alojado no esta cubierto por esta licencia) |
| Formato de pesos | No disponible (no hay pesos; el repositorio contiene una pagina descriptiva, un ejemplo capturado de una ejecucion real y un script Python de resumen) |

## Arquitectura y entrenamiento

El servicio no emplea una arquitectura de red neuronal ni un proceso de entrenamiento con datos. Se compone de dos etapas algoritmicas:

1. **Etapa de planificacion**: un modelo de programacion matematica (mixed-integer programming) que decide, para una ventana de planificacion (por ejemplo, dos o tres semanas), que plan de proceso fabrica cada cantidad pedida, cuanto material fluye por cada tarea y que maquina ejecuta cada tarea y durante cuanto tiempo. Minimiza el coste total de produccion sujeto a restricciones duras de capacidad de maquina y stock disponible. El coste incluye horas de maquina (derivadas de la velocidad de cada maquina) y desperdicio de material (que obliga a incrementar el input de la tarea, el output de tareas anteriores y la materia prima necesaria).

2. **Etapa de scheduling**: un metodo heuristico que transforma el plan en un calendario indexado en el tiempo, asignando inicio y fin a cada tarea en su maquina, respetando calendarios de turnos y el orden de tareas dentro de cada trabajo.

La innovacion tecnica destacable es el modelado conjunto del desperdicio a lo largo de toda la cadena de proceso: el optimizador no minimiza el desperdicio de forma aislada, sino que lo pondera contra el coste por hora de cada maquina. En el ejemplo capturado se observa este trade-off en ambos sentidos: para la tarea 8 elige la maquina 1 (2.000/hora, 10% de perdida) frente a la maquina 2 (5.000/hora, 0% de perdida), aceptando 222 unidades extra de materia prima porque cuestan menos que el tiempo de maquina ahorrado; para la tarea 9 elige la maquina 3 (8.000/hora, 0% de perdida) frente a la maquina 2 (5.000/hora, 10%), porque una perdida en la tarea 9 obligaria a compensarla tambien en la tarea 8, encareciendo el conjunto. El plan de proceso 3, con perdidas del 20% y 50% en sus tareas 3 y 7, no se utiliza.

## Capacidades

- Planificacion de produccion multi-producto con multiples planes de proceso alternativos por producto.
- Asignacion de tareas a maquinas heterogeneas con velocidad, coste por hora y tasa de desperdicio propias.
- Programacion temporal (scheduling) con calendarios de turnos y precedencias entre tareas de un mismo trabajo.
- Optimizacion bajo restricciones duras de capacidad de maquina y stock de materia prima.
- Minimizacion de coste total de produccion con ponderacion del consumo energetico via coste por hora.
- Reduccion de desperdicio de material a lo largo de la cadena de proceso.
- Soporte de decision (decision support) para planificadores de produccion.
- No dispone de generacion de texto, razonamiento en lenguaje natural, codigo, vision, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso

- **Planificacion semanal o quincenal en planta de fabricacion discreta**: el planificador introduce pedidos, planes de proceso, maquinas y turnos, y el servicio devuelve que plan usar para cada producto, que maquina ejecuta cada tarea y el calendario resultante en una ventana de dos o tres semanas, eliminando conflictos de recursos detectados manualmente.
- **Optimizacion energetica via coste por hora**: si la tarifa electrica de cada maquina se incorpora a su coste por hora, el optimizador evita implicitamente las maquinas mas intensivas en energia salvo cuando su velocidad o menor desperdicio compensan, lo que permite reducir consumo sin cambiar el modelo de datos.
- **Seleccion de plan de proceso con trade-off coste-desperdicio**: en productos con varias rutas alternativas, el servicio compara el coste de maquina frente al coste de material perdido a lo largo de toda la cadena, como se ilustra en el ejemplo con las tareas 8 y 9.
- **Reduccion de tiempo muerto entre tareas**: la etapa de scheduling evita dejar maquinas inactivas mientras hay trabajo en espera, respetando los turnos, lo que se traduce en menor tiempo de ciclo y menor consumo en vacio.
- **Analisis de viabilidad de pedidos bajo stock limitado**: antes de aceptar un pedido, el planificador puede comprobar si el stock de materia prima y la capacidad de las maquinas permiten cumplir la ventana de planificacion.
- **Evaluacion de carteras de pedidos con multiples productos**: en el ejemplo capturado, con 3.000 unidades del producto 2 y 2.000 del producto 3 sobre tres maquinas, la etapa 1 devolvio estado `OPTIMAL` con un beneficio de 911.111,11 y 128,9 horas de maquina totales; la etapa 2 programo las cinco tareas de los dos planes en uso entre el 1 de septiembre a las 08:00 y el 8 de septiembre a las 16:53, dentro de una ventana del 1 al 18 de septiembre de 2026.
- **Soporte a la decision en entornos TEF industriales**: el servicio se integra en el facility de testing y experimentation del proyecto EnerTEF como herramienta de analitica prescriptiva para plantas piloto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el ejemplo capturado: estado `OPTIMAL`, beneficio de 911.111,11, 128,9 horas de maquina totales y un calendario del 1 al 8 de septiembre de 2026 para 5.000 unidades repartidas en dos productos. El propio autor advierte que son valores de demostracion.

## Requisitos de hardware

- No aplica VRAM ni GPU: el servicio es una aplicacion de optimizacion alojada, no un modelo neuronal.
- El servicio se ejecuta como servicio hospedado por LMS (Universidad de Patras); no se distribuye codigo del optimizador en el repositorio.
- El repositorio solo contiene una pagina descriptiva, un ejemplo capturado de una ejecucion real y un script Python de resumen, ejecutable en cualquier maquina con Python.
- No hay opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Servicio / herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI-Assisted Production Scheduling (EnerTEF / LMS) | Servicio de optimizacion | MIP + heuristico de scheduling en dos etapas | CC-BY-4.0 solo para el repositorio; servicio no cubierto | Servicio hospedado por LMS, Universidad de Patras |
| Solver MIP generico (por ejemplo, CBC, HiGHS, Gurobi) | Libreria de optimizacion | Programacion matematica | Variable segun solver | Descargable |
| Software APS comercial (Advanced Planning and Scheduling) | Suite empresarial | Planificacion y scheduling integrados | Propietaria | Comercial |
| Planificacion manual en hoja de calculo | Proceso humano | Reglas y experiencia del planificador | No aplica | Inmediata |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de machine learning: no hay pesos, no se puede afinar (fine-tuning) ni ejecutar localmente con frameworks de inferencia.
- El servicio de optimizacion no esta incluido en el repositorio ni cubierto por la licencia CC-BY-4.0; es un servicio alojado de LMS, Universidad de Patras, y su uso requiere acceso al mismo.
- La energia consumida por operacion de maquina no es todavia una entrada separada del modelo; la eficiencia energetica se logra indirectamente a traves del coste por hora y del desperdicio de material.
- Los numeros del ejemplo capturado son valores de demostracion y no deben tomarse como referencia de rendimiento real.
- El servicio esta orientado a planificacion de produccion en manufactura; no cubre otras tareas de IA.
- Idioma de la documentacion: solo ingles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada o reciente.
- No se documentan sesgos, tasas de alucinacion ni restricciones de contexto porque no aplican a un optimizador determinista; el riesgo principal es la calidad de los datos de entrada (costes, velocidades, tasas de desperdicio, turnos y stock), que condiciona la validez del plan.
- Para uso comercial del servicio alojado debe consultarse con el proveedor, ya que la licencia CC-BY-4.0 del repositorio no lo cubre.

## Enlaces

- Hugging Face: https://huggingface.co/EnerTEF/AI-Assisted-Production-Scheduling
- Proyecto EnerTEF: no disponible en la informacion proporcionada
- LMS, Laboratory for Manufacturing Systems and Automation, University of Patras: no disponible en la informacion proporcionada
- Paper o documentacion tecnica adicional: no disponible en la informacion proporcionada
