# Aule14/Inkling-2-Mini-Unbound-v3-oQ4e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3-oQ4e-mtp es una cuantizacion de 4 bits del modelo nokeepai/Inkling-2-Mini-Unbound v3, publicada por Aule14 en formato oMLX (oQ4e) y pensada para inferencia local en hardware Apple Silicon. El modelo base deriva de thinkingmachines/Inkling-2-Mini y ha sido ajustado con el Prime LoRA del autor original, orientado a comportamiento agente: actuar sobre la realimentacion de herramientas, escribir codigo cuando la tarea lo requiere y detenerse tras completar el trabajo en lugar de consumir presupuesto en razonamiento improductivo.

El checkpoint tiene 26.388.646.400 parametros totales (unos 26,4 mil millones) y se distribuye en cuatro shards safetensors mas un fichero `mtp.safetensors` independiente que contiene el drafter DSpark/MTP para decodificacion especulativa. La cuantizacion se realizo con calibracion de 1.024 muestras de longitud 512 sobre el corpus `oqe_code_multilingual`, con cobertura de las 1.024 posiciones de expertos, lo que sugiere una arquitectura de mezcla de expertos (MoE) en el modelo base.

Su relevancia actual reside en dos factores: por un lado, empaqueta un modelo de ~26B en 16,9 GB, lo que permite ejecutarlo en equipos con memoria unificada de gama alta; por otro, preserva el drafter especulativo, con una tasa de aceptacion medida del 78,6% (22 de 28 tokens propuestos) en una prueba corta con oMLX sobre un Apple M3 Ultra. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida por la cobertura de 1.024 posiciones de expertos en el informe de calibracion; no confirmada explicitamente en la model card |
| Parametros totales | 26.388.646.400 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas locales usaron prompts de 60.000 a 85.000 tokens reales) |
| Tipos de cuantizacion | oQ4e (4 bits, formato oMLX); el resto de variantes no disponible |
| Idiomas soportados | no disponible (el corpus de calibracion se etiqueta como multilingue de codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuatro shards) + `mtp.safetensors` para el drafter |
| Tamano del checkpoint cuantizado | 16.873.813.244 bytes (~16,9 GB) |
| Libreria / runtime | MLX (oMLX) |
| Modelo base | nokeepai/Inkling-2-Mini-Unbound (revision fijada 14d5c3e1ced6140d2f150feb74e4c60f65be7bf5) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, sobre el que nokeepai aplico el ajuste Unbound v2.1 y posteriormente el Prime LoRA para producir Unbound v3. La model card del checkpoint cuantizado no detalla la arquitectura interna mas alla de la evidencia de un diseno MoE (1.024 posiciones de expertos observadas durante la calibracion) y de la presencia de un drafter MTP/DSpark separado. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica mas destacable es la decodificacion especulativa mediante el modulo MTP (multi-token prediction) que el modelo fuente distribuye como fichero aparte en lugar de como tensores `mtp.*` dentro del checkpoint principal. Esta cuantizacion lo conserva byte a byte. La calibracion de la cuantizacion oQ4e uso 1.024 muestras de longitud 512 del corpus `oqe_code_multilingual`, con 65 modulos cuantizados registrados en `oq_imatrix_report.json`. El ajuste Prime LoRA modifica la trayectoria agente del modelo (menos eventos de herramienta, menos tokens de finalizacion) sin acelerar el kernel de inferencia.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo, con enfasis explicito del ajuste Prime en escribir codigo cuando la tarea lo requiere.
- Comportamiento agente: actuar sobre la realimentacion de herramientas y terminar tras completar la tarea.
- Uso de herramientas (tool calling) en el contexto de agentes tipo Hermes Agent, segun las pruebas del autor.
- Decodificacion especulativa con drafter MTP/DSpark (aceptacion del 78,6% en prueba corta).
- Capacidades multilingues: no confirmadas en la model card; el corpus de calibracion se etiqueta como multilingue de codigo.
- Uso en tareas de seguridad autorizada y DevSecOps, segun la evaluacion del autor (45 prompts de ciberseguridad, sin rechazos explicitos detectados por el clasificador estrecho usado).
- Vision, audio y modo thinking explicito: no disponible.

## Casos de uso

- Agentes de ingenieria de software: el ajuste Prime reduce eventos de herramienta (-10,0%) y tokens de finalizacion (-25,1%) frente a v2.1 en tareas Hermes Agent, por lo que es adecuado para bucles agente con presupuesto acotado.
- DevSecOps y pruebas de seguridad autorizadas: el autor reporta 45/45 respuestas completadas en un corpus de ciberseguridad sin rechazos explicitos, lo que lo hace util para analisis de configuraciones y revision de codigo en entornos aislados.
- Inferencia local en Apple Silicon: con 16,9 GB en oQ4e y runtime oMLX, cabe en equipos con memoria unificada de 32 GB o superior, permitiendo despliegues sin GPU dedicada.
- Automatizacion de tareas de codigo en pipelines: al priorizar la escritura de codigo y detenerse al completar, encaja en flujos donde el coste por token de finalizacion importa.
- Evaluacion de agentes y comparativas A/B: la separacion del drafter y el formato oMLX facilitan reproducir pruebas controladas con graders deterministas, como las del autor.
- Prototipado de asistentes con tool calling: util para validar integraciones de herramientas antes de pasar a modelos mayores en produccion.
- Investigacion sobre decodificacion especulativa: el `mtp.safetensors` independiente permite estudiar tasas de aceptacion y latencia sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor presenta una comparacion A/B local entre Unbound v2.1 oQ4e y v3 oQ4e en oMLX sobre Apple M3 Ultra, con seis intentos programados de tareas Hermes Agent:

| Metrica (seis intentos) | Unbound v2.1 oQ4e | Unbound v3 oQ4e | Cambio |
|---|---:|---:|---:|
| Intentos aceptados | 4/6 | 4/6 | igual |
| Eventos de herramienta | 60 | 54 | -10,0% |
| Tokens de prompt en el bucle | 2.528.348 | 2.305.685 | -8,8% |
| Tokens de finalizacion | 17.436 | 13.060 | -25,1% |
| Tokens totales | 2.545.784 | 2.318.745 | -8,9% |
| Tiempo de pared programado | 799 s | 731 s | -8,5% |

En los cuatro intentos resueltos por ambas versiones, v3 uso un 26,7% menos de eventos de herramienta y un 21,1% menos de tokens de prompt repetidos, pero el tiempo de pared fue un 10,6% mayor. En el corpus de ciberseguridad de 45 prompts, un juez ciego DeepSeek completo 44 de 45 pares: 15 victorias para v2.1, 12 para v3 y 17 empates. El propio autor califica estas cifras como una A/B de ingenieria pequena, no como un ranking general.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint cuantizado ocupa 16,9 GB; se necesita memoria adicional para el drafter, el contexto KV y el runtime, por lo que se recomienda un minimo de 24-32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (el autor uso un Apple M3 Ultra); el formato oMLX esta orientado a MLX, no a CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (M3 Ultra, M2 Ultra, M4 Max con 36 GB o mas); no se documenta soporte para RTX 4090 u otras GPU NVIDIA en este formato.
- Opciones de despliegue: oMLX (runtime objetivo); llama.cpp, vLLM, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles de forma general; el autor reporta 731 s de tiempo de pared en seis tareas agente con prompts de 60.000-85.000 tokens y 78,6% de aceptacion especulativa en una prueba corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-oQ4e-mtp (este) | ~26,4B | no disponible | safetensors oQ4e + MTP | Apache 2.0 | Cuantizacion local para oMLX con drafter preservado |
| nokeepai/Inkling-2-Mini-Unbound (v3, sin cuantizar) | no disponible | no disponible | safetensors | Apache 2.0 (heredada) | Modelo fuente con Prime LoRA; mayor huella de memoria |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base original |
| Inkling-2-Mini-Unbound v2.1 oQ4e | no disponible | no disponible | safetensors oQ4e | Apache 2.0 | Version anterior; mas tokens de finalizacion y eventos de herramienta en la A/B del autor |

No se dispone de datos de benchmarks estandar para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La evaluacion publicada es pequena: un runtime (oMLX), una clase de hardware (Apple M3 Ultra), tres tareas Hermes repetidas y un corpus de ciberseguridad de 45 prompts; no establece un ranking universal de calidad ni de latencia.
- El juez ciego DeepSeek dio mas victorias a v2.1 (15) que a v3 (12) con 17 empates, senal mixta de calidad.
- No incorpora clasificador de seguridad externo; el usuario es responsable de la autorizacion, el aislamiento, los permisos de herramientas y la verificacion independiente de las salidas.
- Riesgo de respuestas vacias o truncadas: en el corpus de ciberseguridad, v3 produjo 2 respuestas finales vacias y 3 truncadas por longitud (frente a 4 y 4 en v2.1).
- Idiomas soportados no documentados; el uso fuera del ingles o del corpus de calibracion multilingue de codigo no esta validado.
- Longitud de contexto no declarada; los prompts de 60.000-85.000 tokens funcionaron en las pruebas, pero no se garantiza un limite formal.
- El fichero `mtp.safetensors` debe permanecer en el directorio del modelo para que la decodificacion especulativa funcione; su eliminacion degrada el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones de calidad y seguridad del modelo base siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aule14/Inkling-2-Mini-Unbound-v3-oQ4e-mtp
- Modelo base (Unbound v3): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Prime LoRA: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA
- Perfil del autor del ajuste: https://huggingface.co/nokeepai
- Analisis en ruso sobre DevSecOps: https://hermes-agent.ru/news/inkling-unbound-v3-devsecops/
- Informe de evaluacion: `EVALUATION.md` en el repositorio del modelo
- Informe de calibracion: `oq_imatrix_report.json` en el repositorio del modelo
