# 201STS102/STS_B_V14

## Resumen

STS_B_V14 es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, publicado por el usuario 201STS102 en Hugging Face. Se trata de un ajuste fino de un modelo base de la familia Qwen3.5, con 755.465.024 parametros totales almacenados en safetensors y un tamano de repositorio de 2,1 GB. Su proposito declarado no es actuar como asistente general, sino resolver tareas verificables de aritmetica, conversion de unidades, instrucciones, formato y conocimiento basico.

El modelo se publica bajo licencia Apache 2.0 y soporta espanol e ingles. La model card indica que se entrena en local y se publica automaticamente cuando supera un examen fijo de 120 preguntas, en el que esta version obtiene un 75,67% global. La version anterior de referencia es STS_B_V11.

Su relevancia practica es limitada pero concreta: es un modelo pequeno, con licencia permisiva y formato compatible con transformers, orientado a tareas acotadas y verificables mas que a conversacion abierta. La puntuacion desglosada por categorias revela un perfil muy desigual, con dominio de conocimiento y formato pero una debilidad marcada en logica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen3.5, segun el modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B` |
| Parametros totales | 755.465.024 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~0,6B activos, sin confirmacion en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye tag `gguf`, lo que indica disponibilidad de pesos cuantizados en formato GGUF) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un ajuste fino de `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un modelo de arquitectura Mixture of Experts de la familia Qwen3.5. El nombre del modelo base sugiere aproximadamente 0,8B parametros totales con unos 0,6B activos por token, aunque esta cifra no se confirma de forma explicita en la informacion proporcionada. Los pesos publicados suman 755.465.024 parametros.

El entrenamiento se describe como local y con un criterio de publicacion automatico basado en superar un examen fijo de 120 preguntas. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado convencional. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card unicamente caracteriza el modelo como pequeno y orientado a tareas verificables.

## Capacidades

- Generacion de texto en espanol e ingles.
- Aritmetica basica y de varios pasos, con una puntuacion del 73,9% en la categoria aritmetica del examen interno.
- Conversion y manejo de unidades, con un 95,0% en la categoria de unidades.
- Conocimiento basico, con un 100,0% en la categoria de conocimiento del examen.
- Cumplimiento de instrucciones y formato estructurado, con un 100,0% en formato y un 74,1% en instrucciones.
- Manipulacion de simbolos, con un 70,8% en la categoria de simbolos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la baja puntuacion en logica (9,5%) sugiere una capacidad muy limitada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Validacion de expresiones aritmeticas en pipelines de datos: el modelo puede comprobar y resolver operaciones sencillas con una fiabilidad razonable (73,9% en aritmetica), integrandose como paso de verificacion en procesos ETL.
- Conversion de unidades en interfaces tecnicas: con un 95,0% en la categoria de unidades, es adecuado para normalizar magnitudes (longitud, masa, temperatura) en formularios o APIs de ingenieria.
- Generacion de respuestas con formato estricto: su 100,0% en formato lo hace util para producir salidas JSON, CSV o plantillas fijas en entornos donde el esquema no puede fallar.
- Clasificacion y extraccion de conocimiento basico: con un 100,0% en conocimiento, puede emplearse para responder preguntas factuales acotadas dentro de un dominio cerrado y verificado.
- Asistente de soporte en tareas de instruccion simple: con un 74,1% en instrucciones, sirve para comandos directos de un solo paso en herramientas internas, no para dialogos abiertos.
- Prototipado rapido y experimentacion local: al ser un modelo pequeno (755M parametros, repo de 2,1 GB) con licencia Apache 2.0 y pesos GGUF, permite desplegar y probar en hardware modesto sin coste de licencia.
- Filtrado previo en cascada: puede actuar como primer nivel de un sistema mayor, resolviendo consultas triviales y derivando las complejas a un modelo de mayor tamano.

## Benchmarks y rendimiento

Resultados del examen interno del proyecto (120 preguntas), segun la model card:

| Categoria | Puntuacion |
|---|---|
| Global | 75,67% |
| Aritmetica | 73,9% |
| Conocimiento | 100,0% |
| Formato | 100,0% |
| Instrucciones | 74,1% |
| Logica | 9,5% |
| Simbolos | 70,8% |
| Unidades | 95,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 755M parametros, en precision completa (fp32) requiere aproximadamente 3 GB; en fp16, unos 1,5 GB; en cuantizacion de 4 bits, en torno a 0,5-0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar el modelo en fp16 sin problema. Para despliegues en servidor, A100 o H100 son innecesarias pero compatibles.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM, e incluso en CPU para inferencia con GGUF.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante los pesos GGUF del repo, y potencialmente vLLM o TGI si la arquitectura MoE esta soportada por dichos motores (no confirmado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| STS_B_V14 | 755M (MoE) | no disponible | Apache 2.0 | Ajuste fino especializado en tareas verificables |
| Modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B` | ~0,8B | no disponible | no disponible | Base del ajuste, sin las modificaciones de STS_B_V14 |
| STS_B_V11 | no disponible | no disponible | no disponible | Version anterior del mismo proyecto, con menor puntuacion en el examen interno |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente general: la model card lo declara explicitamente y su uso debe restringirse a tareas verificables y acotadas.
- Razonamiento logico muy debil: 9,5% en la categoria de logica del examen interno, lo que desaconseja su uso en problemas de inferencia compleja o multi-paso.
- Riesgo de alucinacion en conocimiento abierto: aunque obtiene un 100,0% en conocimiento dentro del examen fijo, este esta disenado para el proyecto y no garantiza veracidad fuera de ese conjunto.
- Idiomas limitados a espanol e ingles; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base conviene verificar las condiciones de dicho modelo base antes de explotarlo en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La model card no documenta el proceso de entrenamiento ni el dataset, lo que dificulta la reproducibilidad y la evaluacion de riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/201STS102/STS_B_V14
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
