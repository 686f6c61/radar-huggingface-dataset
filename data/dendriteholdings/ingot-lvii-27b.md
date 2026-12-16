# dendriteholdings/Ingot-LVII-27B

## Resumen

Ingot-LVII-27B es un modelo de lenguaje de 27.000 millones de parametros (26.895.998.464 segun los metadatos del Hub) publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se acerca a el. El modelo base es Prism ML Ternary Bonsai 2 27B, del que hereda arquitectura, tokenizador y diseno de cuantizacion ternaria.

El modelo se distribuye como un unico archivo GGUF de aproximadamente 10 GB, con el mismo layout y tokenizador que `dendriteholdings/Ingot-genesis-27B-Q2`, y esta pensado para ejecutarse con el fork de llama.cpp de Dendrite (sobre el fork de PrismML), no con llama.cpp estandar. Su relevancia actual es doble: por un lado demuestra un pipeline de cuantizacion competitiva distribuida via Bittensor; por otro, ofrece una alternativa de ~27B en formato ternario/q2 que cabe en GPU de consumo y en Mac con GPU integrada, con metricas de velocidad medidas y un drafter de decodificacion especulativa asociado.

La evaluacion publicada no es de benchmarks clasicos sino de fidelidad al profesor: KL de 0,03646 frente a 0,03737 del "rey" al que supero en la misma evaluacion. No hay datos publicados de MMLU, HumanEval ni similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal y rotación Hadamard (familia Ternary Bonsai 2 de Prism ML); detalles exactos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF ternario/q2 (layout de `Ingot-genesis-27B-Q2`); drafter opcional Q8_0 (`Ingot-27B-DFlash2-Q8_0.gguf`); mmproj Q8_0 o BF16 para vision |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (un unico archivo `Ingot-LVII-27B.gguf`, ~10 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune/cuantizacion del profesor `prism-ml/Ternary-Bonsai-2-27B-gguf`. La model card menciona explicitamente dos elementos de la familia: una rotacion Hadamard (que el parche Metal del fork de Dendrite fusiona) y una actualizacion de estado de atencion lineal, lo que apunta a un transformer hibrido con capas de atencion lineal eficiente en lugar de atencion cuadratica completa. Los pesos son ternarios (q2), lo que explica que un modelo de ~27B ocupe ~10 GB.

No se especifican datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla el proceso de cuantizacion del minero (algoritmo, calibracion, pasos de optimizacion). Lo unico verificable es la metrica de fidelidad al profesor: KL(profesor BF16 || modelo) por token de respuesta, promediado por dominios ponderados, de 0,03646, frente a 0,03737 del rey anterior en la misma evaluacion.

Como innovacion operativa, la familia dispone de un drafter de decodificacion especulativa DFlash 2 (`dendriteholdings/Ingot-27B-DFlash2`) que propone varios tokens y el modelo los verifica, con una aceleracion declarada de ~1,8x en chat greedy de un solo stream y ~1,3-1,4x con sampling, a cambio de ~6 GB extra de VRAM.

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con `llama-server` y `--jinja`.
- Razonamiento y generacion de codigo: capacidades heredadas del profesor Ternary Bonsai 2 27B, aunque no hay evaluaciones publicadas que las cuantifiquen.
- Soporte de tool calling y function calling a traves de plantillas Jinja en `llama-server` (no se detalla el formato exacto).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no es nativa del archivo; requiere anadir el `mmproj` de `prism-ml/Ternary-Bonsai-2-27B-gguf` (Q8_0 o BF16). La calidad de imagen no esta probada para estos pesos.
- Decodificacion especulativa con el drafter DFlash 2 (`--spec-type draft-dflash`).
- No se menciona modo thinking ni otras capacidades especiales.

## Casos de uso

- Despliegue en GPU de consumo: el archivo de ~10 GB cabe en tarjetas de 12-16 GB (RTX 4090, RTX 5090) con `-ngl 99 -fa on`, lo que permite servir un modelo de ~27B en hardware de escritorio.
- Inferencia local en Apple Silicon: con el fork de Dendrite y el parche Metal se obtienen 56,4 tok/s de decode en un Mac Studio M3 Ultra (80-core GPU), suficiente para chat interactivo de un solo usuario.
- Servicio de chat conversacional de baja latencia: con el drafter DFlash 2 se alcanza ~1,8x de velocidad en greedy single-stream, util para asistentes con requisitos de tiempo real.
- Evaluacion de pipelines de cuantizacion: el modelo sirve como referencia para comparar tecnicas de cuantizacion ternaria frente al profesor BF16 usando la metrica KL publicada.
- Experimentacion con Bittensor/Ingot: permite reproducir la evaluacion de fidelidad al profesor y estudiar el efecto de distintas cuantizaciones q2 en la distribucion de siguiente token.
- Prototipado multimodal: anadiendo el `mmproj` de Ternary Bonsai 2 se puede probar entrada de imagenes en `llama-server`, aunque la calidad no esta garantizada.
- Investigacion sobre atencion lineal y rotaciones Hadamard: el fork de llama.cpp expone el parche Metal que fusiona ambas operaciones, util para medir su impacto en throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos son de fidelidad al profesor y de velocidad.

Fidelidad al profesor (KL por token de respuesta, menor es mejor):

| Modelo | KL |
|---|---|
| Ingot-LVII-27B (esta eval) | 0,03646 |
| Rey anterior (misma eval) | 0,03737 |

Velocidad en GPU (llama-bench, `tg128` y `pp512`, `-ngl 99 -fa 1`, un solo GPU):

| GPU | Archivo | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (96 GB, server) | `Ingot-LVII-27B.gguf` | 137 | 3.865 |

Referencia del profesor: PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090 (no medido por dendriteholdings en otras tarjetas).

Velocidad en Mac (Mac Studio M3 Ultra, 80-core GPU, 512 GB, Metal, `tg128`/`pp512`):

| Build | Archivo | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| Fork de PrismML, stock | `Ingot-LVII-27B.gguf` | 44,5 | 432 |
| Fork de Dendrite (parche Metal) | `Ingot-LVII-27B.gguf` | 56,4 | 432 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~10 GB para el GGUF principal; ~6 GB adicionales si se usa el drafter DFlash 2 Q8_0 (~16 GB en total).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) medida a 137 tok/s; RTX 5090 reportada por PrismML a 142 tok/s para el profesor; cualquier GPU con >=12 GB deberia poder cargar el archivo con `-ngl 99`.
- Cabe en GPU de consumo: si, en RTX 4090/5090 (24/32 GB) y previsiblemente en tarjetas de 12-16 GB; no se han medido otras tarjetas.
- Apple Silicon: Mac Studio M3 Ultra con 512 GB medido a 56,4 tok/s con el fork de Dendrite (44,5 tok/s con el fork stock).
- Opciones de despliegue: solo el fork de Dendrite de llama.cpp en el commit `40e2018` (llama.cpp estandar no lo ejecuta). Comando: `llama-server -m Ingot-LVII-27B.gguf -ngl 99 -fa on --jinja`. Con drafter: `-md Ingot-27B-DFlash2-Q8_0.gguf --spec-type draft-dflash --spec-draft-n-max 5`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks; 137 tok/s decode y 3.865 tok/s prompt en RTX PRO 6000 Blackwell; 56,4 tok/s decode y 432 tok/s prompt en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LVII-27B | ~27B | no disponible | KL 0,03646 vs profesor; 137 tok/s en RTX PRO 6000 | no disponible | GGUF, requiere fork de Dendrite |
| prism-ml/Ternary-Bonsai-2-27B-gguf (profesor) | ~27B | no disponible | KL 0 (referencia BF16); 142 tok/s en RTX 5090 | no disponible | GGUF, fork de PrismML |
| dendriteholdings/Ingot-genesis-27B-Q2 | ~27B | no disponible | no disponible | no disponible | GGUF, mismo layout |

La comparativa directa con el profesor es la mas relevante: Ingot-LVII-27B es una cuantizacion ternaria/q2 del mismo, con KL de 0,03646 frente al BF16, y velocidad comparable (137 vs 142 tok/s en GPUs distintas). Frente a `Ingot-genesis-27B-Q2` comparte layout y tokenizador, pero no se han publicado metricas comparativas de calidad entre ambos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que contactar con el autor antes de desplegarlo en produccion.
- Idiomas no disponibles: no hay informacion sobre cobertura multilingue.
- Requiere un fork especifico de llama.cpp (Dendrite, commit `40e2018`); llama.cpp estandar no ejecuta el archivo. Esto limita la portabilidad y complica el mantenimiento.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factualidad ni de benchmarks estandar.
- La metrica de calidad publicada (KL frente al profesor) mide fidelidad distribucional, no utilidad; un KL bajo no garantiza buen rendimiento en tareas concretas.
- La vision no esta probada con estos pesos: el `mmproj` procede del modelo genesis y no se ha evaluado la calidad de imagen.
- El drafter DFlash 2 anade ~6 GB de VRAM y su aceleracion depende del modo de decodificacion (1,8x greedy, 1,3-1,4x con sampling).
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la ficha: no hay validacion de la comunidad ni soporte conocido.
- No se especifican datos de entrenamiento ni sesgos conocidos; al ser un finetune/cuantizacion de Bonsai 2, hereda los sesgos del profesor, que tampoco estan documentados aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LVII-27B
- Modelo base (profesor): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo genesis con mismo layout: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- mmproj Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- mmproj BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
