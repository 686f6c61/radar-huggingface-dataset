# dendriteholdings/Ingot-LXX-27B

## Resumen

Ingot-LXX-27B es un modelo de lenguaje de 26.895.998.464 parametros publicado por dendriteholdings como espejo publico del ganador de la competicion Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo (Prism ML Ternary Bonsai 2 27B) y el validador corona la copia que mas se aproxima al original. El modelo resultante es un finetune/cuantizacion del modelo base `prism-ml/Ternary-Bonsai-2-27B-gguf`, distribuido en formato GGUF y pensado para ejecutarse con la libreria llama.cpp.

La relevancia de esta ficha es doble: por un lado documenta un modelo conversacional de ~27B parametros derivado de una arquitectura ternaria con atencion lineal, y por otro ilustra un caso de publicacion descentralizada via Bittensor, donde los pesos son exactamente los subidos por el minero ganador (hotkey `5EqfPXmmB1kjFKkXk7rwhoM5GGgpwSZbZfgntNuJF4j8vrFB`, uid 239). El modelo no se ejecuta con llama.cpp stock: requiere el fork de Dendrite de PrismML (commit `40e2018`) por los parches de Metal y CUDA especificos de esta familia.

La metrica principal reportada es la divergencia KL respecto al profesor BF16, con un valor de 0.02655 en la evaluacion ganadora, ligeramente mejor que el 0.02705 del "king" anterior. No se dispone de datos de licencia, idiomas ni benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia derivada de Ternary Bonsai 2, con atencion lineal y rotacion Hadamard segun los parches del fork) |
| Parametros totales | 26.895.998.464 (~26.9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (layout de `Ingot-genesis-27B-Q2`, tamano de archivo 10.0 GB); el modelo base usa cuantizacion ternaria PQ2_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un finetune/cuantizacion del modelo base `prism-ml/Ternary-Bonsai-2-27B-gguf`, que pertenece a la familia Ternary Bonsai 2 de Prism ML. Segun la model card, el modelo emplea atencion lineal y una rotacion Hadamard aplicada en el fork de Dendrite (el parche de Metal fusiona la rotacion Hadamard con la actualizacion de estado de la atencion lineal). El archivo GGUF tiene el mismo layout y tokenizador que `dendriteholdings/Ingot-genesis-27B-Q2`, lo que permite comparar el rendimiento entre todos los "q2 king" con tamanos de archivo identicos.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El proceso de "entrenamiento" en el contexto de Ingot es en realidad un proceso de cuantizacion competitiva: los mineros producen copias cuantizadas del profesor y el validador mide la divergencia KL por token de respuesta frente al profesor BF16, ponderando cada dominio por su peso en las muestras. El modelo ganador obtiene KL 0.02655 frente a 0.02705 del "king" previo. Ademas, se ha entrenado un drafter de decodificacion especulativa DFlash 2 especifico para esta familia (`dendriteholdings/Ingot-27B-DFlash2`), que acelera la decodificacion aproximadamente 1.8x en modo greedy y 1.3-1.4x con muestreo.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno: el modelo esta etiquetado como conversacional y compatible con endpoints.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidad de vision: opcional mediante el proyector multimodal del modelo base (`Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `Ternary-Bonsai-2-27B-mmproj-BF16.gguf`), aunque la model card advierte que fue entrenado para "genesis" y no para estos pesos, y que la calidad de imagen no esta probada.
- Decodificacion especulativa: soportada mediante el drafter DFlash 2 con `--spec-type draft-dflash` y `--spec-draft-n-max 5`.
- Modo thinking: no documentado.

## Casos de uso

- Chat conversacional autoalojado: el modelo puede servir conversaciones multi-turno en un endpoint compatible con la API de llama.cpp (`llama-server`), adecuado para despliegues en una unica GPU de 96 GB o en un Mac Studio con Metal.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo derivado de una competicion de cuantizacion con metrica KL documentada, sirve como caso de estudio para comparar fidelidad frente a un profesor BF16 en pipelines de investigacion.
- Generacion de texto en produccion con latencia controlada: con 137 tok/s de decodificacion en RTX PRO 6000 Blackwell y 3.865 tok/s de prompt, es viable para servicios de generacion de texto de baja concurrencia.
- Despliegue en hardware Apple Silicon: con 56.4 tok/s en Mac Studio M3 Ultra usando el fork de Dendrite, es una opcion para prototipado local sin GPU dedicada.
- Aceleracion mediante decodificacion especulativa: en escenarios de chat greedy de un solo flujo, el drafter DFlash 2 permite reducir la latencia aproximadamente 1.8x a cambio de ~6 GB adicionales de VRAM.
- Experimentacion multimodal: añadiendo el proyector mmproj del modelo base se puede probar entrada de imagenes, aunque con calidad no garantizada.
- Investigacion sobre descentralizacion de modelos: documenta el flujo completo de Bittensor/Ingot, util para estudiar incentivos y verificacion de modelos en subredes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados son de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| KL(profesor BF16 ‖ modelo), evaluacion ganadora | 0.02655 |
| KL del "king" previo, misma evaluacion | 0.02705 |
| Decode tok/s en RTX PRO 6000 Blackwell (96 GB), `tg128`, `-ngl 99 -fa 1` | 137 |
| Prompt tok/s en RTX PRO 6000 Blackwell, `pp512` | 3.865 |
| Decode tok/s en Mac Studio M3 Ultra (80-core GPU, 512 GB), fork PrismML stock | 44.5 |
| Decode tok/s en Mac Studio M3 Ultra, fork Dendrite con parche Metal | 56.4 |
| Prompt tok/s en Mac Studio M3 Ultra (ambos builds) | 432 |
| Referencia PrismML para Bonsai 2 PQ2_0 en RTX 5090 | 142 tok/s (decode) |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 10.0 GB; con `-ngl 99` y `-fa 1` cabe comodamente en GPUs de 16-24 GB, aunque no se han publicado mediciones en tarjetas consumer.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) medida; RTX 5090 referenciada por PrismML para el modelo base (142 tok/s). No se dispone de datos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, por tamano de archivo (10 GB), pero no hay mediciones publicadas en tarjetas consumer distintas de la referencia RTX 5090 del modelo base.
- Opciones de despliegue: llama.cpp mediante el fork de Dendrite (`https://github.com/DendriteLabs/llama.cpp`, commit `40e2018`). llama.cpp stock no ejecuta este modelo. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 137 tok/s decode y 3.865 tok/s prompt en RTX PRO 6000 Blackwell; 56.4 tok/s decode y 432 tok/s prompt en Mac Studio M3 Ultra con el fork de Dendrite. Con el drafter DFlash 2 se espera ~1.8x en greedy y 1.3-1.4x con muestreo, a cambio de ~6 GB extra de VRAM.
- Requisito adicional: el drafter DFlash 2 (`Ingot-27B-DFlash2-Q8_0.gguf`) y el proyector multimodal (si se usa vision) son archivos separados que deben descargarse aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LXX-27B | ~26.9B | no disponible | KL 0.02655 vs profesor BF16; 137 tok/s en RTX PRO 6000 | no disponible | GGUF en HF, requiere fork Dendrite |
| Prism ML Ternary Bonsai 2 27B (profesor/base) | ~27B | no disponible | 142 tok/s en RTX 5090 (PQ2_0) | no disponible | GGUF en HF (`prism-ml/Ternary-Bonsai-2-27B-gguf`) |
| Ingot-genesis-27B-Q2 | no disponible | no disponible | mismo layout y tokenizador que Ingot-LXX-27B | no disponible | GGUF en HF (`dendriteholdings/Ingot-genesis-27B-Q2`) |

No se dispone de datos suficientes para comparar con modelos de la misma categoria fuera de la familia Ingot/Bonsai.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar con el autor antes de usarlo en produccion.
- Idiomas no declarados: no se garantiza soporte multilingue.
- Requiere un fork especifico de llama.cpp (Dendrite, commit `40e2018`); llama.cpp stock no carga el modelo.
- La cuantizacion Q2 puede degradar la calidad respecto al profesor BF16; la metrica KL de 0.02655 es la unica referencia de fidelidad disponible.
- El proyector multimodal del modelo base no fue entrenado para estos pesos; la calidad de imagen es no probada y no se evalua en Ingot.
- Riesgo de alucinacion: no documentado, pero inherente a modelos de ~27B cuantizados a Q2.
- Sesgos conocidos: no documentados.
- El modelo fue seleccionado por una metrica automatica de KL frente al profesor; no hay evaluaciones independientes de calidad, seguridad ni alineacion.
- El drafter DFlash 2 añade ~6 GB de VRAM y solo acelera la decodificacion en configuraciones compatibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un espejo reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LXX-27B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo genesis con mismo layout: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp (Dendrite): https://github.com/DendriteLabs/llama.cpp
- Commit usado en la evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector multimodal Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
