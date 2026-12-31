# claaat/SmolLM2-360M-Instruct-GGUF

## Resumen

SmolLM2-360M-Instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo HuggingFaceTB/SmolLM2-360M-Instruct, publicada por el usuario claaat. El proposito no es crear un modelo nuevo, sino ofrecer versiones comprimidas y listas para consumir con llama.cpp, Ollama y LM Studio, manteniendo la fidelidad respecto al modelo original medida mediante divergencia KL sobre 20.440 tokens de texto.

El modelo base es un transformer de 361.821.120 parametros (~362M) desarrollado por Hugging Face, afinado para instrucciones y generacion conversacional. Este repositorio aporta cinco cuantizaciones (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) generadas con importance matrix en llama.cpp b13865, con una asignacion de bits ajustada a las matrices mas sensibles. El resultado declarado es una distancia del 33% menor respecto al original en Q4_K_M en comparacion con la mezcla estandar de llama.cpp del mismo tamano.

Es relevante para desarrolladores que necesitan ejecutar un modelo instruccional pequeno en CPU, portatiles o entornos embebidos, con ficheros de entre 0,23 GB y 0,39 GB. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SmolLM2-360M-Instruct; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamanos y fidelidad declarados por el autor:

| Fichero | Tamano | Distancia al original (KL) | Misma siguiente palabra |
|---|---|---|---|
| `SmolLM2-360M-Instruct-Q3_K_M.gguf` | 0,23 GB | 0,0339 | 90,1% |
| `SmolLM2-360M-Instruct-Q4_K_M.gguf` | 0,27 GB | 0,0141 | 93,4% |
| `SmolLM2-360M-Instruct-Q5_K_M.gguf` | 0,29 GB | 0,0095 | 94,6% |
| `SmolLM2-360M-Instruct-Q6_K.gguf` | 0,37 GB | 0,0034 | 96,6% |
| `SmolLM2-360M-Instruct-Q8_0.gguf` | 0,39 GB | 0,0023 | 97,2% |

## Arquitectura y entrenamiento

La ficha corresponde a un reempaquetado cuantizado, no a un entrenamiento nuevo. El autor indica que se uso llama.cpp b13865 y una importance matrix en todas las tallas inferiores a Q8_0, ajustando los bits de las matrices sensibles segun la dano medido por matriz. No se proporcionan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO o innovaciones tecnicas como decodificacion especulativa). Tampoco se describe con detalle la arquitectura interna del transformer original.

La evaluacion de fidelidad se realizo sobre 20.440 tokens que cubren Wikipedia, preguntas en varios idiomas, instrucciones y tareas de Python, sin reutilizar textos de prueba en la generacion de las cuantizaciones. La metrica de distancia es divergencia KL (0 equivale al modelo original). El autor indica que no midio velocidad ni probo textos largos.

Comparativa de distancia frente a la mezcla estandar de llama.cpp:

| Talla | Fichero del autor | Mezcla usual |
|---|---|---|
| Q3_K_M | 0,0339 | 0,0519 |
| Q4_K_M | 0,0141 | 0,0210 |
| Q5_K_M | 0,0095 | 0,0109 |
| Q6_K | 0,0034 | 0,0049 |

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`, pipeline `text-generation`).
- Seguimiento de instrucciones, heredado del modelo base Instruct.
- Compatibilidad con endpoints y con los formatos de chat de llama.cpp y Ollama.
- Multiples variantes de cuantizacion para ajustar el equilibrio entre calidad y tamano.
- No se declara soporte especifico de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso en la informacion proporcionada.
- El autor indica explicitamente que es un modelo de solo texto: no hay ficheros para imagenes ni sonido.

## Casos de uso

- Prototipado local en portatil: cargar Q4_K_M (0,27 GB) con `ollama run hf.co/claaat/SmolLM2-360M-Instruct-GGUF:Q4_K_M` para validar flujos conversacionales sin GPU dedicada.
- Generacion de texto en CPU o entornos embebidos: los ficheros de 0,23 a 0,39 GB permiten ejecutar inferencia en dispositivos con poca RAM y sin acelerador.
- Aplicaciones de linea de comandos: `llama-cli -hf claaat/SmolLM2-360M-Instruct-GGUF:Q4_K_M` como base para tareas de resumen o reformulacion en scripts.
- Evaluacion de calidad de cuantizaciones: usar la tabla de distancia KL y misma siguiente palabra para seleccionar la talla adecuada antes de integrar el modelo en una aplicacion.
- Clasificacion o etiquetado ligero de textos cortos en pipelines batch, aprovechando el tamano reducido para ejecutar multiples instancias en paralelo.
- Educacion y pruebas de concepto: comparar Q3_K_M frente a Q8_0 para ilustrar el impacto de la cuantizacion en la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos aportados son las metricas de fidelidad frente al modelo original:

| Fichero | Distancia (KL) | Misma siguiente palabra | Distancia en bartowski Q4_K_M = 0,0206 |
|---|---|---|---|
| Q3_K_M | 0,0339 | 90,1% | 0,0435 (bartowski) / 89,3% |
| Q4_K_M | 0,0141 | 93,4% | 0,0206 (bartowski) / 92,1% |
| Q5_K_M | 0,0095 | 94,6% | 0,0107 (bartowski) / 94,2% |
| Q6_K | 0,0034 | 96,6% | 0,0049 (bartowski) / 95,9% |

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,23 GB (Q3_K_M) y 0,39 GB (Q8_0) para los pesos, mas overhead de contexto y runtime.
- Cabe en cualquier GPU de consumo actual y en CPU; no requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: llama.cpp (b13865), Ollama, LM Studio y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles; el autor declara no haber medido velocidad ni probado textos largos.
- Para entornos embebidos, Q3_K_M minimiza tamano con una perdida de fidelidad mayor; Q8_0 maximiza fidelidad con 0,39 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Distancia al original (Q4_K_M) |
|---|---|---|---|---|---|
| claaat/SmolLM2-360M-Instruct-GGUF | 361,8M | GGUF | no disponible | Apache-2.0 | 0,0141 |
| bartowski/SmolLM2-360M-Instruct-GGUF | 361,8M | GGUF | no disponible | Apache-2.0 | 0,0206 |
| HuggingFaceTB/SmolLM2-360M-Instruct (original) | 361,8M | safetensors (segun model card base) | no disponible | Apache-2.0 | 0 (referencia) |

La diferencia relevante frente a la alternativa de bartowski es la distancia KL declarada (0,0141 frente a 0,0206 en Q4_K_M; 0,0339 frente a 0,0435 en Q3_K_M), medida por el propio autor de esta publicacion sobre el mismo conjunto de prueba.

## Limitaciones y advertencias

- No es una publicacion oficial de los autores del modelo base; la autoria de esta cuantizacion corresponde al usuario claaat.
- La distancia KL mide proximidad al original, no calidad de las respuestas.
- No se ha medido velocidad ni se han probado textos largos.
- Modelo de solo texto: no hay soporte de vision ni audio.
- El autor advierte de posible contaminacion de los textos publicos de prueba (afecta por igual a todos los ficheros).
- La longitud de contexto no se especifica en la informacion disponible; no debe asumirse una ventana concreta al desplegar.
- Sesgos, riesgo de alucinacion e idiomas soportados del modelo base no se detallan en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo base; el autor atribuye todo el credito a HuggingFaceTB.
- El autor no mide la calidad de respuestas tras la cuantizacion: el impacto en tareas generativas puede variar respecto a la metrica de siguiente token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/claaat/SmolLM2-360M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Cuantizacion alternativa de bartowski: https://huggingface.co/bartowski/SmolLM2-360M-Instruct-GGUF
