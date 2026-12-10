# 201STS102/STS_A_B_V2

## Resumen

STS_A_B_V2 es un modelo de lenguaje de tipo texto generativo publicado por el usuario 201STS102 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, una variante de tipo Mixture of Experts (MoE) de la familia Qwen 3.5 con aproximadamente 0,8 mil millones de parametros totales y 0,6 mil millones activos por token. El modelo final cuenta con 755.465.024 parametros reales segun los pesos en safetensors, y esta disponible en formatos safetensors y GGUF.

El modelo se presenta como una version de la familia STS_A_B, entrenada en local y publicada de forma automatica tras superar un examen fijo de 120 preguntas del proyecto. La puntuacion obtenida es del 30,83 %, con un rendimiento muy desigual por categorias: destaca en conocimiento (83,3 %) y unidades (52,9 %), mientras que falla por completo en logica (0,0 %) y obtiene resultados bajos en aritmetica (20,8 %) e instrucciones (25,0 %).

Su relevancia es limitada y acotada: no es un asistente general, sino un modelo pequeno orientado a tareas verificables y a la experimentacion con arquitecturas MoE de bajo coste computacional. Su licencia Apache 2.0 y su reducido tamano lo hacen adecuado para pruebas en hardware de consumo, pero su calidad global es insuficiente para despliegues en produccion que requieran razonamiento fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE), familia Qwen 3.5 (tag `qwen3_5_moe_text`) |
| Parametros totales | 755.465.024 |
| Parametros activos | 0,6B (segun el nombre del modelo base, A0.6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en el repositorio; niveles concretos no disponibles |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Libreria | transformers |
| Tamano del repositorio | 2,1 GB |
| Modelo base | bayliner1980/Qwen3.5-0.8B-MoE-A0.6B |
| Compatibilidad con endpoints | si (`endpoints_compatible`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen3.5-0.8B-MoE-A0.6B`: un transformer con capas de mezcla de expertos (MoE) en el que solo se activan aproximadamente 0,6 mil millones de parametros por token de los 0,8 mil millones totales. Esta configuracion reduce el coste de inferencia respecto a un modelo denso del mismo tamano total, a costa de una mayor complejidad de enrutamiento. El tag de la libreria indica que se ejecuta con `transformers` y que los pesos estan en safetensors, con una version GGUF adicional para despliegue en CPU o GPU de consumo.

El fine-tuning se realizo en local a partir del modelo base y se publico automaticamente tras superar el examen fijo del proyecto (120 preguntas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La model card solo indica que el modelo esta orientado a tareas verificables: aritmetica, unidades, instrucciones, formato y conocimiento basico.

## Capacidades

- Generacion de texto y conversacion basica en espanol e ingles.
- Conocimiento general basico: es la categoria con mejor resultado en el examen del proyecto (83,3 %).
- Conversion de unidades y manejo de formato: rendimiento moderado (52,9 % y 50,0 % respectivamente).
- Aritmetica simple: rendimiento bajo (20,8 %), no apto para calculos fiables.
- Seguimiento de instrucciones: rendimiento bajo (25,0 %).
- Razonamiento logico: sin aciertos en el examen (0,0 %), capacidad practicamente nula en esta categoria.
- Manejo de simbolos: rendimiento bajo (30,0 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado y experimentacion con arquitecturas MoE de bajo coste: el modelo permite probar pipelines de inferencia con `transformers` y GGUF en hardware modesto, gracias a sus 0,6B parametros activos y su licencia Apache 2.0.
- Clasificacion y respuesta a preguntas de conocimiento general: su mejor categoria (83,3 %) lo hace util para tareas de recuperacion de hechos basicos en espanol e ingles, siempre con verificacion posterior.
- Normalizacion y conversion de unidades: con un 52,9 % de acierto, puede emplearse como componente auxiliar en tareas de parseo de magnitudes, combinado con reglas deterministicas.
- Generacion de texto con formato controlado: su 50,0 % en formato sugiere que puede usarse para tareas simples de estructuracion de salida, como plantillas o respuestas con campos fijos, en entornos de prueba.
- Educacion y demostraciones: sirve para ilustrar el comportamiento de un modelo MoE pequeno y comparar su rendimiento por categorias en un examen fijo, util en docencia o divulgacion.
- Base para fine-tuning posterior: al ser un modelo pequeno con licencia permisiva, puede servir como punto de partida para ajustes especificos en dominios acotados donde no se requiera razonamiento logico ni aritmetico.
- Evaluacion de infraestructura de despliegue: su tamano reducido permite validar configuraciones de vLLM, llama.cpp u Ollama antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados del examen fijo del proyecto (120 preguntas), segun la model card:

| Categoria | Puntuacion |
|---|---|
<<<<<<< HEAD
| Aritmetica | 20,8 % |
| Conocimiento | 83,3 % |
| Formato | 50,0 % |
| Instrucciones | 25,0 % |
| Logica | 0,0 % |
| Simbolos | 30,0 % |
| Unidades | 52,9 % |
| **Total** | **30,83 %** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.
=======
| Aritmetica | 20,8 % |
| Conocimiento | 83,3 % |
| Formato | 50,0 % |
| Instrucciones | 25,0 % |
| Logica | 0,0 % |
| Simbolos | 30,0 % |
| Unidades | 52,9 % |
| Total | 30,83 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.
>>>>>>> 1e7834a391f2e95b97d6b0c7b1b1b1b1b1b1b1b1

## Requisitos de hardware

- VRAM estimada para inferencia: con 755 millones de parametros totales y 0,6B activos, en precision FP16 requiere aproximadamente 1,5 GB de VRAM; en cuantizacion de 8 bits, alrededor de 0,8 GB; en 4 bits, en torno a 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16, como una GTX 1650, RTX 3050 o superior. Para mayor throughput, una RTX 4090 o A100 no son necesarias pero acelerarian la inferencia.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo e incluso en CPU con la version GGUF.
- Opciones de despliegue: `transformers` (libreria indicada en la model card), llama.cpp y Ollama mediante el archivo GGUF, y potencialmente vLLM o TGI si el modelo base es compatible (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una latencia baja en GPU de consumo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|---|
| STS_A_B_V2 | 755M | 0,6B | no disponible | Apache 2.0 | 30,83 % en examen propio de 120 preguntas |
| Qwen2.5-0.5B | 0,5B | denso | 32K (segun version) | Apache 2.0 | No comparable directamente; sin datos del examen propio |
| SmolLM2-360M | 360M | denso | 8K (segun version) | Apache 2.0 | No comparable directamente |
| Qwen3.5-0.8B-MoE-A0.6B (base) | 0,8B | 0,6B | no disponible | no disponible | No disponible |

La comparacion directa con alternativas es limitada porque el examen del proyecto es propio y no se ha aplicado a los modelos comparables. Los modelos citados son referencias de tamano similar en la categoria de modelos pequenos, pero no se dispone de sus resultados en el mismo examen ni de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento global bajo: 30,83 % en el examen del proyecto, insuficiente para tareas que requieran fiabilidad.
- Razonamiento logico nulo: 0,0 % de acierto en la categoria de logica, lo que descarta su uso en tareas deductivas.
- Aritmetica debil: 20,8 %, no apto para calculos sin verificacion externa.
- Seguimiento de instrucciones limitado: 25,0 %, con riesgo de ignorar o malinterpretar ordenes complejas.
- No es un asistente general: la propia model card lo advierte; su uso debe limitarse a tareas verificables y acotadas.
- Riesgo de alucinacion: no se documenta mitigacion; al ser un modelo pequeno con conocimiento basico, es probable que genere informacion incorrecta con seguridad aparente.
- Idiomas limitados a espanol e ingles; no se garantiza comportamiento en otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica como experimento.
- Procedencia automatica: la publicacion se realizo de forma automatica tras superar el examen, sin documentacion adicional sobre el proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/201STS102/STS_A_B_V2
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Version anterior mencionada: `STS_A_B_V1` (no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
