# kaustuk000/netwatch-flow-cascade

## Resumen

NetWatch Flow Cascade es un sistema de deteccion temprana de intrusiones de red publicado por el usuario kaustuk000 (repositorio de codigo asociado en GitHub bajo el handle Harsh-DevOps117). No es un modelo de lenguaje, sino una cascada de modelos tabulares y de grafos que clasifica la familia de ataque de un flujo de red a partir de los paquetes visibles en sus primeros 10 milisegundos, es decir, mientras la conexion sigue abierta, y ademas pronostica que hosts alcanzara una campana de ataque a continuacion.

La release v1.0.0 se compone de siete etapas entrenadas y congeladas de forma secuencial (encoder de flujo, encoder de contexto de deteccion, encoder de contexto de pronostico, encoder de registro, compresor, detector y world model), sin que los gradientes crucen las fronteras entre etapas. El entrenamiento se realizo sobre CSE-CIC-IDS2018 y el pipeline declarado es `tabular-classification`, con pesos en formato safetensors y licencia MIT.

Su relevancia practica radica en el regimen de operacion: presupuesto de falsa alarma fijado en el 0,01% sobre trafico benigno de calibracion, veredicto con mediana de 31 ms tras el primer paquete del flujo y capacidad de unos 7.800 flujos por segundo en un solo nucleo de CPU, lo que permite despliegue en linea sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de encoders neuronales: embedding de flujo, encoder de contexto con memoria GRU por enlace y atencion sobre pares recientes, compresor a 32 dimensiones y world model con memoria por host |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de observacion de 10 ms por flujo; memoria sobre pares recientes por endpoint) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; clases de ataque en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (un fichero de tensores mas un `<stage>.config.json` por etapa) |

## Arquitectura y entrenamiento

La cascada separa la percepcion del flujo de la del contexto de red. El `flow_encoder` produce un embedding de 32 dimensiones a partir de los primeros paquetes de un flujo, sin contexto de red. El `context_encoder` de deteccion anade memoria GRU por enlace y atencion sobre los pares distintos recientes de cada endpoint. Para el pronostico se entrena por separado un `world_model_context_encoder` del mismo diseno cuya memoria de enlace tambien lee registros de flujo, alimentado por un `record_encoder` congelado y comprimido a 32 dimensiones por el `compressor`, que conserva el error de reconstruccion. El `world_model` mantiene memoria por host sobre el flujo latente y pronostica el siguiente host alcanzado por la campana. El `detector` nombra la familia de ataque y contiene el escalador de caracteristicas.

El entrenamiento usa CSE-CIC-IDS2018 con una cabeza de deteccion por dia, cada una evaluada sobre el split de test de su propio dia y con umbral propio calibrado para un 0,01% de falsas alarmas sobre trafico benigno (validacion mas 20% de entrenamiento, nunca test). Cada etapa se entrena por separado y se congela antes de que la siguiente la lea; no se documentan fases de RLHF ni DPO, ni el numero de tokens o eventos vistos en entrenamiento.

## Capacidades

- Clasificacion de familia de ataque por flujo de red (DoS-Hulk, DoS-GoldenEye, DoS-Slowloris, Bot, Infiltration) a partir de los primeros 10 ms.
- Deteccion temprana con la conexion aun abierta, sin esperar al cierre del flujo.
- Pronostico de propagacion: estimacion del siguiente host que alcanza una campana, mediante el world model.
- Agrupacion de alertas en incidentes (regla de tres eventos consecutivos por host).
- Operacion en linea sobre trafico real con captura de paquetes integrada en el pipeline de despliegue.
- Extraccion de caracteristicas de flujo mediante CICFlowMeter (requiere JDK 8 en la maquina de despliegue).
- No soporta tool calling, function calling, razonamiento multi-paso generativo, vision, audio ni capacidades multilingues: es un clasificador tabular y de grafos, no un modelo generativo.

## Casos de uso

- Deteccion temprana de DoS volumetrico y de aplicacion: el modelo clasifica flujos de DoS-Hulk y DoS-GoldenEye con F1 de 0,9992 y 0,9967 respectivamente en sus dias de test, con el flujo aun abierto, lo que permite cortar el trafico antes de que la conexion complete su ciclo.
- Mitigacion de ataques de agotamiento lento: DoS-Slowloris se detecta en los primeros 10 ms con recall de 0,8839, util para reglas de proteccion en balanceadores que de otro modo solo reaccionan tras timeouts largos.
- Deteccion de botnets: la cabeza de Bot alcanza precision de 0,9978 y recall de 0,9905 sobre 46.463 ataques de test, adecuada para alimentar listas de bloqueo de hosts comprometidos.
- Analisis de infiltracion interna: la familia Infiltration se detecta con precision de 0,9533, lo que sirve para alertar sobre movimiento lateral dentro de la red corporativa.
- Correlacion de incidentes en un SOC: la agrupacion de tres eventos consecutivos por host reduce el volumen a entre 1,3 y 6,3 incidentes por hora, un ratio manejable para analistas humanos.
- Pronostico de propagacion de campana: el world model estima que hosts alcanzara un ataque a continuacion, lo que permite priorizar aislamiento preventivo de segmentos antes de que se registre trafico malicioso.
- Sensores de bajo coste: con unos 7.800 flujos por segundo en un solo nucleo de CPU y sin GPU, el sistema puede desplegarse en appliances modestos o en el borde de la red.

## Benchmarks y rendimiento

Resultados del detector sobre el split de test de cada dia, con umbral por familia calibrado a un 0,01% de falsas alarmas sobre trafico benigno de calibracion:

| Familia | Dia | Ataques en test | Precision | Recall | F1 | Falsas alarmas |
|---|---|---|---|---|---|---|
| DoS-Hulk | Friday-16-02-2018 | 256.734 | 0,9998 | 0,9986 | 0,9992 | 45 de 736.520 |
| DoS-GoldenEye | Thursday-15-02-2018 | 7.938 | 0,9935 | 0,9999 | 0,9967 | 52 de 330.656 |
| Bot | Friday-02-03-2018 | 46.463 | 0,9978 | 0,9905 | 0,9941 | 103 de 1.115.611 |
| DoS-Slowloris | Thursday-15-02-2018 | 2.653 | 0,9433 | 0,8839 | 0,9126 | 141 de 330.656 |
| Infiltration | Thursday-01-03-2018 | 2.139 | 0,9533 | 0,7737 | 0,8542 | 81 de 1.145.074 |

Metricas de operacion en vivo declaradas por el autor: mediana de 31 ms desde el primer paquete del flujo hasta el veredicto (47 ms en el percentil 99) y aproximadamente 7.800 flujos por segundo por nucleo de CPU. No se publican comparaciones contra otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor declara unos 7.800 flujos por segundo en un solo nucleo, por lo que no se requiere GPU.
- VRAM estimada: no disponible; el repositorio de pesos ocupa 4,5 MB en 30 ficheros, por lo que la huella de memoria es minima.
- GPU recomendadas: no disponibles ni necesarias segun los datos publicados.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el cuello de botella practico es la captura de paquetes y la extraccion de caracteristicas con CICFlowMeter.
- Opciones de despliegue: scripts propios del repositorio (`tools/setup.sh` y `start-netwatch.sh`), con captura de paquetes, servicio de deteccion y servicio de pronostico. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Dependencias de entorno: `git`, `uv` y JDK 8.
- Latencia: mediana de 31 ms por veredicto, 47 ms en el percentil 99.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo de referencia de categoria, los sistemas de deteccion de intrusiones basados en aprendizaje automatico entrenados sobre CSE-CIC-IDS2018 suelen publicarse como clasificadores tabulares (Random Forest, XGBoost, MLP) o como modelos de grafos; NetWatch se distingue por la ventana de 10 ms, el pronostico de propagacion y el presupuesto explicito de falsa alarma, pero no se aportan cifras de terceros para contrastar.

| Criterio | NetWatch Flow Cascade | Alternativas de la categoria |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | ventana de 10 ms por flujo | no disponible |
| Rendimiento | F1 entre 0,8542 y 0,9992 segun familia | no disponible |
| Licencia | MIT | variable |
| Disponibilidad | pesos abiertos en Hugging Face, sin solicitud de acceso | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre CSE-CIC-IDS2018: el rendimiento fuera de la distribucion de ese dataset (redes reales con trafico distinto, trafico cifrado, topologias diferentes) no esta validado.
- Solo cubre cinco familias de ataque (DoS-Hulk, DoS-GoldenEye, DoS-Slowloris, Bot, Infiltration); cada cabeza conoce unicamente las familias de su dia de entrenamiento.
- El recall de Infiltration (0,7737) y de DoS-Slowloris (0,8839) es notablemente inferior al del resto, por lo que estos ataques pueden pasar desapercibidos con mas frecuencia.
- El umbral esta calibrado para un 0,01% de falsas alarmas sobre trafico de calibracion; cambios en la mezcla de trafico benigno pueden alterar la tasa real de falsas alarmas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el world model produce pronosticos de propagacion que son estimaciones y no deben tratarse como certeza operativa.
- Cada etapa son dos ficheros (tensores y `config.json`); separarlos invalida el modelo, ya que el config define formas, orden de clases y umbral, y los tensores carecen de sentido sin el escalador y el orden de clases.
- Requiere JDK 8 y CICFlowMeter en la maquina de despliegue, lo que anade complejidad de entorno.
- El dataset asociado esta restringido (gated) y requiere aceptar terminos e iniciar sesion; el modelo en si es abierto.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantias.
- No hay informacion publicada sobre sesgos, idiomas ni comportamiento ante trafico adversarial disenado para evadir la ventana de 10 ms.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaustuk000/netwatch-flow-cascade
- Dataset asociado: https://huggingface.co/datasets/kaustuk000/netwatch-ids2018-events
- Codigo en GitHub: https://github.com/Harsh-DevOps117/netwatch
- Dataset original CSE-CIC-IDS2018: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
