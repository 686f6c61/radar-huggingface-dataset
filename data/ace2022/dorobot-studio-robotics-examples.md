# Ace2022/dorobot-studio-robotics-examples

## Resumen

Dorobot Studio robotics example policies es un paquete de artefactos de inferencia publicado por Ace2022 para los plugins de gestion, entrenamiento y ensamblaje de robots de la aplicacion Dorobot Studio. No se trata de un modelo de lenguaje generico, sino de un conjunto de tres exportaciones de politicas de control robotico: dos politicas nativas Zealot/Nexus para el robot humanoide Unitree G1 con 23 articulaciones de bisagra y una politica LeRobot ACT (step 4002) para una tarea fija de recogida y colocacion de bloques de madera.

El paquete esta disenado exclusivamente para su uso dentro de Dorobot Studio, que fija una revision inmutable del commit de Hugging Face y verifica cada peso descargado mediante recuento de bytes y SHA-256. Las politicas nativas solo son validas para las configuraciones declaradas de G1 sobre suelo plano con base flotante, mientras que el ejemplo ACT es un caso unico de inferencia con estado inicial fijo y sin generalizacion de posicion verificada.

La relevancia del artefacto es acotada: sirve como material de referencia reproducible para desarrolladores que integran los plugins de robotica de Studio, no como modelo reutilizable para hardware fisico arbitrario. El repositorio ocupa 0,3 GB, esta etiquetado con licencia MIT y declara idiomas ingles y chino, aunque el contenido tecnico es fundamentalmente codigo y configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de control robotico: Zealot/Nexus nativa (G1) y LeRobot ACT (transformer con chunking de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; `language_conditioned: false` en el contrato ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizacion declarada) |
| Idiomas soportados | en, zh (metadatos; el contenido es codigo y configuracion) |
| Licencia | MIT (con avisos de Unitree, LeRobot y TorchVision retenidos en `licenses/`) |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 0,3 GB |
| Pipeline | reinforcement-learning |
| Tarea | Control de robot humanoide G1 (stand, walk) y pick/place fijo con ACT |

## Arquitectura y entrenamiento

El paquete contiene tres exportaciones de inferencia. Las dos politicas nativas Zealot/Nexus controlan el Unitree G1 con 23 articulaciones de bisagra sobre base flotante y suelo plano: `g1-stand23` mantiene velocidad objetivo cero y `g1-walk23` ejecuta un comando forward fijo de 0,3 m/s. La tercera, `g1-woodblock-act4002`, es una politica LeRobot ACT en el paso de entrenamiento 4002 para un G1 de base fija con dos pinzas y tres camaras, correspondiente al primer caso explicitamente preparado de recogida y colocacion de un bloque de madera.

No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Las exportaciones son exclusivamente paquetes de inferencia: no incluyen estado completo de optimizador, entrenador ni generador de numeros aleatorios para continuar el entrenamiento de forma exacta. Tampoco se incluyen episodios de entrenamiento, imagenes, grabaciones de acciones, videos, logs de ejecucion, rutas locales, credenciales ni configuraciones de servicio especificas de maquina. La politica ACT ejecuta diez acciones por inferencia y requiere el estado inicial fijo del primer ejemplo; no incluye fallback de profesor.

## Capacidades

- Control de equilibrio estatico del Unitree G1 con 23 articulaciones sobre suelo plano y base flotante (`g1-stand23`).
- Locomocion forward a velocidad fija de 0,3 m/s en la misma configuracion (`g1-walk23`).
- Manipulacion pick/place de un bloque de madera con G1 de base fija, dos pinzas y tres camaras mediante politica ACT.
- Ejecucion de chunking de acciones: diez acciones por inferencia en el caso ACT.
- Integracion con la capa de plugins de Dorobot Studio mediante contratos versionados de robot, escena y politica.
- Verificacion de integridad de pesos por SHA-256 y recuento de bytes a traves del manifiesto.
- No soporta condicionamiento por lenguaje natural: el contrato ACT declara `language_conditioned: false`; la seleccion de herramientas en lenguaje natural corresponde a la capa Agent separada de la aplicacion.
- No soporta tool calling, agentes multi-paso ni razonamiento generico: no es un modelo de lenguaje.

## Casos de uso

- Validacion de la cadena de descarga e integridad en Studio: el manifiesto fija un commit completo de Hugging Face y verifica cada peso con SHA-256, lo que permite comprobar el pipeline de aprovisionamiento de artefactos antes de desplegar robots en simulacion.
- Reproduccion del ejemplo de equilibrio del G1: `g1-stand23` sirve como referencia para comprobar que el plugin de entrenamiento y ensamblaje carga correctamente una politica nativa sobre la escena de suelo plano declarada.
- Reproduccion del ejemplo de marcha a 0,3 m/s: `g1-walk23` permite verificar el comando forward fijo y la configuracion de base flotante en el simulador antes de abordar politicas propias.
- Demostracion de pick/place con ACT: `g1-woodblock-act4002` ejemplifica el flujo completo de inferencia con chunking de diez acciones, tres camaras y estado inicial fijo, util como plantilla para tareas de manipulacion equivalentes.
- Pruebas de regresion de contratos: los ficheros de configuracion y contrato incluidos permiten comprobar la compatibilidad entre versiones del plugin y las definiciones de robot, escena y politica.
- Formacion de desarrolladores en el ecosistema LeRobot: el ejemplo ACT con LeRobot sirve para ilustrar el formato de exportacion de politicas y su carga en Studio sin necesidad de entrenar desde cero.
- Auditoria de licencias de terceros: los avisos de Unitree, LeRobot y TorchVision bajo `licenses/` permiten revisar el cumplimiento antes de redistribuir el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,3 GB, pero no se desglosa el tamano de cada peso ni los requisitos de memoria del simulador.
- GPU recomendadas: no disponible. La informacion no especifica GPU objetivo para las politicas ni para el motor de simulacion.
- Compatibilidad con GPU de consumo: no disponible. No se confirma que quepa en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: integracion exclusiva a traves de Dorobot Studio mediante `mise run robotics:models` (o `--only <ejemplo>` para un unico ejemplo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dorobot Studio robotics example policies | Politicas de control G1 (Zealot/Nexus + ACT) | no disponible | no aplica | MIT | Hugging Face, uso restringido a Studio |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Las dos politicas nativas solo son validas para las configuraciones declaradas de G1 sobre suelo plano con base flotante; no generalizan a otras alturas, terrenos o comandos.
- El ejemplo ACT es un caso unico con estado inicial fijo; la generalizacion de posicion y la operacion sobre hardware fisico no estan verificadas.
- No es un modelo generico para robots arbitrarios ni para hardware fisico: la model card lo declara explicitamente.
- No incluye fallback de profesor ni estado de entrenamiento completo (optimizador, entrenador, RNG), por lo que no permite continuar el entrenamiento de forma exacta.
- El contrato ACT declara `language_conditioned: false`: no acepta instrucciones en lenguaje natural; la seleccion de herramientas recae en la capa Agent de la aplicacion.
- El repositorio no incluye los motores de simulacion ni las dependencias de la aplicacion, que deben prepararse por separado a traves de Studio.
- La licencia MIT del paquete convive con avisos de terceros (Unitree, LeRobot, TorchVision) que siguen siendo aplicables a su material respectivo; debe revisarse `licenses/` antes de redistribuir.
- No se han publicado benchmarks, requisitos de hardware ni metricas de latencia, lo que impide evaluar el rendimiento en produccion.
- Riesgo de sesgos y alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de comportamiento incorrecto fuera del dominio declarado (estado inicial, escena o comando distintos).

## Enlaces

- Hugging Face: https://huggingface.co/Ace2022/dorobot-studio-robotics-examples
- Repositorio Dorobot Studio (PR de plugins): https://github.com/dorobot-org/dorobot-studio/pull/104
- Guia de configuracion y uso del plugin: https://github.com/glight2000/dorobot-studio/blob/work/training-assembly-plugins/ROBOTS_TRAINING_ASSEMBLY_GUIDE.md
- Definiciones de origen (commit e21c624): https://github.com/glight2000/dorobot-studio/tree/e21c624c8dc8b0e53a56275413c0811478e3ccdf/data/robotics_examples
