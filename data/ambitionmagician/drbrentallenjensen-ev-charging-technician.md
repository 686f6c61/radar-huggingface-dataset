# ambitionmagician/drbrentallenjensen-ev-charging-technician

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-ev-charging-technician` es un ajuste fino especializado del modelo base SmolLM2-1.7B de Hugging Face, orientado a tareas de tecnico de carga de vehiculos electricos (EV). Lo publica el usuario ambitionmagician bajo el nombre de Dr. Brent Allen Jensen (Radical Blueprinting Research) y se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de aproximadamente 1,0 GB, pensado para ejecutarse en local en un portatil sin necesidad de servicios en la nube.

El modelo resuelve consultas educativas sobre carga de nivel 1 y nivel 2, conectores de carga rapida DC, estrategias de gestion de carga, capacidad de cuadro electrico, puesta a tierra, protecciones, estado de carga de la bateria y curvas de carga. Se presenta explicitamente como una demo gratuita y como material de estudio, no como sustitucion de la instruccion de un electricista autorizado.

Es relevante ahora porque ejemplifica el patron de modelos especializados de bolsillo: un modelo base pequeno (1,7 mil millones de parametros) con un adaptador de dominio fusionado y cuantizado para distribucion offline. El autor publica un "recibo" de evaluacion sellada que reporta una mejora de F1 de 0,2466 a 0,6996 en un examen propio de 160 preguntas, aunque advierte que dicha mejora demuestra aprendizaje de plantillas sinteticas mas que dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM2-1.7B; no se detalla configuracion interna) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,1 GB |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer de 1.711.376.384 parametros desarrollado por Hugging Face. Segun la model card, sobre ese base se fusiono un adaptador especializado en "EV Charging Technician" y el resultado se cuantizo a GGUF Q4_K_M. No se detalla la arquitectura interna del base (numero de capas, dimensiones, mecanismo de atencion, tipo de posicional encoding) ni si el adaptador fue de tipo LoRA u otro.

El entrenamiento se realizo con "drills sinteticos con plantillas" (templated synthetic drills), segun la propia model card. El autor declara una evaluacion sellada sobre un examen propio de 160 preguntas de tecnico de carga de EV: F1 base de 0,2466 y F1 ajustado de 0,6996, con un delta de +0,4530 en F1 medio de conjuntos de tokens. El criterio de aceptacion declarado era un delta mayor o igual a +0,05. El propio autor advierte que los prompts sellados no aparecen literalmente en el entrenamiento, pero las plantillas de respuesta si se repiten, por lo que el delta prueba aprendizaje de plantillas y drills, no dominio real de la materia. No se informa del numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sobre temas de carga de vehiculos electricos.
- Explicacion de conceptos: carga de nivel 1 y nivel 2, conectores DC de carga rapida, gestion de carga, capacidad de cuadro, puesta a tierra y protecciones.
- Estimacion de energia, coste y tiempo de carga (segun la model card).
- Comparacion de opciones de carga domestica y en el lugar de trabajo.
- Elaboracion de preguntas para electricistas autorizados o anfitriones de sitio.
- Modo de estudio: explicar de forma sencilla, recorrer ejemplos resueltos y formular preguntas tipo examen.
- Ejecucion offline en portatil mediante Ollama o cualquier runner compatible con llama.cpp.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio previo a certificaciones de tecnico de carga de EV: el modelo puede generar preguntas tipo examen y recorrer ejemplos resueltos sobre nivel 1, nivel 2 y conectores DC, gracias a su ajuste con drills sinteticos de ese dominio.
- Consulta en campo sin conexion: al ejecutarse offline en un portatil con Ollama, permite resolver dudas sobre curvas de carga o estado de carga en lugares sin cobertura, como un garaje subterraneo o un avion.
- Estimacion rapida de coste y tiempo de carga: el modelo puede calcular aproximaciones de energia, coste y duracion para comparar opciones de carga domestica frente a carga en el lugar de trabajo.
- Preparacion de preguntas para un profesional: el modelo ayuda a redactar una lista de preguntas concretas para un electricista autorizado o un anfitrion de sitio antes de una instalacion.
- Formacion interna de personal no tecnico: un equipo de gestion de flotas o de instalaciones puede usar el modelo como material de estudio introductorio sobre gestion de carga y capacidad de cuadro.
- Prototipado de asistentes de dominio: desarrolladores que quieran evaluar el patron de adaptador fusionado mas cuantizacion Q4_K_M pueden usar este repositorio como referencia tecnica de un pipeline de especializacion de bajo coste.

## Benchmarks y rendimiento

| Metrica | Base | Ajustado | Delta |
|---|---|---|---|
| F1 medio de conjuntos de tokens (examen propio de 160 preguntas) | 0,2466 | 0,6996 | +0,4530 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion es el examen propio del autor, con la advertencia explicita de que las plantillas de respuesta se repiten entre entrenamiento y evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 a 1,2 GB con la cuantizacion GGUF Q4_K_M publicada (archivo de unos 1,0 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre; el modelo esta pensado para ejecutarse en portatil, por lo que tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) e incluso en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-ev-charging-technician`), llama.cpp y cualquier runner compatible con GGUF. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 1,7B en Q4_K_M, se espera una generacion fluida en CPU moderna y muy rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-ev-charging-technician | 1,7B | No disponible | Apache-2.0 | GGUF Q4_K_M | Especializado en carga de EV, demo educativa |
| HuggingFaceTB/SmolLM2-1.7B | 1,7B | No disponible en esta ficha | Apache-2.0 | Safetensors / GGUF | Modelo base generalista del que deriva |
| SmolLM2-360M | 360M | No disponible en esta ficha | Apache-2.0 | Safetensors / GGUF | Variante mas pequena del mismo family, menor calidad |
| Qwen2.5-1.5B | 1,5B | No disponible en esta ficha | Apache-2.0 | Safetensors / GGUF | Alternativa generalista multilingue de tamano similar |

La comparativa se limita al mismo rango de tamano; no se conocen modelos publicados equivalentes especializados en carga de vehiculos electricos en este rango de parametros.

## Limitaciones y advertencias

- El propio autor declara que es un modelo demo pequeno que "puede ser fluido y estar equivocado" (fluent and wrong); requiere verificacion contra fuentes primarias.
- Riesgo de alucinacion elevado en un modelo de 1,7B ajustado con datos sinteticos: no debe usarse como fuente de verdad para decisiones de instalacion o seguridad.
- La evaluacion reportada mide aprendizaje de plantillas sinteticas, no dominio real de la materia; el delta de F1 no debe interpretarse como competencia profesional.
- Uso previsto exclusivamente educativo y como ayuda de estudio; no es instruccion electrica autorizada. Hay que seguir las instrucciones del fabricante, la NEC Article 625 adoptada, las normas de la AHJ y de la utility, y solo electricistas autorizados deben realizar instalaciones o servicios.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Longitud de contexto no disponible; no se recomienda para conversaciones largas o documentos extensos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; el autor no ofrece garantia de idoneidad para produccion.
- El modelo se distribuye como demo gratuita y el autor promociona kits "Pro" de pago en Gumroad; no hay informacion sobre soporte ni mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ev-charging-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ev-charging-technician
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kits Pro del autor: https://drbrentallenjensen.gumroad.com
