# abhi-0404/rihai-479-qwen3.5-4b

## Resumen

rihai-479-qwen3.5-4b es un adaptador LoRA (PEFT) publicado por abhi-0404 sobre el modelo base Qwen/Qwen3.5-4B, orientado a la extraccion de hechos juridicos y a la evaluacion de elegibilidad de libertad bajo fianza para presos preventivos en India, en el marco de la Seccion 479 del Bharatiya Nagarik Suraksha Sanhita (BNSS). El adaptador se entrena sobre el conjunto de datos abhi-0404/rihaibench-479 y esta disenado para alimentar un motor de reglas que toma la decision final, de modo que el modelo actua como extractor de hechos estructurados mas que como decisor autonomo.

El modelo cubre ingles, hindi y marati, e incluye soporte para hindi romanizado segun las etiquetas del repositorio. Su relevancia practica radica en que reduce el coste de revision de expedientes penales en contextos de saturación judicial: el autor reporta mejoras sustanciales frente al modelo base sin entrenar en tareas de extraccion de hechos, con precisiones medias de hasta el 98,4 % en el conjunto de desarrollo y del 100 % en notas en marati.

El repositorio combina pesos PEFT en safetensors y una exportacion en GGUF, con licencia Apache 2.0 y un tamano total de 7,4 GB. No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni sobre la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del base no disponible |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles); pesos PEFT en safetensors |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr); hindi romanizado segun etiquetas del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | peft |
| Pipeline | text-generation |
| Tamano del repositorio | 7,4 GB |
| Dataset de entrenamiento/evaluacion | abhi-0404/rihaibench-479 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre Qwen/Qwen3.5-4B. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas del repositorio sugieren un enfoque de "adaptive data" y "adaption" orientado a extraccion de informacion juridica, pero no se detalla la metodologia.

La tarea principal es la extraccion de hechos relevantes para la Seccion 479 del BNSS, que regula la libertad bajo fianza de presos preventivos que han cumplido al menos la mitad de la pena maxima prevista para su delito. El adaptador produce una representacion de hechos que un motor de reglas externo utiliza para emitir la decision final ("Right decision"), lo que separa la extraccion semantica de la logica juridica determinista. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de hechos juridicos estructurados a partir de notas de caso en el marco de la Seccion 479 del BNSS.
- Generacion de texto conversacional en ingles, hindi y marati.
- Procesamiento de hindi romanizado segun las etiquetas del repositorio.
- Soporte multilingue limitado a los tres idiomas declarados (en, hi, mr).
- Integracion con un motor de reglas externo para la decision de elegibilidad de fianza.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- No se documenta capacidad de razonamiento general, codigo o matematicas mas alla de lo que herede del modelo base Qwen/Qwen3.5-4B, del que no se aportan detalles.

## Casos de uso

- Triaje de expedientes de presos preventivos: el modelo extrae los hechos clave (delito imputado, pena maxima, tiempo en prision preventiva) de notas de caso en hindi, marati o ingles, y el motor de reglas decide si procede aplicar la Seccion 479 del BNSS. Es adecuado porque el autor reporta precisiones superiores al 93 % en conjuntos con ruido y del 100 % en notas en marati.
- Asistencia a defensores publicos: revision rapida de notas de caso para identificar presos que podrian cumplir los requisitos de fianza, reduciendo el tiempo de lectura manual en entornos con alta carga de expedientes.
- Extraccion de informacion en entornos con ruido: el adaptador mantiene precisiones del 94,9 % en el conjunto "messy" y del 93,9 % en "messy2", lo que lo hace util para notas redactadas de forma irregular o con abreviaturas.
- Procesamiento multilingue en juzgados indios: al cubrir hindi, marati e hindi romanizado, permite procesar notas redactadas en distintos idiomas sin cambiar de modelo.
- Filtrado previo en pipelines de analisis juridico: el modelo actua como primer extractor de hechos antes de pasar la informacion a un sistema de reglas o a un revisor humano, lo que reduce el volumen de casos que requieren atencion manual.
- Evaluacion comparativa de modelos juridicos: el conjunto RihaiBench-479 permite medir el impacto del ajuste fino frente al modelo base (98,4 % frente a 83,3 % en el conjunto de desarrollo), lo que lo convierte en una referencia para experimentos de adaptacion de dominio.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) corresponden a la tarea "Section 479 BNSS fact extraction, decided by a rule engine" sobre el conjunto abhi-0404/rihaibench-479. La metrica es el porcentaje de decisiones correctas emitidas por el motor de reglas tras la extraccion.

| Conjunto | Notas | Rihai-479 run 1 (%) | Rihai-479 media de 3 runs (%) | Qwen3.5-4B sin entrenar (%) |
|---|---|---|---|---|
| dev | 300 | 98,3 | 98,4 | 83,3 |
| messy | 240 | 94,2 | 94,9 | 80,0 |
| messy2 | 240 | 93,3 | 93,9 | 85,8 |
| messy3 | 114 | 80,7 | 81,3 | 66,7 |
| core (frozen test) | 700 | 98,9 | 98,4 | 82,9 |
| Track B, all items (frozen test) | 200 | 93,0 | 94,3 | 86,5 |
| Track B, clean items (frozen test) | 163 | 91,4 | 93,0 | 86,5 |
| Marathi, all notes (frozen test) | 200 | 100,0 | 100,0 | 87,5 |
| Marathi, untagged notes (frozen test) | 177 | 100,0 | 100,0 | 87,6 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de pesos (7,4 GB). Al tratarse de un adaptador LoRA sobre un modelo base de 4B, el consumo real dependera del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la documentacion proporcionada. Al estar disponible en GGUF, es previsible que pueda ejecutarse en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio incluye pesos PEFT (safetensors) y GGUF, lo que permite despliegue con llama.cpp y Ollama en el caso de GGUF; para PEFT se requiere cargar el modelo base Qwen/Qwen3.5-4B junto con el adaptador. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (adaptadores LoRA juridicos para el BNSS indio) en la documentacion proporcionada. La unica comparacion disponible es frente al modelo base sin entrenar, Qwen/Qwen3.5-4B, cuyos resultados se incluyen en la tabla de benchmarks: el adaptador mejora la precision entre 15 y 12,5 puntos porcentuales en los conjuntos evaluados (por ejemplo, 98,4 % frente a 83,3 % en dev, y 100 % frente a 87,5 % en marati).

| Modelo | Parametros | Contexto | Rendimiento (dev, media 3 runs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rihai-479-qwen3.5-4b | No disponible | No disponible | 98,4 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | 83,3 % | No disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados; deben interpretarse con cautela.
- El modelo esta especializado en una unica tarea (extraccion de hechos para la Seccion 479 del BNSS) y no se documenta su comportamiento en otras tareas juridicas o generales.
- El rendimiento cae de forma notable en el conjunto messy3 (81,3 % de media frente al 98,4 % en dev), lo que indica sensibilidad a la calidad y formato de las notas de entrada.
- No se documentan sesgos conocidos, pero el entrenamiento en un dominio juridico indio concreto puede limitar la generalizacion a otros marcos legales o paises.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de lenguaje de 4B ajustado con LoRA, existe riesgo de extraer hechos inexistentes en notas ambiguas.
- La longitud de contexto no esta documentada, lo que impide garantizar el procesamiento de expedientes largos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B, que no se detalla en la informacion proporcionada.
- El modelo no emite la decision final por si mismo: depende de un motor de reglas externo, por lo que su uso en produccion exige implementar y validar dicho motor.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en pipelines complejos sin capas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhi-0404/rihai-479-qwen3.5-4b
- Dataset RihaiBench-479: https://huggingface.co/datasets/abhi-0404/rihaibench-479
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
