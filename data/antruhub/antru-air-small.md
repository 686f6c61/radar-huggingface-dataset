# ANTRUhub/ANTRU-Air-Small

## Resumen

ANTRU Air Small es un ajuste fino (fine-tune) de Ministral 3 3B Instruct, el modelo de 3.850 millones de parametros y licencia Apache-2.0 publicado por Mistral AI en diciembre de 2026. Lo desarrolla ANTRUhub y su objetivo es especializar un modelo pequeno como agente de programacion capaz de leer un ticket, explorar un proyecto Python real, editar ficheros, ejecutar tests y reintentar hasta que pasen, manteniendo ademas la capacidad de vision heredada del modelo base.

El ajuste se realiza mediante LoRA (rango 16) sobre el modelo cuantizado en 4 bits, entrenado en una unica GPU T4 gratuita de Kaggle durante aproximadamente una hora. La distribucion se hace exclusivamente en formato GGUF para llama.cpp, LM Studio y herramientas compatibles, e incluye un fichero `mmproj` en F16 para el soporte de imagen. El contexto heredado del base alcanza 262.768 tokens, lo que permite sesiones de agente largas con historial de herramientas extenso.

Su relevancia ahora reside en que demuestra un flujo completo de especializacion de agentes de codigo con recursos muy limitados: 29 sesiones reales de depuracion, 30 pasos de entrenamiento y una reduccion del 35% en la perdida sobre sesiones no vistas respecto al modelo base. Aun asi, el propio autor lo presenta como un experimento, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (heredada de Ministral 3 3B Instruct) |
| Parametros totales | 3.429.006.336 (segun metadatos del Hub); el modelo base declara 3,85B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits); fichero de vision `mmproj` en F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, LM Studio y herramientas compatibles) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Ministral 3 3B Instruct: un transformer multimodal de tipo image-text-to-text con proyeccion de vision (`mmproj`). El ajuste fino aplica LoRA de rango 16, alpha 16 y dropout 0 sobre la parte de lenguaje, con las capas de vision congeladas, partiendo de una base cuantizada en 4 bits y utilizando Unsloth. El adaptador se fusiona posteriormente en el modelo base y se convierte a GGUF con llama.cpp.

Los datos de entrenamiento provienen del conjunto megabit-trajectories de Sumama Jameel (licencia MIT). De las 72 sesiones totales, se filtraron 64 marcadas para entrenamiento (tiers `cpt` y `sft`) y de estas se conservaron 32 escritas por DeepSeek (`deepseek-v4.1-flash`), cuyos terminos permiten entrenar con su salida, con tests pasados. Se reservaron 3 para evaluacion y se usaron finalmente 29 sesiones, unos 550.000 tokens en total, de los cuales unos 85.000 corresponden a los propios pasos del agente. Las salidas largas de herramientas se recortaron a 3.200 caracteres. Las sesiones cubren cinco librerias Python: attrs, click, httpie/cli, packaging y tenacity.

El entrenamiento se dividio en tres ejecuciones sucesivas con tasas de aprendizaje de 1e-4, 7e-5 y 5,3e-5, coseno y constancia segun el caso, batch efectivo de 8 con acumulacion de gradientes, y fragmentos de hasta 8.192 tokens en los que se repetia el prompt de sistema, la lista de herramientas y el ticket. La perdida se calculo unicamente sobre los mensajes y llamadas del agente, nunca sobre las salidas de herramientas. En total fueron 30 pasos, aproximadamente dos pasadas sobre los datos, finalizadas el 30 de diciembre de 2026.

## Capacidades

- Generacion de texto en ingles con estilo de agente de codigo.
- Resolucion de tareas de depuracion en proyectos Python: lectura de tickets, exploracion de ficheros, edicion y ejecucion de tests.
- Soporte de tool calling y function calling mediante API compatible con OpenAI (`--jinja` en llama.cpp).
- Razonamiento multi-paso y bucle de agente: ejecutar, leer errores y reintentar.
- Capacidad de vision heredada del modelo base, activada al cargar el fichero `mmproj` en F16 (entrada de imagen y texto).
- Capacidad conversacional multi-turno con contexto largo de hasta 262K tokens.
- Capacidad de codigo limitada al dominio de entrenamiento (Python, cinco librerias concretas).

## Casos de uso

- Agente de depuracion automatica en CI: el modelo puede recibir un ticket y un repositorio Python, explorar los ficheros, aplicar cambios y ejecutar la bateria de tests mediante tool calling hasta que pasen, aprovechando su contexto largo para arrastrar todo el historial de herramientas.
- Asistente de mantenimiento de librerias Python: para proyectos como attrs, click, packaging o tenacity, el ajuste especifico sobre sesiones reales de estas librerias le da familiaridad con sus patrones de test y estructura.
- Automatizacion de revision de errores en pipelines: al soportar function calling y exponer una API compatible con OpenAI en llama.cpp, puede integrarse en un orquestador que le pase logs y le pida proponer parches y comandos de verificacion.
- Analisis de capturas de pantalla con texto: gracias al fichero de vision, puede recibir una imagen (por ejemplo, una traza de error o un ticket con captura) y generar una respuesta textual sobre ella en el mismo flujo de agente.
- Prototipado local en portatiles o GPU de consumo: su cuantizacion Q4_K_M y su tamano de 3,4B parametros permiten ejecutarlo en LM Studio o llama.cpp en equipos modestos para pruebas de agentes sin coste de API.
- Sesiones de agente de larga duracion: con 262K tokens de contexto, adecuado para conversaciones donde se acumulan salidas de comandos, diffs y tickets extensos sin truncar el historial.
- Educacion e investigacion en ajuste fino: sirve como ejemplo reproducible de especializacion LoRA de bajo coste en una T4, con los numeros de entrenamiento publicados en `training_result.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta la perdida media sobre los pasos del agente en 3 sesiones reservadas para test:

| Version | Perdida en 3 sesiones no vistas |
|---|---|
| Ministral 3 3B (base) | 0,982 |
| Tras ejecucion 1 (11 pasos) | 0,721 |
| Tras ejecucion 2 (16 pasos, primera version publicada) | 0,673 |
| ANTRU Air Small (ejecucion 3, 30 pasos) | 0,643 (35% menos que el base) |

El autor aclara que esta prueba es pequena (3 sesiones, 11 fragmentos de hasta 8.192 tokens) y que mide la capacidad de imitar el estilo de las sesiones, no la tasa de exito arreglando bugs reales. Las mismas 3 sesiones se usaron para elegir la version final, lo que introduce un sesgo de seleccion.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-3 GB en Q4_K_M y 4-5 GB en Q8_0 para el modelo de lenguaje; anadir aproximadamente 0,8 GB para el fichero `mmproj` en F16 si se usa vision (el fichero pesa 840.296.320 bytes).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas, como RTX 3060, RTX 4060 o superiores; el propio autor entrenó en una T4 de Kaggle.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM, incluso con vision activada.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y cualquier herramienta compatible con GGUF. El autor indica el comando `llama-server -m antru-air-small-Q4_K_M.gguf --mmproj antru-air-small-mmproj-f16.gguf --jinja -c 32768`, que levanta una API compatible con OpenAI en `http://localhost:8080/v1`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|---|
| ANTRU Air Small | 3,43B (metadatos) / 3,85B (base) | 262K | Si (mmproj F16) | Apache-2.0 | GGUF | Perdida 0,643 en 3 sesiones de agente |
| Ministral 3 3B Instruct 2512 (base) | 3,85B | 262K | Si | Apache-2.0 | Safetensors y otras conversiones | Perdida 0,982 en la misma prueba de agente |
| Qwen2.5-Coder 3B Instruct | 3,09B | 32K | No | Apache-2.0 | Safetensors, GGUF | No disponible en esta informacion |
| Llama 3.2 3B Instruct | 3,21B | 128K | Si | Licencia comunitaria de Llama | Safetensors, GGUF | No disponible en esta informacion |

La comparativa con Qwen2.5-Coder 3B y Llama 3.2 3B es orientativa por categoria y tamano; los datos de contexto y licencia provienen del conocimiento general de dichos modelos, no de la informacion proporcionada en esta ficha.

## Limitaciones y advertencias

- Entrenamiento muy pequeno: 30 pasos sobre 29 sesiones; la mayor parte del conocimiento proviene de Ministral 3 3B y el autor lo califica como experimento.
- Sesgo conocido hacia el uso excesivo de la shell: la propia tarjeta del dataset advierte de que un modelo entrenado con el ejecuta `bash` con demasiada frecuencia.
- Dominio estrecho: solo Python y solo cinco librerias (attrs, click, httpie/cli, packaging, tenacity); sin datos de web, sistemas ni frontend.
- Idioma: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Evaluacion debil: la metrica reportada es la perdida en 3 sesiones que ademas se usaron para seleccionar la version final; no hay tasa de exito en tareas reales.
- Riesgo de alucinacion en calles de herramientas y comandos: no cuantificado en la informacion disponible.
- Fichero de vision corregido el 25 de diciembre de 2026 por un fallo en `v.token_embd.img_break`; las copias anteriores no cargan en llama.cpp.
- Pesos reemplazados el 30 de diciembre de 2026 al completar los 30 pasos; quien descargase las versiones previas debe volver a descargar.
- Licencia Apache-2.0 permite uso comercial, pero los proyectos fuente del dataset mantienen sus propias licencias y la tarjeta no los enumera.
- No se han publicado resultados de benchmarks estandar, latencias ni throughput; cualquier cifra de produccion requiere evaluacion propia.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-Air-Small
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Dataset de trayectorias: https://github.com/Sumama-Jameel/megabit-trajectories
- Unsloth: https://github.com/unslothai/unsloth
