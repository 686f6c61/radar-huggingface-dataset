# iMaxxgx/openarm-rldx1-robot-test

## Resumen

`iMaxxgx/openarm-rldx1-robot-test` es un paquete de distribucion para el robot OpenArm que contiene dos checkpoints de politica robotica derivados de RLWRLD/RLDX-1.1-PT, un modelo base de RLWRLD, Inc. orientado a manipulacion con brazos roboticos. El autor, iMaxxgx, ha hecho fine-tuning sobre demostraciones reales de manipulacion de viales con el OpenArm (4000 y 30000 pasos de entrenamiento), ha exportado los pesos a OpenVINO y los ha comprimido a INT8 para su ejecucion en el PC del robot.

El repositorio no es solo un conjunto de pesos: incluye scripts de descarga, instalacion y arranque (`setup.sh`, `add_30k.sh`, `start.sh`) y un Studio web servido en `http://localhost:3002` que orquesta las camaras, los grippers y la inferencia. El paquete ocupa 24 GB en el repositorio (60 GB de disco en una primera instalacion completa y 25 GB adicionales para anadir el checkpoint de 30000 pasos), lo que da una idea del peso real de los artefactos de inferencia exportados.

Su relevancia es acotada y experimental: el checkpoint de 30000 pasos nunca se ha probado sobre un robot fisico y la licencia RLWRLD Model License v2.0 restringe el uso a fines no comerciales. Ademas, el modelo no soporta RTC (real-time chunking) y las predicciones cubren ventanas de 1,3 segundos de movimiento, de modo que la latencia de inferencia condiciona directamente la fluidez de la ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica robotica derivada de RLWRLD/RLDX-1.1-PT; pesos exportados a OpenVINO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoints comprimidos) |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | RLWRLD Model License v2.0 (`other`), solo uso no comercial. El codigo de Studio, runtime y plugin del robot en `rldx-studio.tar` es Apache 2.0 |
| Formato de pesos | OpenVINO (INT8); el repositorio contiene las carpetas `models` y `models_30k` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base RLWRLD/RLDX-1.1-PT. Lo que si se documenta es el proceso de adaptacion: se parte de ese checkpoint preentrenado por RLWRLD, Inc. y se aplica fine-tuning con demostraciones reales de manipulacion de viales sobre el robot OpenArm. Se generan dos variantes, una de 4000 pasos (`models`) y otra de 30000 pasos (`models_30k`).

Tras el fine-tuning, los pesos se exportan a OpenVINO y se comprimen a INT8 para reducir el coste de inferencia en el PC del robot. Un dato operativo relevante es que cada prediccion del modelo cubre 1,3 segundos de movimiento, y los scripts de instalacion miden e informan del tiempo de una prediccion completa: por debajo de 0,6 s se considera correcto, entre 0,6 y 1,1 s hay que ajustar el umbral de peticion a 0,9, y por encima de 1,1 s los brazos hacen pausas entre movimientos. No se documenta en la informacion disponible si hubo RLHF, DPO ni la composicion exacta del dataset de demostraciones, mas alla de que son demostraciones de manipulacion de viales con ese robot.

## Capacidades

- Generacion de trayectorias de accion para los brazos del robot OpenArm (control de movimiento en ventanas de 1,3 s).
- Ejecucion de tareas de manipulacion de viales y rejillas (racks) con pinzas de dos dedos, con apertura de hasta 65 grados.
- Consumo de tres camaras en directo como entrada de percepcion.
- Ejecucion asincrona de la politica de accion.
- Ajuste de comportamiento entre dos checkpoints: 4000 pasos (variante mas conservadora/antigua) y 30000 pasos (variante nueva).
- Integracion con un Studio web local (`http://localhost:3002`) para seleccionar modelo, texto de tarea y modo de ejecucion.
- No soporta RTC (la opcion aparece deshabilitada en el Studio).
- No se documentan capacidades de texto, codigo, razonamiento, tool calling, agentes ni multilingues: es un modelo de accion robotica.

## Casos de uso

- Experimentacion de manipulacion de viales en laboratorio: el modelo ejecuta la tarea de recoger y colocar viales en rejillas usando las tres camaras como entrada y los dos brazos del OpenArm, con la ventaja de que el checkpoint de 30000 pasos esta entrenado especificamente sobre ese tipo de demostraciones.
- Test de puesta a punto de un robot fisico: los scripts `setup.sh` y `add_30k.sh` permiten validar el modelo en el PC sin mover el robot y despues medir la latencia real de una prediccion antes de exponer los brazos a movimiento, lo que facilita descartar problemas de hardware o de entorno.
- Investigacion academica en politicas de imitacion: al ser un fine-tuning abierto (no comercial) de RLDX-1.1-PT con pesos en OpenVINO INT8, sirve para reproducir y comparar el efecto del numero de pasos de fine-tuning (4000 frente a 30000) sobre una tarea concreta.
- Evaluacion comparativa de cantidad de datos de demostracion: el paquete expone dos checkpoints del mismo base model entrenados con presupuestos distintos, lo que permite medir empiricamente como escala el rendimiento con mas pasos de entrenamiento sobre la misma tarea.
- Benchmark de latencia en el PC del robot: las tablas de umbral del repositorio (0,6 s / 1,1 s) permiten usar el modelo como referencia para caracterizar el rendimiento de inferencia de OpenVINO INT8 en el hardware de bordo y decidir configuraciones de umbral de peticion.
- Prototipado de integracion con el stack de control del OpenArm: el Studio, el runtime y el plugin del robot (Apache 2.0) permiten desarrollar y depurar integraciones de camaras, CAN y pinzas alrededor de un modelo de accion real sin tener que implementar la politica desde cero.
- Validacion de seguridad de politicas roboticas: los protocolos del repositorio (paro de emergencia a mano, nadie cerca de los brazos, rejillas vacias y 10 segundos de observacion antes de usar viales reales) sirven como marco para probar politicas nuevas en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es el tiempo de inferencia por prediccion, medido por los scripts de instalacion con tres umbrales: menos de 0,6 s (correcto), 0,6-1,1 s (requiere umbral de peticion a 0,9) y mas de 1,1 s (pausas entre movimientos). Cada prediccion cubre 1,3 s de movimiento.

## Requisitos de hardware

- Repositorio de 24 GB; la primera instalacion requiere unos 60 GB de disco libre con conexion a internet, y anadir el checkpoint de 30000 pasos requiere 25 GB libres adicionales.
- Inferencia sobre el PC del robot con pesos OpenVINO INT8; no se especifica el modelo de CPU, GPU o acelerador ni la VRAM necesaria.
- No se documenta compatibilidad con GPU concretas (A100, H100, RTX 4090) ni si el modelo cabe en GPU de consumo.
- Despliegue: runtime OpenVINO gestionado mediante el Studio local (`start.sh` y `http://localhost:3002`), con scripts `setup.sh` (instalacion) y `add_30k.sh` (anadir checkpoint). El modelo no soporta RTC.
- Latencia: por debajo de 0,6 s por prediccion es el objetivo; entre 0,6 y 1,1 s hay que ajustar el umbral de peticion a 0,9; por encima de 1,1 s aparecen pausas entre movimientos. No se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iMaxxgx/openarm-rldx1-robot-test | no disponible | no disponible | sin benchmarks publicados; latencia de prediccion medida en el PC del robot | RLWRLD Model License v2.0 (no comercial); codigo Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| RLWRLD/RLDX-1.1-PT (modelo base) | no disponible | no disponible | no disponible | RLWRLD Model License v2.0 | Hugging Face |
| Otros modelos de politica robotica para OpenArm | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint de 30000 pasos nunca se ha probado sobre un robot fisico real; la propia model card indica que es solo para pruebas.
- Uso restringido: la licencia RLWRLD Model License v2.0 prohibe el uso comercial de los pesos; solo el codigo de Studio, runtime y plugin (`rldx-studio.tar`) es Apache 2.0.
- El modelo no soporta RTC; intentar usarlo con real-time chunking no esta contemplado.
- Sensible a la latencia de inferencia: si una prediccion (1,3 s de movimiento) tarda mas de 1,1 s, aparece pausas entre movimientos; si se supera el umbral, hay que recalibrar el parametro de peticion a 0,9.
- Requiere un entorno fisico controlado: paro de emergencia accesible, zona despejada y arranque con rejillas vacias y 10 segundos de observacion antes de manipular viales reales, por riesgo de sacudidas o saltos de los brazos.
- Depende de un montaje concreto: tres camaras en directo, apertura de pinzas a 65 grados, rejillas rellenadas en la disposicion inicial habitual y brazos en la pose inicial.
- Modelo derivado y de nicho: no es un modelo de proposito general, no tiene capacidades de texto ni de codigo, y su rendimiento fuera del dominio de manipulacion de viales del OpenArm no esta documentado.
- Riesgo de alucinacion y sesgos no evaluados; la model card no incluye analisis de seguridad mas alla de las precauciones de ejecucion.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria documentada.
- Solo puede haber un Studio en ejecucion sobre el robot a la vez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iMaxxgx/openarm-rldx1-robot-test
- Modelo base RLWRLD/RLDX-1.1-PT: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Licencia: `LICENSE.md` y `NOTICE` dentro del repositorio (RLWRLD Model License v2.0)
- Studio y runtime: `rldx-studio.tar` dentro del repositorio (Apache 2.0)
- Documentacion adicional, papers, blogs, repos y demos: no disponible en la informacion proporcionada.
