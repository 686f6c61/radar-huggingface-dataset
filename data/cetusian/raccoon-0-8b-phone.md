# cetusian/raccoon-0.8b-phone

## Resumen

Raccoon-0.8b-phone es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian. Su proposito es convertir peticiones en lenguaje natural dirigidas a un telefono ("enciende la linterna y muestrame la biblioteca en el mapa") en llamadas a funciones exactas que el dispositivo ejecutaria. El modelo parte de una tarea de function calling estructurado sobre siete herramientas definidas en el dataset google/mobile-actions.

La relevancia del proyecto es metodologica: demuestra que 20 pasos de GRPO con LoRA de rango 16 sobre una unica GPU L40S (aproximadamente 60 minutos) elevan el exact match en 961 peticiones de validacion del 74,2% al 85,3%, sin reentrenar el modelo base. Es un ejemplo reproducible de ajuste por refuerzo ligero para agentes de dispositivo, con configuraciones publicadas en el repositorio de Surogate.

El modelo es muy pequeno (0,8 mil millones de parametros) y esta especializado en un unico dominio: no es un modelo generalista, sino un adaptador de tarea que hereda las capacidades del base y corrige fallos concretos de completitud de acciones multiples y de fidelidad de argumentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | No disponible (el dataset de entrenamiento es en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El entrenamiento usa GRPO con LoRA de rango 16, 32 peticiones por paso con 8 rollouts por paso, respuestas de hasta 256 tokens y modo de pensamiento desactivado (thinking off). La recompensa es binaria: 1 solo cuando la lista ordenada de nombres de funcion y la lista ordenada de argumentos coinciden exactamente con la respuesta de referencia, siguiendo la regla de exact match del cuaderno oficial de Google para el dataset. No hay recompensa parcial.

Los datos provienen de google/mobile-actions (CC-BY-4.0), con 8.693 peticiones de entrenamiento y 961 de evaluacion sobre siete herramientas (linterna, ajustes de Wi-Fi, eventos de calendario, mapas, correo electronico, contactos, entre otras). El entrenamiento se ejecuto con Surogate Engine (Apache-2.0) mediante el comando `surogate grpo-colocate` en una sola GPU L40S, con evaluacion antes del paso 0 y en el paso 20. Una ejecucion mas larga hasta el paso 40 no mejoro el resultado (83,8%), por lo que se recomienda quedarse en el paso 20.

## Capacidades

- Generacion de llamadas a funciones (function calling) a partir de peticiones en lenguaje natural para siete herramientas de telefono.
- Resolucion de peticiones compuestas de dos acciones encadenadas (por ejemplo, encender la linterna y abrir el mapa).
- Extraccion fiel de argumentos, incluyendo detalles como ubicaciones completas ("The Wandering Page bookstore in Brooklyn").
- Generacion de fechas y horas absolutas a partir de expresiones relativas ("manana a las 15:30"), tomando como referencia la fecha del system prompt del dataset.
- Formato de salida estructurado compatible con `apply_chat_template` y el parametro `tools=`.
- No se documentan capacidades multilingues, de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz para movil: el adaptador traduce una orden hablada transcrita a texto en llamadas ejecutables del sistema (linterna, Wi-Fi, calendario), con un exact match del 85,3% en validacion, adecuado para prototipos de control por voz.
- Automatizacion de tareas compuestas en el dispositivo: peticiones del tipo "apaga la linterna y crea un evento", que el base resolvia a medias, ahora se completan con las dos llamadas en orden.
- Pruebas de pipelines de agentes: sirve como banco de pruebas reproducible para evaluar frameworks de orquestacion de herramientas con una metrica estricta de exact match.
- Investigacion en RL ligero: ejemplo de referencia para estudiar el efecto de GRPO con LoRA en tareas de function calling sobre modelos pequenos, con configuraciones y curvas publicadas.
- Integracion en asistentes de escritorio o IoT con recursos limitados: al ser un adaptador sobre 0,8B, puede servirse en GPUs modestas o incluso CPU con cuantizacion del base.
- Generacion de datos sinteticos de entrenamiento: el adaptador puede etiquetar peticiones nuevas con llamadas correctas para ampliar el dataset de herramientas existentes.
- Evaluacion de robustez de parsers de tool calls: la estricta regla de exact match permite medir con precision errores de formato y de argumentos en pipelines de produccion.

## Benchmarks y rendimiento

| Modelo / configuracion | Exact match en 961 peticiones de validacion |
|---|---|
| Qwen3.5-0.8B base | 74,2% |
| Adaptador tras 20 pasos GRPO | 85,3% |
| Adaptador tras 40 pasos GRPO | 83,8% |
| Base, primeros 48 ejemplos (transformers + peft) | 72,9% |
| Adaptador paso 20, primeros 48 ejemplos | 89,6% |

Los resultados corresponden a decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion y una sola semilla. En la comprobacion externa con `transformers` + `peft` sobre 48 peticiones, el adaptador corrigio 8 respuestas y no rompio ninguna.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos, mas overhead de activaciones y del adaptador LoRA.
- GPU de entrenamiento documentada: una L40S, con unos 60 minutos hasta el paso 20.
- GPU recomendadas para inferencia: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente por el tamano del modelo; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, con amplio margen; tambien puede ejecutarse en CPU con cuantizacion del modelo base.
- Opciones de despliegue: `transformers` + `peft`, y Surogate (`surogate serve`) con el adaptador cargado en tiempo de ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raccoon-0.8b-phone | 0,8B + LoRA | No disponible | Function calling de telefono (7 herramientas) | Apache-2.0 | Hugging Face (16 descargas) |
| Qwen3.5-0.8B base | 0,8B | No disponible | Modelo generalista | No disponible | Hugging Face |
| Adaptadores GRPO sobre modelos pequenos para tool calling | Variable | Variable | Function calling generico | Variable | No disponible |

No se dispone de datos publicados de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre las siete herramientas del dataset; una herramienta nueva requiere nuevas filas de entrenamiento.
- Las fechas se resuelven respecto a la fecha del system prompt del dataset; fuera de ese contexto pueden ser incorrectas.
- El exact match es estricto: un argumento con una palabra extra cuenta como fallo, por lo que la metrica no refleja tolerancia semantica.
- Resultado de una sola ejecucion y una sola semilla; se espera una variacion de uno o dos puntos entre ejecuciones.
- El dataset y los ejemplos estan en ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en argumentos no presentes en la peticion, aunque el entrenamiento penaliza la invencion de detalles.
- Licencia Apache-2.0 en el adaptador; conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de uso comercial.
- Proyecto con muy poca traccion (16 descargas, 0 likes) y sin publicacion de benchmarks externos independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/raccoon-0.8b-phone
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/google/mobile-actions
- Repositorio de Surogate: https://github.com/invergent-ai/surogate
- Configuraciones del ejemplo phone: https://github.com/invergent-ai/surogate/blob/main/examples/kits/phone
- Documentacion del walkthrough: https://docs.surogate.ai/engine/examples/kits/phone/
- Documentacion de adaptadores en runtime: https://github.com/invergent-ai/surogate/blob/main/docs/inference/serving-models.md
