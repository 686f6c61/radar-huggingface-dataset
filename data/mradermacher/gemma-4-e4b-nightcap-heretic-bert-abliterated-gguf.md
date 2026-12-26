# mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF

## Resumen

Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF es una recopilacion de cuantizaciones en formato GGUF generadas de forma estatica por el usuario mradermacher a partir del modelo base hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated. El nombre indica que se trata de una variante derivada de la familia Gemma 4 en su version E4B, sometida a procesos de edicion de comportamiento ("Nightcap", "Heretic") y a una ablacion de un componente BERT, aunque la model card no documenta en detalle en que consisten dichos procesos.

El paquete ofrece los pesos en multiples niveles de cuantizacion (de Q2_K a Q8_0, pasando por Q3_K_S/M/L, Q4_K_S/M, Q5_K_S/M, Q6_K, IQ4_XS y x-f16), lo que permite ejecutar el modelo en hardware muy diverso usando llama.cpp, Ollama o cualquier runtime compatible con GGUF. Los metadatos del Hub indican 7.463.013.674 parametros totales cuando se computan todos los tensores presentes en el repositorio, y un tamano total del repo de 20,9 GB repartido entre los distintos ficheros de cuantizacion.

Es relevante para desarrolladores que quieran experimentar con variantes modificadas de Gemma 4 en entornos locales sin necesidad de GPU de datacenter, si bien conviene tratar el modelo con cautela: no hay licencia declarada, no hay descripcion de datos de entrenamiento ni benchmarks, y el origen de las modificaciones (Nightcap, Heretic, ablacion BERT) no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, variante E4B; el autor no especifica detalles) |
| Parametros totales | 7.463.013.674 (segun metadatos del Hub al contar todos los tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con convert-type hf, quantize-version 2) |

## Arquitectura y entrenamiento

No se dispone de informacion publicada en la model card sobre la arquitectura interna del modelo base ni sobre los procesos de entrenamiento. El identificador sugiere que deriva de una variante Gemma 4 E4B, probablemente de tipo transformer con las innovaciones habituales de la familia Gemma, pero esto no se puede confirmar con los datos aportados. El sufijo "Nightcap-Heretic-BERT-Abliterated" indica que el modelo ha sufrido alguna forma de edicion o ablacion de componentes (posiblemente modulos relacionados con BERT y ajustes de comportamiento), pero no se documenta ni la metodologia ni los datos utilizados en dichas ediciones.

Lo unico verificable es el proceso de cuantizacion aplicado por mradermacher: a partir de un checkpoint en formato Hugging Face (`convert_type: hf`) se han generado cuantizaciones estaticas GGUF con `quantize_version: 2` y `output_tensor_quantised: 1`. No se menciona el uso de RLHF, DPO, ni datos especificos de entrenamiento o ajuste fino. Tampoco se indica si el checkpoint contiene tensores multimodales (la plantilla contempla un campo `skip_mmproj`, pero aparece vacio).

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del Hub sugiere uso en dialogos de chat multi-turno, aunque no se detallan capacidades concretas.
- No se documentan capacidades de razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues especificas.
- No se documenta ningun modo especial (thinking, audio, vision).

## Casos de uso

- Experimentacion local con variantes modificadas de Gemma 4: el paquete permite probar rapidamente distintas cuantizaciones (desde Q2_K hasta Q8_0) en un mismo runtime GGUF y comparar comportamiento cualitativo entre niveles de compresion.
- Chat en local en equipos con GPU consumer: al disponer de cuantizaciones Q4_K_M e IQ4_XS, se puede servir un asistente conversacional en portatiles o estaciones con 8-16 GB de VRAM usando llama.cpp u Ollama.
- Evaluacion comparativa de tecnicas de edicion "Heretic" y "Nightcap": investigadores interesados en entender que tipo de cambios de comportamiento introduce este tipo de intervenciones pueden utilizarlo como sujeto de pruebas frente al modelo original.
- Servido ligero mediante endpoints compatibles con OpenAI, aprovechando el tag `endpoints_compatible` del Hub para integrarlo en frameworks tipo vLLM-gguf o llama-server.
- Pruebas de robustez y calidad tras ablaciones de componentes BERT: util para estudiar hasta que punto la eliminacion de subsistemas afecta a tareas de lenguaje natural.
- Base para re-cuantizaciones o merges: los pesos GGUF pueden servir de punto de partida para experimentos de cuantizacion adicional o blends en la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende fuertemente de la cuantizacion elegida. Con 7,46 mil millones de parametros contados en el repo, una cuantizacion Q4_K_M ocupa del orden de 4,5-5 GB de pesos mas el overhead de cache KV; Q8_0 se situa en torno a 8 GB; x-f16 ronda los 15 GB (estimacion basada en el recuento de parametros; no validada con mediciones oficiales).
- GPU recomendadas: RTX 3060 (12 GB) o superiores en consumer para Q4_K_M; RTX 3080/4070 para Q6_K; A10 o L4 (24 GB) y A100/H100 para F16 o lotes grandes.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para cuantizaciones Q3_K_S/Q4_K_S; con 12 GB o mas para Q5_K_M, Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (mediante Modelfile apuntando al GGUF), llama-cpp-python, y servidores compatibles con el formato GGUF (cualquier runtime que soporte GGUF, dado el `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF | 7.463.013.674 (segun tensores del Hub) | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated | no disponible | no disponible | no disponible | Safetensors (presumible, modelo base) | Hugging Face |
| Gemma 4 E4B original (variante oficial de Google) | no disponible | no disponible | no disponible en la informacion proporcionada | Safetensors, GGUF comunitarios | Hugging Face |

No se dispone de mas datos para comparar con detalle parametros, contexto, rendimiento ni licencias de los modelos alternativos.

## Limitaciones y advertencias

- No hay informacion sobre la licencia; no se puede asegurar el uso comercial sin consultar el modelo base original.
- El origen de las modificaciones (Nightcap, Heretic, ablacion BERT) no esta documentado; el comportamiento del modelo puede diferir de forma impredecible respecto al Gemma 4 original.
- No se han publicado evaluaciones, benchmarks ni analisis de sesgos, por lo que no se puede garantizar la calidad ni la seguridad en produccion.
- Riesgo de alucinacion no evaluado; tratandose de una variante editada sin datos de evaluacion, este riesgo es especialmente incierto.
- Al no indicarse idiomas soportados, no se garantiza un rendimiento adecuado en castellano ni en lenguas distintas del ingles.
- El modelo base proviene de un usuario no verificado (hf92739), por lo que no hay garantia de trazabilidad frente a los pesos oficiales de Gemma.
- El repositorio contiene varias cuantizaciones estaticas; el tamano de 20,9 GB en disco probablemente no cabe en espacios modestos y requiere descarga selectiva de un solo fichero.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF
- Modelo base: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated
