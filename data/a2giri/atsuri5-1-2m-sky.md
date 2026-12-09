# a2giri/atsuri5-1.2M-sky

## Resumen

atsuri5-1.2M-sky es un modelo de la familia atsuri5 publicado por el usuario a2giri en Hugging Face. Se presenta como un ajuste fino (finetune) del modelo base a2giri/atsuri5-ja-2M, especializado en la tarea de respuesta a preguntas (question-answering) y orientado exclusivamente al idioma japones. El nombre sugiere un tamano de aproximadamente 1,2 millones de parametros, lo que lo situa en la categoria de modelos extremadamente pequenos, aunque este dato no se confirma de forma explicita en la informacion disponible.

El modelo se ha entrenado sobre el dataset hotchpotch/fineweb-2-edu-japanese, una coleccion de texto japones de caracter educativo derivada de FineWeb-2. La relevancia de este modelo es limitada en terminos de rendimiento general, pero resulta de interes para experimentacion con modelos minimos en japones, prototipado rapido y estudios de destilacion o ajuste fino sobre arquitecturas de muy bajo coste computacional.

No se dispone de informacion sobre arquitectura interna, contexto maximo, licencia ni formato de pesos en la model card publicada. El repositorio tiene un tamano de 0,0 GB, lo que es coherente con un modelo de muy pocos parametros o con un repositorio que no incluye los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 1,2 millones (inferido del nombre, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card. Por el nombre y el tamano declarado, se trata presumiblemente de un transformer de muy pequenas dimensiones, pero no se confirma el tipo de atencion, el numero de capas ni la dimension del embedding. El modelo es un ajuste fino del checkpoint a2giri/atsuri5-ja-2M, que a su vez parece formar parte de una serie de modelos japoneses de tamano creciente o decreciente dentro del mismo proyecto.

El entrenamiento se ha realizado sobre el dataset hotchpotch/fineweb-2-edu-japanese, una seleccion de contenido japones de caracter educativo. No se especifica el numero de tokens utilizados, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Respuesta a preguntas en japones: es la tarea declarada en el pipeline tag del modelo.
- Generacion de texto en japones, limitada por el tamano extremadamente reducido del modelo.
- Comprension lectora basica sobre pasajes en japones, si el entrenamiento incluyo pares pregunta-respuesta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del japones.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Experimentacion academica con modelos minimos en japones: util para estudiar el comportamiento de modelos de muy pocos parametros en tareas de QA y comparar con modelos mayores de la misma familia.
- Prototipado de pipelines de QA en japones: permite validar la infraestructura de inferencia y el formateo de datos antes de migrar a un modelo de mayor tamano.
- Docencia y demostraciones: adecuado para explicar el funcionamiento de un modelo de lenguaje a estudiantes sin requerir hardware especializado.
- Pruebas de destilacion o ajuste fino: sirve como punto de partida para experimentos de entrenamiento sobre datasets japoneses con coste computacional minimo.
- Generacion de respuestas cortas en japones para entornos con recursos muy limitados, como dispositivos embebidos o pruebas de concepto.
- Evaluacion de datasets: permite comprobar rapidamente la calidad y el formato del dataset fineweb-2-edu-japanese en tareas de QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la mayoria de cuantizaciones, dado el tamano presumiblemente muy reducido del modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable la inferencia en CPU.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o superiores, y en la mayoria de CPUs modernas.
- Opciones de despliegue: llama.cpp, Ollama, transformers con PyTorch o cualquier runtime compatible con el formato de pesos, que no se especifica.
- Latencia y throughput estimados: no disponibles, aunque por el tamano se espera una latencia muy baja en CPU y GPU.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con otros modelos. El modelo pertenece a una familia propia (atsuri5) de la que no se han documentado benchmarks ni caracteristicas tecnicas comparables. Se indica "no disponible".

## Limitaciones y advertencias

- El tamano extremadamente reducido limita severamente la calidad y coherencia de las respuestas.
- Riesgo elevado de alucinacion y de respuestas incoherentes, especialmente fuera del dominio del dataset de entrenamiento.
- Solo soporta japones; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite el uso comercial.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset educativo japones puede heredar sesgos de dicha fuente.
- No se especifica el formato de pesos ni el contexto maximo, lo que dificulta su integracion en produccion.
- El repositorio tiene un tamano de 0,0 GB, lo que sugiere que los pesos podrian no estar incluidos o que el modelo es de muy pocos parametros.

## Enlaces

- Hugging Face: https://huggingface.co/a2giri/atsuri5-1.2M-sky
- Modelo base: https://huggingface.co/a2giri/atsuri5-ja-2M
- Dataset de entrenamiento: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
