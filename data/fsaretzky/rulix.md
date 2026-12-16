# FSaretzky/rulix

## Resumen

RULix es un modelo fundacional para prediccion de vida util restante (remaining useful life, RUL) en mantenimiento predictivo industrial. Lo desarrolla Felix Saretzky junto a Andreas Pauly, Thomas Engel y Jakob Rehof, y se distribuye bajo licencia Apache 2.0 en Hugging Face. A diferencia de los enfoques clasicos de RUL, que requieren entrenar un modelo especifico para cada maquina o sistema con datos de fallo reales, RULix se preentrena exclusivamente con datos sinteticos de tipo run-to-failure y luego se calibra con unas pocas unidades reales del sistema objetivo, sin necesidad de fine-tuning.

El modelo tiene aproximadamente 13 millones de parametros y emplea un encoder xLSTM para estimar el estado de salud actual de la maquina, asi como la deriva y la difusion del proceso de degradacion. La RUL se obtiene simulando ese proceso estocastico hasta alcanzar el nivel de fallo. El repositorio ocupa unos 0,1 GB y contiene los pesos preentrenados en `rulix.pt`, que respaldan los resultados del articulo asociado (arXiv:2611.36076). Es relevante ahora porque propone un paradigma de foundation model para series temporales industriales que reduce drasticamente la dependencia de datos historicos de fallo por activo, un cuello de botella habitual en despliegues reales de mantenimiento predictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xLSTM encoder con modelo estocastico de degradacion (deriva y difusion) |
| Parametros totales | ~13 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`rulix.pt`) |

## Arquitectura y entrenamiento

RULix se basa en un encoder xLSTM que procesa el historial de sensores de una maquina y produce una representacion de su estado de salud. Sobre esa representacion, el modelo estima los parametros de un proceso de degradacion estocastico (deriva y difusion), y la prediccion de RUL se obtiene simulando dicho proceso hasta que cruza el umbral de fallo. Esta formulacion separa la estimacion del estado del modelo generativo de la trayectoria de degradacion, lo que permite obtener no solo un punto estimado sino tambien una distribucion implicita de la RUL.

El preentrenamiento se realiza unicamente con datos sinteticos run-to-failure, sin exponer al modelo a maquinas reales durante esa fase. Para adaptarlo a un sistema concreto se requiere una calibracion con unas pocas unidades run-to-failure del sistema objetivo, que ajusta el modelo sin fine-tuning de los pesos. No se han proporcionado en la informacion disponible detalles sobre el numero exacto de tokens o trayectorias sinteticas, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Prediccion de vida util restante (RUL) a partir de historiales de sensores de una maquina.
- Estimacion del estado de salud actual y de la dinamica de degradacion (deriva y difusion).
- Generalizacion zero-shot a nuevas maquinas gracias al preentrenamiento sintetico.
- Calibracion con pocas unidades run-to-failure del sistema objetivo, sin fine-tuning.
- Inferencia automatica en GPU PyTorch (CUDA o Apple Silicon MPS) con fallback a CPU.
- Integracion mediante la libreria Python `rulix` con API `fit`/`predict`.
- No soporta tool calling, agentes, generacion de texto, vision ni capacidades multilingues, al ser un modelo especifico de series temporales.

## Casos de uso

- Mantenimiento predictivo en planta industrial: el modelo estima la RUL de motores, bombas o rodamientos a partir de sus series de sensores, permitiendo programar intervenciones antes del fallo sin necesitar historicos de fallo de cada activo.
- Monitorizacion de flotas de maquinaria: al calibrarse con unas pocas unidades run-to-failure del sistema, RULix puede desplegarse sobre cientos de equipos del mismo tipo y priorizar las intervenciones segun la RUL estimada.
- Planificacion de paradas de mantenimiento: la distribucion implicita de RUL permite alimentar modelos de coste y riesgo para decidir ventanas de parada con antelacion.
- Sistemas de alerta temprana en SCADA: el modelo puede ejecutarse periodicamente sobre ventanas de sensores para detectar trayectorias de degradacion acelerada.
- Investigacion en prognostica: sirve como baseline fundacional para comparar metodos de RUL en conjuntos como C-MAPSS o turbinas, al no requerir reentrenamiento por activo.
- Prototipado rapido en entornos con pocos datos: en instalaciones nuevas sin historico de fallos, la calibracion con unas pocas unidades reduce el tiempo hasta disponer de un predictor operativo.
- Integracion en pipelines de analitica industrial: la API Python `fit`/`predict` facilita su inclusion en cuadernos, servicios de inferencia o procesos batch sobre datos de sensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv:2611.36076 para los resultados del paper, pero las cifras concretas no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~13 millones de parametros en precision completa (fp32) el modelo ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA o Apple Silicon con MPS; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060 o superior, Apple M1 o superior) e incluso en CPU.
- Opciones de despliegue: libreria Python `rulix` (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RULix | ~13M | no disponible | xLSTM + proceso estocastico, preentrenado sintetico | Apache 2.0 | Hugging Face + GitHub |
| Modelos especificos C-MAPSS (p. ej. LSTM/CNN por dataset) | variable | no disponible | Entrenamiento supervisado por activo | variable | Multiples repos |
| Foundation models de series temporales (p. ej. Chronos, TimesFM) | variable | no disponible | Prediccion general de series, no especifica de RUL | variable | Hugging Face |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; las filas anteriores son categorias genericas y no deben interpretarse como resultados medidos.

## Limitaciones y advertencias

- El modelo esta especializado en RUL y mantenimiento predictivo; no es un modelo de lenguaje ni sirve para tareas generales.
- El preentrenamiento es puramente sintetico, por lo que el rendimiento en sistemas reales depende de la calidad de la calibracion con unidades run-to-failure del sistema objetivo.
- No se han publicado cifras de benchmarks en la informacion disponible, lo que dificulta evaluar su rendimiento frente a alternativas.
- La longitud de contexto y el formato esperado de las series de entrada no estan documentados en la model card.
- Riesgo de alucinacion en el sentido de predicciones de RUL excesivamente optimistas o pesimistas si la calibracion es escasa o poco representativa.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el repositorio GitHub para dependencias y avisos adicionales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y con poca validacion externa.
- No se documentan sesgos conocidos ni limitaciones por idioma (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/FSaretzky/rulix
- GitHub: https://github.com/FelixSaretzky/RULix
- Articulo arXiv: https://arxiv.org/abs/2611.36076
