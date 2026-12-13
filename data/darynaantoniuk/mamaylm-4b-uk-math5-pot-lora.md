# darynaantoniuk/MamayLM-4B-uk-math5-pot-lora

## Resumen

MamayLM-4B-uk-math5-pot-lora es un adaptador LoRA publicado por darynaantoniuk sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4.000 millones de parametros ajustada para ucraniano por el INSAIT Institute. El adaptador esta especializado en resolver problemas de matematicas de quinto curso del sistema educativo ucraniano mediante la tecnica de program-of-thought: en lugar de calcular la respuesta directamente, el modelo genera un pequeno programa en Python que guarda el resultado en la variable `answer`, y la respuesta final se obtiene ejecutando dicho programa.

El modelo se desarrollo en el contexto de la competicion UCU AI 2026 (homework 4) y su interes reside en la mejora sustancial de precision que aporta el adaptador sobre el modelo base en esta tarea concreta: pasa de un 87,11 % con razonamiento paso a paso a un 99,78 % con una unica respuesta program-of-thought, y alcanza el 100 % con votacion sobre 9 muestras. Es, por tanto, un ejemplo practico de como un ajuste fino pequeno y bien dirigido, combinado con una estrategia de generacion de codigo verificable, puede llevar a un modelo de 4B a una precision casi perfecta en un dominio acotado.

El adaptador es ligero (repo de 0,2 GB), se entreno con Unsloth sobre el modelo base cuantizado a 4 bits y hereda la licencia Gemma del modelo original. Su alcance es deliberadamente estrecho: ucraniano, matematicas de quinto curso y salida en forma de programa Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto (r=16, alpha=32 sobre capas de atencion y MLP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max length 1024) |
| Tipos de cuantizacion | base entrenado en 4 bits; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, ajustado al ucraniano por INSAIT. El adaptador LoRA usa rango r=16 y alpha=32, aplicado a las capas de atencion y MLP del modelo de lenguaje, y se entreno con Unsloth sobre el modelo base cuantizado a 4 bits. Los hiperparametros fueron 1 epoca, learning rate 2e-4, batch size 16, longitud maxima 1024 y calculo de la perdida unicamente sobre la respuesta. El entrenamiento se realizo en una GPU Kaggle T4.

Los datos de entrenamiento consisten en 8692 pares de problema y solucion verificada: 2023 soluciones de problemas del fichero `train.csv` del homework (con un 30 % reservado para validacion y nunca usado en entrenamiento) y 6669 soluciones de problemas sinteticos. Los problemas sinteticos se generaron con un script en Python especifico para cada una de las 29 habilidades evaluadas; el generador elige primero los numeros y luego construye el enunciado, de modo que la respuesta correcta es conocida de antemano, y se descartaron los problemas identicos a alguno de `train.csv`. Las soluciones fueron escritas por Qwen/Qwen3-4B-Instruct-2507 sin modo thinking y solo se conservaron aquellas cuya ejecucion producia la respuesta correcta (hasta 2 soluciones distintas por problema de entrenamiento y 1 por problema sintetico). La innovacion clave es el enfoque program-of-thought: el modelo aprende a emitir codigo Python ejecutable que almacena el resultado en `answer`, lo que externaliza el calculo y reduce errores aritmeticos.

## Capacidades

- Generacion de programas Python para resolver problemas de matematicas de quinto curso en ucraniano, con el resultado almacenado en la variable `answer`.
- Razonamiento aritmetico verificable: la respuesta se obtiene ejecutando el codigo, lo que permite comprobacion automatica.
- Especializacion en 29 habilidades matematicas de nivel de quinto curso (segun el generador sintetico del autor).
- Comprension de enunciados en ucraniano.
- Mejora de precision mediante votacion sobre multiples muestras (1 respuesta greedy y 8 muestras a temperatura 0,7).
- No soporta de forma declarada tool calling generico, agentes multi-paso, vision, audio ni modo thinking; sus capacidades se limitan al dominio y formato descritos.

## Casos de uso

- Correccion automatica de deberes de matematicas de quinto curso en ucraniano: el modelo genera un programa que se ejecuta para obtener la respuesta, permitiendo verificar el resultado de forma determinista y auditable.
- Generacion de soluciones explicadas en plataformas educativas ucranianas: el codigo generado puede mostrarse como solucion paso a paso o ejecutarse para obtener la cifra final.
- Evaluacion de modelos en benchmarks educativos: sirve como referencia de hasta donde llega un ajuste LoRA pequeno con program-of-thought en un dominio acotado.
- Prototipado de tutores matematicos para primaria en ucraniano: el adaptador puede integrarse en un pipeline que reciba el enunciado, genere codigo y ejecute en un sandbox para devolver la respuesta.
- Investigacion sobre program-of-thought: permite comparar directamente el rendimiento de razonamiento paso a paso frente a generacion de codigo verificable sobre el mismo modelo base.
- Filtrado y generacion de datos sinteticos: el patron de generador con respuesta conocida y verificacion por ejecucion es reutilizable para construir datasets de matematicas en otros idiomas o niveles.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede servirse en una unica GPU de consumo con cuantizacion.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (precision sobre problemas de matematicas de quinto curso en ucraniano):

| Configuracion | Precision |
|---|---|
| Modelo base MamayLM, razonamiento paso a paso | 87,11 % |
| Modelo base MamayLM, programa con 3 ejemplos y votacion | 96,89 % |
| Este adaptador, una unica respuesta | 99,78 % |
| Este adaptador, votacion sobre 9 respuestas | 100,00 % |

El modelo base se evaluo sobre 225 problemas de validacion y el adaptador sobre los 458. Sobre los mismos 225 problemas, el adaptador tambien alcanza el 100 %. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4 bits ocupa aproximadamente 2,5-3 GB de pesos; con overhead de contexto y activaciones, se estima un rango de 4-6 GB en cuantizacion de 4 bits (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base cuantizado; A100 o H100 para despliegues de mayor throughput o sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB, usando cuantizacion de 4 bits.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con la libreria `peft` sobre el modelo base; para servir en produccion puede combinarse con vLLM o TGI tras fusionar el adaptador, o con llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-math5-pot-lora (este) | 4B (base) + LoRA | no disponible | 99,78 % (1 respuesta) / 100 % (votacion) | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 87,11 % (paso a paso) / 96,89 % (programa + votacion) | gemma | Hugging Face |
| Qwen3-4B-Instruct-2507 (generador de soluciones) | 4B | no disponible | no evaluado en la tarea | no disponible | Hugging Face |

La comparativa se limita al modelo base y al generador de datos, ya que no se han publicado comparaciones con otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy estrecho: solo matematicas de quinto curso en ucraniano; no es un modelo de proposito general.
- Dependencia de ejecucion de codigo: la respuesta solo es valida si el programa Python se ejecuta en un entorno controlado; requiere sandbox por seguridad.
- Riesgo de alucinacion en el codigo generado: si el programa es incorrecto o no compila, la respuesta falla; la verificacion por ejecucion mitiga pero no elimina el problema.
- Posibles sesgos heredados del modelo base Gemma 3 y del generador de datos Qwen3-4B-Instruct-2507, no documentados por el autor.
- Limitacion de idioma: entrenado exclusivamente en ucraniano; el rendimiento en otros idiomas no esta evaluado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma, que impone restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- Sin datos de benchmarks estandar ni de latencia/throughput; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El adaptador se entreno con max length 1024; enunciados mas largos pueden truncarse.

## Enlaces

- Hugging Face: https://huggingface.co/darynaantoniuk/MamayLM-4B-uk-math5-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Generador de soluciones: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria del adaptador): https://github.com/huggingface/peft
