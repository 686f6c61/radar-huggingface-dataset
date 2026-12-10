# clickpclick/modo-fidelity-kit

## Resumen

Modo Fidelity Kit (v0.1, GPU track) es un paquete de artefactos de referencia publicado por clickpclick para el Modo Fidelity Benchmark, un banco de pruebas que mide si un modelo del mundo aprendido (world model) es capaz de ordenar politicas de robotica igual que lo hace la fisica real. No es un modelo generativo de proposito general, sino un kit compuesto por diez checkpoints de Diffusion Policy entrenados sobre 1.000 demostraciones expertas del entorno ModoPushT-v0 y un modelo del mundo de referencia (Modo World Model v0) que sirve como entrada base en la clasificacion del benchmark.

El kit resuelve un problema concreto de evaluacion: comparar world models requiere un conjunto fijo de politicas con calidad similar, de modo que las diferencias de ranking se atribuyan al modelo y no a la variabilidad de las politicas. Los diez checkpoints de Diffusion Policy tienen una cobertura real tras 150 pasos entre 0,70 y 0,91, lo que los hace deliberadamente dificiles de ordenar y, por tanto, utiles como prueba discriminativa.

El modelo del mundo de referencia es de escala reducida: un autoencoder de 2,4 millones de parametros, una dinamica latente con modulacion FiLM de 1,4 millones de parametros y una sonda de estado, entrenado sobre 2.000 episodios de interaccion aleatoria. El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque la evaluacion de world models para robotica carece de protocolos estandarizados y este kit propone uno reproducible con leaderboard publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder (2,4 M de parametros) + dinamica latente con modulacion FiLM (1,4 M de parametros) + sonda de estado; politicas Diffusion Policy |
| Parametros totales | Aproximadamente 3,8 M en el world model de referencia; diez checkpoints de Diffusion Policy de tamano no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; horizonte de evaluacion de 150 pasos) |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`policies/dp_pusht_state_step*.pt`, `world_model/wm.pt`) |

## Arquitectura y entrenamiento

El componente de world model combina un autoencoder de 2,4 millones de parametros que comprime observaciones en un espacio latente, una dinamica latente de 1,4 millones de parametros con modulacion FiLM para condicionar la transicion en la accion, y una sonda de estado que extrae variables fisicas relevantes del latente. Se entreno sobre 2.000 episodios de interaccion aleatoria en el entorno ModoPushT-v0, no sobre demostraciones expertas, lo que lo convierte en una referencia de escala GPU accesible.

Las politicas son diez checkpoints de Diffusion Policy con observaciones de estado y acciones de posicion, tomados cada 10.000 pasos de entrenamiento (de 10.000 a 100.000) sobre 1.000 demostraciones expertas de ModoPushT-v0. Su cobertura real tras 150 pasos oscila entre 0,70 y 0,91, un rango estrecho que dificulta el ranking y pone a prueba la sensibilidad del world model evaluado. El protocolo de evaluacion es el de accion emparejada (matched-action) con 50 semillas y horizonte de 150 pasos.

## Capacidades

- Prediccion de dinamica latente en el entorno Push-T para simulacion de rollouts condicionados por accion.
- Extraccion de variables de estado mediante sonda sobre el espacio latente.
- Evaluacion de ranking de politicas mediante correlacion de Spearman, MMRV (mean maximum rank violation) y brecha media de cobertura absoluta.
- Generacion de trayectorias de politica mediante Diffusion Policy con observaciones de estado.
- Integracion con el paquete `modo-sim` mediante interfaz de clase Python (`--world-model paquete.modulo:MiWorldModel`).
- Soporte de comparacion contra referencias integradas (`random` y `hold`) sin necesidad de ficheros adicionales.
- No dispone de tool calling, capacidades de agente, multilingues, vision general, audio ni modo de razonamiento.

## Casos de uso

- Evaluacion de world models propios: un investigador entrena su modelo del mundo y lo evalua contra el conjunto fijo de diez politicas del kit con `benchmarks/fidelity.py`, obteniendo Spearman y MMRV comparables con el leaderboard.
- Reproduccion de resultados publicados: los checkpoints y el `wm.pt` permiten replicar exactamente las cifras de referencia (Spearman 0,88, MMRV 0,018) con 50 semillas y horizonte 150.
- Desarrollo de metodos de ranking: el rango estrecho de cobertura (0,70 a 0,91) de las politicas convierte el kit en un banco de pruebas para algoritmos que deben discriminar diferencias sutiles de calidad.
- Validacion de pipelines de simulacion: sirve para comprobar que la infraestructura de evaluacion (cache de ground truth, semillas, horizonte) produce resultados consistentes antes de escalar a modelos mayores.
- Investigacion en robotica con Diffusion Policy: los diez checkpoints permiten estudiar el efecto del numero de pasos de entrenamiento sobre la cobertura en Push-T sin reentrenar.
- Docencia y prototipado: el tamano reducido (0,7 GB, 3,8 M de parametros en el world model) permite ejecutar el benchmark completo en una sola GPU de consumo.
- Integracion en CI: el script `fidelity.py` y las referencias integradas permiten incluir una comprobacion de regresion de ranking en pipelines de investigacion.

## Benchmarks y rendimiento

Resultados de referencia del kit (protocolo de accion emparejada v0.1, 50 semillas):

| World model | Spearman | MMRV | Brecha media de cobertura absoluta |
|---|---|---|---|
| Oráculo fisico (referencia superior) | 0,80 | 0,023 | 0,025 |
| `world_model/wm.pt` | 0,88 | 0,018 | 0,061 |
| World model congelado (referencia inferior) | 0,05 | 0,180 | 0,577 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el kit no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el world model de referencia (3,8 M de parametros); los diez checkpoints de Diffusion Policy y el cache de ground truth requieren memoria adicional no especificada.
- GPU recomendadas: cualquier GPU con soporte CUDA; el kit esta etiquetado como "GPU track" y no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: si, cualquier GPU consumer moderna es suficiente dado el tamano del modelo.
- Opciones de despliegue: paquete Python `modo-sim` instalado desde GitHub (`pip install "modo-sim @ git+https://github.com/CLICKPCLICK/modo-sim"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Modo Fidelity Kit (world model v0) | 3,8 M aprox. | Horizonte 150 pasos | Spearman 0,88; MMRV 0,018 | Apache 2.0 | Hugging Face |
| Oráculo fisico del benchmark | No aplica | Horizonte 150 pasos | Spearman 0,80; MMRV 0,023 | No aplica | Integrado en `modo-sim` |
| World model congelado (referencia inferior) | No disponible | Horizonte 150 pasos | Spearman 0,05; MMRV 0,180 | No disponible | Integrado en `modo-sim` |

No se dispone de informacion sobre otros world models comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El kit esta restringido al entorno ModoPushT-v0 y a tareas de empuje 2D; no generaliza a otros dominios roboticos sin reentrenamiento.
- El world model de referencia es de escala muy reducida (3,8 M de parametros) y no debe interpretarse como un modelo del mundo de proposito general.
- Las politicas tienen calidad deliberadamente similar (cobertura 0,70 a 0,91), lo que limita su uso para evaluar diferencias grandes de rendimiento.
- El world model de referencia obtiene un Spearman superior al oráculo fisico (0,88 frente a 0,80), lo que indica que el protocolo de evaluacion puede favorecer ciertos sesgos; conviene interpretar el ranking con cautela.
- Los resultados dependen del numero de semillas (50) y del horizonte (150 pasos); otros valores pueden alterar el ranking.
- No se documentan sesgos etnicos, de genero ni linguisticos por no tratarse de un modelo de lenguaje.
- Riesgo de alucinacion no aplica en el sentido habitual, pero el modelo puede generar predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0 permite uso comercial; no obstante, el kit se publica como artefacto de evaluacion y no como componente listo para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/clickpclick/modo-fidelity-kit
- Codigo, protocolo y leaderboard: https://github.com/CLICKPCLICK/modo-sim
- Leaderboard: https://github.com/CLICKPCLICK/modo-sim (ver `benchmarks/LEADERBOARD.md`)
- Informe tecnico: Priyanshu Yadav, *Modo: An Open Simulator for Checking Whether Robot World Models Rank Policies Like Physics*, 2026, DOI: 10.5281/zenodo.25065102
