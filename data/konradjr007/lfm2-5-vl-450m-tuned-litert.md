# konradjr007/LFM2.5-VL-450M-tuned-LiteRT

## Resumen

LFM2.5-VL-450M-tuned-LiteRT es un modelo de vision-lenguaje de 450 millones de parametros derivado de LiquidAI/LFM2.5-VL-450M, publicado por el usuario konradjr007 el 31 de diciembre de 2026. Se trata de un ajuste fino de la parte textual del modelo base mediante LoRA fusionado sobre 566 conversaciones inventadas, con el objetivo de que el modelo responda en una o dos frases cortas y calidas, como haria una pequena mascota. La parte visual del modelo permanece sin cambios respecto al original.

El resultado se ha convertido al formato LiteRT-LM (`.litertlm`) con cuantizacion int4, siguiendo los parametros del modelo LFM2.5-VL-450M_int4_fixB_v0200.litertlm de litert-community. Esto lo hace apto para ejecucion en dispositivos moviles mediante el runtime LiteRT-LM 0.20.0 o superior. Su relevancia radica en demostrar un flujo completo de personalizacion (fine-tuning ligero y despliegue en edge) sobre un modelo multimodal pequeno, aunque su proposito es experimental y no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en el modelo LiquidAI/LFM2.5-VL-450M (detalles internos no disponibles) |
| Parametros totales | 450 millones (segun denominacion del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (formato `.litertlm`) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-VL-450M, un modelo multimodal de 450 millones de parametros que procesa imagen y texto. El ajuste realizado por el autor se aplica exclusivamente a la componente textual: se entreno un adaptador LoRA y se fusiono en los pesos, sin modificar la torre visual. Posteriormente, el modelo resultante se convirtio a formato LiteRT-LM aplicando los mismos ajustes de conversion que el artefacto `LFM2.5-VL-450M_int4_fixB_v0200.litertlm` publicado por litert-community.

El conjunto de entrenamiento consta de 566 conversaciones inventadas, sin uso de mensajes de personas reales. No se ha publicado informacion sobre la arquitectura interna (tipo de capas, mecanismo de atencion), el numero de tokens de entrenamiento original, la composicion del dataset base ni tecnicas de alineamiento como RLHF o DPO. No hay innovaciones tecnicas documentadas mas alla de la cuantizacion int4 y la conversion a LiteRT-LM para despliegue en dispositivo.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline `image-text-to-text`).
- Respuestas cortas y calidas limitadas a una o dos frases, comportamiento inducido por el ajuste.
- Procesamiento de imagenes en ingles.
- Despliegue en dispositivo movil mediante LiteRT-LM 0.20.0 o superior.
- Ejecucion de la parte visual en CPU cuando se utiliza GPU de telefono.
- Soporte de tool calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: limitadas a ingles.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Prototipado de asistentes multimodales en movil: el modelo puede describir imagenes capturadas por la camara de un telefono en una o dos frases gracias a su cuantizacion int4 y al runtime LiteRT-LM, lo que permite integrarlo en aplicaciones Android sin servidor.
- Demostracion de personalizacion de estilo: sirve como referencia para equipos que quieran ajustar un modelo multimodal pequeno con LoRA y un conjunto minimo de conversaciones, replicando el flujo de 566 ejemplos seguido por el autor.
- Companero virtual de bajo consumo: el comportamiento de "pequena mascota" encaja en aplicaciones de acompanamiento donde se requiere respuesta breve y el coste computacional debe ser minimo.
- Investigacion sobre fine-tuning en edge: util para estudiar como un ajuste LoRA fusionado afecta a un modelo multimodal de 450M tras la conversion a int4.
- Pruebas de pipeline LiteRT-LM: permite validar la ejecucion de un modelo vision-lenguaje en el runtime de Google para dispositivos, incluida la asignacion de la torre visual a CPU.
- Educacion y talleres: ejemplo didactico de entrenamiento ligero y despliegue movil sin infraestructura GPU propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta cuantizado en int4 y pesa aproximadamente 0,4 GB en el repositorio, apto para memoria de telefono.
- GPU recomendadas: no se especifican; el despliegue previsto es en GPU de telefono con la parte visual en CPU.
- GPU de consumo: puede ejecutarse en dispositivos moviles modernos con LiteRT-LM; el rendimiento concreto en RTX serie 40 o similares no esta documentado.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-tuned-LiteRT | 450M | No disponible | LFM Open License v1.0 | LiteRT-LM int4 | Ajuste LoRA para respuestas breves |
| LiquidAI/LFM2.5-VL-450M | 450M | No disponible | LFM1.0 | Multiples formatos | Modelo base sin ajuste |
| litert-community/LFM2.5-VL-450M | 450M | No disponible | No especificada | LiteRT-LM int4 | Conversión int4 sin fine-tuning |

## Limitaciones y advertencias

- El autor advierte que el modelo es pequeno, alucina con frecuencia y puede atribuir al usuario afirmaciones que no ha hecho.
- No debe usarse para asesoramiento sobre salud, seguridad o finanzas.
- Solo soporta ingles; el uso en castellano u otros idiomas no esta previsto.
- El ajuste se realizo sobre 566 conversaciones inventadas, por lo que el estilo aprendido puede no generalizar bien.
- La licencia LFM Open License v1.0 restringe el uso comercial a empresas por encima del umbral de ingresos anuales que establece el texto de licencia.
- No esta hecho ni respaldado por Liquid AI.
- No se han publicado datos de contexto, benchmarks ni requisitos detallados de hardware; debe tratarse como un artefacto experimental.
- La regla de ejecutar la parte visual en CPU en GPU de telefono responde a una limitacion de funcionamiento documentada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konradjr007/LFM2.5-VL-450M-tuned-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Version int4 de referencia: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Licencia LFM Open License v1.0: https://huggingface.co/konradjr007/LFM2.5-VL-450M-tuned-LiteRT/blob/main/LICENSE
