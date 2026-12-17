# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e es una cuantizacion en formato MLX (oQ4e, 4 bits) realizada por el usuario fritskarl sobre el modelo Thinking Machines Inkling-2-Mini, un modelo MoE de 26B parametros con arquitectura de bucle (looped transformer) orientado a tareas de agente y codigo. El checkpoint apila tres modificaciones publicadas por terceros: Unbound v3 (elimina rechazos y anade el complemento Prime para reducir deliberacion), Fast (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento) y un LoRA de pi (entrenado por RL como modelo detras del agente de codigo pi, con menos llamadas a herramientas).

El resultado es un modelo de 16 GB con vision, disenado para ejecutarse en Apple Silicon mediante MLX y Splash con el drafter DFlash2, alcanzando 58 tok/s en un MacBook Pro M3 Max. Su relevancia practica radica en que es una de las variantes con menos bucles de llamadas a herramientas en pruebas de agente reales, aunque el propio autor advierte que esta version esta superseded por una build final con el adaptador pi definitivo.

Es un modelo sin censura (uncensored) y con licencia Apache 2.0. El autor recomienda migrar a Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e, que usa el adaptador pi final y completa las mismas tareas en 2,4-2,7 minutos frente a 3,3-3,7 minutos de esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura de bucle (inkling2_loop), transformer con atencion y expertos |
| Parametros totales | 26B (segun el modelo base Inkling-2-Mini de 26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la variante GGUF IQ3_M soporta 64K en RTX 5060 Ti) |
| Tipos de cuantizacion | oQ4e (4 bits, MLX); variante IQ3_M en GGUF disponible aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Thinking Machines Inkling-2-Mini, un MoE de 26B parametros con arquitectura de bucle (looped transformer), en la que el bloque se aplica repetidamente. Sobre el se aplican tres modificaciones: Unbound v3 de nokeepai, que actua sobre atencion y expertos para eliminar rechazos y anadir el complemento Prime que hace que el modelo deje de deliberar y actue; Fast de Lucebox, que actua unicamente sobre `attn.wo_ud` para producir razonamiento conciso con aproximadamente la mitad de tokens de pensamiento; y el LoRA pi de harness-hub, entrenado por RL sobre las proyecciones q/k/v/o de atencion para reducir llamadas a herramientas. Posteriormente fritskarl cuantiza el conjunto con oMLX en formato oQ4e.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion destacable es la combinacion de las tres modificaciones en un unico checkpoint y el uso de decodificacion especulativa con el drafter DFlash2 a traves de Splash, que permite alcanzar 58 tok/s en hardware Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (thinking off / high).
- Generacion de codigo y resolucion de tareas de programacion (HumanEval 38/40 en M3 Max con Splash).
- Capacidades de vision (pipeline image-text-to-text).
- Soporte de tool calling y function calling, optimizado por el LoRA pi para reducir llamadas redundantes.
- Uso como agente de codigo multi-paso dentro del agente pi, con manejo de proyectos en curso y ficheros de estado (NOTES.md).
- Uso de navegador dentro de entornos de agente (probado en Orca).
- Modelo sin censura: elimina rechazos y sigue instrucciones potencialmente daninas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo local en Apple Silicon: el modelo puede ejecutarse con MLX y Splash en un MacBook Pro M3 Max a 58 tok/s, gestionando sesiones de agente de varios turnos sobre un proyecto de codigo con ficheros de estado, sin bucles de llamadas a herramientas.
- Automatizacion de tareas de mantenimiento de proyectos: en las pruebas del autor, el modelo retomo un proyecto Python + Pillow a medio terminar, resolvio rotacion EXIF, un crash de transparencia PNG, miniaturas deformadas, watermark y escapes HTML, y construyo el sitio para verificarlo en el navegador.
- Pipelines de CI/CD con tool calling: el LoRA pi reduce el numero de llamadas a herramientas para obtener el mismo resultado, lo que abarata la ejecucion de agentes en entornos automatizados.
- Desarrollo asistido con vision: al aceptar entrada image-text-to-text, puede analizar capturas o imagenes junto con el codigo para depurar interfaces o documentar cambios.
- Evaluacion de agentes y benchmarking local: el autor lo usa con un subconjunto de 40 problemas de HumanEval y una prueba de bucle de agente reproducible, util para comparar variantes de cuantizacion en hardware consumer.
- Despliegue en GPU NVIDIA de 16 GB: la variante IQ3_M GGUF del mismo modelo cabe en una RTX 5060 Ti con 64K de contexto a 61 tok/s, para entornos llama.cpp o LM Studio.
- Prototipado de agentes sin restricciones de contenido: en escenarios de investigacion donde se requiere un modelo que no rechace peticiones, con la responsabilidad de filtrado por parte de la aplicacion.

## Benchmarks y rendimiento

| Prueba | Resultado | Entorno |
|---|---|---|
| HumanEval (subconjunto de 40 problemas) | 38/40 | MacBook Pro M3 Max con Splash |
| HumanEval (subconjunto de 40 problemas) | 37/40 | RTX 5060 Ti, IQ3_M GGUF, 64K contexto |
| Throughput | 58 tok/s | M3 Max, oMLX + Splash + DFlash2 |
| Throughput | 62,6 tok/s | M3 Max con Splash (variante IQ3_M) |
| Throughput | 61 tok/s | RTX 5060 Ti (variante IQ3_M) |

Prueba de agente en pi dentro de Orca (proyecto Python + Pillow a medio terminar):

| Modelo | Ejecuciones | Bucles (racha identica mas larga) | Llamadas a herramientas (media) | Tiempo medio |
|---|---:|---|---:|---:|
| Unbound v2.1 + Fast + Anti-Overthinking | 2 | 286 llamadas identicas (detenido a los 24 min) | no disponible | no disponible |
| Unbound v2.1 + Fast | 2 | ninguno | 37 | 4,8 min |
| Unbound v2.1 + Fast + pi LoRA | 2 | ninguno | 40 | 2,8 min |
| Unbound v3 | 4 | ninguno | 65 | 6,4 min |
| Unbound v3 + pi LoRA | 8 | ninguno | 51 | 5,1 min |
| Unbound v3 + Fast + pi LoRA (esta build) | 8 | ninguno | 38 | 3,9 min (3,2 con thinking high) |

En 6 de 8 ejecuciones de esta build se obtuvieron 10/10 en las pruebas originales; en las otras dos se detuvo correctamente para preguntar por la foto inexistente, con 7/10 esperado.

## Requisitos de hardware

- VRAM estimada: 16 GB para la cuantizacion oQ4e en MLX (tamano del repo 16,9 GB); 12 GiB para la variante IQ3_M GGUF.
- GPU recomendadas: Apple Silicon (MacBook Pro M3 Max probado); NVIDIA RTX 5060 Ti de 16 GB para la variante GGUF.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con la cuantizacion IQ3_M (64K de contexto completo en GPU en RTX 5060 Ti).
- Opciones de despliegue: oMLX con Splash y drafter DFlash2 (Apple Silicon); llama.cpp y LM Studio para la variante GGUF; la libreria del repo es mlx.
- Latencia y throughput: 58 tok/s en M3 Max con oMLX + Splash + DFlash2; 62,6 tok/s en M3 Max con Splash; 61 tok/s en RTX 5060 Ti con IQ3_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e (esta build) | 26B MoE | no disponible | 38/40 HumanEval; 3,9 min medios en prueba de agente | apache-2.0 | HF, MLX |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e | 26B MoE | no disponible | 2,4-2,7 min en la misma prueba de agente, sin bucles | apache-2.0 | HF, MLX |
| Inkling-2-Mini-Unbound-v3 + pi LoRA | 26B MoE | no disponible | 51 llamadas medias, 5,1 min | apache-2.0 | HF |
| Inkling-2-Mini-Unbound-v3 (sin Fast ni pi) | 26B MoE | no disponible | 65 llamadas medias, 6,4 min | apache-2.0 | HF |
| Inkling-2-Mini-Unbound-v2.1 + Fast + Anti-Overthinking | 26B MoE | no disponible | 286 llamadas identicas en bucle | apache-2.0 | HF |

## Limitaciones y advertencias

- Version superseded: el autor recomienda usar Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e, con el adaptador pi final entrenado a esfuerzo de razonamiento high; esta build usa el adaptador preview.
- Modelo sin censura: Unbound elimina rechazos y sigue instrucciones daninas; la responsabilidad del filtrado recae en la aplicacion.
- Pruebas limitadas: un solo Mac, un proyecto de agente pequeno ejecutado 8 veces y un subconjunto de 40 problemas de HumanEval.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; en la prueba de agente el modelo gestiono correctamente una imagen inexistente, pero no hay datos sistematicos.
- Idiomas soportados no disponibles; no hay garantia de rendimiento multilingue.
- Contexto maximo no especificado para la version MLX; la variante GGUF IQ3_M soporta 64K.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores de terceros pueden tener condiciones adicionales no detalladas en la informacion disponible.
- La cuantizacion oQ4e es especifica de MLX; para otros entornos hay que usar la variante GGUF IQ3_M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Build recomendada (final): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Variante GGUF IQ3_M: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Unbound v3: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Fast (LuceLoop-26B-Fast-GGUF): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi (preview): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Agente pi: https://github.com/earendil-works/pi
- Orca: https://github.com/stablyai/orca
