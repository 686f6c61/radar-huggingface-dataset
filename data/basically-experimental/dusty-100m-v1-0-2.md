# basically-experimental/Dusty-100M-v1.0.2

## Resumen
Dusty 100M v1.0.2 es un checkpoint intermedio de preentrenamiento del modelo Pebble 1.5, publicado por el usuario basically-experimental bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de aproximadamente 96,3 millones de parametros, entrenado sobre 50.000 millones de tokens en el paso 47.694, sin datos de vision ni ajuste fino supervisado (SFT). Su publicacion responde a fines de evaluacion: el autor lo distribuye como instantanea de mitad de entrenamiento para comparar su progreso frente a un checkpoint anterior (beta 001, paso 32.430, 34.000 millones de tokens).

El modelo emplea una arquitectura propia denominada `pebble_1_5`, integrada en la libreria `transformers` mediante codigo personalizado (`custom_code`), con pesos en formato safetensors y un repositorio de 0,2 GB. Es relevante para desarrolladores e investigadores interesados en modelos pequenos entrenados desde cero con datos multilingues (ingles, chino y aleman) y en el seguimiento de la evolucion de un mismo entrenamiento por etapas, ya que la model card publica comparativas detalladas de benchmarks entre el checkpoint beta 001 y el beta 002, que es este.

No obstante, al tratarse de un checkpoint sin SFT ni instrucciones, su utilidad practica se limita a investigacion, evaluacion y continuacion del entrenamiento; no esta pensado como asistente conversacional ni para despliegues en produccion sin ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pebble_1_5 (arquitectura propia con codigo personalizado en transformers; detalles internos no disponibles) |
| Parametros totales | 96.287.232 (aproximadamente 96,3M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se mencionan variantes GGUF cuantizadas) |
| Idiomas soportados | Ingles (en), chino (zh) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Dusty 100M v1.0.2 utiliza la arquitectura `pebble_1_5`, expuesta mediante codigo personalizado en la libreria `transformers`. La model card no especifica la estructura interna (si es un transformer estandar, una variante hibrida o algun otro diseno), solo el identificador de la arquitectura y el tamano de parametros (96,3M). Tampoco se documenta la composicion exacta del dataset de entrenamiento.

Lo que si se detalla es el proceso de entrenamiento: 50.000 millones de tokens consumidos en el paso 47.694, frente a los 34.000 millones de tokens del paso 32.430 del checkpoint beta 001. El modelo no incluye vision ni SFT, lo que confirma que se trata de un checkpoint puro de preentrenamiento. Las comparativas publicadas entre beta 001 y beta 002 muestran mejoras al aumentar los tokens, especialmente en razonamiento logico (Elo 1029 a 1100 en BananaMind Base Bench) y sentido comun (Elo 808 a 967), mientras que en pruebas aritmeticas y algunas de completado de lenguaje el rendimiento se estanca o retrocede ligeramente (ArithMark 4 no esta disponible publicamente, segun el autor). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Generacion de texto autoregresiva en ingles, chino y aleman.
- Completado de lenguaje, con 80,00% de acierto en la categoria `language_completion` del BananaMind Base Bench 1.1.
- Razonamiento logico y sentido comun limitados pero en mejora (54,00% y 58,00% de acierto respectivamente en el mismo benchmark).
- Completado de codigo basico (54,00% de acierto en `code_completion` del BananaMind Base Bench 1.1), sin soporte de tool calling ni function calling documentado.
- Conocimiento del mundo y seguimiento de contexto basicos (52,00% y 38,00% de acierto en sus categorias).
- Sin capacidades de vision, audio ni multimodalidad (confirmado: "No vision").
- Sin modo de razonamiento explicito ni etiquetas think.
- Sin soporte documentado de agentes ni razonamiento multi-paso.

## Casos de uso
- Evaluacion comparativa de checkpoints: el uso principal declarado por el autor es la evaluacion de mitad de entrenamiento de Pebble 1.5; sirve para medir el progreso entre beta 001 y beta 002 con benchmarks estandarizados (ARC, PIQA, HellaSwag, ArithMark, BananaMind).
- Investigacion sobre curva de escalado en modelos pequenos: al disponer de dos checkpoints del mismo modelo con 34B y 50B tokens, permite estudiar como evoluciona el rendimiento de un modelo de ~100M al aumentar los datos de preentrenamiento.
- Completado de texto y codigo de baja complejidad: con un 54% de acierto en completa de codigo y 80% en completado de lenguaje en el BananaMind Base Bench, puede usarse para tareas muy acotadas de autocompletado en experimentos, no en produccion.
- Base para continuar el entrenamiento: el modelo puede servir como punto de partida para seguir preentrenando o para aplicar SFT posterior, dado que es un checkpoint intermedio sin ajuste fino.
- Pruebas de infraestructura e integraciones con `transformers`: al sermuy pequeno (96,3M de parametros, 0,2 GB en disco), es adecuado para validar pipelines de carga de modelos con `trust_remote_code` antes de desplegar modelos mayores.
- Analisis multilingue comparativo: permite estudiar comportamientos basicos en ingles, chino y aleman con un modelo pequeno y de codigo abierto bajo licencia permisiva.

## Benchmarks y rendimiento
Los benchmarks publicados comparan el checkpoint beta 001 (paso 32.430, 34B tokens) con beta 002 (paso 47.694, 50B tokens), que corresponde a esta version 1.0.2:

| Benchmark | Metrica | beta 001 | beta 002 |
|---|---|---:|---:
| ARC-Easy | acc_norm | 40,40% | 40,19% |
| ARC-Challenge | acc_norm | 23,63% | 23,12% |
| PIQA | acc_norm | 61,92% | 61,15% |
| HellaSwag | acc_norm | 31,27% | 31,45% |
| ArithMark 2.0 | acc | 36,32% | 39,92% |
| ArithMark 3.0 | acc_norm | 35,20% | 37,60% |

Indices agregados: Int index de 13,89 para beta 002 (frente a 13,80 en beta 001), con una posicion estimada 59 de 288 en el ranking (la posicion es una estimacion del autor a fecha de 2026.12.16 y ArithMark 4 no es publico, por lo que el ranking real podria variar).

BananaMind Base Bench 1.1 (beta 002): Elo global de 991 (frente a 949 en beta 001), precision de 176/350 (50,29%) y precision ponderada de 46,77% (41,49% en beta 001). Por categorias, las cifras de beta 002 son: `language_completion` 80,00% (Elo 1118), `commonsense` 58,00% (Elo 967), `world_knowledge` 52,00% (Elo 936), `context_tracking` 38,00% (Elo 911), `quantitative` 16,00% (Elo 739), `logical_reasoning` 54,00% (Elo 1100) y `code_completion` 54,00% (Elo 1129).

BananaMind Instruct Bench 1.1 (beta 002): Elo global de 611 (frente a 724 en beta 001), tasa de aprobados de 32/300 (10,67%) y puntuacion ponderada de 7,73%, lo que muestra un retroceso en el formato instructivo al avanzar el entrenamiento, coherente con la ausencia de SFT.

## Requisitos de hardware
- VRAM estimada para inferencia: al tener 96,3M de parametros, en precision completa (FP32) ocuparia aproximadamente 0,4 GB de memoria para pesos; en FP16/BF16 alrededor de 0,2 GB, y en cuantizacion de 8 bits o 4 bits, por debajo de 0,15 GB (aunque no se publican variantes cuantizadas).
- GPU recomendadas: no se requiere GPU de datacenter; el modelo cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) e incluso puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual dado su tamano (0,2 GB en safetensors). Tambien es viable en CPU y en dispositivos de borde con memoria RAM limitada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo personalizado de la arquitectura `pebble_1_5`); no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, y no se distribuyen pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se han publicado comparativas con modelos de terceros en la informacion disponible. La unica comparacion publicada es interna, entre beta 001 y beta 002 del mismo proyecto Pebble 1.5 (ver seccion de benchmarks). Para modelos de ~100M de parametros de proposito general, no se dispone en esta ficha de datos verificados de alternativas como GPT-2 (124M) o SmolLM (135M), por lo que la comparativa con terceros queda como no disponible.

## Limitaciones y advertencias
- Es un checkpoint intermedio de preentrenamiento sin SFT: no esta disenado para seguir instrucciones y su rendimiento en el BananaMind Instruct Bench es bajo (10,67% de aprobados, Elo 611) y ademas empeora respecto al checkpoint anterior.
- Riesgo alto de alucinacion: al no haber pasado por fases de alineacion (RLHF/DPO), el modelo generara texto plausible pero frecuentemente incorrecto, especialmente en conocimiento del mundo y datos cuantitativos (16,00% de acierto en la categoria quantitative).
- Sin capacidades de vision, audio ni multimodalidad.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Cobertura linguistica limitada a ingles, chino y aleman; no hay soporte declarado de castellano.
- Requiere `trust_remote_code` por el uso de codigo personalizado (`pebble_1_5`), lo que implica ejecutar codigo del autor del modelo y revisarlo antes de desplegar en entornos sensibles.
- Licencia Apache 2.0: permisiva para uso comercial y modificaciones, pero el modelo se publica con fines de evaluacion y su calidad es insuficiente para uso en produccion sin entrenamiento adicional.
- El ranking estimado (59 de 288) es una estimacion del autor y podria diferir del real, ya que ArithMark 4 no es publico.
- Sin datos de cuantizacion, contexto o rendimiento bajo cargas elevadas; no se recomienda su uso en aplicaciones criticas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/basically-experimental/Dusty-100M-v1.0.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
