# MoMarzouk/FaseehLM-600M-V0.2

## Resumen

FaseehLM-600M-V0.2 es un modelo de lenguaje en fase de entrenamiento experimental, publicado por el usuario MoMarzouk en Hugging Face el 26 de diciembre de 2026. El repositorio actúa como punto de publicacion de checkpoints intermedios del experimento `faseehlm_600m_v0_2`, con un diseno de unos 600 millones de parametros segun indica el propio nombre del modelo. En el momento de la ultima actualizacion (1 de enero de 2027) el entrenamiento llevaba 24.000 de 76.293 pasos completados (31,46 %) y 12.567 mil millones de tokens procesados de un presupuesto previsto de 40.000 millones.

El modelo se presenta como un proyecto en curso y no como un artefacto listo para produccion: la model card solo expone el estado del entrenamiento (paso actual, tokens vistos y mejor perdida de validacion de 2,5592) y no describe arquitectura, datos de entrenamiento, licencia ni idiomas. Es relevante para desarrolladores e investigadores que quieran seguir el progreso de un entrenamiento de escala media desde cero o evaluar checkpoints intermedios, pero carece de la documentacion habitual de un modelo publicable. El tamano del repositorio, de 1.131,9 GB, indica que contiene multiples checkpoints acumulados en lugar de un unico conjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de ~600M segun el nombre del modelo) |
| Parametros totales | ~600 millones (inferido del nombre; cifra exacta no disponible) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 1.131,9 GB, consistente con multiples checkpoints) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: no se especifica si es un transformer decoder-only clasico, si usa atencion lineal, mezcla de expertos u otra variante. El nombre `FaseehLM-600M-V0.2` y el identificador del experimento `faseehlm_600m_v0_2` sugieren una familia de modelos de ~600 millones de parametros en su segunda iteracion de diseno, pero no hay model card tecnica que confirme capas, dimensiones, cabezas de atencion ni funcion de activacion.

Los datos de entrenamiento publicados se limitan al presupuesto de tokens y al progreso: 12,567 mil millones de tokens vistos sobre 40.000 millones previstos (31,46 % del presupuesto), 24.000 pasos de 76.293 totales y una mejor perdida de validacion de 2,5592 con fecha de actualizacion del 1 de enero de 2027. No se informa de la composicion del dataset, del tokenizador, de si hubo fases de RLHF, DPO o SFT posteriores al preentrenamiento, ni del esquema de optimizacion. El resultado de perdida de validacion de 2,5592 es coherente con un modelo de vocabulario amplio a medio entrenar, pero no equivale a un modelo convergido.

## Capacidades

- Generacion de texto autoregresiva como objetivo base del entrenamiento, si bien no hay evaluacion publicada que la verifique.
- Razonamiento, matematicas y generacion de codigo: no disponibles; no se han publicado resultados que permitan confirmar estas capacidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el autor no declara idiomas soportados y el castellano ni el arabe aparecen confirmados, pese al nombre FaseehLM.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles; el pipeline no esta informado en Hugging Face.
- Capacidad de servir como checkpoint de evaluacion intermedia para seguir el progreso del entrenamiento: si, es su uso documentado.
- Compatibilidad con cuantizacion o despliegue en inferencia: no disponible, no hay pesos convertidos a GGUF ni documentacion de formatos.

## Casos de uso

- Seguimiento longitudinal de un entrenamiento: el repositorio publica el paso actual, los tokens vistos y la mejor perdida de validacion, de modo que un investigador puede trazar la curva de aprendizaje y detectar divergencias antes de que el modelo alcance los 76.293 pasos.
- Investigacion academica sobre preentrenamiento a escala media: con un presupuesto de 40.000 millones de tokens y ~600 millones de parametros, sirve como referencia para comparar hiperparametros o tecnicas de tokenizacion frente a otros modelos del mismo orden.
- Estudio de leyes de escala en la region de 10 a 40 mil millones de tokens: los checkpoints intermedios permiten medir la perdida en funcion de los tokens vistos sin esperar al fin del entrenamiento.
- Recuperacion o reinicio de entrenamientos: el commit de actualizacion periodica (ultima el 1 de enero de 2027 a las 16:11 UTC) permite reanudar desde el paso 24.000 sin perder trabajo.
- Pruebas tempranas del pipeline de inferencia: aunque no hay pesos finales documentados, los checkpoints permiten validar la carga del modelo, el tokenizador y los scripts de evaluacion antes de disponer de una version estable.
- Analisis de consumo de almacenamiento y gestion de artefactos: con 1.131,9 GB en el repositorio, sirve para estudiar estrategias de retencion y poda de checkpoints para cargas masivas de entrenamiento.
- Uso en produccion, atencion al cliente, agentes o generacion de codigo: no recomendado, ya que el modelo esta al 31,46 % del entrenamiento, no tiene licencia declarada ni evaluaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la mejor perdida de validacion de 2,5592 en el paso 24.000 de 76.293; no hay comparaciones con MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: para ~600 millones de parametros se puede estimar aproximadamente 1,2 GB en FP16, 2,4 GB en FP32 y alrededor de 0,4 GB en cuantizacion de 4 bits, pero estas cifras son estimaciones teoricas y no constan en la documentacion; habria que anadir memoria para la caché KV, desconocida por no publicarse la longitud de contexto.
- GPU recomendadas: no disponible; el autor no indica referencias. En el caso de un modelo de este tamano, una RTX 3090, RTX 4090, A100 o H100 serian mas que suficientes, pero es una apreciacion general y no un requisito documentado.
- Encaje en GPU de consumo: plausible en cualquier GPU con 4 GB o mas de VRAM por las estimaciones anteriores, aunque no verificado.
- Opciones de despliegue: no disponibles, no hay adaptaciones a vLLM, llama.cpp, Ollama o TGI ni formato GGUF documentado.
- Latencia y throughput: no disponibles; no se publican mediciones.
- Almacenamiento: el repositorio ocupa 1.131,9 GB en disco, lo que exige planificar el espacio antes de clonarlo.

## Comparativa con modelos similares

No disponible. La informacion no incluye referencias a modelos comparables, y la falta de arquitectura, licencia y evaluaciones impide compararlo con otros modelos de ~600 millones de parametros como Pythia-410M, Qwen2.5-0.5B o SmolLM2-360M de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| FaseehLM-600M-V0.2 | ~600M (inferido) | no disponible | no disponible | checkpoints al 31,46 % |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo incompleto: al 31,46 % del entrenamiento (24.000 de 76.293 pasos), con una perdida de validacion de 2,5592 aun alta.
- Sin licencia declarada: no hay permiso explicito de uso comercial ni de redistribucion; conviene tratarlo como material de investigacion privado hasta que el autor defina una licencia.
- Sin documentacion tecnica: faltan arquitectura, tokenizador, datos de entrenamiento, idiomas y formato de pesos, lo que impide reproducir o evaluar el modelo.
- Riesgo alto de alucinacion y coherencia limitada en esta fase de entrenamiento, sin que existan evaluaciones que lo respalden con datos.
- Limitaciones de contexto e idioma desconocidas: no se informa de la ventana de contexto ni de los idiomas cubiertos.
- Sin resultados de benchmarks ni de seguridad (sesgos, toxicidad, robustez), por lo que no es apto para produccion.
- El pipeline de Hugging Face no esta informado, de modo que las herramientas de evaluacion no pueden cargarlo automaticamente.
- No es un checkpoint de referencia: la model card solo documenta el progreso del entrenamiento, sin avales de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoMarzouk/FaseehLM-600M-V0.2
- Repositorio del modelo: https://huggingface.co/MoMarzouk/FaseehLM-600M-V0.2/blob/main/README.md
- Autor en Hugging Face: https://huggingface.co/MoMarzouk
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
