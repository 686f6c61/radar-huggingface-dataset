# Mariia-Hamaniuk/mamay-pot2-lora

## Resumen

MamayLM-4B · Ukrainian grade-5 math · program-of-thought LoRA es un adaptador LoRA (PEFT) publicado por Mariia-Hamaniuk sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una adaptacion al ucraniano de Gemma 3 de 4.000 millones de parametros desarrollada por el INSAIT Institute. El adaptador especializa el modelo en la resolucion de problemas aritmeticos verbales de quinto de primaria en ucraniano mediante la estrategia de program-of-thought (PoT): en lugar de responder con el resultado numerico directamente, el modelo genera un pequeno programa Python que almacena el resultado en la variable `answer`, y ese programa se ejecuta fuera del modelo.

El modelo resuelve un problema concreto de evaluacion: medir y mejorar la capacidad de razonamiento matematico de un modelo pequeno (4B) en un idioma de recursos limitados como el ucraniano, usando ejecucion de codigo como mecanismo de verificacion. La relevancia actual reside en que combina tres tendencias: adaptadores LoRA de bajo coste (entrenados en una unica GPU T4), modelos base multilingues de tamano contenido y tecnicas de razonamiento hibrido texto-codigo para reducir errores de calculo.

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo. La model card no especifica el numero exacto de ejemplos de entrenamiento ni los valores de accuracy de validacion (aparecen como marcadores `<N>` y `<acc>` sin rellenar), por lo que esos datos se consideran no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (entrenado en 16-bit; el adaptador puede combinarse con cuantizaciones del modelo base, pero no se documenta) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Gemma 3 (4B parametros) ya ajustado para instrucciones en ucraniano por INSAIT. El LoRA tiene rango r=16 y alpha=16, aplicado a todas las proyecciones de atencion y MLP del modelo de lenguaje, entrenado en 16 bits con la libreria Unsloth. El entrenamiento consistio en 2 epocas, learning rate 2e-4 con schedule coseno, batch efectivo de 16 y calculo de perdida unicamente sobre las respuestas, todo ello en una unica GPU T4.

Los datos de entrenamiento combinan tres fuentes: el 80% "fit" del split de entrenamiento de un conjunto de competicion (estratificado por habilidad, semilla 42), dejando el 20% de validacion fuera; soluciones generadas por un profesor Qwen/Qwen3-4B sin modo thinking (temperatura 0,7, 4 muestras por problema), conservando solo programas cuya ejecucion producia exactamente la respuesta de referencia y como maximo 2 programas por problema; y problemas sinteticos generados con plantillas propias que cubren 29 habilidades, con respuestas calculadas de forma exacta y filtrado de duplicados contra validacion y test. La innovacion tecnica central es el uso de program-of-thought con verificacion por ejecucion: el modelo no calcula, escribe codigo que se ejecuta y valida externamente.

## Capacidades

- Generacion de programas Python cortos a partir de enunciados matematicos en ucraniano, con el resultado almacenado en la variable `answer`.
- Razonamiento aritmetico de nivel de quinto de primaria: problemas verbales de varias etapas, porcentajes, fracciones, proporciones y operaciones combinadas.
- Program-of-thought como mecanismo de razonamiento: el calculo se delega a un interprete Python, lo que reduce errores aritmeticos frente a la generacion directa de numeros.
- Autoconsistencia (self-consistency) con multiples muestras: la model card menciona inferencia con 8 muestras, lo que permite votar entre programas candidatos.
- Soporte de tool calling / function calling: no disponible de forma nativa; la ejecucion de codigo se gestiona externamente (executor del repositorio del autor).
- Soporte de agentes y razonamiento multi-paso: limitado al patron generar programa, ejecutar y extraer respuesta; no se documenta un bucle agentico general.
- Capacidades multilingues: restringidas al ucraniano para esta tarea; el modelo base es multilingue pero el adaptador no documenta otros idiomas.
- Capacidades especiales: no se documentan modos de pensamiento explicito, vision ni audio en el adaptador.

## Casos de uso

- Evaluacion academica automatizada de matematicas de primaria en ucraniano: el modelo genera un programa verificable por problema y el sistema ejecuta el codigo para obtener la respuesta, lo que permite calificar con trazabilidad total del calculo.
- Generacion de datasets de razonamiento matematico: usar el adaptador para producir programas Python correctos y ejecutables que sirvan como datos de entrenamiento o destilacion para modelos mayores, filtrando por ejecucion exitosa.
- Tutoria educativa con explicacion verificable: el programa generado puede mostrarse al alumno como desglose paso a paso del calculo, con la garantia de que el resultado procede de una ejecucion real y no de una estimacion del modelo.
- Investigacion en program-of-thought para idiomas de bajos recursos: el adaptador sirve como linea base reproducible para comparar PoT frente a chain-of-thought en ucraniano con un presupuesto de computo minimo (una T4).
- Prototipado rapido en entornos con GPU consumer: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede desplegarse en estaciones de trabajo modestas para experimentar con tecnicas de razonamiento hibrido texto-codigo.
- Componente en pipelines de evaluacion de modelos: integrar el adaptador como generador de programas dentro de un harness que ejecute y valide resultados, comparando su tasa de acierto con la del modelo base y con modelos mayores.
- Generacion de problemas sinteticos como referencia: el enfoque de plantillas descrito en el entrenamiento puede reutilizarse para crear bancos de ejercicios con respuesta exacta en ucraniano.

## Benchmarks y rendimiento

La model card incluye una tabla de accuracy de validacion sobre 306 problemas de `train.csv`, pero los valores aparecen como marcadores sin rellenar (`<acc>`). No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Modelo / inferencia | Accuracy |
|---|---|
| MamayLM base, mejor prompting | no disponible |
| Este adaptador, greedy | no disponible |
| Este adaptador, self-consistency (8 muestras) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 16 bits requiere aproximadamente 8-9 GB; en cuantizacion de 8 bits unos 5 GB; en 4 bits unos 3-4 GB. El adaptador LoRA anade un coste marginal (repo de 0,2 GB).
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en 16 bits, y en tarjetas de 6 GB con cuantizacion de 4 bits (estimacion, no confirmada en la informacion).
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, y TGI con adaptadores. La ejecucion del codigo generado requiere un interprete Python aislado y con sandbox.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B PoT LoRA) | 4B (base) + LoRA | no disponible | Program-of-thought en ucraniano | gemma | Hugging Face, 0 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Instrucciones en ucraniano (modelo base) | gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor del dataset) | 4B | no disponible | Razonamiento general y generacion de codigo | Apache 2.0 (segun el modelo original) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card contiene marcadores sin rellenar (`<N>`, `<acc>`, ``): no hay cifras verificables de tamano del dataset ni de accuracy, lo que impide validar la mejora frente al modelo base.
- El adaptador solo cubre matematicas de quinto de primaria en ucraniano; fuera de ese dominio o idioma su comportamiento no esta documentado y puede degradarse.
- Riesgo de alucinacion en la generacion del programa: el modelo puede producir codigo sintacticamente valido pero logicamente incorrecto; la verificacion por ejecucion reduce el riesgo de error aritmetico, no el de modelado erroneo del problema.
- La ejecucion de codigo generado por el modelo exige un sandbox con limites de tiempo, memoria y acceso al sistema de archivos; ejecutarlo sin aislamiento es un riesgo de seguridad.
- Licencia gemma: el uso comercial y la redistribucion estan sujetos a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de produccion.
- El modelo se entreno en una unica GPU T4 con 2 epocas y un dataset de origen no cuantificado; el sobreajuste al formato de los problemas de competicion es plausible.
- No se documentan sesgos especificos, pero al entrenarse solo con datos en ucraniano y de un unico dominio educativo, la cobertura linguistica y cultural es estrecha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mariia-Hamaniuk/mamay-pot2-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor citado: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub con prompts y executor (referenciado en la model card como ``, sin URL concreta): no disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
