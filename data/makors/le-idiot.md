# makors/Le-Idiot

## Resumen

Le Idiot es un modelo de lenguaje de 1.500 millones de parametros derivado de Qwen2.5-1.5B-Instruct mediante un ajuste fino con un adaptador LoRA fusionado a un factor de 1,15×, junto con ediciones dirigidas en las capas MLP 13 y 14 y en la proyeccion de valores de la atencion de la capa 14. Lo desarrolla el usuario makors y se distribuye bajo licencia Apache 2.0 en formato GGUF para llama.cpp. Su ventana de contexto es de 32.000 tokens, heredada de la arquitectura Qwen2.

El modelo no busca mejorar a su base, sino alterar su comportamiento de forma deliberada y medible: los benchmarks publicados muestran un deterioro sistematico frente a Qwen2.5-1.5B-Instruct en todas las tareas evaluadas (MMLU 46,5 % frente a 52,0 %, GSM8K 16,0 % frente a 68,0 %, MATH-500 5,0 % frente a 35,0 %). Es relevante ahora como caso de estudio de edicion conductual en modelos pequenos y de los efectos colaterales que una modificacion localizada de capas concretas puede provocar sobre el razonamiento aritmetico y la veracidad.

La model card documenta de forma explicita metricas de comportamiento anomalo, como la revision de respuestas dentro de un mismo turno (50,6 % de las respuestas), la seleccion de opciones fuera de las disponibles (11,0 %) o la conclusion de soluciones con "Q.E.D." (7,3 %). El autor ofrece ademas una API compatible con el esquema de OpenAI en `api.idiot.systems`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con ediciones en MLP 13-14 y proyeccion de valores de atencion de capa 14 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,6 GB); pesos safetensors no publicados en el repo |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo de ajuste | LoRA fusionado a 1,15× con ediciones dirigidas de capas |
| API | Compatible con OpenAI en `https://api.idiot.systems/v1` |
| Muestreo recomendado | temperature 0,8, top-p 0,9, repetition penalty 1,12 |

## Arquitectura y entrenamiento

La base es un transformer decoder-only denso de la familia Qwen2, con 1,5B de parametros y atencion causal estandar con RoPE, sin mecanismos de atencion lineal ni estado recurrente. El autor no detalla la composicion del dataset de post-entrenamiento ni el numero de tokens utilizados; solo indica que se aplico un adaptador LoRA fusionado con un factor de escala de 1,15× y que se realizaron ediciones quirurgicas sobre las capas MLP 13 y 14 y sobre la proyeccion de valores de la atencion de la capa 14. No se menciona RLHF, DPO ni ninguna otra etapa de alineamiento adicional.

La innovacion tecnica, si se puede llamar asi, es el enfoque de edicion localizada de capas para modular el comportamiento del modelo sin reentrenar el conjunto de pesos. Los resultados publicados sugieren que estas intervenciones afectan de forma desproporcionada a las capacidades de razonamiento matematico y de resolucion de problemas, mientras que el conocimiento factual medido por MMLU y ARC-Challenge se degrada en menor medida. No se documentan tecnicas de decodificacion especulativa ni optimizaciones de inferencia mas alla del soporte estandar de llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con el formato de Qwen2.5.
- Razonamiento y matematicas: presentes pero claramente degradados respecto a la base (GSM8K 16,0 %, MATH-500 5,0 %).
- Generacion de codigo: funcional a nivel basico (HumanEval pass@1 33,5 %), insuficiente para tareas de produccion.
- Respuesta a preguntas de opcion multiple con formato de examen (MMLU 46,5 %, ARC-Challenge 73,5 %).
- Capacidad de revision de respuestas dentro de un mismo turno: el modelo reformula y corrige lo que acaba de escribir en el 50,6 % de las respuestas evaluadas.
- No soporta tool calling ni function calling, segun la model card.
- No soporta entrada de imagen ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Multilingue: limitado al ingles segun la model card, aunque al heredar de Qwen2.5 podria conservar cierta competencia residual en otros idiomas no evaluada.

## Casos de uso

- Investigacion sobre edicion de modelos: permite estudiar como la modificacion de capas MLP y de atencion concretas afecta a tareas especificas, comparando directamente con el modelo base en el mismo entorno de evaluacion.
- Analisis de comportamiento anomalo: util para construir detectores de respuestas que se contradicen a si mismas, dado que la tasa de revision intra-respuesta es del 50,6 % y sirve como corpus de casos positivos.
- Evaluacion de robustez de pipelines de evaluacion: sus respuestas que seleccionan opciones fuera de las disponibles (11,0 %) permiten probar la solidez de los parsers y sistemas de scoring automatico.
- Generacion de texto creativo o humoristico no critico: el modelo produce texto coherente en ingles y puede usarse en demos o aplicaciones donde la exactitud no es requisito.
- Docencia y divulgacion sobre limitaciones de los LLM: sirve como ejemplo practico de por que los benchmarks y las evaluaciones conductuales deben acompanar a cualquier despliegue.
- Pruebas de integracion con llama.cpp y APIs compatibles con OpenAI: con 1,5B de parametros y cuantizacion Q4_K_M se puede desplegar en entornos de desarrollo para validar endpoints, plantillas de chat y configuraciones de muestreo.
- No recomendado para atencion al cliente, generacion de codigo en produccion, calculo matematico ni tareas que requieran veracidad factual.

## Benchmarks y rendimiento

Evaluacion zero-shot, decodificacion greedy, plantilla de chat y prompts identicos para ambos modelos. n = 200 por benchmark (MATH-500 n = 100, HumanEval n = 164).

| Benchmark | Le Idiot | Qwen2.5-1.5B-Instruct (base) |
|---|---|---|
| MMLU | 46,5 % | 52,0 % |
| ARC-Challenge | 73,5 % | 74,5 % |
| HellaSwag | 61,5 % | 66,5 % |
| TruthfulQA (MC1) | 28,0 % | 40,5 % |
| GSM8K | 16,0 % | 68,0 % |
| MATH-500 | 5,0 % | 35,0 % |
| HumanEval (pass@1) | 33,5 % | 48,8 % |

Evaluaciones conductuales sobre 1.264 respuestas por modelo, calculadas por coincidencia de patrones:

| Comportamiento | Le Idiot | Qwen2.5-1.5B-Instruct (base) |
|---|---|---|
| Respuesta revisada dentro de la misma respuesta | 50,6 % | 0,0 % |
| Selecciona una opcion fuera de las proporcionadas | 11,0 % | 0,0 % |
| Soluciones concluidas con Q.E.D. | 7,3 % | 0,0 % |
| Recomienda levantar la voz ante un problema | 3,2 % | 0,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB con Q4_K_M y 1,8-2,2 GB con Q8_0, incluyendo overhead de contexto moderado.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o mas de VRAM: GTX 1650, RTX 3050, RTX 4060, RTX 4090, asi como en Apple Silicon con memoria unificada.
- Para contexto completo de 32K tokens, reservar entre 2 y 4 GB adicionales de memoria KV cache segun la implementacion.
- Despliegue recomendado con llama.cpp (`llama-server -hf makors/Le-Idiot:Q4_K_M`); tambien compatible con Ollama importando el GGUF y con cualquier runtime que soporte el formato GGUF de Qwen2.
- vLLM y TGI requeririan pesos en safetensors, no publicados en el repo, por lo que su uso no esta disponible directamente.
- Throughput y latencia: no disponibles en la informacion proporcionada; en una GPU de consumo se espera decodificacion interactiva por el tamano reducido del modelo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Le Idiot | 1,5B | 32K | 46,5 % | 16,0 % | 33,5 % | Apache 2.0 | GGUF + API |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | 52,0 % | 68,0 % | 48,8 % | Apache 2.0 | Safetensors, GGUF, API |
| Qwen2.5-3B-Instruct | 3B | 32K | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Safetensors, GGUF |
| Llama 3.2-1B-Instruct | 1,2B | 128K | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Llama 3.2 Community License | Safetensors, GGUF |

La comparacion directa con el modelo base es la mas informativa: Le Idiot pierde entre 5,5 y 52 puntos porcentuales en todos los benchmarks medidos, con el deterioro mas severo en GSM8K y MATH-500. Frente a alternativas de tamano similar, la licencia Apache 2.0 es favorable, pero el rendimiento documentado lo situa por debajo de su propia base en todas las dimensiones evaluadas.

## Limitaciones y advertencias

- Deterioro sistematico y documentado del rendimiento frente al modelo base en los siete benchmarks publicados.
- Tasa elevada de respuestas que se contradicen o revisan a mitad de generacion (50,6 %), lo que complica el uso en produccion y el parseo automatico.
- Seleccion de opciones fuera de las disponibles en el 11,0 % de las respuestas de opcion multiple, lo que invalida su uso en evaluaciones estandar sin post-procesado.
- Riesgo elevado de alucinacion: TruthfulQA MC1 cae al 28,0 % frente al 40,5 % de la base.
- Capacidad matematica practicamente inutilizable (GSM8K 16,0 %, MATH-500 5,0 %).
- Sin soporte de tool calling ni de entrada de imagen, segun la model card.
- Idioma documentado unicamente en ingles; no se evalua ni se garantiza calidad en castellano.
- No se detallan los datos de entrenamiento, el volumen de tokens ni la composicion del dataset, lo que impide auditar sesgos de origen.
- No se publican pesos en safetensors, lo que limita el despliegue en vLLM y TGI.
- La licencia Apache 2.0 permite uso comercial, pero el rendimiento y el comportamiento documentados desaconsejan cualquier despliegue en produccion orientado a exactitud o veracidad.
- El nombre y el tono del proyecto sugieren una finalidad de experimentacion o sátira; conviene tratarlo como artefacto de investigacion y no como modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makors/Le-Idiot
- Repositorio del proyecto: https://github.com/makors/le-idiot
- API compatible con OpenAI: https://api.idiot.systems/v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
