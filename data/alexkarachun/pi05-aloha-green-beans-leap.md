# AlexKarachun/pi05-aloha-green-beans-leap

## Resumen
`AlexKarachun/pi05-aloha-green-beans-leap` es un checkpoint de ajuste fino (step 15000) derivado de `AskGPT/pi05-aloha-green-beans`, un modelo de politica robotica del ecosistema pi05 (vision-language-action) orientado a tareas de manipulacion ALOHA. El autor del repositorio, AlexKarachun, ha aplicado una modificacion LEAP que ajusta 177 filas de la matriz de embeddings de entrada, manteniendo los pesos en FP32 con forma 257152 x 2048. El caso concreto de uso es una instruccion en cinco idiomas (ingles, ruso, arabe, coreano y chino) para coger una lata de judias verdes y colocarla en un bol verde. Es relevante porque demuestra la adaptacion multilingue de instrucciones en modelos de accion robotica de tipo VLA, un nicho donde la mayoria de checkpoints solo cubren ingles. El repositorio ocupa 4,2 GB y se distribuye bajo los terminos de la licencia Gemma.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformador vision-language-action (pi05); detalles internos no disponibles |
| Parametros totales | No disponible (matriz de embeddings de entrada: 257152 x 2048 en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Ingles, ruso, arabe, coreano, chino |
| Licencia | Gemma |
| Formato de pesos | No disponible (checkpoint `smoothed_step_015000`, FP32) |

## Arquitectura y entrenamiento
El modelo parte de `AskGPT/pi05-aloha-green-beans`, un checkpoint de la familia pi05 para tareas ALOHA, y se ha fine-tuneado hasta el paso 15000 con una tecnica denominada LEAP por el autor. La modificacion documentada consiste en ajustar 177 filas del embedding de entrada, con una matriz de 257152 x 2048 en FP32. No se especifica en la informacion disponible la arquitectura exacta del backbone, el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el algoritmo LEAP ni si se entrenaron capas adicionales.

## Capacidades
- Generacion de acciones de manipulacion robotica condicionada por instrucciones en lenguaje natural en cinco idiomas.
- Comprension de instrucciones multilingues (en, ru, ar, ko, zh) referidas a objetos y recipientes especificos (lata de judias verdes, bol verde).
- Ejecucion de una tarea concreta de pick-and-place sobre el entorno ALOHA.
- Capacidad de responder a variantes de la misma instruccion (la model card incluye dos formulaciones distintas por idioma para ruso, arabe, coreano y chino).
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Automatizacion de pick-and-place en laboratorio: usar el checkpoint para coger una lata identificada y colocarla en un recipiente objetivo en un entorno ALOHA, como demuestran las instrucciones de la model card.
- Investigacion en instrucciones multilingues para robots: evaluar la transferencia de ordenes en ruso, arabe, coreano o chino sobre una misma politica entrenada con datos en ingles.
- Benchmarking de tecnicas de edicion de embeddings: el repositorio documenta una modificacion LEAP sobre 177 filas, por lo que sirve como caso reproducible para comparar contra el modelo base `AskGPT/pi05-aloha-green-beans`.
- Prototipos de voz-a-accion: combinar un ASR multilingue con este checkpoint para controlar un brazo robotico mediante ordenes habladas en cinco idiomas.
- Evaluacion de robustez a parafraseos: la model card lista dos formulaciones por idioma, lo que permite medir la sensibilidad de la politica a variaciones de redaccion.
- Base para fine-tuning especifico de tareas de cocina o manipulacion de alimentos envasados, dado que el dominio del checkpoint es la lata de judias verdes y el bol.
- Docencia en sistemas VLA: ejemplo compacto (4,2 GB) de adaptacion de un modelo base con edicion selectiva de embeddings.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repo pesa 4,2 GB en FP32, lo que da una cota inferior del orden de 4-5 GB solo para los pesos almacenados.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamano del repo (4,2 GB) es plausible en GPUs con 8-12 GB de VRAM, pero no hay dato oficial.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AlexKarachun/pi05-aloha-green-beans-leap` | No disponible (repo 4,2 GB) | No disponible | Sin benchmarks | Gemma | HF: AlexKarachun/pi05-aloha-green-beans-leap |
| `AskGPT/pi05-aloha-green-beans` (modelo base) | No disponible | No disponible | Sin benchmarks en la informacion disponible | No disponible | HF |
| Otros checkpoints pi05 para ALOHA | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- No se han publicado benchmarks ni metricas de exito de la tarea; el rendimiento real es desconocido.
- El dominio funcional documentado se limita a una tarea concreta (coger una lata de judias verdes y colocarla en un bol verde) en un entorno ALOHA; no hay evidencia de generalizacion a otras tareas.
- Riesgo de alucinacion o de ejecucion erronea de la accion: no evaluado en la model card.
- Sesgos conocidos: no documentados; el ajuste LEAP sobre 177 filas de embeddings puede introducir comportamientos no verificados.
- Restricciones de licencia: se aplica la seccion 3.2 de los Gemma Terms of Use y la politica de usos prohibidos de Gemma (gemma.ai/resources/prohibited_use_policy); el uso comercial esta condicionado por dichos terminos.
- Los idiomas declarados (en, ru, ar, ko, zh) solo cuentan con dos ejemplos de instruccion por idioma en la model card; no hay evaluacion cuantitativa de cobertura.
- No se documenta el formato de pesos para despliegue en produccion (safetensors, GGUF, etc.) ni requisitos de runtime.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/AlexKarachun/pi05-aloha-green-beans-leap
- Modelo base: https://huggingface.co/AskGPT/pi05-aloha-green-beans
- Terminos de uso de Gemma: https://raw.githubusercontent.com/google-gemma/docs/dc72cba459a96a8dd2878667bf23420bbe7c81ee/docs/resources/terms.md
- Politica de usos prohibidos de Gemma: https://gemma.ai/resources/prohibited_use_policy
- Terminos de Gemma (referencia general): https://gemma.ai/resources/terms
