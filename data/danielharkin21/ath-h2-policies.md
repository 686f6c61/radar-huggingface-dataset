# danielharkin21/ath-h2-policies

## Resumen

ATH H2 policies es una coleccion de politicas de control entrenadas mediante aprendizaje por refuerzo para un robot humanoide Unitree H2 que aprende a jugar al tenis en el simulador MuJoCo. El autor, danielharkin21, publica los pesos en formato ONNX junto con ficheros de especificacion (`spec.json`) y metadatos de validacion (`metadata.json`), de modo que las politicas pueden desplegarse directamente en entornos de simulacion sin necesidad de reconstruir el codigo de entrenamiento.

El repositorio no contiene un modelo de lenguaje ni una red neuronal generativa, sino artefactos de control motor: el entrenamiento se realizo en Kaggle usando MJX en precision float32 con el algoritmo PPO de la libreria brax, y cada politica se verifica despues en un "oraculo" MuJoCo en CPU con precision float64. Esta separacion entre entrenamiento rapido en GPU y validacion estricta en doble precision es la aportacion metodologica mas interesante del proyecto.

La relevancia actual radica en que el control de humanoides con RL esta pasando de demos academicas a pipelines reproducibles con artefactos exportables. El repo ocupa 57,3 GB, lo que sugiere que incluye checkpoints intermedios, trayectorias o datos de evaluacion ademas de las politicas finales. La licencia MIT facilita su reutilizacion, aunque el alcance practico es acotado: es material de investigacion en robotica, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de RL (red neuronal para control motor) exportada a ONNX; no se detalla la topologia interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (los artefactos publicados son ONNX en float32) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`policy.onnx`), con `spec.json` y `metadata.json` |

## Arquitectura y entrenamiento

El entrenamiento se realizo con MJX (la implementacion en JAX de MuJoCo) en precision float32 sobre Kaggle, empleando PPO de brax como algoritmo de optimizacion. El entorno simula a un humanoide Unitree H2 ejecutando una tarea de tenis. No se especifica en la informacion disponible el numero de parametros de la red, el tamano del dataset de entrenamiento (en RL no aplica el concepto de tokens) ni el numero de pasos de simulacion consumidos.

La innovacion metodologica declarada es el doble canal de validacion: las politicas se entrenan en float32 acelerado por GPU, pero solo se consideran validadas si superan un "oraculo" MuJoCo en CPU con precision float64. El autor es explicito al respecto en los metadatos: la politica `stand/v3/` se publica solo a efectos de visualizacion porque falla el oraculo float64 (cae en menos de 3 segundos bajo empujes). Esta distincion entre politicas visualmente plausibles y politicas robustas numericamente es un caveat importante para cualquiera que quiera reutilizar los artefactos.

El repositorio se organiza en `index.json` (indice con la politica recomendada), `best/` (la politica que muestra el sitio ATH, con `policy.onnx`, `spec.json` y `metadata.json`), y directorios `ball-contact/latest/` y `ball-contact/best/` que el kernel de entrenamiento escribe tras cada evaluacion.

## Capacidades

- Control motor de un humanoide Unitree H2 en simulacion MuJoCo para una tarea de tenis.
- Ejecucion de politicas exportadas en ONNX, lo que permite inferencia fuera del stack de entrenamiento (por ejemplo, con ONNX Runtime).
- Layout de observaciones y acciones documentado en `spec.json`, lo que facilita la integracion con otros simuladores o pipelines.
- Validacion reproducible mediante oraculo float64 en CPU.
- Tarea de "ball contact" con artefactos actualizados tras cada evaluacion.
- Politica de mantenerse de pie (`stand/v3/`) disponible, aunque marcada como no validada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en control de humanoides: usar `best/policy.onnx` como linea base para comparar nuevos algoritmos de RL en tareas de tenis o contacto con objetos, aprovechando que el layout de observaciones esta documentado en `spec.json`.
- Reproduccion de experimentos: el pipeline MJX float32 mas oraculo float64 sirve como plantilla metodologica para validar politicas de robotica antes de publicarlas.
- Simulacion de contacto con pelota: los directorios `ball-contact/` permiten estudiar el comportamiento de la politica en el instante de impacto, un caso habitualmente problematico en control de humanoides.
- Evaluacion de robustez: el fallo documentado de `stand/v3/` bajo empujes en float64 ofrece un caso de estudio concreto sobre la brecha entre precision de entrenamiento y de despliegue.
- Integracion en entornos ONNX: al estar en formato ONNX, la politica puede cargarse en ONNX Runtime y ejecutarse en un bucle de simulacion propio sin depender de JAX ni brax.
- Docencia en robotica: el repositorio, con licencia MIT y artefactos separados por estado de validacion, es material util para explicar el ciclo entrenamiento-validacion en RL aplicado a robots.
- Benchmarking de simuladores: comparar el comportamiento de la misma politica en MJX float32 y en MuJoCo CPU float64 permite cuantificar el impacto de la precision numerica en el control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento presentes son cualitativos: la politica `stand/v3/` cae en menos de 3 segundos bajo empujes en el oraculo float64, y el autor indica que las politicas de `best/` y `ball-contact/` son las que superan dicha validacion, sin cifras de recompensa, tasa de exito ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una politica de control en ONNX, la huella de inferencia es previsiblemente pequena, pero el tamano del modelo no se documenta.
- GPU recomendadas: no disponible. El entrenamiento se realizo en Kaggle (GPU no especificada) con MJX; la validacion se ejecuta en CPU con MuJoCo float64.
- Cabe en GPU de consumo: probablemente si, dado que se trata de una politica de control y no de un modelo de lenguaje, pero no hay datos que lo confirmen.
- Opciones de despliegue: ONNX Runtime para la politica exportada; MuJoCo (CPU, float64) para el oraculo de validacion; MJX/brax para reproducir el entrenamiento.
- Latencia y throughput: no disponible.
- Espacio en disco: el repositorio ocupa 57,3 GB, por lo que conviene descargar solo los subdirectorios necesarios (`best/`, `ball-contact/`) en lugar del repo completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATH H2 policies (danielharkin21) | Politica RL para humanoide en MuJoCo | no disponible | no aplica | MIT | Hugging Face, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde a prompts y no admite tool calling. Cualquier uso en ese sentido es un error de categoria.
- La politica `stand/v3/` no supera el oraculo float64 y cae en menos de 3 segundos bajo empujes; solo debe usarse para visualizacion.
- La validacion se limita a la simulacion: no hay evidencia de transferencia a un robot Unitree H2 fisico.
- El rendimiento depende de la precision numerica; el propio autor distingue entre resultados en float32 (entrenamiento) y float64 (validacion), lo que implica riesgo de degradacion al cambiar de entorno.
- El repositorio de 57,3 GB incluye artefactos de entrenamiento que pueden no ser necesarios; descargarlo completo consume recursos considerables.
- No se documentan sesgos (no aplica en el sentido habitual), pero si existe el riesgo de sobreajuste al simulador concreto y a la tarea de tenis.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y de validacion en hardware real desaconseja cualquier despliegue en produccion sin evaluacion adicional.
- No hay informacion sobre los parametros de la red ni sobre el numero de pasos de entrenamiento, lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danielharkin21/ath-h2-policies
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este modelo.
