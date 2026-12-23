# jgchaparro/Llama-Leonida-Small-Base-GGUF

## Resumen

Leonida Small Base GGUF es la version cuantizada en Q8_0 de Leonida Small Base, un modelo de traduccion automatica griego moderno <-> tsaconio (una lengua griega en peligro de extincion hablada en el Peloponeso) desarrollado por jgchaparro. Deriva de Leonida, un modelo basado en la familia Llama 3.1, al que se le ha aplicado una poda agresiva de vocabulario: de 149.248 tokens a 32.276, lo que reduce aproximadamente un 12 % el numero de parametros respecto al modelo original.

El modelo esta pensado como herramienta experimental para lenguas de bajos recursos, con un enfoque muy concreto: traduccion bidireccional griego-tsaconio manteniendo intactas las palabras en alfabeto latino que aparezcan en el texto fuente. Cuenta con 7.243.993.152 parametros en pesos completos (unos 7,2 mil millones, coherente con un Llama de tamano 8B tras la poda) y se distribuye unicamente en formato GGUF para su uso con llama.cpp.

Su relevancia radica en dos aspectos: por un lado, demuestra una tecnica de compresion via poda de vocabulario aplicada a un modelo de traduccion especializado; por otro, aborda un caso de uso linguistico poco cubierto por los modelos comerciales, como es el tsaconio en ortografia Kostakis. La precision es ligeramente inferior a la de Leonida completo, pero la diferencia es pequena y medida con rigor estadistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base: jgchaparro/Llama-Leonida, derivado de Llama 3.1) con vocabulario podado |
| Parametros totales | 7.243.993.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `leonida-small-base-q8_0.gguf`) |
| Idiomas soportados | Griego moderno (el) y tsaconio (ortografia Kostakis); palabras en alfabeto latino preservadas |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (tokenizer incluido en el propio archivo GGUF) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1 y hereda el checkpoint de Leonida, sobre el que se aplica una reduccion del vocabulario de 149.248 a 32.276 tokens. La poda afecta principalmente a las representaciones de palabras en alfabeto latino, que pasan a escribirse con letras individuales salvo las piezas necesarias para la instruccion en ingles. Tras la poda, el modelo se entreno brevemente para copiar correctamente las palabras latinas con esa nueva tokenizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que las puntuaciones publicadas provienen del modelo en 16 bits ejecutado en GPU, y que la version Q8_0 produjo la misma traduccion en 56 de 62 frases, sin perdida de puntuacion en las 40 frases del benchmark incluidas en esa comparacion. La decodificacion recomendada es greedy y se debe usar la plantilla de chat del propio modelo, no el `tokenizer.json` de Leonida.

## Capacidades

- Traduccion bidireccional griego moderno -> tsaconio y tsaconio -> griego moderno.
- Preservacion de palabras en alfabeto latino presentes en el texto fuente (105 de 107 frases mantuvieron exactamente esas palabras; 2 mezclaron alfabetos dentro de una palabra).
- Manejo de la ortografia Kostakis del tsaconio (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Instrucciones en ingles mediante plantilla de chat con system prompt y prompt de usuario especificos.
- Generacion de texto conversacional basica (tag `conversational` en el Hub), aunque el uso previsto es la traduccion.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se ha probado con textos en alfabetos distintos del griego y el latino.

## Casos de uso

- Traduccion de documentacion linguistica y materiales de revitalizacion: el modelo traduce frases entre griego moderno y tsaconio en ortografia Kostakis, util para preparar glosarios o fichas didacticas que despues revisa un hablante nativo.
- Digitalizacion de corpus orales transcritos: convertir transcripciones en tsaconio a griego moderno para facilitar su analisis por investigadores que no dominan la lengua.
- Herramienta de apoyo en aulas de tsaconio: generar borradores de ejercicios o traducciones de referencia con la advertencia de que requieren revision por un hablante.
- Prototipos de traduccion automatica para lenguas de bajos recursos: servir como linea base reproducible (7,2 B parametros, GGUF Q8_0) para comparar tecnicas de poda de vocabulario o ajuste fino.
- Integracion en pipelines de bajo coste con llama.cpp: al ser un GGUF Q8_0 de 7,7 GB, puede desplegarse en entornos sin GPU dedicada para traduccion por lotes de frases cortas.
- Preservacion de terminologia en alfabeto latino: en textos mixtos (nombres propios, siglas, prestamos) el modelo mantiene las palabras latinas, util para traducciones que no deben alterar entidades.
- Investigacion sobre compresion de modelos: comparar el rendimiento de Leonida Small Base frente a Leonida completo permite medir el coste real de reducir el vocabulario en un ~12 %.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 600 traducciones:

| Benchmark | Leonida | Leonida Small Base |
|---|---|---|
| chrF++, ambas direcciones | 84,73 | 84,31 |
| chrF++, griego -> tsaconio | 83,65 | 83,37 |
| chrF++, tsaconio -> griego | 85,89 | 85,32 |
| BLEU, ambas direcciones | 73,03 | 72,53 |
| TER, ambas direcciones (menor es mejor) | 15,55 | 15,92 |

La diferencia global es pequena pero estadisticamente significativa: bootstrap emparejado con intervalo de confianza del 95 % de -0,80 a -0,03 chrF++. En 107 frases griegas con palabras en alfabeto latino, el modelo conservo exactamente esas palabras en 105 casos y en 2 mezclo letras griegas y latinas dentro de una palabra. La cuantizacion Q8_0 coincidio con el modelo de 16 bits en 56 de 62 frases y no perdio puntuacion en las 40 frases del benchmark incluidas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB con la cuantizacion Q8_0 (archivo de 7,7 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). En GPUs de 8 GB puede requerir descarga parcial de capas a CPU.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas; en 8 GB solo con offload parcial.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y servidores compatibles con la API de endpoints del Hub. No se menciona soporte especifico para vLLM o TGI.
- Latencia y throughput estimados: no disponible. La model card solo indica que las puntuaciones se obtuvieron con el modelo de 16 bits en GPU y que la version Q8_0 produjo traducciones equivalentes en la mayoria de frases probadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (chrF++ ambas dir.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leonida Small Base GGUF (este) | 7,24 B | no disponible | 84,31 | Llama 3.1 Community | GGUF Q8_0 en HF |
| Leonida (completo) | no disponible | no disponible | 84,73 | Llama 3.1 Community | HF (repo jgchaparro/Llama-Leonida) |
| Modelos de traduccion genericos (p. ej. NLLB, M2M-100) | no disponible | no disponible | no disponible para tsaconio | varian | no disponible |

El unico comparable directo documentado es Leonida completo, del mismo autor, con una diferencia de 0,42 puntos chrF++ a favor del modelo sin poda. No se dispone de datos de otros sistemas de traduccion evaluados sobre tsaconio en la informacion proporcionada.

## Limitaciones y advertencias

- Precision ligeramente inferior a Leonida completo, con diferencia estadisticamente significativa aunque pequena (-0,80 a -0,03 chrF++ en intervalo del 95 %).
- No es sustituto de un hablante nativo: cualquier texto destinado a publicacion, ensenanza o senaletica debe ser revisado por un hablante de tsaconio.
- En 2 de 107 frases con palabras latinas se produjeron mezclas de alfabetos dentro de una palabra.
- No se ha probado con textos en alfabetos distintos del griego y el latino.
- El modelo esta disenado para traduccion; no se documentan capacidades de razonamiento, codigo, matematicas ni tool calling, y su uso fuera de la tarea de traduccion no esta validado.
- Riesgo de alucinacion en traducciones no evaluado en la informacion disponible.
- Restricciones de licencia: Llama 3.1 Community License y su Acceptable Use Policy; el uso comercial esta sujeto a los terminos de dicha licencia.
- No se debe usar el `tokenizer.json` de Leonida con este modelo: el tokenizer correcto esta embebido en el archivo GGUF.
- Se recomienda decodificacion greedy y la plantilla de chat con el system prompt y el formato de usuario indicados; desviarse de ellos puede degradar la calidad.
- No se dispone de informacion sobre sesgos, longitud de contexto ni comportamiento en conversaciones multi-turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-Small-Base-GGUF
- Modelo base (Leonida): https://huggingface.co/jgchaparro/Llama-Leonida
- Licencia Llama 3.1 Community: https://www.llama.com/llama3_1/license/
- Logo del proyecto: https://huggingface.co/jgchaparro/Llama-Leonida/resolve/main/logo.png
