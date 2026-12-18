# mradermacher/AmhariXLM-120M-v3-GGUF

## Resumen

AmhariXLM-120M-v3-GGUF es la version cuantizada en formato GGUF del modelo AmhariXLM-120M-v3, desarrollado originalmente por fidelizML y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 121 millones de parametros orientado a la generacion de texto en amharico e ingles, disenado especificamente para escenarios de bajos recursos: dispositivos edge, moviles y entornos sin conexion.

El modelo emplea una arquitectura tipo Llama con tokenizador SentencePiece y ha sido sometido a fine-tuning supervisado (SFT) con enfasis en educacion y razonamiento encadenado (chain-of-thought). Su reducido tamano lo hace especialmente adecuado para despliegues en hardware muy limitado, incluyendo aplicaciones Android (APK) y entornos offline donde no es viable ejecutar modelos de mayor escala.

La relevancia de esta ficha radica en que cubre un nicho poco atendido: modelos ligeros con soporte real para amharico, una de las lenguas etiopicas con menor representacion en el ecosistema de IA open source. La licencia Apache 2.0 facilita su adopcion comercial y su integracion en productos educativos o de acceso a la informacion en la region.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags del repositorio) |
| Parametros totales | 121.082.880 (~121M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Amharico (am), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer de tipo Llama, con tokenizador SentencePiece, segun los tags declarados en el repositorio. Con 121 millones de parametros, se situa en la categoria de modelos pequenos disenados para inferencia en dispositivos con recursos restringidos. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion ni numero de cabezas en la documentacion proporcionada.

El entrenamiento incluyo una fase de fine-tuning supervisado (SFT) orientada a tareas educativas y razonamiento encadenado (chain-of-thought), segun los tags del modelo. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La version GGUF ha sido generada por mradermacher mediante cuantizacion estatica del modelo base en safetensors, con cuantizaciones disponibles desde Q2_K hasta f16.

## Capacidades

- Generacion de texto en amharico e ingles.
- Razonamiento encadenado (chain-of-thought) gracias al entrenamiento SFT con enfasis en este tipo de tareas.
- Aplicaciones educativas, segun los tags del modelo.
- Ejecucion offline y en dispositivos edge o moviles (tags: lite, offline, edge, mobile, apk).
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.
- Capacidades multilingues limitadas a los dos idiomas declarados (am, en).

## Casos de uso

- Aplicaciones educativas offline en Etiopia: el modelo puede integrarse en APKs Android para ofrecer asistencia textual en amharico sin conexion a internet, aprovechando su tamano reducido (0,2 GB en cuantizaciones Q4).
- Tutoria basica en amharico: generacion de explicaciones paso a paso (chain-of-thought) para conceptos educativos, adecuado por su entrenamiento SFT orientado a educacion.
- Traduccion asistida amharico-ingles: el modelo soporta ambos idiomas, por lo que puede emplearse en tareas basicas de traduccion o generacion bilingue en entornos con recursos limitados.
- Despliegue en dispositivos moviles de gama baja: con cuantizaciones Q2_K o Q3_K (0,2 GB), puede ejecutarse en telefonos con poca RAM mediante llama.cpp u Ollama.
- Prototipado rapido de asistentes conversacionales en amharico: util para desarrolladores que necesitan un modelo ligero para validar flujos conversacionales antes de escalar a modelos mayores.
- Investigacion sobre modelos ligeros para lenguas de bajos recursos: sirve como referencia para estudiar el rendimiento de modelos de ~120M en amharico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K, Q3_K) y 0,3 GB (f16) segun los tamanos de los archivos GGUF publicados.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe en GPUs integradas y en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (incluso GTX 1050 o inferiores) y en la mayoria de telefonos moviles modernos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmhariXLM-120M-v3-GGUF | 121M | No disponible | am, en | Apache 2.0 | GGUF en HF |
| Modelos Llama de ~100-150M (p. ej. TinyLlama) | ~1B | Variable | en principalmente | Apache 2.0 / otros | GGUF en HF |
| Modelos multilingues ligeros tipo Qwen2-0.5B | 500M | Variable | multi | Apache 2.0 | GGUF en HF |

No se dispone de modelos comparables directos con soporte especifico para amharico en la informacion proporcionada. La comparativa se limita a modelos ligeros de proposito general; AmhariXLM destaca por su enfoque en amharico, pero tiene un tamano menor que la mayoria de alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado por el reducido tamano del modelo (121M parametros).
- Capacidad de razonamiento limitada en comparacion con modelos de mayor escala.
- Longitud de contexto no documentada; probablemente reducida, lo que limita conversaciones largas.
- Sesgos conocidos no documentados; al entrenarse con datos limitados en amharico, puede presentar sesgos derivados de la composicion del dataset.
- Cobertura linguistica restringida a amharico e ingles; no soporta otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (fidelizML); conviene verificar condiciones del modelo original.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No se han publicado benchmarks que permitan validar su rendimiento en tareas concretas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/AmhariXLM-120M-v3-GGUF
- Modelo base: https://huggingface.co/fidelizML/AmhariXLM-120M-v3
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AmhariXLM-120M-v3-GGUF
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
