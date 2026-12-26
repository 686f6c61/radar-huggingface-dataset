# litetune/functiongemma-270m-it-litert-lm

## Resumen
`litetune/functiongemma-270m-it-litert-lm` es una conversion del modelo `google/functiongemma-270m-it` a bundles `.litertlm` para el runtime LiteRT-LM, orientado a inferencia on-device. El checkpoint publicado incluye una cuantizacion int8 con activaciones en float32 (`dynamic_wi8_afp32`) cuyo fichero `model.litertlm` ocupa 455.890.224 bytes (aproximadamente 0,46 GB). El modelo base es FunctionGemma 270M, una variante de Gemma especializada en llamadas a funciones, con aproximadamente 270 millones de parametros y una ventana de contexto de 128K tokens segun la documentacion de Google, aunque la model card del autor no lo explicita.

La conversion la realiza la herramienta `litetune` 0.13.1 (repositorio `github.com/DenisovAV/litetune`), que tambien aplica un proceso de verificacion: comprueba que el modelo responde, que los tokens del prompt coinciden con la referencia en transformers en float32 y mide el coste de conversion sobre filas held-out del conjunto `google/mobile-actions` usando la ruta de herramientas de LiteRT-LM con las siete declaraciones de herramientas del dataset. El coste de conversion reportado es de -0,0484 ±0,0289 (negativo significa que el fichero puntua mejor que el modelo float), resuelto como fuera del intervalo de confianza y medido sobre 640 filas.

Su relevancia practica radica en que ofrece un artefacto listo para ejecutar en Android, iOS, web y Flutter a traves de LiteRT-LM 0.21.0, con un modelo de 270M parametros cuantizado que cabe en memoria de dispositivos moviles y esta especializado en tool calling. No obstante, el LoRA aplicado durante la generacion del registro de tuneo se ejecuto con learning rate 1e-30 sobre 8 filas, de modo que los tensores fusionados son identicos bit a bit a los del modelo base (236/236 tensores comparados): el valor anadido de este repositorio es el paquete cuantizado y verificado, no un ajuste funcional.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (Familia Gemma 3), no disponible la configuracion exacta de capas y cabezas en la informacion proporcionada |
| Parametros totales | aproximadamente 270M (segun el identificador del modelo base `google/functiongemma-270m-it`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada del repositorio; el modelo base Gemma 3 270M declara 128K tokens |
| Tipos de cuantizacion | int8 dinamico en pesos con activaciones float32 (`dynamic_wi8_afp32`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (con restricciones adicionales de la Gemma Prohibited Use Policy) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM; la libreria es `litert-lm`) |

## Arquitectura y entrenamiento
El artefacto es una conversion a formato LiteRT-LM del modelo `google/functiongemma-270m-it`, un transformer decoder-only de la familia Gemma adaptado para generacion de llamadas a funciones. El proceso de produccion consistio en cargar el modelo base en un registro de tuneo de litetune con un LoRA de learning rate 1e-30 sobre 8 filas; los tensores fusionados resultaron identicos bit a bit a los del base (236/236 comparados), por lo que el resultado publicado es en la practica una cuantizacion del checkpoint original sin cambios funcionales en los pesos. El bundle incluye su propia plantilla de chat, que el runtime aplica en la inferencia.

La innovacion del repositorio no esta en el entrenamiento sino en el pipeline de conversion y verificacion: LiteRT-LM 0.21.0 ejecuta el bundle, y `litetune verify` aporta comprobaciones de liveness (descarta respuestas vacias, degeneradas o formadas por tokens especiales) y paridad de tokens de prompt frente a la referencia float32, junto con una medicion del coste de cuantizacion mediante McNemar sobre filas emparejadas. Los datos de entrenamiento originales de FunctionGemma (numero de tokens, composicion del dataset, uso de RLHF o DPO) no aparecen en la informacion proporcionada.

## Capacidades
- Generacion de texto autoregresiva con plantilla de chat aplicada por el runtime.
- Llamada a funciones (tool calling) en el formato que expone la ruta de herramientas de LiteRT-LM; la evaluacion se realizo con las siete declaraciones de herramientas del dataset `google/mobile-actions`.
- Capacidad de seguir instrucciones de tipo instruct (`-it`) heredada del modelo base.
- Ejecucion on-device sin red en CPU mediante el backend `Backend.CPU()` de LiteRT-LM.
- Integracion en Android, iOS, web y Flutter segun la documentacion de LiteRT-LM.
- No se documentan en la informacion proporcionada capacidades de vision, audio, modo thinking ni razonamiento multi-paso especifico.

## Casos de uso
- Asistentes moviles con llamadas a funciones: el bundle se ejecuta en Android o iOS a traves de LiteRT-LM y permite al asistente invocar acciones del sistema (calendario, contactos, ajustes) sin enviar datos a un servidor, aprovechando la especializacion del modelo en tool calling con un fichero de 455 MB.
- Automatizacion de tareas en aplicaciones Flutter o web: al estar soportado por la API overview de LiteRT-LM para estas plataformas, el modelo puede resolver intentos del usuario y traducirlos a llamadas de API internas de la app en local.
- Clasificacion e interpretacion de ordenes con bajo consumo de memoria: con 270M parametros en int8 y activaciones float32, el modelo cabe en un movil de gama media y se usa para descomponer una frase en una llamada estructurada con nombre y argumentos.
- Ejecucion de pruebas locales de tool calling en desarrollo: al incluir la receta `dynamic_wi8_afp32` y las comprobaciones de verify documentadas, el fichero sirve de referencia para comparar el comportamiento del modelo en movil con el del modelo float32 en transformers.
- Prototipado de agentes de un solo paso en entornos con conectividad limitada: el modelo genera la llamada, el runtime la ejecuta y el resultado se devuelve en la conversacion, todo en local con latencia baja al no depender de red.
- Evaluacion de cuantizacion en pipelines de CI: las metricas de `attribution.conversion_cost` permiten fijar umbrales de regresion (aqui -0,0484 con intervalo ±0,0289 sobre 640 filas) para detectar futuras conversiones que degraden el acierto en tool calls.
- Base para fine-tuning con datos propios: litetune documenta como entrenar con filas propias y medir el coste de conversion sobre el fichero final, partiendo de este checkpoint como punto de inicio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion presentes son la medicion propia del proceso de conversion:

| Metrica | Valor |
|---|---|
| Coste de conversion (float32 menos fichero int8, exact match en tool calls) | -0,0484 ± 0,0289 |
| Resuelto | si (la diferencia queda fuera del intervalo de confianza del 95%) |
| Filas evaluadas | 640 (filas held-out de `google/mobile-actions`) |
| Dataset de evaluacion | `google/mobile-actions`, con las siete declaraciones de herramientas del dataset |
| Ruta de evaluacion | LiteRT-LM 0.21.0, ruta de herramientas, respuesta puntuada por la llamada parseada |

## Requisitos de hardware
- VRAM/RAM estimada: el fichero `model.litertlm` pesa 455.890.224 bytes (aproximadamente 0,46 GB); la inferencia en CPU con `dynamic_wi8_afp32` requiere un margen adicional para el contexto y el estado del motor, no cuantificado en la informacion disponible.
- GPU recomendadas: el backend documentado en el ejemplo es `litert_lm.Backend.CPU()`, orientado a dispositivos moviles; no se indican GPUs de escritorio recomendadas.
- GPU de consumo: el modelo esta disenado para ejecutarse en Android, iOS, web y Flutter sin GPU dedicada; cualquier GPU de consumo con soporte del runtime y 1 GB o mas de memoria disponible resultaria sobrada.
- Opciones de despliegue: LiteRT-LM 0.21.0 (`pip install litert-lm==0.21.0` y `litert-lm run ./int8/model.litertlm`), con backend CPU; tambien ejecutable desde Python mediante `litert_lm.Engine`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.litertlm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `litetune/functiongemma-270m-it-litert-lm` | ~270M | no disponible en el repo (base: 128K) | `.litertlm` (int8) | Gemma Terms of Use | Cuantizado y verificado para LiteRT-LM on-device |
| `google/functiongemma-270m-it` | ~270M | 128K (segun documentacion de Google) | safetensors en transformers | Gemma Terms of Use | Modelo base de referencia, float32; requiere transformers/GPU o un runtime compatible |
| `google/gemma-3-270m-it` | ~270M | 128K (segun documentacion de Google) | safetensors, GGUF, litertlm | Gemma Terms of Use | Variante instruct generalista de la misma escala, sin especializacion en tool calling |
| Otros modelos de tool calling < 1B | no disponible | no disponible | no disponible | no disponible | Sin datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- El LoRA aplicado durante el tuneo se ejecuto con learning rate 1e-30 sobre 8 filas y sus tensores son identicos bit a bit al modelo base (236/236): no hay mejora funcional respecto a `google/functiongemma-270m-it` mas alla de la cuantizacion.
- La cuantizacion int8 dinamica introduce una diferencia medible frente al modelo float32; aunque en esta medicion el resultado fue favorable (-0,0484), el intervalo ±0,0289 indica que la variacion es del orden de unos pocos puntos porcentuales en filas individuales.
- La evaluacion documentada se limita a `google/mobile-actions` con siete herramientas; no hay datos sobre exactitud en otros dominios de tool calling, en generacion de texto abierto o en lenguas distintas del ingles.
- Los idiomas soportados no estan declarados en la informacion disponible; no se debe asumir un buen rendimiento en castellano.
- Un modelo de 270M parametros presenta un riesgo alto de alucinacion y de generar llamadas incorrectas o argumentos mal formados; en produccion debe validarse la salida contra un esquema de herramientas antes de ejecutarla.
- La licencia Gemma Terms of Use impone restricciones de uso, en particular las de la Seccion 3.2 y la Gemma Prohibited Use Policy; el uso comercial esta permitido bajo esas condiciones, pero requiere cumplir las obligaciones de notificacion incluidas en el fichero `NOTICE`.
- El runtime LiteRT-LM esta fijado en la version 0.21.0 en el ejemplo de uso; no se documenta compatibilidad con versiones distintas.
- El repo no incluye informacion sobre sesgos heredados del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litetune/functiongemma-270m-it-litert-lm
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Dataset de evaluacion: `google/mobile-actions` (referenciado en la model card)
- Herramienta de conversion litetune: https://litetune.dev
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Documentacion de verificacion de litetune: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Mediciones de litetune: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#the-same-model-through-the-runtimes-tool-path
- Guia de uso de los ficheros en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- API overview de LiteRT-LM: https://developers.google.com/edge/litert-lm/api_overview
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://gemma.ai/resources/prohibited_use_policy
