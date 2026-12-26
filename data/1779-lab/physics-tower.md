# 1779-lab/physics-tower

## Resumen

Physics Tower es un modelo transformer para pronostico de series temporales industriales, desarrollado por 1779-lab (codigo en GitHub bajo el usuario celesnity). El modelo predice los sensores de una maquina a partir de su historial reciente y de los comandos planificados, lo que permite hacer tanto forecasting como preguntas what-if sobre el efecto de una accion futura.

La arquitectura es un transformer de 30 millones de parametros en su configuracion por defecto, con una ventana de entrada de 256 pasos y un horizonte de prediccion de 96 pasos. Cada maquina puede aportar su propia lista de sensores y comandos, lo que lo hace adaptable a distintos equipos industriales sin reentrenar desde cero. La salida son nueve cuantiles (del 10% al 90%) para cada sensor en cada paso futuro, lo que proporciona intervalos de incertidumbre.

Su relevancia actual reside en que el repositorio incluye el codigo de entrenamiento, las pruebas y una capa de mezcla ("gate") que combina el transformer con modelos mas simples (lineal, ultimo ciclo, ultimo valor y media historica) segun su acierto reciente. Es codigo de investigacion: el repositorio no incluye pesos entrenados ni datos de entrenamiento, por lo que el usuario debe entrenarlo con sus propios registros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulo predictor (bloques predictor configurables) y entrenamiento tipo JEPA (`--jepa-weight`) |
| Parametros totales | 30 millones en la configuracion por defecto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 pasos de historial; horizonte de prediccion de 96 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (series temporales); la model card no los lista |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.pt` (PyTorch, libreria pytorch); no se distribuyen pesos entrenados |

## Arquitectura y entrenamiento

El modelo es un transformer que toma las ultimas 256 observaciones de un conjunto de senales con nombre (sensores con rol target u observed y comandos con rol control) y predice los proximos 96 pasos de los sensores target. La configuracion de entrenamiento permite ajustar `--width`, `--heads`, `--blocks`, `--predictor-blocks` y `--jepa-weight`, lo que indica un esquema con representaciones latentes y prediccion en el espacio latente (JEPA). Cada paso de prediccion puede muestrear ventanas de varias maquinas (`--machines 4`, donde el batch debe ser multiplo de ese numero) y escalar una parte de las ventanas con una referencia basada en la media y dispersion del episodio; por defecto esa referencia solo usa el pasado anterior al inicio del pronostico.

Los datos de entrenamiento son los logs propios del usuario: cada fuente es una carpeta con `train.npz`, `val.npz` y `manifest.json`, con episodios de al menos 352 pasos en la configuracion por defecto y huecos representados como NaN. El entrenador lee las primeras 16 senales (sensores antes que comandos) y descarta el resto sin aviso, salvo que se ajuste `--max-series`; para detectar fallos por error de prediccion, la recomendacion es entrenar solo con operacion sana. La model card reporta mediciones sobre ejecuciones cortas de 12.000 pasos: usar cuatro maquinas por paso reduce el error de pronostico un 9,6% en siete conjuntos publicos diarios, un 5,8% en cinco conjuntos publicos finales (3,6% sin MetroPT-3) y un 2,2% en diez maquinas no vistas, con una semilla; la referencia basada solo en el pasado reduce un 3,4% en los siete diarios, empeora un 1,05% en los cinco finales y queda practicamente igual en maquinas no vistas, con dos semillas. El autor advierte que una o dos semillas son poca evidencia y que ambas mejoras no se probaron combinadas.

Ademas del transformer, el repositorio incluye un "gate" (una red pequena tras el tower entrenado) que, para cada sensor y cada sexto del horizonte, mezcla cinco candidatos: el tower, un modelo lineal ajustado sobre el pasado de la ventana, el ultimo ciclo escrito, el ultimo valor y la media del pasado. Los pesos se fijan segun el desempeno de cada candidato en los ultimos 96 pasos del historial.

## Capacidades

- Pronostico multihorizonte de sensores industriales: salida de nueve cuantiles (10% a 90%) por sensor y por paso para los 96 pasos siguientes.
- Preguntas what-if sobre comandos: modificando el vector `future` de un comando se re-ejecuta el pronostico para evaluar el efecto planificado.
- Manejo de multiples maquinas en un mismo lote, con conjuntos de sensores y comandos propios por maquina.
- Mezcla adaptativa con modelos simples mediante el gate, para maquinas periodicas o casi lineales.
- Deteccion de fallos basada en el error de pronostico (el codigo de scoring no esta incluido).
- Datos con huecos: los episodios admiten NaN como valor faltante.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes; es un modelo especifico de series temporales.
- No soporta idiomas naturales; las señales se identifican por nombre en el manifiesto de cada maquina.

## Casos de uso

- Mantenimiento predictivo industrial: entrenando solo con operacion sana, el error de pronostico sobre los sensores target actua como senal de anomalia; el modelo aporta cuantiles para fijar umbrales por banda de incertidumbre, aunque el codigo de scoring debe implementarse aparte.
- Analisis what-if de comandos: cambiar el `future` de una senal de control (por ejemplo, arrancar un compresor) y volver a pronosticar permite comparar escenarios antes de ejecutar la accion en planta.
- Planificacion de consignas en maquinas ciclicas: la mezcla con el ultimo ciclo y el modelo lineal del gate evita que el transformer degrade el pronostico cuando la maquina repite patrones regulares.
- Monitorizacion de flotas heterogeneas: el entrenamiento con `--machines 4` permite que un mismo modelo cubra varios equipos con listas de sensores distintas, reduciendo el numero de modelos a mantener.
- Deteccion de deriva en sensores: los nueve cuantiles permiten seguir la calibracion de la incertidumbre a lo largo del tiempo y detectar cambios de regimen en la distribucion de las senales.
- Simulacion y gemelos digitales de bajo coste: el modelo puede anticipar 96 pasos las variables de proceso a partir de comandos planificados, util para previsualizar transiciones de arranque o parada sin un simulador fisico completo.
- Investigacion en pronostico de series temporales: al no incluir pesos, el repositorio sirve como base reproducible para entrenar y comparar variantes (JEPA, referencia por episodio, multi-maquina) sobre conjuntos publicos como MetroPT-3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la tabla de ablaciones descrita arriba (cambio en el error de pronostico con cuatro maquinas por paso y con referencia solo del pasado), sin cifras absolutas de error ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 30 millones de parametros en precision completa el peso del modelo ocupa aproximadamente 120 MB, pero el consumo real depende de la ventana, el numero de senales y el lote.
- GPU recomendadas: no disponibles; las pruebas y la ejecucion de ejemplo funcionan en CPU (`--device cpu`).
- Cabe en GPU de consumo: si, en principio cualquier GPU con al menos 1-2 GB de memoria libre deberia poder cargar el modelo de 30 M de parametros, aunque no hay datos medidos publicados.
- Opciones de despliegue: PyTorch (`pytorch`), con el objeto `LpmForecaster` y `GatedForecaster` del propio paquete `physics_tower`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se identifican en la informacion disponible modelos comparables de pronostico industrial con esta configuracion concreta; por tanto, la comparativa con alternativas como modelos fundacionales de series temporales no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Physics Tower | 30 M (por defecto) | 256 pasos entrada / 96 pasos horizonte | Apache 2.0 | Codigo publico, sin pesos |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es codigo de investigacion: el repositorio no incluye pesos entrenados ni los datos de las ejecuciones reportadas, por lo que no puede usarse directamente como modelo listo para produccion.
- La validacion experimental es debil: las ablaciones usan una o dos semillas y no se probaron combinadas.
- El entrenador descarta silenciosamente las senales a partir de la 16 sin aviso, un riesgo si la maquina tiene mas sensores.
- Requiere episodios de al menos 352 pasos y trata los huecos como NaN; registros mas cortos o con otro formato no son validos.
- La deteccion de fallos solo funciona con sentido si el entrenamiento se limita a operacion sana; el codigo de scoring de fallos no esta incluido.
- El gate debe ajustarse con maquinas no vistas por el tower, o aprendera a confiar demasiado en el modelo y perdera la ventaja de la mezcla.
- Las ventanas de una misma llamada a `many` deben compartir numero de senales, historial, horizonte y `step_seconds`.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de texto, pero la incertidumbre del pronostico puede estar mal calibrada en regimenes no vistos; la documentacion no aporta datos sobre sesgos ni cobertura empirica de los cuantiles.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el aviso de autor sobre el estado de investigacion debe tenerse en cuenta antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1779-lab/physics-tower
- Repositorio GitHub: https://github.com/celesnity/physics-tower
- Paper referenciado (arXiv): https://arxiv.org/abs/2510.15821
- Paper referenciado (arXiv): https://arxiv.org/abs/2511.08544
