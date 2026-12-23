# Lucasgitguy-co/wiki-model-GGUF

## Resumen

wiki-model-GGUF es la distribucion en formato GGUF de Lucasgitguy-co/wiki-model, un fine-tune de SmolLM2-135M orientado a generar hechos breves, responder preguntas y corregir afirmaciones falsas. Lo publica el usuario Lucasgitguy-co y esta pensado para ejecutarse en llama.cpp y en aplicaciones construidas sobre el, con un peso total de 134.515.008 parametros y un repositorio de 0,8 GB que incluye varias cuantizaciones.

El modelo no usa plantilla de chat: consume etiquetas especificas (`<fact>`, `<q>`, `<fix>` y `<ctx>`) que delimitan la tarea y, opcionalmente, el texto fuente. Su entrenamiento se apoya en datos derivados de Wikipedia y en el dataset FactfulDataset, y esta disponible bajo licencia Apache-2.0, con datos derivados de Wikipedia bajo CC BY-SA 4.0.

Su relevancia practica reside en el tamano: al tratarse de un modelo de 135 millones de parametros, las cuantizaciones F16 (0,271 GB), Q8_0 (0,145 GB) y Q4_K_M (0,105 GB) caben en cualquier equipo, lo que permite desplegar un generador de hechos y respuestas factuales en entornos con recursos muy limitados. La model card advierte, no obstante, que sin texto de contexto solo entre el 5 y el 12 % de los hechos generados resultaron respaldados en la evaluacion de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, y variantes dinamicas Q3_K_M, Q4_K_M y Q5_K_M con imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (datos derivados de Wikipedia bajo CC BY-SA 4.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M, un transformer decoder-only de 134.515.008 parametros, ajustado mediante fine-tuning para tres tareas concretas: escribir hechos cortos sobre un tema, responder preguntas y corregir afirmaciones falsas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas como RLHF o DPO.

Los datos de entrenamiento proceden de tres fuentes declaradas: Lucasgitguy-co/wiki-model-facts, wikimedia/structured-wikipedia y Bulutthecat/FactfulDataset. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp (checkout `1b6935b`); como el modelo fuente se guardo con transformers 5, fue necesario reescribir dos campos para el conversor (`rope_parameters.rope_theta` con valor 100000 copiado a `rope_theta`, y la lista `extra_special_tokens` convertida en `additional_special_tokens`), sin modificar los pesos.

Las variantes dinamicas (`*-dyn-*.gguf`) se generaron con una matriz de importancia (`imatrix.gguf`) propia del modelo, asignando mas bits a embeddings, salida, atencion V, FFN down y bloques de borde. La model card reporta divergencia KL frente a BF16 en texto no visto por la imatrix: Q3_K_M dinamico 0,073195 frente a 0,194243 del cuantizado plano; Q4_K_M dinamico 0,015368 frente a 0,05093; Q5_K_M dinamico 0,009106 frente a 0,036116.

## Capacidades

- Generacion de hechos breves sobre un tema mediante la etiqueta `<fact> ... </fact>`.
- Respuesta a preguntas mediante la etiqueta `<q> ... </q>`.
- Correccion de afirmaciones falsas mediante la etiqueta `<fix> ... </fix>`.
- Respuesta condicionada a texto fuente mediante `<ctx> ... </ctx>` combinado con `<q>`.
- Generacion de texto en ingles; no se declaran otros idiomas.
- No dispone de plantilla de chat; el control de la tarea se realiza exclusivamente con etiquetas.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- El modo `--grounded` del paquete Python (indice BM25 de Wikipedia) no forma parte de estos ficheros GGUF.

## Casos de uso

- Generacion de fichas factuales breves: el modelo recibe `<fact> tema </fact>` y devuelve una frase corta, util para poblar glosarios o resumenes de entidades en pipelines de bajo coste.
- Respuesta a preguntas frecuentes en ingles: con `<q> pregunta </q>` se obtienen respuestas concisas, adecuadas para asistentes de documentacion tecnica donde el coste por consulta debe ser minimo.
- Deteccion y correccion de afirmaciones erroneas: la etiqueta `<fix>` permite pasar una frase falsa y obtener una version corregida, aplicable a revision de contenidos o a sistemas de control de calidad editorial.
- Respuesta anclada a documentacion propia: introduciendo el texto en `<ctx>` y la pregunta en `<q>` se obtiene una respuesta limitada al contexto aportado, lo que reduce el riesgo de alucinacion en comparacion con el modo sin contexto.
- Prototipado en local y en dispositivos con pocos recursos: con 0,105 GB en Q4_K_M y 0,271 GB en F16, el modelo se ejecuta en CPU y en GPU de gama baja mediante llama.cpp, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir pares de pregunta y respuesta o hechos breves en ingles para aumentar datasets de entrenamiento de modelos mayores.
- Integracion en aplicaciones de escritorio o moviles basadas en llama.cpp: al no requerir plantilla de chat y usar etiquetas simples, la integracion en clientes ligeros se reduce a construir la cadena de prompt adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta datos de evaluacion interna:

| Metrica | Resultado |
|---|---|
| Hechos respaldados en modo sin contexto (evaluacion de origen) | 5-12 % |
| Coincidencia de ids de token con el tokenizador de transformers | Si |
| Salida greedy del fichero F16 frente a transformers (float32), 4 prompts de 40 tokens | Identica |
| Verificacion de Q8_0 y Q4_K_M | Comprobacion puntual: misma respuesta en un prompt |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,27 GB en F16, 0,15 GB en Q8_0 y 0,11 GB en Q4_K_M, segun los tamanos de fichero declarados.
- GPU recomendadas: no se especifican; por tamano, el modelo cabe en cualquier GPU consumer, incluidas las de gama de entrada, y tambien se ejecuta en CPU.
- Cabe en GPU consumer: si, en todas las cuantizaciones publicadas.
- Opciones de despliegue: llama.cpp (probado con la version 1.0.0, build 12359) y aplicaciones construidas sobre llama.cpp; la model card muestra el uso con `llama-completion -m wiki-model-Q8_0.gguf -no-cnv --temp 0 -n 100 -p "<q> Who wrote Hamlet? </q>"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| wiki-model-GGUF | 134.515.008 | no disponible | en | Apache-2.0 | GGUF |
| SmolLM2-135M (modelo base) | 135M (aproximado; dato no detallado en la informacion) | no disponible | no disponible | no disponible en la informacion | safetensors y GGUF (fuera de esta ficha) |
| Alternativas de 135M orientadas a hechos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos del mismo tamano o de la misma tarea no puede completarse con los datos proporcionados; solo se conoce la relacion de dependencia respecto a SmolLM2-135M, del que este modelo es un fine-tune.

## Limitaciones y advertencias

- Riesgo alto de alucinacion sin contexto: en la evaluacion de origen solo el 5-12 % de los hechos generados en modo sin contexto resultaron respaldados. Para respuestas fiables debe aportarse texto en `<ctx>`.
- El modo `--grounded` del paquete Python, que usa un indice BM25 de Wikipedia, no esta incluido en estos ficheros GGUF.
- El paquete Python bloquea repeticiones de 4-gramas dentro de la respuesta; llama.cpp no lo hace por defecto, por lo que pueden aparecer repeticiones.
- No tiene plantilla de chat: usar el modelo como chat convencional sin adaptar las etiquetas producira resultados fuera de distribucion.
- Solo soporta ingles; no se declaran capacidades multilingues.
- La longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: los pesos estan bajo Apache-2.0, pero los datos derivados de Wikipedia estan bajo CC BY-SA 4.0, lo que puede implicar obligaciones de atribucion y comparticion si se redistribuyen contenidos derivados.
- Las cuantizaciones Q8_0 y Q4_K_M solo fueron comprobadas de forma puntual en un prompt; la verificacion de equivalencia completa se realizo unicamente con el fichero F16.
- La model card indica que la conversion requirio reescribir dos campos de configuracion para el conversor; otras herramientas que lean los pesos originales pueden necesitar ajustes equivalentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Directorio de calibracion: https://huggingface.co/Lucasgitguy-co/wiki-model/tree/main/calibration
- Herramienta de cuantizacion dinamica: https://github.com/Gitguy268/lvw-calibrate
- Dataset Lucasgitguy-co/wiki-model-facts: no disponible (enlace no incluido en la informacion)
- Dataset wikimedia/structured-wikipedia: no disponible (enlace no incluido en la informacion)
- Dataset Bulutthecat/FactfulDataset: no disponible (enlace no incluido en la informacion)
