# cagataydev/microduck-sock-unfold

## Resumen

Unfold es una política de control robótico publicada por cagataydev dentro del MicroDuck Sock Challenge, un entorno de simulación en MuJoCo orientado a la manipulación de tiras de tela (calcetines) con un robot MicroDuck de Pollen Robotics. No es un modelo de lenguaje: es un artefacto de inferencia para robótica que contiene un plan de control de 44 coeficientes denominado `ease`, ejecutado sobre el runtime del reto (percepción, filtro de lenguaje, controlador del cuerpo y simulador MuJoCo 3.10.0).

La política aborda la tarea de plegar o desplegar una tira de 60 mm sujetándola con el pico del robot, levantándola con el movimiento Pivot y liberándola sobre el carril. Su relevancia es acotada: sirve como referencia reproducible para comparar estrategias de agarre y liberación dentro del reto, con resultados verificables (4/8 holds verificados y 0/8 ciclos completos en el recorrido estándar).

El repositorio de Hugging Face tiene 0 GB de tamaño, 0 descargas y 0 likes, y no declara licencia ni idiomas. El artefacto es un `policy.json` descargable, no un conjunto de pesos neuronales en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plan de control de 44 coeficientes (`ease`) sobre el runtime del MicroDuck Sock Challenge; no es una red neuronal con arquitectura declarada |
| Parametros totales | 44 coeficientes de control (no se declaran pesos neuronales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card; la geometría MicroDuck de Pollen Robotics usada en los replays es CC BY-NC-SA 4.0 |
| Formato de pesos | `policy.json` (plan de control); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

Unfold no emplea una arquitectura transformer ni MoE. Es una política de control definida por un plan de 44 coeficientes que se ejecuta dentro del entorno del reto, que aporta la percepción, el filtro de lenguaje, el controlador del cuerpo y el simulador MuJoCo 3.10.0. El plan se identifica como `a79d975257b2` y la build de puntuación como `7793280ecb15`.

La model card no documenta el proceso de entrenamiento (número de tokens, dataset, RLHF/DPO) porque no aplica a este tipo de artefacto. La única información de evaluación disponible indica que, en 19 holds simulados sobre 24 arranques distintos, Unfold redujo la superposición máxima mediana de 2,916 mm a 2,528 mm respecto a Ease, sin que ninguna de las dos completara un ciclo limpio. El clip de ejemplo (semilla `2700300`) muestra un hold correcto y una liberación fallida: el punto más bajo de la tira se mantuvo al menos 50,90 mm por encima del carril durante el hold de un segundo, pero la tira alcanzó el carril antes de que las mandíbulas se desacoplaran.

## Capacidades

- Control de manipulación de una tira de tela de 60 mm con el pico del MicroDuck en simulación MuJoCo.
- Secuencia de agarre, elevación con Pivot y liberación sobre el carril.
- Ejecución reproducible por semilla (por ejemplo, `2700300`) para comparación entre políticas.
- Integración en el Hub de políticas del reto como política B frente a Pivot como política A.
- Evaluación automática con criterios de hold verificado (30 mm de holgura durante un segundo, contacto opuesto de mandíbulas, soporte de carga y revisión de contacto de 67 mallas).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Comparación de políticas de agarre en el reto: Unfold se selecciona como política B frente a Pivot como política A para medir superposición máxima y tasa de holds verificados en el mismo conjunto de semillas.
- Reproducción de fallos de liberación: la semilla `2700300` permite reproducir el caso de hold correcto con liberación fallida y analizar por qué la tira toca el carril antes de abrir el pico.
- Ajuste de parámetros de control: el plan `ease` de 44 coeficientes puede modificarse siguiendo la guía de entrenamiento del reto para probar variantes de la secuencia Pivot-elevación-liberación.
- Evaluación de criterios de hold verificado: sirve para validar el pipeline de puntuación (holgura de 30 mm, contacto de mandíbulas, revisión de 67 mallas) con un caso conocido.
- Docencia en robótica de manipulación: el replay interactivo y el MP4 permiten ilustrar el compromiso entre precisión de agarre y timing de liberación en un entorno simulado reproducible.
- Benchmark interno de políticas del reto: los resultados por semilla (`results.json`) permiten construir una tabla comparativa entre las cinco políticas de la colección.

## Benchmarks y rendimiento

| Metrica | Unfold | Ease | Notas |
|---|---|---|---|
| Holds verificados (recorrido estándar) | 4/8 | no disponible | Criterio: 30 mm de holgura 1 s, contacto opuesto, soporte de carga, 67 mallas |
| Ciclos completos (recorrido estándar) | 0/8 | no disponible | Requiere liberación limpia y retorno erguido |
| Superposición máxima mediana (19 holds, 24 arranques) | 2,528 mm | 2,916 mm | Reducción de 0,388 mm |
| Holgura mínima en semilla `2700300` | 50,90 mm | no disponible | Hold de un segundo; liberación fallida |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No requiere VRAM: el artefacto es un `policy.json` de 44 coeficientes, no un modelo neuronal.
- Requiere el runtime del MicroDuck Sock Challenge y MuJoCo 3.10.0 para ejecutarse.
- La ejecución puede hacerse en CPU; no se especifican GPU recomendadas.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- El despliegue previsto es el Hub de políticas del reto en Hugging Face Spaces o la ejecución local del simulador MuJoCo.
- No se declaran latencia ni throughput; el replay se reproduce a media velocidad para mostrar agarre y liberación.

## Comparativa con modelos similares

| Politica | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Unfold (`cagataydev/microduck-sock-unfold`) | Plan de control `ease` | 44 coeficientes | no aplica | 4/8 holds, 0/8 ciclos; 2,528 mm de superposición mediana | no disponible | Hugging Face, 0 descargas |
| Ease | Plan de control | no disponible | no aplica | 2,916 mm de superposición mediana; 0 ciclos completos | no disponible | Colección del reto |
| Pivot | Plan de control | no disponible | no aplica | no disponible | no disponible | Colección del reto; usado como política A en la comparación |

La colección del reto incluye cinco políticas en total; la model card solo detalla la comparación con Ease y el uso de Pivot como política A.

## Limitaciones y advertencias

- Solo se ha evaluado en simulación MuJoCo; calcetines sueltos y hardware físico no han sido probados.
- Ningún ciclo completo se completó en el recorrido estándar (0/8); la liberación es el punto débil documentado.
- El contacto con la carcasa inferior de la cabeza y el movimiento excesivo de la bisagra invalidan el ciclo.
- La licencia del artefacto no está declarada; la geometría MicroDuck de Pollen Robotics usada en replays y póster es CC BY-NC-SA 4.0, lo que restringe el uso comercial de esos materiales.
- El artefacto depende del runtime del reto y de MuJoCo 3.10.0; no es portable a otros entornos sin adaptación.
- No hay información sobre sesgos, alucinación ni multilingüismo porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-unfold
- Replay MP4: https://huggingface.co/cagataydev/microduck-sock-unfold/resolve/main/replay.mp4
- Poster: https://huggingface.co/cagataydev/microduck-sock-unfold/resolve/main/poster.jpg
- Policy JSON: https://huggingface.co/cagataydev/microduck-sock-unfold/resolve/main/policy.json?download=true
- Resultados de las ocho pruebas: https://huggingface.co/cagataydev/microduck-sock-unfold/resolve/main/results.json
- Space del reto: https://cagataydev-microduck-sock-challenge.hf.space/?open=hub
- Replays interactivos: https://cagataydev-microduck-sock-challenge.hf.space/?open=board
- Colección de las cinco políticas: https://huggingface.co/collections/cagataydev/microduck-sock-challenge-6b2b565dfb25a7f13583f4fe
- Guía de entrenamiento: https://huggingface.co/cagataydev/microduck-sock-training-guide
- MicroDuck RL de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- MicroDuck Objects: https://cagataycali.github.io/microduck-objects/
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
