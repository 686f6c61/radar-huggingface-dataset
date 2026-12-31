# ambitionmagician/drbrentallenjensen-ev-charging-technician

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-ev-charging-technician` es un ajuste especializado y cuantizado en GGUF (Q4_K_M) del modelo base `HuggingFaceTB/SmolLM2-1.7B`, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el paraguas de Radical Blueprinting Research. Su objetivo declarado es ser un asistente de estudio y consulta rapida sobre tecnicas de carga de vehiculos electricos: niveles de carga (Level 1 y Level 2), conectores de carga rapida DC, estrategias de gestion de carga, capacidad de cuadro electrico, puesta a tierra, proteccion, curva de carga y estado de carga de la bateria.

Se trata de una version gratuita de demostracion, orientada a ejecutarse localmente en un portatil sin dependencia de la nube ni de cuentas de usuario, lo que permite su uso en campo o sin conectividad. Por su tamano (aproximadamente 1.700 millones de parametros) y su cuantizacion Q4_K_M, es un modelo adecuado para entornos con recursos muy limitados y para la consulta puntual, no para tareas generalistas.

El autor declara una mejora medida en su propio conjunto de evaluacion interno: F1 por conjunto de tokens pasa de 0,2466 en el base a 0,6996 en el ajustado, una diferencia de +0,4530. No obstante, el propio autor advierte que esa evaluacion se basa en ejercicios sinteticos con plantillas, por lo que mide principalmente aprendizaje de plantillas y no dominio real del tema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-1.7B), con adaptador especializado fusionado |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del modelo base `HuggingFaceTB/SmolLM2-1.7B`, un transformer decoder-only de aproximadamente 1.700 millones de parametros. Sobre ese base se ha fusionado un adaptador entrenado especificamente para el dominio de tecnicas de carga de vehiculos electricos, y el resultado se ha exportado a GGUF con cuantizacion Q4_K_M (aproximadamente 1,0 GB, segun indica la model card, y 1,1 GB de tamano total del repositorio en el Hub).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. El autor si describe que los datos de ajuste incluyen ejercicios sinteticos con plantillas ("templated synthetic drills"), y que su evaluacion interna se realizo sobre un examen de 160 preguntas de tecnicas de carga de vehiculos electricos. La propia model card aclara que las plantillas de respuesta recurrentes en el conjunto de entrenamiento invalidan una interpretacion optimista de la mejora medida.

## Capacidades

- Generacion de texto en ingles centrada en el dominio de tecnicas de carga de vehiculos electricos.
- Explicacion de conceptos de carga: carga Level 1 y Level 2, conectores de carga rapida DC y curva de carga.
- Estimacion de energia, coste y tiempo de carga a partir de parametros basicos introducidos por el usuario.
- Comparacion de opciones de carga domestica y en el puesto de trabajo.
- Ayuda para comprender conceptos de cuadro electrico, puesta a tierra y proteccion.
- Preparacion de preguntas para un electricista cualificado o para el responsable de la instalacion.
- Uso como asistente de estudio: formular cuestionarios, recorrer ejemplos resueltos y explicar ideas de forma sencilla.
- Uso offline en portatil mediante GGUF y cualquier runner compatible con llama.cpp.
- No se documentan capacidades de tool calling, function calling, razonamiento en multiples pasos, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistencia de estudio para tecnicos de carga de vehiculos electricos en formacion: el modelo responde preguntas sobre niveles de carga, conectores y proteccion sin necesidad de conexion a Internet, lo que resulta adecuado para estudio en campo o sin acceso a la red.
- Explicacion de la ralentizacion de una sesion de carga: dado un escenario descrito por el usuario, el modelo puede articular la relacion entre curva de carga, estado de carga de la bateria y potencia disponible en el punto, orientando al usuario hacia las causas mas habituales.
- Estimacion de coste, energia y tiempo de carga: a partir de datos de potencia del inversor o del cuadro, capacidad de la bateria y tarifa local, puede servir para hacer un calculo aproximado de referencia antes de consultar fuentes primarias.
- Comparativa de opciones de carga domestica frente a carga en puesto de trabajo: el modelo puede enumerar ventajas e inconvenientes que ayuden al usuario a elaborar su propia lista de criterios antes de decidir o consultar a un profesional.
- Preparacion de preguntas para un electricista cualificado: al describir una instalacion domestica, el modelo puede sugerir que preguntas concretas formular sobre cuadro electrico, protecciones, puesta a tierra y normativa aplicable.
- Generacion de cuestionarios de repaso para autoevaluacion: el modelo puede proponer preguntas sobre nomenclatura, conectores y curvas de carga y corregir las respuestas dadas por el estudiante, con la advertencia de que puede cometer errores.
- Apoyo documental sin conectividad: en un portatil sin acceso a Internet, el modelo funciona como ficha tecnica de bolsillo para resolver dudas terminologicas, util en entornos con conectividad limitada.

## Benchmarks y rendimiento

La unica metrica publicada por el autor es su evaluacion propia:

| Evaluacion | Base | Modelo ajustado | Delta |
|---|---|---|---|
| F1 media de conjunto de tokens sobre examen interno de 160 preguntas | 0,2466 | 0,6996 | +0,4530 |

Segun la model card, el umbral exigido era un delta mayor o igual a +0,05. El autor advierte que las plantillas de respuesta recurrentes entre entrenamiento y evaluacion hacen que estas cifras midan aprendizaje de plantillas y no dominio especifico real.

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamano del archivo GGUF Q4_K_M: aproximadamente 1,0 GB, segun la model card; el repositorio del Hub ocupa 1,1 GB.
- VRAM estimada para inferencia: alrededor de 1,2 - 1,5 GB para el GGUF Q4_K_M, lo que deja margen para bucles de generacion y contexto. No se ha publicado un calculo exacto.
- GPU recomendadas: no hay requisitos especificos publicados; al ser un modelo de alrededor de 1.700 millones de parametros en cuantizacion Q4, funciona en GPU de nivel consumidor como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y tambien se recomienda ejecutarlo en CPU.
- Cabe en GPU de nivel consumidor: si, en la practica totalidad de GPU con al menos 2 GB de VRAM libres y en portatiles modernos con CPU de varias decenas de miles de millones de operaciones por segundo.
- Despliegue: Ollama (comando documentado en la model card), cualquier runner compatible con llama.cpp y, en general, herramientas que consuman ficheros GGUF.
- Latencia y throughput estimados: no disponibles. Por el tamano y la cuantizacion, la generacion en CPU en un portatil habitual puede ser de decenas de tokens por segundo; no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica publicada | Licencia | Disponible en |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-ev-charging-technician | 1.711.376.384 | no disponible | F1 0,6996 en examen interno de 160 preguntas (base 0,2466) | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B (modelo base) | aproximadamente 1.700 millones | no disponible en esta informacion | no disponible | Apache-2.0 | Hugging Face |
| Llama 3.2 3B | aproximadamente 3.200 millones | no disponible en esta informacion | no disponible en esta informacion | Llama 3.2 Community License | Hugging Face y Ollama |
| Gemma 2 2B | aproximadamente 2.000 millones | no disponible en esta informacion | no disponible en esta informacion | Gemma Terms of Use | Hugging Face |

Nota: para las alternativas comparativas, el autor de esta ficha no dispone de datos de benchmark verificados en la informacion proporcionada; la comparativa debe leerse como orientativa por tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: no se han publicado estudios de sesgo. Al estar entrenado con datos sinteticos de dominio muy reducido, puede reproducir sesgos propios de los ejercicios con plantilla con los que se ajusto.
- Riesgo de alucinacion: el autor lo declara explicitamente ("it can be fluent and wrong"). Este modelo puede generar afirmaciones tecnicas plausibles pero incorrectas en instalaciones electricas y en calculos de carga.
- Limitaciones de contexto: la longitud de contexto no ha sido publicada en la informacion disponible; no se recomienda asumir ventanas amplias.
- Idioma: soporta unicamente ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion; la unica obligacion es conservar los avisos de copyright y licencia. No se han documentado restricciones adicionales.
- Caveat de produccion: es una demostracion educativa, no una instruccion electrica licenciada. La model card pide seguir las instrucciones del fabricante, la NEC Articulo 625, la autoridad competente (AHJ) y las reglas de la compania electrica; las instalaciones y reparaciones solo deben realizarlas electricistas cualificados.
- Advertencia metodologica: la mejora reportada en F1 se obtuvo sobre preguntas con plantillas recurrentes respecto a los ejercicios de entrenamiento; no debe interpretarse como evidencia de dominio general.
- Limitacion de dominio: fuera de los temas de carga de vehiculos electricos las respuestas seran de mucha menor calidad que las de un modelo generalista del mismo tamano.
- Recomendacion: cualquier dato que se utilice para decisiones tecnicas debe verificarse en fuentes primarias.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ev-charging-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ev-charging-technician
- Kim de kits Pro del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
