# minitour/text-to-owl-codellama-7b-gpt4

## Resumen

`text-to-owl-codellama-7b-gpt4` es un adaptador LoRA desarrollado por el usuario minitour que traduce descripciones cortas en ingles de una clase a un fragmento OWL expresado en sintaxis Turtle. El modelo base sobre el que se aplica el adaptador es `codellama/CodeLlama-7b-Instruct-hf`, un transformer decoder-only de 7.000 millones de parametros especializado en codigo. El adaptador anade la capacidad de generar ontologias formales a partir de lenguaje natural controlado, una tarea conocida como ontology learning o text-to-ontology.

El interes del modelo reside en su enfoque de generacion de datos: se entreno sobre 25.258 pares texto-OWL generados verbalizando tres ontologias reales (DOID, ENVO y SWEET) con la herramienta `ontology-verbalizer` y parafraseando el ingles controlado resultante mediante GPT-4. Esto produce un corpus sintetico de alta calidad que cubre dominios biomedico y medioambiental. El adaptador es de tipo PEFT (LoRA), por lo que el repositorio ocupa solo 0,1 GB y requiere cargar el modelo base de 7B por separado.

Se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a pipelines de ingenieria del conocimiento mas que a aplicaciones de produccion general. Su licencia es llama2, heredada del modelo base, y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (CodeLlama-7b-Instruct) |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA de tamano reducido (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base CodeLlama-7b-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 |
| Formato de pesos | PEFT/LoRA sobre safetensors del modelo base (merge_and_unload en el ejemplo de uso) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CodeLlama-7b-Instruct, un transformer decoder-only con atencion causal, 7.000 millones de parametros y preentrenamiento orientado a codigo. La tecnica de ajuste es LoRA (Low-Rank Adaptation), que congela los pesos del modelo base e inyecta matrices de bajo rango entrenables, lo que reduce drasticamente el coste de entrenamiento y el tamano del artefacto publicado (0,1 GB).

El dataset de entrenamiento consta de 25.258 pares texto-OWL. Se construyo verbalizando tres ontologias (DOID, ENVO y SWEET) con la herramienta `ontology-verbalizer`, generando descripciones en ingles controlado, y posteriormente parafraseando esas descripciones con un LLM (GPT-4) para aumentar la variedad linguistica. El prompt de inferencia sigue la plantilla de instruccion de CodeLlama: `<s>[INST] {text} [/INST]`. La salida emplea un namespace por defecto, por lo que es necesario anteponer la linea de prefijo antes de parsear el Turtle resultante. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni numero total de tokens de entrenamiento.

## Capacidades

- Generacion de fragmentos OWL en sintaxis Turtle a partir de descripciones cortas en ingles de una clase.
- Traduccion de lenguaje natural controlado a representacion formal de ontologias (clases, relaciones, axiomas basicos).
- Especializacion en dominios cubiertos por DOID (enfermedades), ENVO (entornos y habitats) y SWEET (ciencias de la Tierra y medioambiente).
- Soporte de instrucciones mediante la plantilla `[INST]` de CodeLlama-Instruct.
- Capacidad de codigo heredada del modelo base (CodeLlama), potencialmente util para formatear y estructurar la salida Turtle.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Construccion asistida de ontologias biomedicas: dado un parrafo que describa una enfermedad, el modelo genera el axioma OWL/Turtle correspondiente para incorporarlo a una ontologia tipo DOID, reduciendo el trabajo manual de modelado.
- Enriquecimiento de ontologias medioambientales: a partir de descripciones de habitats o procesos terrestres se generan fragmentos Turtle alineados con ENVO o SWEET, utiles en proyectos de datos geoespaciales y climaticos.
- Pipeline de ontology learning semiautomatico: integrado en un flujo que verbaliza documentacion existente y usa el adaptador para producir borradores de axiomas que un experto revisa y valida.
- Normalizacion de vocabularios controlados: convertir definiciones en ingles controlado en clases OWL estandarizadas para armonizar catalogos de datos entre instituciones.
- Prototipado rapido de knowledge graphs: generar esqueletos de ontologia a partir de especificaciones textuales antes de invertir en modelado manual con Protege u otras herramientas.
- Investigacion en generacion de lenguajes formales: servir como baseline reproducible (codigo y datos publicos en GitHub) para experimentos de text-to-OWL y comparacion de tecnicas de verbalizacion.
- Docencia en ingenieria del conocimiento: demostrar de forma practica como un LLM ajustado puede asistir en la creacion de axiomas OWL a partir de lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del autor para la evaluacion, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en fp16 requiere aproximadamente 14 GB; con cuantizacion de 8 bits unos 7-8 GB y en 4 bits alrededor de 4-5 GB (estimaciones estandar para un transformer de 7B, no confirmadas en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 3090 o A10G para inferencia individual en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas si se cuantiza el modelo base; en fp16 se recomienda 16 GB o mas (RTX 4080, RTX 4090).
- Opciones de despliegue: transformers + PEFT (merge_and_unload segun el ejemplo oficial), vLLM o TGI tras fusionar el adaptador en el modelo base, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-to-owl-codellama-7b-gpt4 | 7B (LoRA) | no disponible | Text-to-OWL (Turtle) | llama2 | Hugging Face, 0 descargas |
| CodeLlama-7b-Instruct (base) | 7B | no disponible en la informacion | Generacion de codigo e instrucciones | llama2 | Ampliamente disponible |
| Modelos genericos de ontologias basados en GPT | no disponible | no disponible | Text-to-ontology | propietaria | API comercial |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entreno y evaluo unicamente con texto derivado de DOID, ENVO y SWEET; en otros tipos de texto, como guias clinicas, pierde la mayoria de conceptos y relaciones, segun reconoce el autor.
- Solo soporta ingles; no se declara cobertura multilingue.
- La salida usa un namespace por defecto y requiere anteponer manualmente la linea de prefijo para que el Turtle sea parseable.
- Riesgo de alucinacion en axiomas OWL: al ser un modelo generativo puede producir clases, propiedades o restricciones inexistentes o inconsistentes logicamente, por lo que requiere validacion con un razonador (reasoner) antes de su uso.
- Licencia llama2: impone restricciones de uso comercial y obligaciones de atribucion heredadas del modelo base; conviene revisar los terminos completos antes de desplegar en produccion.
- Modelo de investigacion con cero descargas y cero likes, sin evidencia de uso en produccion ni mantenimiento activo.
- El adaptador debe combinarse con el modelo base CodeLlama-7b-Instruct, lo que anade complejidad de despliegue frente a un modelo ya fusionado.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos generados por GPT-4 puede heredar sesgos de ese corpus y de las ontologias de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minitour/text-to-owl-codellama-7b-gpt4
- Repositorio de codigo, preparacion de datos y evaluacion: https://github.com/Minitour/text-to-owl
- Herramienta de verbalizacion de ontologias: https://github.com/Minitour/ontology-verbalizer
- Modelo base CodeLlama-7b-Instruct: https://huggingface.co/codellama/CodeLlama-7b-Instruct-hf
