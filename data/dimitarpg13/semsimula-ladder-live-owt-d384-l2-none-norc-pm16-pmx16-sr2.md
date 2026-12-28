# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2

## Resumen
`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por dimitarpg13 dentro de su estudio escalonado *Semantic Simulation*. No emplea bloques de atencion tipo transformer: modela la generacion como un sistema fisico con potencial escalar, dinamica lagrangiana y geometria riemanniana (metricas de Jacobi y geodesicas), con 16 pozos de modo de Poisson ("PMX-K16") y dinamica de segundo orden con integracion tipo BAOAB y gradientes activos ("live gradients").

Se trata de una ablacion pre-registrada dentro de la "Gen 3" del estudio, con presupuesto de tokens emparejado (532,5 millones de tokens de OpenWebText) frente a su gemelo de primer orden. Su relevancia es metodologica: sirve para responder si la dinamica de segundo orden (velocidad e inercia) aporta ventaja sobre un modelo de primer orden entrenado de forma identica. El resultado declarado por el autor es que el gemelo de primer orden va por delante (53,73 frente a 54,24 de perplejidad), si bien el modelo de 16 pozos iguala aproximadamente la perplejidad de la variante de 64 pozos.

Es un artefacto de investigacion (repo de 0,3 GB, etiquetado `research` y `no-attention-block`), no un modelo de produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar anisotropico gaussiano, dinamica de segundo orden, pozos de modo de Poisson (16) y geometria riemanniana (metrica de Jacobi, geodesicas) |
| Parametros totales | No disponible (d384 y "l2" aparecen en el nombre del modelo, sin desglose de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las evaluaciones se realizan a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria `pytorch`; 0,3 GB en el repo) |

## Arquitectura y entrenamiento
La arquitectura abandona el transformer y el bloque de atencion. El modelo se describe como un sistema conservativo: un potencial escalar \(V_\theta\) con componentes rigidas y 16 pozos de modo de Poisson (frente a las 64 de la variante PMX). En la variante de segundo orden, los pozos y los modos rigidos del potencial se integran exactamente como un muelle amortiguado unico, y la velocidad se transmite de capa en capa. El muestreo y la dinamica emplean un integrador BAOAB sobre una geometria riemanniana definida por la metrica de Jacobi y sus geodesicas. Etiquetas adicionales del autor apuntan a un espacio de Fock, "parflm", "CfC" y gradientes activos ("live gradients").

El entrenamiento es una comparacion emparejada a presupuesto fijo: exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el mismo calendario de la escalera Gen 3, iniciado en el paso 0 con semilla 0 igual que su gemelo de primer orden. Ambos modelos ven los mismos lotes de entrenamiento y evaluacion, de modo que la diferencia se mide emparejada (las evaluaciones paso a paso correlacionan a 0,999). No se declara el uso de RLHF ni DPO.

## Capacidades
- Generacion de texto autoregresiva en ingles mediante decodificacion fisica (integrador BAOAB), no mediante atencion.
- Modelado del lenguaje con perplejidad declarada de 54,24 en la validacion de OpenWebText (bloque 512).
- Dinamica de segundo orden con transporte de velocidad entre capas (comparada con su gemelo de primer orden).
- Potencial anisotropico gaussiano con 16 pozos de modo de Poisson.
- No hay soporte declarado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking".
- Capacidades multilingues: solo ingles.
- Capacidades especiales: arquitectura fisico-informada, sin bloque de atencion, orientada a investigacion y ablaciones de mecanismo.

## Casos de uso
- Ablaciones de investigacion sobre dinamica de primer frente a segundo orden: el modelo existe para medirse emparejadamente contra su gemelo de primer orden, con los mismos lotes y semilla, y asi aislar el efecto de la inercia.
- Estudio de eficiencia de pozos de Poisson: comparar 16 pozos frente a 64 (54,24 frente a 54,63) para evaluar el coste-beneficio del numero de pozos del potencial.
- Investigacion en modelado linguistico no transformer: servir como punto de partida reproducible para quien estudie modelos sin atencion con formulaciones energeticas o lagrangianas.
- Prueba de conceptos sobre metodos de integracion (BAOAB, geodesicas riemannianas) en generacion de texto: permite variar integrador o metrica manteniendo el presupuesto de tokens.
- Docencia y divulgacion tecnica: ilustrar con un artefacto reproducible (532,5 millones de tokens, calendario fijo) como se disena una comparacion controlada de mecanismos.
- Reproduccion de resultados en la escalera Gen 3: con semilla 0 y protocolo pre-registrado, sirve para verificar los numeros publicados en el documento `First_vs_Second_Order_Series.md`.
- No es adecuado para despliegues comerciales de atencion al cliente, generacion de codigo en produccion ni agentes, dado el alcance experimental y las capacidades no declaradas.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados):

| Metrica | Dataset | Resultado |
|---|---|---|
| Perplejidad de validacion a bloque 512 (valores mas estables: media de las tres ultimas evaluaciones cada 500 pasos) | OpenWebText, split validation | 54,24 |

Informacion adicional de la model card: mejor perplejidad 52,28 en el paso 31.000; evaluaciones finales 54,17, 54,37 y 54,17. Comparaciones emparejadas en OpenWebText (532,5 millones de tokens):

| Modelo | Orden | Perplejidad | Diferencia del primer orden frente al segundo |
|---|---|---:|---:|
| PMX-K16 (este modelo) | Segundo | 54,24 | -0,9% (gemelo de primer orden 53,73) |
| PMX (64 pozos) | Segundo | 54,63 | -1,1% (gemelo de primer orden 54,02) |
| PM2-PMX16 | Segundo | 54,71 | -1,6% (gemelo de primer orden 53,81) |
| SR2 (sin pozos) | Segundo | 58,32 | +4,9% (gemelo de primer orden 61,16) |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,3 GB en pesos PyTorch, por lo que la inferencia en precision nativa deberia caber en GPUs de consumo actuales.
- GPU recomendadas: no disponible; se recomienda una GPU con soporte CUDA para PyTorch, sin especificaciones del autor.
- Caben en GPU de consumo: no disponible (sin datos de consumo de memoria del integrador BAOAB ni del paso de generacion).
- Opciones de despliegue: `pytorch` (libreria indicada); no hay artefactos GGUF ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Perplejidad OWT (bloque 512) | Orden | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| semsimula PMX-K16 (este) | No disponible | No disponible | 54,24 | Segundo | CC-BY-4.0 | Hugging Face |
| semsimula PMX (64 pozos) | No disponible | No disponible | 54,63 | Segundo | No disponible | Hugging Face |
| semsimula PM2-PMX16 | No disponible | No disponible | 54,71 | Segundo | No disponible | Hugging Face |
| semsimula SR2 (sin pozos) | No disponible | No disponible | 58,32 | Segundo | No disponible | Hugging Face |
| Gemelo FO-b-PMX-K16 (primer orden) | No disponible | No disponible | 53,73 | Primero | No disponible | Hugging Face |

No se dispone de comparaciones con modelos transformer de referencia en la informacion proporcionada.

## Limitaciones y advertencias
- El resultado declarado es que su gemelo de primer orden lo supera: 53,73 frente a 54,24 (-0,9%), por lo que la dinamica de segundo orden no muestra ventaja en esta configuracion.
- Entrenado solo en ingles; no hay capacidades multilingues declaradas.
- Solo se reporta perplejidad; no hay evaluaciones de tareas (razonamiento, codigo, matematicas) ni de seguridad.
- Riesgo de alucinacion: no evaluado; no se han publicado pruebas de robustez ni de alineamiento.
- Contexto maximo no especificado (evaluado a bloque 512); el uso con secuencias mas largas no esta validado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo esta etiquetado como investigacion y carece de soporte o garantias de produccion.
- No soporta tool calling, agentes ni multimodalidad, por lo que no es apto para flujos de aplicacion habituales.
- Los datos de rendimiento son declarados por el autor y figuran como no verificados (`verified: false`).

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Gemelo de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante PMX de 64 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Coleccion primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas pre-registradas del estudio: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
