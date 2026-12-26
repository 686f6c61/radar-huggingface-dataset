# jasonzhango/OpenHumaniom-HUMANO-Joint

## Resumen

OpenHumaniom-HUMANO-Joint es una política de vision-language-action (VLA) para robótica humanoide publicada por el usuario jasonzhango y entrenada sobre el banco de simulación HUMANO de Symbiosis-Robotics. El modelo se presenta como una política única entrenada durante 150.000 pasos que cubre 100 tareas del benchmark HUMANO en su protocolo Joint, e incluye en el propio repositorio los pesos, el código del modelo, el procesador, la geometría de cámara, las estadísticas de normalización y la configuración de servicio, sin necesidad de un checkpoint base externo para inferencia.

La arquitectura es un modelo unificado multimodal con codificación visual-linguística y dos expertos de acción (etiqueta `unified`, con código personalizado `custom_code` e imagen `transformers`), con 5.562.037.759 parámetros declarados en los metadatos del Hub y un repositorio de 11,1 GB. La entrada es una imagen RGB ego de 360×640, 46 valores de estado y una instrucción de tarea; la salida son 80 acciones a 50 Hz, de las que se devuelven las 40 primeras, cada una con 64 valores SONIC y siete objetivos articulares nativos Dex3 por mano.

Su relevancia actual es limitada pero específica: se trata de un paquete de inferencia reproducible (SHA-256 y `provenance.json` incluidos) para el benchmark HUMANO, orientado exclusivamente a simulación. El autor indica explícitamente que el modelo no ha sido evaluado para despliegue en robot físico y que el checkpoint empaquetado no ha pasado una segunda evaluación cerrada completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Unificada multimodal vision-language-action con dos expertos de accion (etiqueta `unified`, `custom_code`) |
| Parametros totales | 5.562.037.759 (metadatos del Hub); pesos de 11.124.444.176 bytes en `model.safetensors` |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la inferencia documentada exige BF16 |
| Idiomas soportados | No disponible (la entrada linguistica es una instruccion de tarea) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`, con codigo personalizado) |

Datos adicionales de entrada/salida: imagen RGB ego 360×640 redimensionada por el adaptador a 270×480 y con padding a 288×480; 46 valores de estado; instruccion de tarea. Salida de 80 acciones a 50 Hz, devolviendo las 40 primeras filas de 78 columnas (64 SONIC + 7 Dex3 por mano). Decodificacion SONIC a cargo del simulador.

## Arquitectura y entrenamiento

El modelo es una politica unificada de vision-language-action para control de robot humanoide. Procesa observaciones compuestas por imagen ego, vector de estado de 46 dimensiones e instruccion en lenguaje natural, y emite trayectorias de accion continuas para el robot simulado Unitree G1 con manos Dex3. El paquete conserva el embedding aprendido `unitree_g1_dex3` y la proyeccion fija `humano` para los dos expertos, y omite estado del optimizador y parametros no relacionados con la inferencia. La inferencia documentada requiere CUDA, BF16 y FlashAttention 2, y la evaluacion usa cinco pasos de denoising, semilla 42 y sin RTC.

El entrenamiento arranco desde el checkpoint E3 etapa 3, paso 35.544, con 5.000 demostraciones y un lote global de 256, hasta completar 150.000 pasos. El muestreo balanceado por tareas, episodios y fotogramas iniciales comenzo a partir del paso 70.000. El conjunto de datos declarado es `Symbiosis-Robotics/HUMANO`. No se documentan en la informacion disponible detalles sobre el volumen total de tokens, la composicion del dataset, ni sobre fases de RLHF o DPO. El archivo `provenance.json` del repositorio recoge las huellas del origen y de los pesos.

## Capacidades

- Generacion de acciones roboticas de alta frecuencia: predice 80 acciones a 50 Hz y devuelve las 40 primeras, con 64 valores SONIC y siete objetivos articulares Dex3 por mano.
- Control condicionado por lenguaje: acepta una instruccion de tarea junto con la observacion visual y el estado del robot.
- Percepcion visual ego: consume una imagen RGB de 360×640 (redimensionada a 270×480 con padding a 288×480).
- Cobertura multitarea: una sola politica entrenada para 100 tareas del benchmark HUMANO en protocolo Joint.
- Robustez parcial frente a cambios de dominio: evaluada en HUMANO-Plus OOD bajo siete tipos de desplazamiento (distractores, iluminacion, fondo, camara, lenguaje, sensor e inicializacion del robot).
- Inferencia reproducible: el repositorio incluye pesos, codigo, procesador, geometria de camara, estadisticas de normalizacion y ajustes de servicio; el SHA-256 del peso esta documentado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision general fuera del bucle de control, audio ni modo de razonamiento explicito.

## Casos de uso

- Benchmarking de politicas humanoides en simulacion: el modelo sirve como referencia reproducible en el protocolo Joint de HUMANO, con 25 resets por tarea y condicion, para comparar nuevas politicas frente a un baseline con resultados publicados por suite y por condicion.
- Investigacion en aprendizaje por imitacion multitarea: al estar entrenada con 5.000 demostraciones y una unica politica para 100 tareas, es util como punto de partida o linea base para estudiar escalado de tareas en VLA roboticos.
- Evaluacion de robustez OOD: el desglose por los siete desplazamientos de HUMANO-Plus permite analizar sistematicamente donde falla la politica (camara y sensor son los puntos debiles) y disenar aumentos de datos dirigidos.
- Desarrollo de infraestructura de servicio de politicas: el servidor `humano.policy.server` con adaptador `humaniom.serve.loaders.humano_sonic` permite levantar un endpoint local en `127.0.0.1:22085` para integrar la politica en pipelines de evaluacion automatizados.
- Replicacion y auditoria de resultados: la combinacion de SHA-256 del checkpoint, `provenance.json` y comparacion de matrices de accion 40×78 con semilla 42 permite verificar que una copia local produce salidas identicas a las del modelo original en una observacion dada.
- Generacion de datos sinteticos de control: las trayectorias de 80 acciones a 50 Hz pueden usarse en el simulador HUMANO para analizar distribuciones de accion, realizar diagnostico de articulaciones Dex3 o construir conjuntos de datos de comportamiento.
- Estudio de arquitecturas con dos expertos de accion: la proyeccion fija `humano` y el embedding `unitree_g1_dex3` permiten investigar el reparto de carga entre expertos en tareas de manipulacion con manos dextras.

## Benchmarks y rendimiento

Resultados del protocolo Joint a 150.000 pasos, evaluacion local del autor (sin posicion oficial en el leaderboard). Una unica politica evaluada en las 100 tareas con 25 resets por tarea y condicion.

| Metrica joint | Tasa de exito | Episodios exitosos |
| --- | ---: | ---: |
| HUMANO ID · Task | 49,36 % | 1.234 / 2.500 |
| HUMANO-Plus · OOD | 37,34 % | 6.535 / 17.500 |
| HUMANO ID · Suite | 51,80 % | No disponible |

HUMANO ID, desglose por suite:

| Basic | Advanced | Spatial | Object | Movement | Goal | Long | Conditional |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 70,0 % | 64,4 % | 54,4 % | 64,4 % | 56,4 % | 36,0 % | 24,8 % | 44,0 % |

HUMANO-Plus OOD, desglose por condicion:

| Distractor | Lighting | Background | Camera | Language | Sensor | Robot Init. |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 51,56 % | 39,68 % | 55,56 % | 0,20 % | 56,32 % | 0,08 % | 58,00 % |

Notas del autor: la evaluacion ID produjo 37 registros duplicados, incluidos cinco resultados contradictorios, y se usaron los primeros registros por suite, tarea y episodio. La evaluacion OOD uso renderizado regular en 489 episodios y renderizado rapido en 17.011, sin que se haya establecido su equivalencia. Camara y sensor son las condiciones mas debiles, con 5 y 2 exitos respectivamente sobre 2.500 episodios cada una. En la primera observacion de la demostracion 0 de la tarea Basic Table Apple Pick, el modelo empaquetado y el original produjeron matrices de accion 40×78 identicas con semilla 42. No hay resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,56 mil millones de parametros en BF16 se situa en torno a 11 GB solo para pesos, a los que hay que sumar activaciones (cifra no documentada). El repositorio ocupa 11,1 GB.
- Requisitos documentados: CUDA obligatorio, precision BF16 y FlashAttention 2.
- GPU recomendadas: no se especifican; el codigo de ejemplo usa `device="cuda:0"` y perfil de servidor local en `127.0.0.1:22085`.
- GPU de consumo: no disponible; no hay datos publicados de ejecucion en GPUs consumer.
- Opciones de despliegue: servidor propio de Humaniom (`python -m humano.policy.server` con adaptador `humaniom.serve.loaders.humano_sonic:load_policy`) e inferencia directa con `Policy.from_pretrained` de `humaniom.serve.policy` y `policy.predict(observation)`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Simulador: requiere el repositorio HUMANO (commit `564d5e5a5801f59a162524949b479d732cceeeb6`) y la variable de entorno `HUMANO_REPO`; las dependencias se instalan con `uv sync --locked`.
- Latencia y throughput: no disponibles. La politica emite 80 acciones a 50 Hz (y devuelve 40) por paso de inferencia, con cinco pasos de denoising y semilla 42.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenHumaniom-HUMANO-Joint | 5.562 M | Imagen ego 360×640 + 46 estados + instruccion | HUMANO ID Task 49,36 %; HUMANO-Plus OOD 37,34 % | No disponible | Hugging Face, 0 descargas, 0 likes |
| E3 Joint (baseline citado, etapa 3 paso 35.544) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros modelos del leaderboard HUMANO Joint | No disponible | No disponible | No disponible | No disponible | Leaderboard web |

La informacion disponible solo identifica como referencia el checkpoint E3 etapa 3 paso 35.544, del que parte entrenamiento el modelo, y las clasificaciones publicas de HUMANO ID y HUMANO-Plus OOD. No se ofrecen datos comparativos de parametros, contexto ni licencia de las alternativas.

## Limitaciones y advertencias

- Orientado exclusivamente a simulacion: el autor indica que no ha sido evaluado para despliegue en robot fisico.
- El checkpoint empaquetado no ha pasado una segunda evaluacion cerrada completa; las puntuaciones publicadas provienen de la evaluacion original.
- Debil robustez OOD en las condiciones de camara (0,20 %, 5/2.500 exitos) y sensor (0,08 %, 2/2.500 exitos).
- La evaluacion ID contiene 37 registros duplicados, con cinco resultados contradictorios; se selecciono el primer registro por suite, tarea y episodio.
- Mezcla de renderizado regular (489 episodios) y rapido (17.011) en OOD sin equivalencia establecida.
- Rendimiento desigual por suite: Long 24,8 % y Goal 36,0 % frente a Basic 70,0 %.
- Licencia no disponible en el repositorio, lo que impide determinar restricciones de uso comercial.
- Idiomas soportados no disponibles; la instruccion de tarea es la unica entrada linguistica documentada.
- Requisitos estrictos de entorno: CUDA, BF16, FlashAttention 2, dependencias bloqueadas con `uv sync --locked` y un commit concreto del simulador HUMANO.
- Riesgo de alucinacion y sesgos: no hay informacion publicada al respecto; al ser una politica de accion, el fallo se manifiesta como acciones invalidas o trayectorias incompletas, no como texto inventado.
- Traccion nula: 0 descargas y 0 likes en el repositorio, sin rank oficial en el leaderboard.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonzhango/OpenHumaniom-HUMANO-Joint
- Repositorio HUMANO (simulador): https://github.com/Symbiosis-Robotics/HUMANO
- Commit de HUMANO requerido: https://github.com/Symbiosis-Robotics/HUMANO/tree/564d5e5a5801f59a162524949b479d732cceeeb6
- Leaderboard HUMANO Joint ID: https://symbiosis-robotics.github.io/HUMANO/benchmark.html?protocol=joint&split=id
- Leaderboard HUMANO-Plus Joint OOD: https://symbiosis-robotics.github.io/HUMANO/benchmark.html?protocol=joint&split=ood
- Dataset: Symbiosis-Robotics/HUMANO
