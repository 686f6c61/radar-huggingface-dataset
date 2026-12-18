# KyrieDai/smolvla-so100-bushing-procon-20261218

## Resumen

`KyrieDai/smolvla-so100-bushing-procon-20261218` es un archivo de politicas de robotica basadas en SmolVLA, un modelo de vision-lenguaje-accion (VLA) orientado a control de robots manipuladores. Lo publica el usuario KyrieDai y contiene seis politicas entrenadas por imitacion para una tarea concreta sobre un brazo SO-100: agarrar una pieza cilindrica de goma con dos rebordes circulares ("rubber bushing"). Todas parten del modelo base `lerobot/smolvla_base` y se han ajustado con el framework LeRobot usando el dataset `KyrieDai/so100_bushing_50` (50 demostraciones) mas rollouts de exito y fracaso.

El interes del repositorio es metodologico: compara tres variantes de entrenamiento (Filtered-BC, ProCon y ProCon A) y varios checkpoints (20.000, 26.000 y 28.000 actualizaciones) para estudiar como el reponderado de acciones a partir de rollouts fallidos afecta al aprendizaje por imitacion. No es un modelo de proposito general, sino un artefacto de investigacion reproducible para evaluar politicas VLA en un entorno real de bajo coste.

El repo ocupa 5,4 GB e incluye pesos en safetensors, configuracion de politica, procesadores de observacion y accion con sus tensores de normalizacion, y la configuracion de entrenamiento. No se declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion, transformer multimodal con cabeza de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como texto; el model card no declara cobertura linguistica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (via LeRobot) |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | KyrieDai/so100_bushing_50 |
| Entradas | vistas top y wrist (dos camaras) |
| Chunk length | 50 |
| Pasos de accion configurados | 10 |
| Tamano del repo | 5,4 GB |
| Checkpoints incluidos | 6 politicas (Filtered-BC 20k; ProCon 20k/26k/28k; ProCon A 20k/26k) |

## Arquitectura y entrenamiento

SmolVLA es una politica de vision-lenguaje-accion que combina un codificador visual, un modelo de lenguaje pequeno y un decodificador de acciones que genera "chunks" de acciones (aqui de longitud 50, con 10 pasos de accion configurados). El modelo recibe dos vistas de camara (top y wrist) y una instruccion textual de tarea, y produce comandos de accion para el brazo SO-100. Los detalles exactos de capas, dimensiones y parametros del backbone no se especifican en el model card.

El entrenamiento es de imitacion supervisada con tres variantes. Filtered-BC usa 50 demostraciones y 71 rollouts exitosos con pesos de accion uniformes. ProCon anade 48 rollouts fallidos: la fase P1 pondera demostraciones y rollouts exitosos, y la fase P2 suprime acciones riesgosas en los rollouts fallidos; cuando todas las acciones validas de un chunk fallido tienen peso cero, se sustituye por un chunk de demostracion. ProCon A usa el mismo pool de rollouts e impone un peso minimo final de 0,25 a las acciones de demostracion manteniendo su peso medio. Se excluyo un rollout que termino en parada de proteccion. El entrenamiento se ejecuto con dos GPU y batch de 32 por GPU; el presupuesto planificado era de 28.000 actualizaciones (ProCon A solo llega a 26.000 en este archivo).

## Capacidades

- Generacion de acciones de robot (politica de control) para la tarea de agarre de una pieza cilindrica de goma sobre SO-100.
- Percepcion multimodal: procesa dos vistas de camara (top y wrist) junto con una instruccion textual.
- Aprendizaje por imitacion con reponderado de acciones (variantes Filtered-BC, ProCon y ProCon A).
- Salida en chunks de acciones (chunk length 50, 10 pasos configurados).
- Evaluacion comparativa entre checkpoints a igual numero de actualizaciones (20.000).
- No es un modelo de chat ni de generacion de texto; no se declaran capacidades de tool calling, agentes, vision general, audio ni razonamiento multi-paso.

## Casos de uso

- Investigacion en aprendizaje por imitacion: comparar Filtered-BC frente a ProCon y ProCon A a 20.000 actualizaciones para medir el efecto del reponderado de acciones a partir de rollouts fallidos en una tarea real.
- Reproduccion de experimentos de robotica de bajo coste: el brazo SO-100 y el dataset de 50 demostraciones permiten replicar el pipeline completo con LeRobot en laboratorios con presupuesto reducido.
- Evaluacion de politicas VLA en tareas de agarre: usar los checkpoints de 20.000, 26.000 y 28.000 para estudiar la curva de rendimiento frente al numero de actualizaciones.
- Estudio de seguridad en politicas de imitacion: analizar como ProCon suprime acciones riesgosas en rollouts fallidos y como ProCon A evita que las demostraciones pierdan peso.
- Integracion en pipelines de LeRobot: descargar un unico directorio `pretrained_model` con `snapshot_download` y `allow_patterns` para cargar la politica junto con sus procesadores y tensores de normalizacion.
- Docencia y formacion en robotica: ilustrar el ciclo completo de recogida de datos, entrenamiento, versionado de checkpoints y verificacion de integridad con SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card indica explicitamente que no implica ninguna clasificacion por exito en robot real ("No ranking by real-robot success is implied").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el model card; el repo pesa 5,4 GB y contiene seis politicas, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible. El entrenamiento se realizo con dos GPU y batch de 32 por GPU, sin especificar modelo.
- Cabe en GPU de consumo: no confirmado; al tratarse de SmolVLA (modelo pequeno de VLA) es plausible en GPU de consumo con VRAM suficiente, pero no hay datos publicados.
- Opciones de despliegue: LeRobot (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KyrieDai/smolvla-so100-bushing-procon-20261218 | Politica VLA (SO-100) | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| KyrieDai/smolvla-so100-bushing-50-20261216 | Politica VLA baseline (solo demostraciones) | no disponible | no disponible | no disponible | Hugging Face, archivado por el mismo autor |
| lerobot/smolvla_base | Modelo base VLA | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al entrenarse con 50 demostraciones y 71 rollouts exitosos de un unico operador y entorno, la politica estara fuertemente sesgada hacia esas condiciones.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de acciones erroneas fuera de la distribucion de entrenamiento; el model card menciona un rollout que termino en parada de proteccion, excluido de todos los entrenamientos.
- Limitaciones de contexto o idioma: no disponibles; la politica esta especializada en una unica tarea (agarre de la pieza de goma) y no generaliza a otras tareas sin reentrenamiento.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para produccion: el archivo incluye seis politicas y no indica cual es la mejor; el directorio registra el paso real del checkpoint mientras que `steps` en `train_config.json` es el presupuesto planificado; ProCon A solo llega a 26.000 de 28.000 actualizaciones; los estados del optimizador no se incluyen; la ruta home del host de entrenamiento se sustituyo por `~` en el JSON exportado.
- Verificacion de integridad: se recomienda comprobar los ficheros con `SHA256SUMS` (42 ficheros de politica) antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KyrieDai/smolvla-so100-bushing-procon-20261218
- Dataset de demostraciones: https://huggingface.co/datasets/KyrieDai/so100_bushing_50
- Baseline solo con demostraciones: https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Checksums SHA-256: https://huggingface.co/KyrieDai/smolvla-so100-bushing-procon-20261218/blob/main/SHA256SUMS
