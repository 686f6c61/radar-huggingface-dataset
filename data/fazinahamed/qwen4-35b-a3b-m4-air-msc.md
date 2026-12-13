# fazinahamed/Qwen4-35B-A3B-M4-Air-MSC

## Resumen

Qwen4-35B-A3B-M4-Air-MSC es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario fazinahamed bajo el paradigma que el autor denomina "Mosaic" (MSC). No se trata de un modelo entrenado desde cero, sino de una edicion de pesos comprimidos pensada especificamente para ejecutarse en un MacBook Air con chip M4 y 16 GB de memoria unificada, usando llama.cpp con backend Metal. La innovacion del paquete es separar los pesos principales en cuantizacion muy agresiva (UD-IQ1_M, 10,83 GB) de una tabla de consulta de mayor precision almacenada en SSD (Q8_0, 21,76 GB), de modo que el runtime lee la tabla bajo demanda.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parametros nominales y aproximadamente 3B activos por token, segun la nomenclatura A3B del identificador. El repositorio declara un total de 56.376.690.560 parametros en safetensors, cifra que no coincide con los 35B del nombre y que conviene tratar con cautela. La ventana de contexto anunciada es de 131.072 tokens.

Su relevancia es practica: demuestra una via para ejecutar un MoE de gran tamano en hardware de consumo con memoria unificada limitada, aceptando una perdida de calidad medible frente a Q8_0. La evaluacion publicada por el autor es una prueba corta de 20 preguntas de respuesta cerrada, no un conjunto de benchmarks estandar, y el propio autor reconoce que no mide recall de documentos largos ni razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun nomenclatura A3B del modelo base |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo); el identificador indica 35B |
| Parametros activos | aproximadamente 3B por token (inferido del sufijo A3B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Pesos principales UD-IQ1_M (10,83 GB); tabla de consulta Q8_0 (21,76 GB); claves y valores Q4_0 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime llama.cpp con Metal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos, en el que solo una fraccion de los parametros se activa por token (aproximadamente 3B de 35B). Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos corresponden a la model card de Qwen y no se incluyen en la informacion proporcionada.

La contribucion de esta edicion es de compresion e inferencia, no de entrenamiento. El autor aplica una estrategia en dos niveles: los pesos principales se cuantizan a UD-IQ1_M (unos 1,5 bits efectivos por peso) y se complementan con una tabla de consulta Q8_0 que el runtime lee desde SSD cuando es necesario, lo que permite mantener una huella en memoria compatible con 16 GB. El paquete incluye un runtime Metal y scripts de verificacion (`run.sh check`). En las pruebas de calidad el autor emplea decodificacion greedy, sin modo thinking, semilla 1 y un limite de 24 tokens de respuesta.

## Capacidades

- Generacion de texto conversacional de un solo usuario, que es el caso de uso declarado por el autor.
- Aritmetica basica y de varios pasos: acerto 57x23, 7!, ecuacion lineal, conversion horaria y calendario en la prueba de 20 preguntas.
- Conocimiento factual puntual: capitales, simbolos quimicos, traduccion de palabras sueltas.
- Extraccion de campos en JSON y lectura de listas.
- Expresiones cortas de Python: acerto `len(set(...))` y el valor decimal de un hexadecimal, pero fallo el operador XOR (`10 ^ 6`) y el slicing de cadenas.
- Recuperacion de valores explicitos en contexto largo: el autor reporta 3 de 3 codigos de seis digitos recuperados en orden sobre 130.583 tokens de entrada en una prueba de una sola semilla ejecutada en una NVIDIA A10, no en el M4.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Asistente personal offline en un MacBook Air M4 de 16 GB: el modelo cabe en memoria unificada gracias a la separacion entre pesos IQ1_M y tabla Q8_0 en SSD, lo que permite generar texto sin conexion y sin coste por token.
- Prototipado y evaluacion de prompts en local: util para iterar sobre plantillas y formatos de salida antes de desplegar en un modelo mayor, asumiendo que la calidad es inferior a Q8_0.
- Procesamiento de documentos largos con recuperacion de datos explicitos: la ventana de 131.072 tokens permite localizar identificadores, codigos o campos concretos en logs o informes extensos, si bien la prueba de recall disponible es limitada y de una sola semilla.
- Extraccion estructurada de campos: la prueba de extraccion de JSON fue correcta, por lo que encaja en tareas de parsing de respuestas y normalizacion de datos en pipelines ligeros.
- Educacion y demostraciones: sirve para mostrar en una charla o clase como funciona un MoE cuantizado y que compromisos de calidad introduce la cuantizacion extrema.
- Base para experimentos de cuantizacion: investigadores pueden comparar IQ1_M con IQ2_XXS y Q8_0 usando el mismo arnes de evaluacion incluido en el repo.
- Generacion de codigo en produccion: no recomendable como caso principal, dado que el modelo fallo el operador XOR y el slicing de cadenas en las pruebas publicadas.

## Benchmarks y rendimiento

El autor publica una prueba propia de 20 preguntas de respuesta cerrada, no benchmarks estandar. Los resultados son los siguientes:

| Prueba corta | Correctas | Misma respuesta que Q8 |
|---|---:|---:|
| Q8_0 (referencia) | 18/20 | referencia |
| M4 Air MSC (esta edicion) | 17/20 | 16/20 |
| RTX 3060 MSC | 17/20 | 16/20 |
| RTX 3060 MSC con MTP | 17/20 | 16/20 |

En 16 de las 20 preguntas ambas variantes devolvieron exactamente la misma respuesta correcta. Las discrepancias fueron: en `Python 10 ^ 6` el modelo MSC devolvio `1000000` frente a `12` de Q8_0; en la inversion de la cadena `mosaic` ninguna de las dos acerto (`casaim` frente a `ciaosam`); en `print('lighthouse'[2:5])` MSC devolvio `gho` frente a `ght`; y en `7!` Q8_0 anadio explicacion pese a la instruccion de respuesta sola. El autor senala que el conjunto de 20 preguntas mueve la puntuacion en cinco puntos porcentuales por pregunta y no mide recall de documentos largos ni razonamiento extendido.

Ademas, el autor reporta una recuperacion de 3 de 3 codigos de seis digitos en orden sobre 130.583 tokens de entrada, en una prueba de una sola semilla ejecutada en una NVIDIA A10 con tabla IQ4_NL y drafting de dos tokens. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete completo ocupa 32,59 GB en disco (10,83 GB de pesos principales mas 21,76 GB de tabla Q8_0). El objetivo declarado es un MacBook Air M4 con 16 GB de memoria unificada, apoyandose en lectura de la tabla desde SSD.
- GPU recomendadas: Apple M4 (backend Metal) para esta edicion; el autor publica una edicion paralela para RTX 3060.
- GPU de consumo: si, en M4 con 16 GB mediante el esquema de dos niveles; en RTX 3060 existe una edicion especifica.
- Opciones de despliegue: llama.cpp con backend Metal; el repo incluye runtime y script `run.sh check`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. El autor no publica tokens por segundo ni latencias medidas en el M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-M4-Air-MSC | 35B nominales, ~3B activos | 131.072 | UD-IQ1_M + tabla Q8_0 | Apache 2.0 | Hugging Face (este repo) |
| Qwen4-35B-A3B-RTX3060-MSC | 35B nominales, ~3B activos | 131.072 | UD-IQ2_XXS (punto de partida) | Apache 2.0 | Hugging Face, edicion del mismo autor |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | 131.072 | safetensors sin cuantizar | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de modelos competidores de la misma categoria. En la prueba corta del autor, las tres variantes cuantizadas obtienen 17/20 frente a 18/20 de Q8_0.

## Limitaciones y advertencias

- La prueba de calidad es de 20 preguntas de respuesta cerrada; cada pregunta vale cinco puntos porcentuales y no cubre recall de documentos largos, razonamiento extendido ni proyectos de codigo.
- El modelo fallo tareas elementales de Python (XOR y slicing) y la inversion de cadenas; no es fiable para generacion de codigo sin verificacion.
- La cuantizacion UD-IQ1_M es muy agresiva; el autor solo ha medido la concordancia con Q8_0 en esta prueba corta, y la concordancia a nivel de libro para IQ1_M queda sin medir.
- La prueba de recuperacion a 128K se hizo en una NVIDIA A10, con otra tabla (IQ4_NL) y una sola semilla; no valida el rendimiento en el M4 ni la comprension global del documento.
- El rendimiento depende de la velocidad del SSD para leer la tabla Q8_0; no se publican latencias ni throughput.
- El total de parametros declarado en safetensors (56,38B) no coincide con los 35B del identificador; conviene verificar la configuracion real antes de dimensionar el despliegue.
- Idiomas soportados no disponibles; la prueba incluida solo cubre ingles y una traduccion de espanol a ingles.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre calidad en produccion.
- Riesgo de alucinacion no medido en la informacion disponible; los sesgos conocidos no estan documentados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-M4-Air-MSC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion para RTX 3060: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-RTX3060-MSC
- Evaluacion completa del autor: ./evaluation.json (en el repositorio)
- Script de puntuacion: ./runtime/quality_gpu.py (en el repositorio)
