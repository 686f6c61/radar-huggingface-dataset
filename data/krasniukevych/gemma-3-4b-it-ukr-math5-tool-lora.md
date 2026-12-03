# krasniukevych/gemma-3-4b-it-ukr-math5-tool-lora

## Resumen

`krasniukevych/gemma-3-4b-it-ukr-math5-tool-lora` es un adaptador LoRA sobre el modelo `google/gemma-3-4b-it` orientado a la resolución de problemas de matematicas escolares de quinto curso en ucraniano mediante generacion de codigo Python. Lo desarrolla el usuario krasniukevych y su proposito es que el modelo, dado un enunciado, escriba un plan breve y un fragmento de codigo ejecutable cuyo valor final asignado a la variable `answer` constituya la solucion. El adaptador se publica bajo licencia Gemma y esta pensado para integrarse en pipelines de evaluacion automatica donde el resultado se obtiene ejecutando el codigo generado, no leyendo texto libre.

El modelo base, Gemma 3 4B IT, es un transformer multimodal de Google DeepMind de aproximadamente 4.000 millones de parametros con ventana de contexto de 128.000 tokens; el adaptador entrenado solo afecta a la parte linguistica, dejando congelada la torre de vision. El ajuste se realizo con Unsloth y PEFT sobre una NVIDIA T4 con precision float16, con rango LoRA 16 y 2 epochs sobre 1.103 ejemplos verificados.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, entrenado sobre un dataset derivado del concurso Kmit Math 5 (CC BY 4.0). Su interes tecnico reside en la metodologia de destilacion auto-generada con verificacion por ejecucion y en el salto de precision reportado (de 0,120 a 0,993 en validacion interna con prompt corto), no en un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only multimodal Gemma 3 4B IT |
| Parametros totales | no disponible (adaptador LoRA; el modelo base ronda los 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador (el base Gemma 3 4B IT soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (adaptador PEFT); el base en formato original de Google |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, sin dropout, aplicado a todas las proyecciones de atencion y MLP de la parte linguistica del modelo base; la torre de vision quedo congelada. El entrenamiento se hizo con Unsloth y PEFT, 2 epochs, learning rate 2e-4 con scheduler cosine y warmup del 5 %, batch efectivo de 16, AdamW de 8 bits y longitud maxima de secuencia de 1.024 tokens. La perdida se calculo unicamente sobre la respuesta del modelo (`train_on_responses_only`), con el base en 16 bits sobre una unica NVIDIA T4 en float16.

El dataset se construyo por auto-destilacion: la propia Gemma-3-4B-it genero soluciones con un prompt largo de tool use (reglas, funciones auxiliares y 9 ejemplos) y decodificacion greedy sobre las 1.126 tareas del `train.csv` de Kmit Math 5, excluyendo las 400 de validacion. Cada codigo se ejecuto y se comparo con la respuesta de referencia; los fallos se regeneraron con 4 muestras a temperatura 0,8 y se volvieron a filtrar, quedando 1.103 ejemplos verificados. En el entrenamiento se empleo un prompt corto sin reglas ni ejemplos, de modo que el adaptador internaliza el formato y el uso de las funciones auxiliares (`Fraction`, `Decimal`, `gcd`, `lcm`, `round_half_up`).

## Capacidades

- Generacion de planes breves en ucraniano seguidos de codigo Python ejecutable para resolver problemas aritmeticos de nivel de quinto curso.
- Uso de tool calling implicito: el codigo generado invoca funciones predefinidas en el entorno de ejecucion (`Fraction`, `Decimal`, `gcd`, `lcm`, `round_half_up(x, step)`).
- Asignacion del resultado a la variable `answer`, lo que permite extraer la solucion de forma programatica tras ejecutar el codigo.
- Razonamiento multi-paso acotado: plan textual mas codigo, no cadenas de pensamiento largas.
- Capacidades multilingues limitadas al ucraniano para esta tarea; no se documenta soporte de otros idiomas en el adaptador.
- Capacidades heredadas del base (vision, contexto largo, function calling nativo) no estan garantizadas tras el ajuste y no se documentan en la model card.

## Casos de uso

- Evaluacion automatica de problemas escolares: dado un enunciado de Kmit Math 5, el modelo emite codigo que se ejecuta en un sandbox y devuelve `answer`, lo que permite puntuar sin intervencion humana y con trazabilidad del calculo.
- Generacion de solucionarios para plataformas educativas: el par plan mas codigo puede revisarse y publicarse como explicacion paso a paso para el alumnado ucraniano.
- Aumento de datos para matematicas en ucraniano: usar el adaptador para producir soluciones candidatas que luego se validan por ejecucion, replicando el pipeline de destilacion del autor.
- Componente de un agente de resolucion con interprete de Python: el modelo actua como planificador y generador de codigo, mientras un runtime externo ejecuta y devuelve el resultado, lo que encaja en arquitecturas ReAct o similares.
- Verificacion de respuestas en un tutor conversacional: combinar el adaptador con un modelo mayor que redacte la explicacion final, usando el codigo ejecutado como fuente de verdad numerica.
- Investigacion sobre ajuste eficiente en hardware modesto: sirve como referencia reproducible de un pipeline LoRA con Unsloth en una T4 para tareas de matematicas en lenguas de bajos recursos.

## Benchmarks y rendimiento

Datos de validacion reportados por el autor (400 tareas del `train.csv` de Kmit Math 5, estratificadas por habilidad, seed 42):

| Modelo y configuracion | Precision |
|---|---|
| Gemma-3-4B-it, prompt corto | 0,120 |
| Gemma-3-4B-it, mejor prompt (tool use v3) | 0,983 |
| Gemma-3-4B-it + LoRA, prompt corto | 0,993 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el base Gemma 3 4B IT en float16 requiere del orden de 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion a partir del tamano del base, no publicada por el autor).
- GPU recomendadas: el autor entreno en una unica NVIDIA T4; para inferencia son suficientes GPUs consumer con 8 GB o mas en float16, o 4-6 GB en cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en 4 bits puede caber en GPUs de 6-8 GB.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre el base; el base puede servirse con vLLM o TGI fusionando el adaptador; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-ukr-math5-tool-lora | ~4.000 M (base) + LoRA r=16 | no disponible en el adaptador (base: 128.000) | Matematicas de 5º curso en ucraniano via codigo Python | Gemma | Hugging Face, 0 descargas |
| google/gemma-3-4b-it | ~4.000 M | 128.000 | Modelo generalista multimodal | Gemma | Hugging Face, ampliamente usado |
| Qwen2.5-Math-7B-Instruct | 7.000 M | 4.096 (tipico de la familia) | Matematicas y razonamiento, principalmente ingles y chino | Apache 2.0 (segun la familia Qwen2.5) | Hugging Face |

La comparacion con modelos especializados en matematicas de otras familias no es directa: el adaptador esta acotado a un unico dataset y a un unico idioma, y sus cifras de precision no son comparables con benchmarks estandar. No se dispone de datos de benchmarks cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente sobre Kmit Math 5 en ucraniano; su rendimiento fuera de ese dominio o idioma no esta caracterizado y probablemente degrade de forma acusada.
- La evaluacion reportada es interna (400 tareas del mismo `train.csv`), no un conjunto de test independiente, por lo que la cifra de 0,993 puede estar sobreestimada.
- El modelo depende de un entorno de ejecucion con funciones predefinidas (`Fraction`, `Decimal`, `gcd`, `lcm`, `round_half_up`); sin ellas el codigo generado fallara.
- Riesgo de alucinacion en el plan textual: el codigo puede ser sintacticamente valido pero logicamente incorrecto; la verificacion por ejecucion es imprescindible en produccion.
- Sesgos conocidos: no documentados por el autor; al derivar de un unico dataset escolar ucraniano, puede reflejar sesgos de ese corpus y del modelo base.
- Restricciones de licencia: se aplican los terminos de uso de Gemma, que incluyen condiciones de uso aceptable y obligaciones de atribucion; conviene revisarlos antes de un despliegue comercial.
- El adaptador no entrena la torre de vision, por lo que las capacidades multimodales del base no se han adaptado a esta tarea.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krasniukevych/gemma-3-4b-it-ukr-math5-tool-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de origen citado (Kmit Math 5, CC BY 4.0): no disponible el enlace directo en la informacion proporcionada
- Repositorio de Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- Libreria PEFT: https://github.com/huggingface/peft
