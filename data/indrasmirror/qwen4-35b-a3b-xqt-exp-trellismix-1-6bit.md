# IndrasMirror/Qwen4-35B-A3B-XQT-EXP-TrellisMix-1.6bit

## Resumen

Qwen4-35B-A3B-XQT-EXP-TrellisMix-1.6bit, apodado "Rayn", es una cuantizacion experimental de muy bajo bit del modelo Qwen4-35B-A3B de Qwen. Lo publica el usuario IndrasMirror como un fichero de investigacion, no como una version recomendada para uso general. El objetivo declarado es medir cuanto puede recuperar una "heal LoRA" (un adaptador pequeno entrenado sobre los pesos ya cuantizados) el comportamiento de un modelo fuertemente comprimido respecto a su padre en Q8_0.

El modelo combina expertos enrutados de dos linajes de cuantizacion (XQ y XQT basado en trellis), con la mayoria de pesos de expertos en TQP3, aproximadamente 1,6 bits por peso y unos 7 GB de expertos enrutados. El nucleo ocupa del orden de 10 GB en GPU. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, segun la nomenclatura del modelo base.

Su relevancia es acotada y de investigacion: demuestra que un adaptador LoRA de rango 16 y 83 MB puede cerrar cerca del 59 % de la brecha de KL respecto a Q8_0 en un modelo de 1,6 bits. No es un artefacto para produccion ni para uso general, y requiere el motor Xolotl en lugar de llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQP3 (~1,6 bits por peso de experto), mezcla XQ + XQT (trellis) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere motor Xolotl, no llama.cpp upstream) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos. Sobre esa base, IndrasMirror aplica una cuantizacion mixta de muy bajo bit: los expertos enrutados se reparten entre el esquema XQ y el esquema XQT basado en trellis (linaje QTIP / turboderp EXL3), con la mayoria en TQP3 a aproximadamente 1,6 bits por peso. El nucleo resultante ocupa unos 10 GB en GPU, de los cuales unos 7 GB corresponden a expertos enrutados.

La innovacion principal es la "heal LoRA": un adaptador de rango 16 de 83 MB entrenado dentro del motor de Xolotl sobre los pesos cuantizados tal y como se sirven, destilado hacia las predicciones del modelo padre en Q8_0. Segun la model card, este adaptador reduce la divergencia KL frente a Q8_0 de 0,476 a 0,246 y los "harmful flips" del 8,45 % al 5,31 %, cerrando cerca del 59 % de la brecha respecto a Q8_0. Las cifras se midieron sobre 32,7K posiciones en una GPU distinta, con un suelo Q8_0-vs-Q8_0 entre dos tarjetas de 0,087. El autor indica que los resultados siguen mejorando con mas datos. No se detallan datos de entrenamiento del modelo base ni composicion del dataset.

## Capacidades

- Generacion de texto heredada del modelo base Qwen4-35B-A3B, sujeta a la degradacion propia de una cuantizacion de 1,6 bits.
- Razonamiento y codigo: capacidades del modelo base, no verificadas en esta cuantizacion.
- Soporte de tool calling y function calling: no documentado en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidad especial: "heal LoRA" de rango 16 que aproxima el comportamiento del padre en Q8_0.

## Casos de uso

- Investigacion sobre cuantizacion extrema: sirve para estudiar como se degrada un MoE de 35B a 1,6 bits y cuanto recupera una LoRA de curacion, comparando KL y flips frente a Q8_0.
- Experimentos de destilacion in-situ: permite reproducir el metodo de entrenar una LoRA sobre pesos cuantizados tal y como se sirven, destilando hacia un padre de mayor precision.
- Pruebas de motores de inferencia: util para validar el motor Xolotl y el formato de adaptadores `.lst` en un caso real de baja huella de memoria.
- Despliegue en GPU de gama consumer con VRAM limitada: el nucleo de ~10 GB puede caber en tarjetas de 12-16 GB, siempre que se acepte la perdida de calidad.
- Evaluacion de robustez y alucinacion en modelos muy comprimidos: los "harmful flips" medidos (5,31 % con LoRA) ofrecen una metrica concreta para estudiar el riesgo.
- Reproduccion academica de linajes de cuantizacion (QTIP, EXL3, TQP3): comparar esquemas trellis frente a XQ sobre el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Rayn | Rayn + heal LoRA | Suelo Q8_0-vs-Q8_0 |
|---|---|---|---|
| KL vs Q8_0 (32,7K posiciones) | 0,476 | 0,246 | 0,087 |
| Harmful flips | 8,45 % | 5,31 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 10 GB de nucleo en GPU, de los cuales ~7 GB son expertos enrutados.
- GPU recomendadas: no especificadas por el autor; por tamano, tarjetas con 12-16 GB de VRAM o mas.
- Cabe en GPU consumer: previsiblemente si, en modelos con 12 GB o mas, aunque no esta confirmado por el autor.
- Despliegue: requiere el motor Xolotl (https://github.com/Indras-Mirror/Xolotl); no es compatible con llama.cpp upstream. El adaptador se carga con `XOLOTL_LORA_STACK=Qwen4-35B-A3B-XQT-Rayn-heal-r16.lst`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQT-EXP-TrellisMix-1.6bit (Rayn) | 35B totales / 3B activos | no disponible | TQP3 ~1,6 bits | apache-2.0 | Experimental, requiere Xolotl |
| Qwen4-35B-A3B-XQ-Uncensored (24 GB / 29 GB) | 35B totales / 3B activos | no disponible | mayor bit | apache-2.0 | Recomendado por el propio autor para uso normal |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Q8_0 y otras | apache-2.0 | Referencia de calidad |

## Limitaciones y advertencias

- Es un fichero de investigacion; el propio autor recomienda no usarlo como cuantizacion por defecto.
- La cuantizacion a ~1,6 bits introduce degradacion medible: 8,45 % de harmful flips sin LoRA y 5,31 % con ella.
- La heal LoRA solo funciona con el fichero exacto sobre el que se entreno; no debe aplicarse a otras cuantizaciones de Qwen4.
- Requiere el motor Xolotl; no es compatible con llama.cpp estandar, lo que limita su integracion en pipelines existentes.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica para esta cuantizacion.
- Idiomas soportados y longitud de contexto no disponibles.
- Licencia apache-2.0 heredada del modelo base, lo que permite uso comercial, pero la calidad reducida hace desaconsejable su uso en produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQT-EXP-TrellisMix-1.6bit
- Cuantizaciones recomendadas por el autor: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
