# dendriteholdings/Ingot-LXVIII-27B

## Resumen

Ingot-LXVIII-27B es un modelo de lenguaje de 27.000 millones de parametros (26.895.998.464 segun los metadatos del Hub) publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que mas se aproxima a el. El modelo base o "genesis" de la competicion es Prism ML Ternary Bonsai 2 27B, y los pesos de Ingot-LXVIII-27B son la subida del minero `5E54JKiy9G7TXx1S9ESJuk6bhM57cA5hP4Dgj6PeMPzXfczt` (uid 235), byte a byte, sin modificaciones.

Se distribuye unicamente en formato GGUF con el layout y el tokenizador de `dendriteholdings/Ingot-genesis-27B-Q2`. No funciona con llama.cpp estandar: requiere el fork de Dendrite de llama.cpp de PrismML en el commit `40e2018`, que anade soporte para la familia (rotacion de Hadamard y actualizacion de estado de atencion lineal). Su relevancia es doble: por un lado es un ejemplo de cuantizacion competitiva verificada por KL frente al profesor en BF16; por otro, documenta un stack de inferencia especializado (fork de llama.cpp, decodificacion especulativa DFlash 2) con cifras de rendimiento medidas en GPU y en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Prism ML Ternary Bonsai 2 27B; el material menciona rotacion de Hadamard y atencion lineal) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2 (familia q2; el repo ocupa 10,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-LXVIII-27B.gguf`) |

## Arquitectura y entrenamiento

No se dispone de la arquitectura interna detallada del modelo base. El material indica que la familia emplea rotacion de Hadamard y una actualizacion de estado de atencion lineal, lo que sugiere un transformer con componentes de atencion lineal o hibrida; el parche Metal del fork de Dendrite fusiona precisamente esas dos operaciones. El modelo no se entrena desde cero: es un finetune/cuantizacion del profesor `prism-ml/Ternary-Bonsai-2-27B-gguf`, y la competicion Ingot evalua la fidelidad de la distribucion de siguiente token frente al profesor en BF16.

La metrica de seleccion es KL(profesor ‖ modelo) por token de respuesta, promediada sobre dominios ponderados por su cuota de muestras. Ingot-LXVIII-27B obtiene 0,02822 frente a 0,02871 del "king" al que supero en la misma evaluacion. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Como innovacion de despliegue, el autor publica un drafter de decodificacion especulativa DFlash 2 (`dendriteholdings/Ingot-27B-DFlash2`) entrenado para esta familia.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no hay evaluacion publicada en el material disponible.
- Soporte de tool calling / function calling: no documentado explicitamente; el servidor se lanza con `--jinja`, lo que habilita plantillas de chat con herramientas, pero no se confirma.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Vision: no es nativa del archivo. El autor indica que se puede anadir el tower de vision de `prism-ml/Ternary-Bonsai-2-27B-gguf` como proyector (`Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `-BF16.gguf`), pero ese proyector se hizo para el genesis y la calidad de imagen no esta probada.
- Decodificacion especulativa opcional con DFlash 2: aproximadamente 1,8x mas rapida en chat greedy de un solo flujo y 1,3-1,4x con muestreo, a cambio de unos 6 GB adicionales de VRAM.

## Casos de uso

- Chat conversacional de un solo flujo en local: el modelo esta pensado para `llama-server` con `--jinja` y decodifica a 137 tok/s en una RTX PRO 6000 Blackwell y a 56,4 tok/s en un Mac Studio M3 Ultra con el fork de Dendrite, lo que permite una experiencia interactiva fluida en hardware de gama alta.
- Sustitucion de un modelo de 27B en BF16 por una version Q2 de 10 GB: el KL de 0,02822 frente al profesor indica una deriva de distribucion contenida, util para desplegar en equipos con memoria limitada manteniendo el comportamiento del modelo original.
- Evaluacion de pipelines de cuantizacion: sirve como referencia publica de una submission ganadora de Ingot para comparar tecnicas propias de cuantizacion midiendo KL frente al profesor BF16 con la misma metodologia.
- Generacion acelerada con decodificacion especulativa: en escenarios de un solo usuario y baja concurrencia, anadir el drafter DFlash 2 reduce la latencia por token entre 1,3x y 1,8x, adecuado para asistentes de codigo o chat en tiempo real.
- Prototipado en Apple Silicon: con el fork de Dendrite y el parche Metal se obtienen 56,4 tok/s de decodificacion y 432 tok/s de prompt en un M3 Ultra, suficiente para experimentacion local sin GPU dedicada.
- Experimentos multimodales exploratorios: cargando el `mmproj` de Bonsai 2 se puede probar entrada de imagen en `llama-server`, aunque la calidad no esta validada y no deberia usarse en produccion sin evaluacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos son de fidelidad al profesor y de velocidad:

| Metrica | Valor |
|---|---|
| KL(profesor BF16 ‖ modelo) en evaluacion ganadora | 0,02822 |
| KL del "king" superado en la misma evaluacion | 0,02871 |

Rendimiento medido con `llama-bench` (`tg128` y `pp512`, `-ngl 99 -fa 1`):

| Hardware | Build | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell 96 GB | Dendrite fork | 137 | 3.865 |
| Mac Studio M3 Ultra, 80-core GPU | PrismML fork, stock | 44,5 | 432 |
| Mac Studio M3 Ultra, 80-core GPU | Dendrite fork, parche Metal | 56,4 | 432 |
| NVIDIA RTX 5090 (dato de PrismML para Bonsai 2 PQ2_0) | no disponible | 142 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 10,0 GB, por lo que se necesita algo mas de 10 GB de VRAM o memoria unificada para cargarlo completo con `-ngl 99`.
- Con decodificacion especulativa DFlash 2 hay que sumar aproximadamente 6 GB adicionales de VRAM (unos 16 GB en total).
- GPU recomendadas segun los datos disponibles: NVIDIA RTX PRO 6000 Blackwell (96 GB) medida a 137 tok/s; PrismML reporta 142 tok/s en RTX 5090 para el modelo base equivalente.
- En GPU de consumo: cabe en tarjetas con 12 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, RTX 5090), aunque no hay mediciones publicadas para esas tarjetas.
- Apple Silicon: medido en Mac Studio M3 Ultra con 512 GB de memoria unificada; el requisito real seria de al menos 16 GB de memoria unificada, sin datos medidos en equipos mas pequenos.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp en el commit `40e2018` (`llama-server`, `llama-bench`). llama.cpp estandar no ejecuta este archivo. No hay soporte documentado para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 137 tok/s de decodificacion y 3.865 tok/s de prompt en RTX PRO 6000 Blackwell; 56,4 tok/s de decodificacion y 432 tok/s de prompt en M3 Ultra con el fork de Dendrite. Con el drafter DFlash 2 se estima 1,8x en greedy y 1,3-1,4x con muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LXVIII-27B | 26,9B | no disponible | KL 0,02822; 137 tok/s en RTX PRO 6000 | no disponible | GGUF, fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B-gguf (profesor) | 27B | no disponible | 142 tok/s en RTX 5090 (PQ2_0) | no disponible | GGUF, fork de llama.cpp |
| dendriteholdings/Ingot-genesis-27B-Q2 | 27B | no disponible | KL no disponible | no disponible | GGUF, mismo layout y tokenizador |
| dendriteholdings/Ingot-27B-DFlash2 | drafter (no es un LM completo) | no disponible | Acelera 1,3-1,8x al modelo principal | no disponible | GGUF, requiere el fork |

La comparativa se limita a los artefactos de la misma familia porque no hay datos de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribucion; hay que contactar con el autor antes de usarlo en produccion.
- Idioma no documentado: no hay lista de idiomas soportados ni evaluaciones multilingues.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tareas de razonamiento; el unico criterio de calidad es la fidelidad al profesor, no la correccion factual.
- Compatibilidad restringida: no funciona con llama.cpp estandar ni, presumiblemente, con motores habituales de produccion como vLLM o TGI; depende de un fork concreto en un commit fijo (`40e2018`), lo que complica el mantenimiento y las actualizaciones.
- Cuantizacion agresiva Q2: aunque el KL frente al BF16 es bajo (0,02822), una cuantizacion de 2 bits puede degradar tareas sensibles (matematicas, codigo, instrucciones largas) mas de lo que refleja la metrica agregada.
- Vision no validada: el `mmproj` recomendado se creo para el modelo genesis y el autor advierte de que la calidad de imagen no esta probada.
- Sin datos de contexto: se desconoce la ventana maxima, por lo que no se puede planificar el uso con documentos largos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya reportado problemas ni correcciones.
- El modelo es un espejo de una submission de minero: los pesos no han pasado por un proceso editorial del autor del repo, solo por la evaluacion de la subred.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LXVIII-27B
- Modelo base (profesor): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Genesis con el mismo layout: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
