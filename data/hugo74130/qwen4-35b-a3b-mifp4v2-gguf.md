# hugo74130/Qwen4-35B-A3B-miFP4v2-GGUF

## Resumen

Qwen4-35B-A3B-miFP4v2-GGUF es una cuantizacion comunitaria en 4 bits del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hugo74130 el 21 de diciembre de 2026. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, aunque estos datos provienen del nombre del modelo y no han sido verificados de forma independiente en esta ficha. La cuantizacion usa el formato propietario miFP4 en su version v3 (con GPTQ en expertos enrutados y proyecciones de atencion), disenado especificamente para la GPU AMD Instinct MI50, a la que le faltan unidades hardware para FP8 y FP4.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 35.000 millones de parametros en una unica MI50 de 32 GB con 167 tokens por segundo en pruebas puntuales, ademas de incluir la capa MTP (multi-token prediction) para decodificacion especulativa. El repositorio pesa 83,1 GB, con un archivo Basalt de 41,9 GB del que unos 19,5 GB corresponden a una tabla de n-gramas. La model card advierte de forma explicita que estos pesos no cargan en llama.cpp ni en versiones oficiales de Basalt, y que requieren una bifurcacion especifica del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformador denso con expertos enrutados; cuantizacion miFP4 + GPTQ (segun model card) |
| Parametros totales | 35.000 millones (segun nombre del modelo; no verificado) |
| Parametros activos | 3.000 millones (segun nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | miFP4 v3 (4,25 bits por peso), GPTQ en expertos enrutados y proyecciones de atencion; bloques de 32 pesos sobre rejilla no lineal IQ4_NL, 1 byte de escala por bloque, superbloques de 256 pesos en 136 bytes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato propietario de esta cuantizacion, derivado de GGUF); no compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, segun el identificador del repositorio. Esta cuantizacion se genero directamente a partir de la version oficial en FP8 (Qwen/Qwen4-35B-A3B-FP8), sin pasar por un intermedio de 16 bits, y se convirtio primero a GGUF y despues al formato Basalt. La torre de vision fue eliminada, por lo que el resultado es exclusivamente de texto. No se elimino ningun experto del modelo original.

La innovacion tecnica principal es el formato miFP4 v3: bloques de 32 pesos en 4 bits sobre la rejilla no lineal IQ4_NL, con un byte de escala por bloque consistente en un signo y un exponente en log2 con pasos de 1/4. Ocho bloques se empaquetan en un superbloque de 136 bytes (256 pesos) para alinear las lecturas. Los pesos se decodifican a int8 mediante tabla de consulta para aprovechar el producto punto int8 rapido de la MI50, dado que esa GPU carece de soporte hardware para FP8 y FP4. La matriz de importancia (imatrix) se calibro sobre datos de chat, codigo y llamadas a herramientas. Se incluye la capa MTP para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo unicamente texto (la torre de vision fue retirada).
- Razonamiento y resolucion de problemas generales, derivado del modelo base Qwen4-35B-A3B (no verificado de forma independiente en esta cuantizacion).
- Generacion de codigo: la evaluacion HumanEval+ reportada obtiene 77,4% pass@1, lo que la situa en un rango util para tareas de completado de codigo.
- Probable soporte de llamadas a funciones y uso de herramientas, ya que la model card indica que la imatrix se calibro sobre llamadas a herramientas; no se confirma si el modelo base expone una API concreta de function calling.
- Decodificacion especulativa mediante la capa MTP incluida en los pesos, activable en la bifurcacion de Basalt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo vision y audio: no disponibles (la torre de vision fue eliminada).

## Casos de uso

- Completado de codigo en entornos de desarrollo local: el modelo alcanza un 77,4% en HumanEval+, lo que permite su uso como asistente de autocompletado en editores integrados y en revision de codigo sobre hardware AMD de gama media, gracias a que solo activa 3.000 millones de parametros por token.
- Despliegue en una unica GPU MI50 de 32 GB: el archivo Basalt de 41,9 GB cabe en un MI50 (con parte de la tabla de n-gramas en memoria del sistema), y la model card reporta 167 tokens por segundo en una respuesta de 995 tokens, lo que lo hace adecuado para aplicaciones interactivas de generacion en ese hardware.
- Prototipado de agentes de razonamiento con decodificacion especulativa: la inclusion de la capa MTP y la calibracion sobre llamadas a herramientas permiten integrar el modelo en bucles de agente, siempre que la aplicacion use la bifurcacion de Basalt y no llama.cpp.
- Evaluacion de codigo en CI/CD ligado a hardware NVIDIA Blackwell: la model card recoge 129 y 136 tokens por segundo en una RTX 5070 de 12 GB con el resto de expertos en CPU, lo que permite usar el modelo en pipelines de revision de codigo en maquinas de gama media.
- Comparacion de estrategias de cuantizacion en investigacion: el formato miFP4 v3 puede compararse con la version NVFP4 o con miFP4 v2 en terminos de KLD (0,0446 frente a 0,0377) para estudiar el impacto de la cuantizacion en modelos MoE.
- Servicio de texto en ingles o multilingue en local (si el modelo base lo soporta): con el chat como parte de la calibracion de imatrix, es razonable su uso en asistentes locales de conversacion, aunque la informacion de idiomas no esta disponible.

## Benchmarks y rendimiento

Resultados de HumanEval+ reportados por el autor (164 problemas, lm-evaluation-harness, greedy, raw completion, RTX 5070):

| Modelo | Motor | pass@1 | Margen 95% |
|---|---:|---:|---:|
| miFP4 v3 + MTP (este repo) | Bifurcacion Basalt mi50 | 77,4% | ± 6,4 |
| Qwen4-35B-A3B NVFP4 | Basalt v0.10.0 | 73,2% | ± 6,8 |

El autor advierte que los margenes se solapan y que 127 aciertos frente a 120 no prueban que v3 sea mejor.

Fidelidad respecto al original (8 fragmentos retenidos de 2048 tokens, llama.cpp, referencia FP32 exacta; menor KLD es mejor):

| Cuantizacion | KLD medio | Mismo token top |
|---|---:|---:|
| miFP4 v3 (este repo) | 0,0446 | 92,7% |
| miFP4 v2 + GPTQ | 0,0377 | 93,6% |

Velocidad:

| Hardware | Ajuste | Velocidad |
|---|---:|---:|
| 1× MI50 32 GB | MTP, respuesta de 995 tokens | 167 t/s |
| RTX 5070 12 GB, resto de expertos en CPU | sin MTP, dos respuestas cortas | 129 y 136 t/s |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Basalt ocupa 41,9 GB, de los cuales unos 19,5 GB son tabla de n-gramas; no se indica una cifra de VRAM minima verificada.
- GPU recomendadas: AMD Instinct MI50 (32 GB) para el formato miFP4; NVIDIA RTX 5070 (12 GB) con el resto de expertos en CPU segun la model card; chips NVIDIA Blackwell de la serie RTX 50 para compilar Basalt.
- Viabilidad en GPU de consumo: si, con una RTX 5070 12 GB colocando el resto de expertos en CPU; no hay datos para otras GPU de consumo.
- Opciones de despliegue: bifurcacion Basalt (rama `mi50`, servidor `basalt serve`, puerto 8081); no es compatible con llama.cpp ni con versiones oficiales de Basalt.
- Latencia y rendimiento: 167 t/s en MI50 32 GB con MTP (una ejecucion de 6 segundos, con la tarjeta a 86 °C y aun calentandose, por lo que el rendimiento sostenido es desconocido); 129 y 136 t/s en RTX 5070 12 GB con expertos en CPU. En la MI50 la mayor parte de la mejora procede del motor: los mismos pesos en IQ4_XS rinden a la misma velocidad.
- Advertencia de temperatura: la model card recomienda vigilar la temperatura de la MI50 (la tarjeta alcanzo 86 °C en la prueba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen4-35B-A3B miFP4 v3 (este repo) | 35B totales / 3B activos (no verificado) | No disponible | HumanEval+ 77,4%; KLD 0,0446 | Apache 2.0 | Hugging Face, requiere Basalt mi50 |
| Qwen4-35B-A3B NVFP4 | 35B totales / 3B activos | No disponible | HumanEval+ 73,2% | Apache 2.0 | Basalt v0.10.0, para NVIDIA |
| Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| miFP4 v2 + GPTQ | 35B totales / 3B activos | No disponible | KLD 0,0377 (mejor que v3) | Apache 2.0 | Ya no se publica en este repositorio |

## Limitaciones y advertencias

- Compatibilidad: la model card avisa de que este archivo no carga en llama.cpp ni en versiones oficiales de Basalt; se necesita la bifurcacion Colloseus-Core/basalt rama mi50.
- Formato propietario: miFP4 v3 solo esta implementado en esa bifurcacion, lo que ata la produccion a un motor mantenido por la comunidad.
- Sesgos: no se ha documentado ningun analisis de sesgos para esta cuantizacion ni para el modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no se aportan datos especificos, pero la cuantizacion a 4 bits (KLD 0,0446, 92,7% mismo token top) introduce una deriva medible frente al FP32 exacto.
- Idiomas: no se documenta la lista de idiomas soportados ni su calidad.
- Vision: eliminada; no se puede usar para tareas de imagen.
- Rendimiento: los datos de velocidad de la MI50 corresponden a una unica ejecucion de 6 segundos con la tarjeta calentandose a 86 °C; no hay dato de rendimiento sostenido ni de latencia en carga real.
- Licencia: Apache 2.0 (igual que el original); la model card indica que el checksum esta en `MIFP4V3-MTP-Basalt/SHA256SUMS`. No se indican restricciones adicionales para uso comercial.
- Tamano del repositorio: 83,1 GB, sensiblemente mayor que el archivo Basalt de 41,9 GB, lo que complica el despliegue en disco.
- Numero de parametros: el recuento de parametros no ha sido verificado; los valores 35B/3B proceden del nombre del modelo y deben comprobarse antes de planificar capacidad de hardware.
- Cuantizacion comunitaria: no esta afiliada ni respaldada por Qwen; la calidad debe validarse en el caso de uso concreto antes de llevarla a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hugo74130/Qwen4-35B-A3B-miFP4v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Bifurcacion Basalt (rama mi50): https://github.com/Colloseus-Core/basalt/tree/mi50
- Documentacion de instalacion en MI50: https://github.com/Colloseus-Core/basalt/blob/mi50/docs/mi50.md
