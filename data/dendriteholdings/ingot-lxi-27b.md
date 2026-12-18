# dendriteholdings/Ingot-LXI-27B

## Resumen

Ingot-LXI-27B es un modelo de lenguaje de 27.000 millones de parametros (26.895.998.464 pesos en los metadatos del Hub) publicado por dendriteholdings como espejo publico del ganador de Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo maestro fijo y el validador corona la copia que mas se aproxima a el. El modelo genesis de la competicion es Ternary Bonsai 2 27B de Prism ML, y los pesos de Ingot-LXI-27B son la subida del minero `5FEdkrtSvdFaAXDrWZRv5g5Ar68FUh1oVoxijHbYasejdt8K` (uid 184), byte a byte, a partir del envio `628cab76-725e-4487-9a17-481c6357630d`.

Se distribuye como un unico archivo GGUF (`Ingot-LXI-27B.gguf`) con el layout y el tokenizer de `dendriteholdings/Ingot-genesis-27B-Q2`, lo que lo situa en la categoria de cuantizacion de 2 bits (q2). Su interes practico es doble: por un lado, demuestra que una cuantizacion ternaria/q2 de un modelo de 27B puede mantener una divergencia muy baja respecto al maestro en BF16 (KL de 0,03156 frente a 0,03223 del rey anterior); por otro, sirve como referencia reproducible de inferencia de bajo ancho de banda en GPU de consumo y Apple Silicon.

El repositorio ocupa 10,0 GB y no requiere GPU de gama alta: el autor reporta 137 tokens/s de decodificacion en una RTX PRO 6000 Blackwell y 56,4 tokens/s en un Mac Studio M3 Ultra con un fork parcheado de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Ternary Bonsai 2; el autor menciona atencion lineal y rotacion de Hadamard en el contexto del fork) |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q2 (layout de `Ingot-genesis-27B-Q2`); drafter opcional Q8_0; mmproj Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (un unico archivo `Ingot-LXI-27B.gguf`, 10,0 GB de repo) |

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura interna en la informacion disponible. El modelo es un finetune (relacion `finetune`) de `prism-ml/Ternary-Bonsai-2-27B-gguf`, y el autor describe el proceso de Ingot como una competicion de cuantizacion: los mineros producen copias cuantizadas de un maestro fijo y el validador selecciona la que minimiza la divergencia respecto al maestro. Los pesos finales son exactamente los del envio ganador, sin post-procesado adicional declarado.

La innovacion tecnica destacable no esta en el entrenamiento sino en el runtime. El modelo requiere el fork de llama.cpp de DendriteLabs (commit `40e2018879d328e41cb0695ecaa862755172612c`), que anade un parche Metal que fusiona la rotacion de Hadamard con la actualizacion de estado de la atencion lineal para esta familia de modelos. Ademas, el autor entrena un drafter de decodificacion especulativa DFlash 2 (`dendriteholdings/Ingot-27B-DFlash2`) que propone varios tokens por paso y los verifica el modelo principal.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Decodificacion especulativa mediante el drafter DFlash 2, con alrededor de 1,8x de aceleracion en decodificacion greedy de un solo flujo y 1,3-1,4x con muestreo.
- Entrada de imagenes opcional acoplando el tower de vision de `prism-ml/Ternary-Bonsai-2-27B-gguf` como proyector (`mmproj`), aunque la calidad de imagen no esta verificada para estos pesos.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia en GPU de consumo: con 10 GB de pesos en GGUF q2, el modelo cabe en tarjetas de 12-16 GB de VRAM y permite servir un 27B en un unico equipo domestico, algo inviable con el maestro en BF16.
- Despliegue en Apple Silicon: el autor mide 56,4 tokens/s de decodificacion en un Mac Studio M3 Ultra con el fork de Dendrite, lo que lo hace adecuado para asistentes locales en estaciones de trabajo Mac sin GPU dedicada.
- Servidores con latencia estricta de un solo flujo: 137 tokens/s de decodificacion y 3.865 tokens/s de prompt en una RTX PRO 6000 Blackwell lo situan como opcion para chats interactivos de baja concurrencia.
- Investigacion sobre cuantizacion extrema: sirve como caso de estudio reproducible de cuantizacion ternaria/q2 con metrica KL frente al maestro BF16, util para validar tecnicas de compresion de pesos.
- Evaluacion de decodificacion especulativa: el par modelo + drafter DFlash 2 permite medir el compromiso entre velocidad de decodificacion y 6 GB extra de VRAM en pipelines de generacion greedy.
- Prototipado de asistentes conversacionales con `llama-server` y `--jinja`: el binario expone una API compatible con endpoints y plantillas de chat, adecuada para integrar en aplicaciones internas antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta la metrica de fidelidad al maestro y mediciones de velocidad.

| Metrica | Valor |
|---|---|
| KL(maestro ‖ modelo) en la evaluacion ganadora | 0,03156 |
| KL del rey anterior en la misma evaluacion | 0,03223 |

Rendimiento medido con `llama-bench` (`tg128` y `pp512`):

| Plataforma | Archivo | Decodificacion (tok/s) | Prompt (tok/s) |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (96 GB), `-ngl 99 -fa 1` | `Ingot-LXI-27B.gguf` | 137 | 3.865 |
| Mac Studio M3 Ultra (80 nucleos GPU, 512 GB), fork PrismML stock | `Ingot-LXI-27B.gguf` | 44,5 | 432 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | `Ingot-LXI-27B.gguf` | 56,4 | 432 |
| RTX 5090 (dato de PrismML para Bonsai 2 PQ2_0, no medido por el autor) | — | 142 | No disponible |

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan aproximadamente 10 GB en GGUF q2; con el drafter DFlash 2 Q8_0 se anaden unos 6 GB adicionales.
- GPU recomendadas segun las mediciones del autor: NVIDIA RTX PRO 6000 Blackwell (96 GB, 137 tok/s de decodificacion) y, como referencia de PrismML, RTX 5090 (142 tok/s para Bonsai 2 PQ2_0).
- Cabe en GPU de consumo: si, al tratarse de un archivo de 10 GB; no se han medido tarjetas concretas de consumo distintas de la referencia de PrismML.
- Apple Silicon: Mac Studio M3 Ultra con 80 nucleos GPU y 512 GB de memoria unificada, con 56,4 tok/s usando el fork de Dendrite.
- Opciones de despliegue: `llama-server` del fork de DendriteLabs de llama.cpp (commit `40e2018879d328e41cb0695ecaa862755172612c`). llama.cpp estandar no ejecuta el modelo. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; la decodificacion especulativa con DFlash 2 mejora aproximadamente 1,8x en greedy y 1,3-1,4x con muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LXI-27B | 26.895.998.464 | No disponible | KL 0,03156 frente al maestro; 137 tok/s en RTX PRO 6000 Blackwell | No disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Ingot-genesis-27B-Q2 | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face, mismo layout y tokenizer |
| Ternary-Bonsai-2-27B (Prism ML) | No disponible | No disponible | 142 tok/s en RTX 5090 para la variante PQ2_0 | No disponible | GGUF en Hugging Face, incluye mmproj para vision |
| Ingot-27B-DFlash2 | Drafter de decodificacion especulativa | No disponible | Acelera 1,8x en greedy | No disponible | GGUF Q8_0 en Hugging Face |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar los terminos del modelo base y del repositorio antes de desplegarlo.
- Compatibilidad restringida: llama.cpp estandar no ejecuta el archivo; es obligatorio usar el fork de DendriteLabs en el commit indicado, lo que limita las opciones de despliegue y el soporte a largo plazo.
- Calidad de vision no verificada: el proyector mmproj procede del modelo genesis y no fue entrenado para estos pesos; el autor indica que la calidad de imagen no se ha probado.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual, razonamiento ni codigo; la unica metrica disponible es la divergencia KL frente al maestro, que mide parecido distribucional y no correccion.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se declaran, por lo que no se pueden garantizar ventanas largas ni cobertura multilingue.
- Cuantizacion agresiva (q2): aunque la KL es baja, la precision numerica es limitada y puede degradar tareas sensibles a matices, como matematicas o generacion de codigo, sin que existan mediciones que lo confirmen.
- El modelo es una copia cuantizada de un maestro, no un entrenamiento nuevo: sus capacidades estan acotadas por las del modelo genesis Ternary Bonsai 2 27B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni comunidad que reporte incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LXI-27B
- Modelo base (Ternary Bonsai 2 27B, Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Repositorio genesis con el mismo layout: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter de decodificacion especulativa DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit del fork usado en la evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
