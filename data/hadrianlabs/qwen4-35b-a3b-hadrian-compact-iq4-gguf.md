# HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF

## Resumen

Hadrian-Qwen4-35B-A3B-Compact-IQ4 es una cuantizacion GGUF de tipo IQ4 del modelo Qwen4-35B-A3B desarrollada por Hadrian Labs. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B), pensado para ejecutarse en hardware de consumo mediante llama.cpp, Ollama o LM Studio sin dependencias de runtimes propietarios.

El objetivo de esta version es ofrecer una fidelidad casi sin perdida respecto al modelo original en BF16 con un peso de 29,91 GiB (32,11 GB), lo que supone 2,12 GiB menos que las cuantizaciones NVFP4 estandar de 4 bits. El autor declara una concordancia Top-1 del 94,59 % frente a BF16 y una divergencia KL media de 0,04387 nats sobre ocho dominios fuera de distribucion, ademas de conservar la longitud de contexto nativa de 1.048.576 tokens.

La relevancia actual reside en que permite desplegar un modelo MoE de razonamiento y codigo de gran contexto en una unica GPU de 16 GB mediante offloading de expertos a CPU, manteniendo un rendimiento declarado de 67,6 a 71,3 tok/s en decodificacion. Esta publicacion es exclusivamente de texto: el proyector de vision del modelo base se ha omitido para reducir el tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (metadatos del Hub: 55.518.065.792) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens (nativa, preservada) |
| Tipos de cuantizacion | IQ4 (variante Compact-IQ4, archivo unico) |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file) |
| Tamano del archivo | 29,91 GiB (32,11 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Modalidad | Solo texto (proyector de vision omitido) |
| Compatibilidad | llama.cpp, ik_llama.cpp, Ollama, LM Studio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts en la que cada token activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones, lo que reduce el coste computacional por token manteniendo la capacidad del modelo completo. Esta version concreta es una cuantizacion IQ4 realizada por Hadrian Labs: no se ha reentrenado el modelo, sino que se han recuantizado los pesos originales en BF16 a 4 bits con un esquema IQ4 optimizado para preservar la fidelidad numerica.

El autor declara que la cuantizacion mantiene la plantilla de chat y la longitud de contexto nativa del modelo base, y que la fidelidad se ha medido sobre 1.571 tokens de ocho dominios no vistos durante el proceso de calibracion (prosa, ciencia, Rust, Python, frances/aleman, chino/japones, matematicas y arquitectura de sistemas). No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni sobre si este recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento cientifico de nivel avanzado (GPQA Diamond declarado en 69,70 % con thinking desactivado).
- Generacion de codigo con ejecucion estricta (HumanEval declarado en 91,46 % pass@1).
- Razonamiento matematico (MATH-500 declarado en 80,80 % con equivalencia SymPy).
- Soporte multilingue en ingles, chino, frances, aleman y japones.
- Modo de razonamiento con etiquetas think, evaluado en esta ficha con thinking desactivado.
- Compatibilidad con tool calling y function calling heredada del modelo base Qwen4.
- Capacidad de agentes y razonamiento multi-paso (heredada del modelo base; no verificada de forma independiente en esta cuantizacion).
- Sin capacidades de vision en esta version (proyector omitido).

## Casos de uso

- Generacion de codigo en produccion: el modelo declara un 91,46 % de pass@1 en HumanEval con ejecucion estricta, por lo que puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches en Rust y Python, dos de los lenguajes evaluados en la fidelidad de cuantizacion.
- Razonamiento cientifico asistido: con un 69,70 % en GPQA Diamond en modo thinking desactivado, es adecuado para responder preguntas de nivel posgrado en fisica, quimica y biologia dentro de herramientas de investigacion, siempre con revision humana.
- Tutoria matematica y resolucion de problemas: el 80,80 % en MATH-500 y la desagregacion por dificultad (67,9 % en nivel L5) permiten usarlo en plataformas de aprendizaje adaptativo que escalan la dificultad de los ejercicios.
- Despliegue local en estaciones de trabajo: con 29,91 GiB y offloading de expertos a CPU, cabe en una GPU de 16 GB (por ejemplo, RTX 5060 Ti) y permite asistentes privados sin conexion para equipos que no pueden enviar datos a la nube.
- Atencion al cliente multilingue: soporta conversaciones largas en cinco idiomas con contexto de hasta 1.048.576 tokens, util para historiales de ticket extensos o bases de conocimiento embebidas en el prompt.
- Analisis de documentacion tecnica extensa: la ventana de contexto nativa permite procesar repositorios completos o manuales de sistemas en una sola pasada, aprovechando el dominio de "arquitectura de sistemas" incluido en las pruebas de fidelidad.
- Prototipado con Ollama y LM Studio: al ser un GGUF compatible con Ollama y LM Studio, se puede desplegar en Apple Silicon con 48 GB o mas de memoria unificada para demos y evaluaciones internas rapidas.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluados en una NVIDIA RTX 5060 Ti de 16 GB sobre PCIe Gen 5 x 8, con temperature=0, seed=42 y thinking desactivado:

| Benchmark | Hadrian Compact-IQ4 | Baseline NVFP4 estandar | Delta |
|---|---:|---:|---:|
| WikiText-2 PPL (ctx=512) | 7,5149 ± 0,1125 | 7,4991 ± 0,1118 | +0,0158 |
| GPQA Diamond (n=198) | 69,70 % (138/198) | 67,17 % (133/198) | +2,53 pp |
| HumanEval pass@1 (n=164) | 91,46 % (150/164) | 90,85 % (149/164) | +0,61 pp |
| MATH-500 (n=500) | 80,80 % (404/500) | 81,20 % (406/500) | -0,40 pp |
| Total combinado (n=862) | 80,28 % (692/862) | 79,81 % (688/862) | +0,46 pp |

Fidelidad frente a BF16 en ocho dominios fuera de distribucion (1.571 tokens):

| Metrica | Hadrian Compact-IQ4 | Baseline NVFP4 |
|---|---:|---:|
| Divergencia KL media vs. BF16 | 0,04387 nats | 0,04608 nats |
| Concordancia Top-1 vs. BF16 | 94,59 % | 92,87 % |
| PPL cuantizada / PPL BF16 (3,3769) | 3,3229 (0,9840x) | 3,4280 (1,0151x) |

MATH-500 por dificultad: L1 88,4 % (38/43); L2 85,6 % (77/90); L3 87,6 % (92/105); L4 82,8 % (106/128); L5 67,9 % (91/134). Rendimiento medido: 67,6 a 71,3 tok/s de decodificacion mediana con `--cpu-moe` en RTX 5060 Ti 16 GB. Los intervalos de confianza de Wilson al 95 % y los valores p de McNemar aparecen en la model card; ningun resultado esta verificado de forma independiente segun los metadatos.

## Requisitos de hardware

- VRAM estimada: 29,91 GiB para cargar el archivo completo; con offloading de expertos a CPU (`--cpu-moe`) cabe en una GPU de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (configuracion medida por el autor con offloading), RTX 4090 24 GB, A100 40/80 GB, H100 80 GB.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con offloading parcial y en GPUs de 16 GB con `--cpu-moe`; en Apple Silicon se recomienda memoria unificada de 48 GB o mas.
- Despliegue: llama.cpp (`llama-server`, requiere build reciente con soporte `qwen4exp`), ik_llama.cpp, Ollama (`ollama create` con Modelfile), LM Studio.
- Flags recomendados por el autor: `-ngl 99 --cpu-moe --moe-cache-mib 6144 -fa on --cache-type-k q8_0 --cache-type-v q8_0 -c 32768`.
- Throughput declarado: 67,6 a 71,3 tok/s de decodificacion mediana en RTX 5060 Ti 16 GB con `--cpu-moe`. No se dispone de datos de latencia de prefill ni de throughput con la GPU completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| Hadrian-Qwen4-35B-A3B-Compact-IQ4 | 35B totales / 3B activos | 1.048.576 | GPQA 69,70 %; HumanEval 91,46 %; MATH-500 80,80 % | Apache 2.0 | GGUF IQ4 |
| Baseline NVFP4 de Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | GPQA 67,17 %; HumanEval 90,85 %; MATH-500 81,20 % | Apache 2.0 | NVFP4 |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | 1.048.576 | PPL BF16 3,3769 en el conjunto de fidelidad | Apache 2.0 | safetensors BF16 |

No se dispone de datos de comparacion con otros modelos de la misma categoria (por ejemplo, otros MoE de 30-40B) en la informacion proporcionada.

## Limitaciones y advertencias

- Esta version es solo texto: el proyector de vision del modelo base se ha omitido, por lo que no admite imagenes.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- La evaluacion se realizo con thinking desactivado; el rendimiento en modo razonamiento extendido no se ha publicado en esta ficha.
- Riesgo de alucinacion inherente al modelo base; en dominios cientificos y matematicos conviene validar las salidas con herramientas externas (por ejemplo, SymPy en el caso de MATH-500).
- Sesgos conocidos del modelo base no documentados en la informacion disponible; el ajuste de cuantizacion puede introducir degradaciones adicionales en idiomas con menor representacion.
- Idiomas soportados limitados a ingles, chino, frances, aleman y japones; el castellano no figura entre los idiomas declarados.
- La cuantizacion IQ4 reduce la fidelidad frente a BF16 (94,59 % de concordancia Top-1), lo que puede afectar a tareas de alta precision no cubiertas por los benchmarks publicados.
- El contexto nativo de 1.048.576 tokens no implica que el rendimiento se mantenga en esa longitud; los benchmarks se han ejecutado con contextos mucho menores (por ejemplo, 512 tokens en WikiText-2).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Hadrian Labs: https://github.com/hadrian-labs
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset GPQA Diamond: https://huggingface.co/datasets/fingertap/GPQA-Diamond
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
