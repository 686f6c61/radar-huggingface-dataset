# gplsi/Llama-3.2-1B-DBpediaArchivo-StructSelect-Q1-e1

## Resumen

Llama-3.2-1B-DBpediaArchivo-StructSelect-Q1-e1 es un modelo de lenguaje causal especializado en la generacion de ontologias, desarrollado por el grupo GPLSI de la Universidad de Alicante. Parte del checkpoint base meta-llama/Llama-3.2-1B, al que se le aplico una epoca de preentrenamiento continuado (continual pretraining, CPT) sobre Q1, un subconjunto de DBpedia Archivo seleccionado por criterios estructurales. El modelo no es un asistente conversacional de proposito general: su tarea es continuar fragmentos RDF/OWL serializados en Turtle, generando tripletas coherentes con la ontologia de entrada.

El trabajo que lo introduce, "Quality over Quantity: Ontology Dataset Selection for Efficient Triple Generation in LLMs" (Canal-Esteve et al., 2026), aborda un problema concreto: el coste de adaptar modelos de lenguaje a la generacion de tripletas ontologicas cuando el corpus disponible es enorme y de calidad heterogenea. La aportacion principal es el criterio de seleccion Q1, que prioriza ontologias con estructura rica (jerarquia de clases, relaciones no taxonomicas y densidad de propiedades) en lugar de volumen bruto de tokens.

Con 1.235.814.400 parametros y un repositorio de 2,5 GB, el modelo es deliberadamente pequeno: la hipotesis del paper es que una seleccion de datos cuidadosa permite reducir drasticamente la tasa de error en la generacion de tripletas con un coste de entrenamiento minimo (11,15 horas de GPU en A100 de 40 GB). La evaluacion reportada muestra una tasa media de error del 1,7% frente al 6,6% del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), heredada de Llama 3.2 1B |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128K tokens) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el dominio de uso es RDF/OWL en Turtle, independiente del idioma natural) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,5 GB |
| Modelo base | meta-llama/Llama-3.2-1B |
| Dataset de entrenamiento | gplsi/DBpediaOntoTrain (subconjunto Q1) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 1B original: un transformer decoder-only denso con atencion causal, sin modificaciones estructurales. El ajuste consiste en una epoca de preentrenamiento continuado con objetivo de modelado de lenguaje causal sobre texto Turtle, utilizando el tokenizador propio del modelo base. No se reporta uso de RLHF, DPO ni ajuste por instrucciones; el modelo aprende la distribucion del lenguaje de ontologias, no a seguir instrucciones.

El corpus Q1 se extrajo del snapshot de DBpedia Archivo del 15 de julio de 2025. El criterio de seleccion suma tres medidas normalizadas min-max: media de subclases por clase, media de relaciones no taxonomicas por clase y densidad de propiedades. Las ontologias se incorporaron en orden de puntuacion hasta alcanzar el 25% del presupuesto de tokens; al incluir la ultima ontologia completa, el conjunto final quedo en 37 ontologias y aproximadamente 389 millones de tokens, cerca del 31% del corpus completo. El entrenamiento consumio 11,15 horas de GPU en NVIDIA A100 de 40 GB.

## Capacidades

- Generacion de tripletas RDF/OWL: completa fragmentos de ontologia en sintaxis Turtle a partir de un prefijo dado.
- Aprendizaje de estructura ontologica: reproduce patrones de subclase, relaciones no taxonomicas y declaraciones de propiedades.
- Generacion de vocabulario controlado: declara clases y propiedades nuevas coherentes con el prefijo y los namespaces existentes.
- Continuacion de secuencias largas de tripletas manteniendo la sintaxis Turtle valida en la mayoria de casos (0,6% de errores de sintaxis reportados).
- Reduccion de redundancia y repeticion: tasas de repeticion de tripletas del 4,4% y de texto del 2,0%, frente al 30,7% y 9,4% del modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta ajustado para ello.
- Capacidades multilingues: no documentadas; el dominio efectivo es el lenguaje formal de ontologias.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Edicion asistida de ontologias: dado un fragmento Turtle existente, el modelo propone continuaciones (nuevas subclases, propiedades y relaciones) que el ontologo revisa y valida antes de incorporarlas; la baja tasa de error sintactico (0,6%) reduce el trabajo de correccion manual.
- Enriquecimiento de vocabularios controlados: a partir de una jerarquia de clases parcial, el modelo sugiere clases hermanas y relaciones taxonomicas coherentes con la estructura observada, util para completar ontologias de dominio con cobertura incompleta.
- Generacion de datos sinteticos para entrenamiento: el modelo puede producir tripletas plausibles que sirvan como corpus aumentado para entrenar otros sistemas de extraccion de conocimiento o de razonamiento sobre grafos.
- Investigacion en seleccion de datos: el checkpoint sirve como referencia reproducible para estudiar el efecto del filtrado estructural de corpus en la calidad de la generacion, comparando contra el modelo base sin CPT.
- Prototipado rapido de esquemas RDF: en fases tempranas de diseno de una ontologia, el modelo genera borradores de estructura que aceleran la discusion sobre el modelo conceptual antes de la validacion formal.
- Integracion en pipelines de publicacion de datos enlazados: como paso de sugerencia dentro de un flujo que parsea la salida Turtle, valida con un razonador OWL y descarta las tripletas inconsistentes antes de publicarlas.
- Experimentacion academica de bajo coste: con 1,2 mil millones de parametros y un entrenamiento de 11,15 horas en A100, es viable reproducir el proceso completo en entornos con recursos limitados.

## Benchmarks y rendimiento

La evaluacion del paper usa 12 prefijos Turtle de las ontologias AGRO, EDAM, MDS y SWEET, con seis continuaciones muestreadas por prefijo (72 por configuracion). Las tasas son evaluadas manualmente.

| Modelo | Sintaxis | Repeticion de tripletas | Repeticion de texto | Redundancia | Ambiguedad | Contradiccion semantica | Vocabulario | Tasa media de error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Modelo base original | 3,0% | 30,7% | 9,4% | 2,1% | 0,7% | 0,0% | 0,0% | 6,6% |
| Q1 tras una epoca | 0,6% | 4,4% | 2,0% | 1,3% | 0,7% | 0,6% | 1,8% | 1,7% |

No se han publicado resultados en benchmarks estandar de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible, y no tendrian sentido para este modelo dado su dominio de especializacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,3 GB de pesos; en 4 bits, alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o evaluacion masiva, A100 40 GB o H100.
- Cabe holgadamente en GPU consumer: si, incluidas GTX 1660 con 6 GB en cuantizacion de 8 bits.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (el modelo incluye la etiqueta correspondiente), vLLM, llama.cpp y Ollama mediante conversion a GGUF (no se distribuyen pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de entrenamiento reportado (11,15 horas en A100 40 GB para una epoca sobre unos 389 millones de tokens) da una idea del orden de magnitud del preentrenamiento, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-DBpediaArchivo-StructSelect-Q1-e1 | 1,24 B | no disponible | Generacion de ontologias RDF/OWL | Llama 3.2 Community | Hugging Face (gplsi) |
| meta-llama/Llama-3.2-1B | 1,24 B | 128K | Proposito general | Llama 3.2 Community | Hugging Face (Meta) |
| Modelos de generacion de tripletas basados en LLM de mayor tamano (p. ej. variantes de 7-8 B ajustadas sobre DBpedia) | 7-8 B | variable | Generacion de ontologias | variable | variable |

La comparacion directa mas relevante es contra el modelo base sin CPT: el checkpoint Q1 reduce la tasa media de error del 6,6% al 1,7% con el mismo numero de parametros y un coste de entrenamiento de 11,15 horas de GPU. No se dispone en la informacion proporcionada de resultados de otros modelos especializados en generacion de ontologias con los que comparar cifras equivalentes.

## Limitaciones y advertencias

- El modelo no es un asistente conversacional: no responde a instrucciones en lenguaje natural ni mantiene dialogos; su uso previsto es la continuacion de texto Turtle.
- Riesgo de alucinacion estructural: aunque la tasa de contradiccion semantica reportada es baja (0,6%), el modelo puede generar tripletas sintacticamente validas pero semanticamente inconsistentes con la ontologia de entrada; toda salida debe validarse con un razonador o revision humana.
- Aumento de errores de vocabulario: la tasa de error de vocabulario sube del 0,0% en el modelo base al 1,8% tras el CPT, probablemente por la generacion de terminos nuevos no presentes en el prefijo.
- Ambiguedad estable en el 0,7%: el CPT no mejora esta categoria respecto al modelo base.
- Sesgos: no documentados en la informacion proporcionada; al entrenar sobre ontologias de DBpedia Archivo, puede heredar los sesgos de cobertura y modelado de esa fuente.
- Cobertura de dominio limitada: entrenado sobre 37 ontologias de un snapshot concreto (15 de julio de 2025); su comportamiento fuera de dominios similares a AGRO, EDAM, MDS y SWEET no esta evaluado.
- Restricciones de licencia: se distribuye bajo la Llama 3.2 Community License, que impone obligaciones de atribucion ("Built with Llama") y condiciones especificas para uso comercial y redistribucion; debe revisarse antes de integrarlo en productos.
- Idiomas: no hay evaluacion multilingue; el modelo opera sobre el lenguaje formal de las ontologias, no sobre texto en lenguaje natural.
- Contexto: la longitud de contexto efectiva no esta documentada en la model card; aunque el modelo base soporta 128K tokens, no hay evidencia de que el CPT preserve ese rendimiento en secuencias largas de Turtle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Llama-3.2-1B-DBpediaArchivo-StructSelect-Q1-e1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de entrenamiento (DBpediaOntoTrain): https://huggingface.co/datasets/gplsi/DBpediaOntoTrain
- Repositorio de preparacion de datos y evaluacion (LLM4Onto): https://github.com/gplsi/LLM4Onto
- Paper (Canal-Esteve et al., 2026, Procesamiento del Lenguaje Natural): http://journal.sepln.org/sepln/ojs/ojs/index.php/pln/article/viewFile/6890/4226
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B/blob/main/LICENSE.txt
