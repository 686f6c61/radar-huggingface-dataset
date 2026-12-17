# Bluexxx/pi05_robosyn_all10

## Resumen

PeaceVLA es un modelo de vision-language-action (VLA) construido sobre la arquitectura π0.5 de Physical Intelligence y publicado por el equipo PeaceVLA (autores del informe: Wenhao Li, Yurong Liu, Kai Kang, Yilong Yin, Liqiang Nie) como su propuesta final para la RoboSynChallenge de NeurIPS 2026, bajo el título *Time-Aligned Sim-Real Co-Training and Guarded Execution for Dual-Arm Manipulation*. Se trata de una única política π0.5 afinada para cubrir las diez tareas de manipulacion bimanual del desafio, donde la instruccion en lenguaje natural selecciona la tarea a ejecutar.

El modelo parte del checkpoint base π0.5 y se ajusta integramente con el codigo OpenPI en JAX mediante un esquema de co-entrenamiento sim-real en tres fases, combinando 23.082 episodios sinteticos con 600 episodios reales liberados por los organizadores. El resultado es un artefacto de investigacion orientado a la plataforma dual-arm CobotMagic simulada y al robot fisico PiPER, con un rendimiento oficial del 27,0 % de exito en la ronda final sobre robot fisico (54 de 200 ensayos, puesto 8 de 19) y un 68,4 % en simulacion bajo el protocolo preliminar (684 de 1.000 episodios).

Su relevancia es acotada pero clara: demuestra una receta reproducible de co-entrenamiento sim-real con promediado uniforme de cuatro semillas, y sirve como referencia para quienes investiguen manipulacion bimanual con modelos VLA de tipo flow matching. No es un modelo de proposito general ni un LLM: es una politica robotica especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (OpenPI, implementacion JAX); detalles internos de capas no disponibles |
| Parametros totales | No disponible (el export de inferencia ocupa unos 5 GB en bfloat16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el export se distribuye en bfloat16 |
| Idiomas soportados | No disponible (las instrucciones de tarea se proporcionan en lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | Parametros en bfloat16 dentro de `params/`, con estadisticas de normalizacion en `assets/`, tokenizer en `openpi_cache/`, manifiesto SHA-256 y salidas de referencia en `robosyn_golden.npz` |

## Arquitectura y entrenamiento

El modelo deriva del π0.5 base publicado con OpenPI y se ha afinado en su totalidad (todos los parametros) con el codigo OpenPI en JAX. El entrenamiento sigue un unico schedule coseno dividido en tres etapas: 30.000 pasos sobre datos sinteticos, 45.000 pasos con un 10 % de muestras reales y 20.000 pasos con un 50 % de muestras reales. La ultima etapa emplea 23.082 episodios sinteticos y los 600 episodios reales liberados, con las demostraciones reales leidas al doble de su tasa de grabacion original. El proceso se ejecuto con cuatro semillas y el checkpoint publicado es el promedio uniforme de los cuatro conjuntos de parametros.

La innovacion metodologica del trabajo es la co-alineacion temporal sim-real (time-aligned sim-real co-training) combinada con una capa de ejecucion protegida (guarded execution) en el paquete de evaluacion. El repositorio incluye dos revisiones relevantes: `4a3d4288be3c81dfbc42369a574789509d5762d6`, que corresponde al modelo final enviado y es la revision fijada por el paquete de evaluacion, y `4956f6e3a19f16b5c51a8527c973a2a45c4af7bc`, el modelo preliminar entrenado solo con datos sinteticos. No se documentan en la informacion disponible detalles sobre atencion, decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de acciones de manipulacion bimanual para diez tareas del RoboSynChallenge, seleccionables mediante instruccion en lenguaje natural.
- Control de politicas VLA sobre la plataforma dual-arm CobotMagic simulada y sobre el robot fisico PiPER de la ronda final.
- Integracion con el ecosistema OpenPI (libreria `openpi`, runtime JAX).
- Ejecucion con capa de guarda (guard layer) proporcionada por el paquete de evaluacion del repositorio de codigo.
- Carga verificable mediante manifiesto SHA-256 y salidas de referencia (`robosyn_golden.npz`) para comprobar la correccion de la carga.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en manipulacion bimanual simulada: el modelo puede evaluarse directamente sobre las diez tareas del RoboSynChallenge en CobotMagic siguiendo el protocolo de 100 semillas fijas por tarea empleado por los autores, lo que permite reproducir el 68,4 % de exito reportado en simulacion.
- Punto de partida para afinado en nuevos conjuntos de tareas: al estar construido sobre el checkpoint base π0.5 y distribuirse con el codigo OpenPI, sirve como inicializacion para experimentos propios de co-entrenamiento sim-real.
- Estudio de tecnicas de promediado de modelos: el checkpoint es el promedio uniforme de cuatro semillas, por lo que resulta util como referencia para comparar estrategias de model averaging en politicas VLA.
- Generacion de datos sinteticos de demostracion: el equipo publica el dataset `Bluexxx/robosyn_peacevla_sim_demos` generado con esta linea de trabajo, util para entrenar o aumentar politicas de manipulacion dual-arm.
- Validacion de pipelines de despliegue OpenPI/JAX: el export incluye estadisticas de normalizacion, tokenizer, manifiesto de integridad y salidas doradas, lo que facilita comprobar la correccion de un entorno de inferencia antes de lanzar experimentos.
- Evaluacion comparativa de politicas VLA: con resultados oficiales publicados (27,0 % en robot fisico, puesto 8 de 19; 56,3 % en la ronda preliminar, puesto 6 de 47), sirve como baseline para comparar metodos alternativos en el mismo banco de pruebas.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Ronda final sobre robot fisico (oficial) | 54 de 200 ensayos (27,0 %), puesto 8 de 19 |
| Simulacion, ejecucion propia del protocolo preliminar (100 semillas fijas por tarea, RTX 5090) | 684 de 1.000 episodios (68,4 %) |
| Ronda preliminar oficial (revision `4956f6e3...`, solo datos sinteticos) | 56,3 % de exito, puntuacion 48,8, puesto 6 de 47 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de lenguaje o vision (MMLU, HumanEval, GSM8K u otros), ya que el modelo es una politica robotica y no un modelo de proposito general.

## Requisitos de hardware

- El export de inferencia ocupa aproximadamente 5 GB en bfloat16, por lo que la VRAM necesaria para cargar los pesos es del orden de 5-8 GB, mas el estado del runtime JAX y los buffers de observacion.
- Los autores reportan ejecucion en simulacion sobre una RTX 5090, lo que indica que el modelo cabe en GPU de consumo de gama alta.
- GPU recomendadas: no se especifican oficialmente; por tamano de pesos, cualquier GPU con 8 GB o mas de VRAM deberia poder cargar el export, y una RTX 5090 esta verificada por los autores.
- Opciones de despliegue: runtime OpenPI en JAX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeaceVLA (este modelo) | No disponible (export de ~5 GB en bfloat16) | No disponible | 27,0 % en robot fisico (ronda final); 68,4 % en simulacion propia | Apache-2.0 | Hugging Face, revision fijada `4a3d4288...` |
| π0.5 base (OpenPI) | No disponible | No disponible | No disponible en esta informacion | Licencia de OpenPI (no detallada aqui) | Repositorio Physical-Intelligence/openpi |
| Revision preliminar de PeaceVLA (`4956f6e3...`) | No disponible | No disponible | 56,3 % de exito, puntuacion 48,8, puesto 6 de 47 | Apache-2.0 | Misma repo, revision anterior |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion restringido a las diez tareas del RoboSynChallenge sobre CobotMagic simulado y la plataforma PiPER; no debe esperarse generalizacion fuera de ese dominio.
- El resultado en robot fisico es del 27,0 % de exito, por lo que los propios autores advierten que no debe ejecutarse en hardware sin la capa de guarda del paquete de evaluacion y sin supervision humana.
- El resultado en simulacion (68,4 %) se selecciono sobre las mismas semillas que se reportan, lo que introduce un sesgo de seleccion reconocido por los autores.
- La licencia Apache-2.0 del modelo convive con los terminos de los datos de los organizadores del RoboSynChallenge, que siguen aplicando; conviene revisarlos antes de uso comercial.
- No se documentan sesgos linguisticos ni de otro tipo, ni riesgos de alucinacion en el sentido de los LLM, al tratarse de una politica de accion.
- No se dispone de informacion sobre cuantizacion, latencias ni requisitos de hardware oficiales mas alla de la ejecucion en RTX 5090 reportada.
- El repositorio pesa 26,3 GB en total, aunque el export de inferencia de una revision concreta ocupa unos 5 GB; conviene descargar por revision fijada para evitar arrastrar checkpoints antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bluexxx/pi05_robosyn_all10
- Checkpoints de resultados y ablaciones del paper: https://huggingface.co/Bluexxx/pi05_robosyn_all10_paper_models
- Dataset de demostraciones sinteticas: https://huggingface.co/datasets/Bluexxx/robosyn_peacevla_sim_demos
- Codigo, receta de entrenamiento y paquete de evaluacion: https://github.com/peacelwh/robosyn_team_submission
- OpenPI (modelo base π0.5): https://github.com/Physical-Intelligence/openpi
