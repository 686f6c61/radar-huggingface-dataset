# ambitionmagician/drbrentallenjensen-ev-charging-technician

## Resumen

EV Charging Technician Specialist es un modelo de lenguaje de generacion de texto afinado sobre HuggingFaceTB/SmolLM2-1.7B, publicado por ambitionmagician (atribuido en la model card a Dr. Brent Allen Jensen, Radical Blueprinting Research) bajo licencia Apache-2.0. Su dominio es la carga de vehiculos electricos: carga de nivel 1 y 2, carga rapida DC, conectores, gestion de carga, capacidad de cuadro electrico, puesta a tierra y protecciones, estado de carga de bateria, curvas de carga, calculos de energia y tiempo, mantenimiento y seguridad.

Se distribuye como un archivo GGUF cuantizado en Q4_K_M de aproximadamente 1,0 GB, pensado para ejecutarse en local sin conexion a la nube ni cuenta de usuario, mediante Ollama o cualquier runner compatible con llama.cpp. La model card lo presenta explicitamente como una demo gratuita de un producto mayor de pago (kits "Pro" con biblioteca de referencia consultable) y como material de estudio, no como instruccion electrica autorizada.

Su relevancia es acotada: se trata de un especialista de nicho, de 1,7 mil millones de parametros, con cero descargas y cero likes en el momento de la consulta, y con evidencia de mejora limitada a un examen sintetico propio de 160 preguntas. Es util como ejemplo de afinado de bajo coste y despliegue offline, no como referencia de rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de HuggingFaceTB/SmolLM2-1.7B; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 1,7 mil millones (heredados del modelo base SmolLM2-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM2-1.7B y aplica un adaptador especializado ("EV Charging Technician specialist adapter") que se fusiona con el modelo base y despues se cuantiza a GGUF Q4_K_M. La informacion proporcionada no detalla la arquitectura interna del base (numero de capas, dimensiones, atencion, etc.), ni la longitud de contexto, ni el regimen de entrenamiento del adaptador (LoRA, QLoRA u otro), ni el numero de tokens de entrenamiento.

El autor publica un "recibo" de evaluacion: sobre un examen propio de 160 preguntas de EV Charging Technician, el F1 por conjunto de tokens pasa de 0,2466 en el modelo base a 0,6996 en el modelo afinado, con un delta de +0,4530 (umbral declarado de +0,05). El propio autor advierte de que los datos de entrenamiento son ejercicios sinteticos con plantillas y que, aunque los prompts sellados no aparecen literalmente en el entrenamiento, las plantillas de respuesta si se repiten; por tanto, el delta demuestra aprendizaje de plantillas y ejercicios, no dominio real de la materia. No se menciona RLHF, DPO ni otra fase de alineacion.

## Capacidades

- Generacion de texto en ingles orientada a preguntas y respuestas sobre carga de vehiculos electricos.
- Explicacion de conceptos: carga de nivel 1 y 2, carga rapida DC, conectores, gestion de carga, capacidad de cuadro, puesta a tierra y protecciones.
- Calculos basicos de energia, coste y tiempo de carga, y explicacion de curvas de carga y estado de carga de bateria.
- Comparacion de opciones (carga domestica frente a carga en el puesto de trabajo, por ejemplo).
- Ejemplos resueltos paso a paso y generacion de preguntas de repaso tipo examen.
- Redaccion de preguntas para consultar a un electricista autorizado o al anfitrion de una instalacion.
- Ejecucion offline en local mediante Ollama o llama.cpp.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta thinking mode ni etiquetas think).
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: limitado al ingles segun los metadatos.

## Casos de uso

- Estudio y repaso de conceptos de carga de VE: el modelo responde preguntas en lenguaje natural sobre niveles de carga, conectores y protecciones, y puede generar preguntas tipo examen para autoevaluacion, aprovechando su entrenamiento especifico en el dominio.
- Estimacion de energia, coste y tiempo de carga: el usuario plantea un escenario concreto (potencia, capacidad de bateria, tarifa) y el modelo desglosa el calculo paso a paso; es adecuado como borrador de calculo que despues se verifica.
- Comparativa de opciones de carga domestica frente a laboral: el modelo puede estructurar ventajas y limitaciones de cada opcion (potencia disponible, coste de instalacion, tiempos) para ayudar a preparar una decision.
- Formacion de tecnicos y personal de mantenimiento: como material de apoyo offline para repasar procedimientos y conceptos de seguridad antes de una formacion presencial.
- Uso en campo sin conectividad: al ser un GGUF de 1,0 GB ejecutable con Ollama o llama.cpp, puede llevarse en un portatil sin internet para consultas rapidas durante una visita o un desplazamiento.
- Preparacion de consultas a profesionales: el modelo ayuda a redactar una lista de preguntas tecnicas concretas para un electricista autorizado o el anfitrion de la instalacion, lo que reduce idas y vueltas en la fase de proyecto.
- Prototipado de asistentes de nicho: sirve como ejemplo reproducible de afinado de un modelo de 1,7B y despliegue local para equipos que quieran evaluar la viabilidad de un asistente especializado de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el examen interno del autor:

| Evaluacion | Modelo base | Modelo afinado | Delta |
|---|---|---|---|
| Examen EV Charging Technician (160 preguntas, F1 por conjunto de tokens) | 0,2466 | 0,6996 | +0,4530 |

Advertencia del propio autor: la evaluacion mide aprendizaje de plantillas y ejercicios sinteticos, no dominio real de la materia.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,0 GB en cuantizacion Q4_K_M (tamano del archivo GGUF), mas la sobrecarga del runtime; en la practica, entre 1,5 y 2,5 GB de memoria total segun contexto y backend.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 4 GB o mas de VRAM es suficiente, y el modelo puede ejecutarse integramente en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (por ejemplo, series RTX 30/40 con 4 GB o mas), y tambien en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-ev-charging-technician`) y cualquier runner compatible con llama.cpp. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EV Charging Technician Specialist (este modelo) | 1,7B | No disponible | Especialista en carga de VE, afinado sobre SmolLM2-1.7B | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B (modelo base) | 1,7B | No disponible en la informacion proporcionada | Modelo generalista pequeno en ingles | Apache-2.0 | Hugging Face |
| Otros especialistas de nicho sobre modelos de 1-2B | No disponible | No disponible | Afinados de dominio con adaptadores fusionados | Variable | Variable |

La comparativa se limita al modelo base, ya que la informacion proporcionada no identifica alternativas equivalentes de dominio publicadas. Frente al base, el especialista sacrifica generalidad a cambio de un mejor ajuste a preguntas de carga de VE segun el examen interno del autor.

## Limitaciones y advertencias

- Riesgo de alucinacion alto: el autor advierte explicitamente de que el modelo "puede ser fluido y estar equivocado"; cualquier dato critico debe verificarse contra fuentes primarias.
- La mejora medida procede de ejercicios sinteticos con plantillas; el propio autor senala que el delta demuestra aprendizaje de plantillas y no dominio real de la materia.
- No es instruccion electrica autorizada: es material educativo y de estudio. Las instalaciones y reparaciones deben seguir las instrucciones del fabricante, la NEC Article 625 y las normas del AHJ y de la compania electrica, y ser realizadas por electricistas autorizados.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no disponible; al derivar de un modelo de 1,7B, es previsible que sea limitada, aunque no se confirma en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; el autor no impone restricciones adicionales documentadas, pero el uso en produccion de un modelo de este tamano y con estas tasas de error exige validacion humana.
- Senales de adopcion nulas en el momento de la consulta (0 descargas, 0 likes) y fecha de creacion futura en los metadatos, lo que sugiere un repositorio recien publicado o de caracter experimental.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no es adecuado para pipelines que dependan de ellas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ev-charging-technician
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ev-charging-technician
- Kits Pro del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
