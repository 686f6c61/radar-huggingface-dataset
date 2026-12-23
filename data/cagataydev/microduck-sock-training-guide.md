# cagataydev/microduck-sock-training-guide

## Resumen

`cagataydev/microduck-sock-training-guide` no es un modelo de lenguaje ni una red neuronal entrenada, sino un repositorio de Hugging Face que actua como guia de entrenamiento y punto de entrada para el "MicroDuck Sock Challenge", un reto de robotica y aprendizaje por refuerzo. El autor, `cagataydev`, publica aqui un kit de entrenamiento, un ejemplo de politica (`policy.json`) y las instrucciones para entrenar, evaluar y publicar controladores numericos que compiten en un simulador MuJoCo alojado en un Hugging Face Space.

El "modelo" que se entrena es una correccion numerica acotada que se aplica sobre una politica corporal preexistente denominada Pivot. El entorno suministra un gate de vision-lenguaje congelado, dos fotogramas RGB sinteticos, realimentacion articular, una politica corporal a 50 Hz y un simulador MuJoCo a 200 Hz. La tarea consiste en que un pato recoja una tira de tela, la sostenga un segundo, la deposite y se vuelva a incorporar.

Es relevante ahora porque ilustra un patron creciente: retos de robotica evaluados de forma reproducible en Spaces publicos, con politicas declarativas en JSON (sin codigo ejecutable en el simulador) y marcadores comparativos contra una linea base. La informacion disponible no incluye parametros de red, contexto, idiomas ni licencia, por lo que esta ficha documenta la infraestructura y el procedimiento, no un modelo de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal publicada; politica de correccion numerica acotada sobre una politica corporal Pivot de 50 Hz en simulador MuJoCo a 200 Hz |
| Parametros totales | No disponible (la politica es un vector de coeficientes: 20 para `sight`, 35 para `pivot`/`tender`/`loft`, 36 para `furl`, 44 para `ease`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No aplica / no disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | JSON UTF-8 (`policy.json`, maximo 8 KiB), campo `format` = `microduck-sock-v1`, array plano `plan` de numeros finitos en [−1, 1] |

## Arquitectura y entrenamiento

El sistema no es un transformer ni un SSM. El simulador ejecuta un bucle fisico MuJoCo a 200 Hz con una politica corporal Pivot a 50 Hz, alimentada por dos fotogramas RGB sinteticos, realimentacion articular y un gate de vision-lenguaje congelado que puede rechazar peticiones mal emparejadas o de salida. La politica nunca recibe la pose objetivo real (ground truth). La entrada del participante es una correccion numerica acotada que se suma a la senal de Pivot.

Para la familia `sight`, los nueve primeros numeros forman tres filas de tres coeficientes; cada fila actua sobre una constante, un error de rango estimado y un voltaje de alimentacion estimado, y sus salidas ajustan cuello, cabeceo e inclinacion. Los seis siguientes ajustan aproximacion y cierre. Los parametros 16 y 17 sintonizan el agarre, y los parametros 18 a 20 combinan desplazamiento lateral estimado, guinada y sesgo. La numeracion empieza en uno. Otras familias (`pivot`, `tender`, `loft` con 35 coeficientes; `furl` con 36; `ease` con 44) cubren alcance, agarre y retorno tras una sujecion de Pivot; `furl` y `ease` se disparan con la decision de sujecion del simulador y ambas comparaciones reciben dos segundos extra.

El entrenamiento se realiza en el Space (sin instalacion local) o desde terminal con `train.py`, que requiere Python 3.10 o superior, solo biblioteca estandar e internet, y ejecuta en la CPU compartida del Space. Cada ronda prueba cuatro correcciones candidatas sobre los mismos tres arranques aleatorizados, conserva la mejor y actualiza la distribucion de muestreo con las dos mejores. La recompensa prioriza ciclos completos y sujeciones revisadas, premia soporte de carga y holgura, y penaliza solapamientos y violaciones de bisagra. El entrenamiento usa semillas entre 30.000.000 y 38.999.999; una ejecucion de cuatro rondas evalua 48 trayectorias de entrenamiento. El ejemplo incluido parte de 20 coeficientes a cero y no tiene correccion entrenada.

## Capacidades

- Control de un agente robotico simulado (pato) para recoger una tira de tela, sostenerla, soltarla e incorporarse.
- Correccion visual sobre una politica base congelada mediante coeficientes acotados en [−1, 1].
- Evaluacion comparativa sincronizada frente a Pivot con vistas conmutables y camara de pico.
- Entrenamiento sin instalacion en el Space y entrenamiento local reproducible por semilla.
- Exportacion de resultados en JSON (configuracion completa) y CSV (puntuaciones por ensayo).
- Publicacion de politicas como repositorios de modelo publicos de Hugging Face, puntuables en el marcador.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No admite Python arbitrario, ONNX ni politicas de marcha de otros retos dentro de esta interfaz.

## Casos de uso

- Investigacion en aprendizaje por refuerzo de bajo coste: usar el Space para comparar variantes de busqueda de politicas sobre arranques identicos y medir el efecto de cada coeficiente en el ciclo de agarre.
- Docencia en robotica: los estudiantes entrenan una correccion visual desde el navegador o con `train.py` y observan en tiempo real como cambian cuello, cabeceo e inclinacion.
- Reproducibilidad de experimentos: fijar semillas (30.000.000-38.999.999 para entrenamiento; 1015108 para la comparacion inicial) y descargar JSON/CSV para replicar resultados.
- Evaluacion comparativa de politicas: enfrentar una politica publica contra Pivot con el boton "Compare" y el cambio sincronizado de politica para aislar decisiones divididas.
- Publicacion y marcador: subir `policy.json` y la model card a un repositorio publico con la etiqueta `microduck-sock-challenge` y puntuar esa revision en el marcador en vivo.
- Analisis de fallos de agarre: inspeccionar con los botones de evento bajo la grafica el momento de agarre y liberacion, y usar "Policies disagree" en el benchmark de 128 semillas para revisar las 15 decisiones divididas.
- Integracion en pipelines de evaluacion: automatizar `python3 train.py --test policy.json --first 1260000 --count 8 --out example` para validar un archivo existente sin reentrenar.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles provienen del benchmark archivado de 128 semillas (configuracion centrada mas facil, semillas 1241000 a 1241127):

| Metrica | Pivot | Sight |
|---|---:|---:|
| Sujecion CAD superada (de 128 arranques centrados) | 120 | 115 |
| Ciclos completos | Ninguno completado | Ninguno completado |
| Decisiones divididas en el benchmark | 15 (filtro "Policies disagree") | 15 (filtro "Policies disagree") |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor advierte explicitamente de que una recompensa de entrenamiento no es un resultado de test. El marcador en vivo usa ocho arranques estandar (semillas 2700300 a 2700307) y puntua contra Pivot; esas entradas y las ejecuciones ordinarias son temporales y se reinician con el Space.

## Requisitos de hardware

- Inferencia y evaluacion: no requiere GPU; el simulador y las comparaciones corren en el Space alojado.
- Entrenamiento en el Space: CPU compartida del Space, sin instalacion local.
- Entrenamiento local: `train.py` solo necesita Python 3.10 o superior, biblioteca estandar e internet; el calculo se delega en la CPU del Space.
- VRAM estimada: no aplica (no hay pesos de red neuronal que cargar; el archivo de politica es JSON de menos de 8 KiB).
- GPU recomendadas: no disponibles / no aplica.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: navegador (Space del reto), CLI de Hugging Face para publicar (`hf repos create`, `hf upload`), y ejecucion local de `train.py`.
- Latencia y throughput: no disponibles; el simulador corre a 200 Hz y la politica corporal a 50 Hz, pero no se publican cifras de latencia ni de rendimiento por segundo.

## Comparativa con modelos similares

| Aspecto | microduck-sock-training-guide | Pivot (linea base del reto) | Otras familias del reto (`tender`, `loft`, `furl`, `ease`) |
|---|---|---|---|
| Tipo | Guia de entrenamiento y ejemplo de politica `sight` | Politica base congelada del simulador | Familias de control alternativas |
| Coeficientes | 20 (familia `sight`) | No aplica (referencia) | 35 (`tender`, `loft`), 36 (`furl`), 44 (`ease`) |
| Sujecion CAD (128 semillas centradas) | 115 | 120 | No disponible |
| Ciclos completos | Ninguno | Ninguno | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad | Publico en Hugging Face | Integrado en el Space | Interfaz documentada en la model card |

No se dispone de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier expectativa de MMLU, HumanEval o GSM8K no aplica.
- La licencia no esta declarada, por lo que el uso comercial queda sin cobertura explicita y requiere consultar al autor.
- El ejemplo incluido tiene 20 coeficientes a cero y ninguna correccion entrenada; no debe presentarse como politica funcional.
- Una recompensa alta de entrenamiento no garantiza exito en test; el autor insiste en validar con semillas nuevas.
- Una sujecion correcta puede terminar en una liberacion fallida; el exito parcial no equivale a ciclo completo.
- El gate de vision-lenguaje puede rechazar peticiones mal emparejadas o de salida, y la politica nunca ve la pose objetivo real.
- Las entradas del marcador y las ejecuciones ordinarias son temporales y se reinician con el Space; solo el benchmark de 128 semillas conserva repeticiones archivadas.
- La interfaz no admite Python arbitrario, ONNX ni politicas de marcha de otros retos.
- El archivo `policy.json` debe ser UTF-8, llamarse exactamente asi, medir menos de 8 KiB y contener numeros finitos en [−1, 1]; cualquier desviacion invalida la entrada.
- No hay datos de sesgo, alucinacion ni cobertura idiomatica porque no existe componente generativo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-training-guide
- Simulador (Space): https://cagataydev-microduck-sock-challenge.hf.space
- Kit de entrenamiento (ZIP): https://cagataydev-microduck-sock-challenge.hf.space/kit/sock-training-kit.zip
- Politica de ejemplo: https://huggingface.co/cagataydev/microduck-sock-training-guide/blob/main/policy.json
- Modo entrenamiento del Space: https://cagataydev-microduck-sock-challenge.hf.space/?open=train
- Benchmark de 128 semillas: https://cagataydev-microduck-sock-challenge.hf.space/?open=benchmark
- Repeticion de ejemplo (decision dividida a 4,12 s): https://cagataydev-microduck-sock-challenge.hf.space/?replay=1241004&policy=pivot&t=4.12&compare=1&view=lane
