# Naveen-1234/AXIOUM-M3

## Resumen

AXIOUM M3 es un checkpoint experimental de investigación publicado por T. Naveen Raghavan (usuario Naveen-1234 en Hugging Face). Se trata de un adaptador rsLoRA de rango 32 y 34.865.152 parámetros (cifra derivada de la configuración) montado sobre el modelo Qwen/Qwen3-1.7B congelado y serializado en cuantización NF4 con doble cuantización. El objetivo declarado es investigar cambios específicos en el rendimiento en tareas de estado estructurado mediante ajuste fino con adaptadores de bajo rango sobre un backbone de 1.7B de parámetros cuantizado a 4 bits.

El repositorio almacena únicamente el adaptador seleccionado de la fase D de entrenamiento por refuerzo (RL), no un checkpoint supervisado intermedio ni un modelo fusionado. El backbone cuantizado y el adaptador se distribuyen por separado, lo que obliga a cargar ambos artefactos de forma conjunta para la inferencia. El tamaño del repositorio es de 1,5 GB y la licencia es Apache 2.0 heredada del modelo base de Alibaba Cloud.

La relevancia de este checkpoint es fundamentalmente metodológica: documenta un experimento de adaptación pequeña (aproximadamente un 2 % de parámetros adicionales) sobre un modelo base cuantizado, con hashes SHA-256 verificables, un manifiesto de configuración y herramientas de verificación estadística en CPU. El propio autor advierte de que no está recomendado para entornos de producción o de alto riesgo y de que la reproducción completa del entrenamiento y de los benchmarks no está establecida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador rsLoRA acoplado; backbone congelado |
| Parámetros totales | 34.865.152 parámetros de adaptador (calculados a partir de la configuración); el backbone Qwen3-1.7B se distribuye aparte |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NF4 con doble cuantización (bitsandbytes), aritmética en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`base_nf4/model.safetensors` y `selected_adapter/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo se compone de dos artefactos separados. El backbone es Qwen/Qwen3-1.7B en la revisión fijada `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, serializado en NF4 con doble cuantización mediante bitsandbytes y aritmética en FP16; no es una distribución original del autor upstream. Sobre ese backbone congelado se acopla un adaptador rsLoRA (rank-stabilized LoRA) configurado con rango 32, alpha 64 y dropout 0,05. El checkpoint distribuido es el resultado de la fase D de entrenamiento por refuerzo (RL), seleccionado a partir de resultados de desarrollo.

El proyecto publica hashes SHA-256 de los artefactos: `b96301ae1d6c52683de967a23db1cae2e375cb845cc58266867facd89394ac33` para `base_nf4/model.safetensors` y `2a5cb6d53605d10ce89debacc81735cc394cddeb750a5f35475d2e9b664e21ce` para `selected_adapter/adapter_model.safetensors`, junto con una instantánea de pesos fijada (`0068245b56dafb0462dc76fc5d7ff568aba3a852`). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO más allá de la mención genérica a una fase de RL. Tampoco se describe ninguna innovación arquitectónica propia: la contribución reside en el procedimiento de adaptación y en la documentación reproducible, no en cambios estructurales del transformer.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (los idiomas concretos no están declarados en el repositorio).
- Razonamiento de tipo "thinking": la etiqueta `reasoning` está presente en el modelo y el modelo base Qwen3 incluye modo de pensamiento con etiquetas think.
- Tareas de estado estructurado y razonamiento espacial, ámbito declarado de la evaluación del adaptador.
- Razonamiento aritmético y matemático básico (evaluado en GSM8K, aunque con resultados confundidos por truncamiento).
- Soporte de tool calling y function calling: no disponible como capacidad verificada en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no verificado en este checkpoint.
- Capacidades multilingües: no verificadas; no hay declaración de idiomas en la model card.
- Capacidad especial: inferencia sobre backbone cuantizado NF4 con adaptador acoplado en FP16.

## Casos de uso

- Investigación sobre adaptación eficiente de parámetros: el checkpoint sirve como referencia reproducible para estudiar cómo un adaptador rsLoRA de ~35M de parámetros altera el comportamiento de un backbone cuantizado a 4 bits, con hashes verificables y scripts de verificación estadística en CPU.
- Evaluación de tareas de estado estructurado: el adaptador está entrenado y evaluado en tareas de estado estructurado; puede utilizarse como banco de pruebas para medir exactitud conjunta en plantillas compartidas con el entrenamiento.
- Verificación de artefactos y cadena de custodia: los hashes SHA-256 y la instantánea de pesos fijada permiten auditar la integridad de los archivos en pipelines de investigación reproducible.
- Docencia y divulgación de técnicas PEFT: el repositorio incluye scripts de carga (`load_model.py`) e inferencia (`inference.py`) que ilustran cómo combinar un backbone NF4 con un adaptador externo.
- Experimentos de razonamiento espacial: la evaluación descriptiva de exactitud espacial (26/29 dentro de las longitudes de movimiento de entrenamiento y 13/38 más allá) permite estudiar la generalización fuera de distribución en tareas espaciales.
- Reproducción metodológica de entrenamiento con RL: el checkpoint de fase D documenta el resultado de una etapa de refuerzo y puede emplearse para comparar variantes de entrenamiento si se dispone de los datos y la receta original.

## Benchmarks y rendimiento

Los resultados publicados son comparaciones archivadas de una sola ejecución, no replicadas de forma independiente y no válidas como resultados de leaderboard.

| Evaluación | Base NF4 | Base FP16 | AXIOUM M3 |
|---|---|---|---|
| Exactitud conjunta en tareas de estado estructurado | 3/213 | No disponible | 137/213 (plantillas compartidas con entrenamiento) |
| Exactitud conjunta espacial (dentro de longitudes de entrenamiento) | No disponible | No disponible | 26/29 |
| Exactitud conjunta espacial (más allá de longitudes de entrenamiento) | No disponible | No disponible | 13/38 |
| Exactitud normalizada en seis tareas | 562/1.200 | 591/1.200 | 591/1.200 |
| GSM8K | No establecido (confundido por truncamiento) | No establecido | No establecido |

El autor advierte de que no se realizó ningún adaptador de control, ablación ni evaluación emparejada del modelo base en las tareas externas; la selección del checkpoint utilizó resultados de desarrollo; el anclaje documental no es un resultado de evaluación establecido; y la reproducción completa del entrenamiento y de los benchmarks no está demostrada. Los totales iguales en la evaluación de seis tareas (591/1.200) no implican equivalencia ni rendimiento idéntico a nivel de ítem.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Qwen3-1.7B en NF4 con doble cuantización ocupa aproximadamente 1,0–1,2 GB, más ~140 MB del adaptador en FP16 y el overhead de activaciones y caché KV; en la práctica se puede inferir en GPUs con 4–6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para el backbone cuantizado; para FP16 sin cuantizar del modelo base se recomienda al menos 8 GB. GPUs de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: el adaptador requiere cargar el backbone NF4 mediante bitsandbytes y aplicar el adaptador PEFT; no es compatible directamente con GGUF ni llama.cpp en el formato actual. Es posible fusionar el adaptador en un backbone FP16 y convertir a GGUF para uso con llama.cpp u Ollama, aunque este proceso no está documentado en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AXIOUM M3 | 34,9M adaptador + backbone 1,7B congelado | No disponible | Apache 2.0 | Hugging Face, investigación |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en esta ficha | Apache 2.0 | Hugging Face, uso general |
| Qwen3-1.7B con otros adaptadores LoRA/rsLoRA | ~1,7B + adaptador | No disponible | Depende del adaptador | Hugging Face, variable |
| Modelos PEFT experimentales sobre backbones cuantizados (varios) | Variable | Variable | Variable | Hugging Face, investigación |

No se dispone de datos comparativos independientes entre AXIOUM M3 y modelos de la misma categoría; la única comparación pública es la del propio autor frente a su backbone NF4 y FP16, con las salvedades metodológicas indicadas.

## Limitaciones y advertencias

- El propio autor declara que el checkpoint no está recomendado para entornos de producción ni de alto riesgo.
- Los resultados de evaluación son de una sola ejecución y no han sido replicados de forma independiente; los datos de entrenamiento y la receta de reproducción no se distribuyen.
- Los resultados de tareas de estado estructurado proceden de plantillas compartidas con el entrenamiento, por lo que no constituyen un benchmark independiente.
- La evaluación en GSM8K está confundida por truncamiento; no se puede concluir ni ganancia ni regresión.
- No se realizó adaptador de control, ablación ni evaluación emparejada del modelo base en tareas externas.
- El modelo base cuantizado en NF4 es un artefacto modificado por el proyecto, no una distribución original de Alibaba Cloud; la licencia Apache 2.0 se aplica en la medida de los derechos del autor y no sustituye los términos del modelo upstream.
- No se distribuyen los archivos de entrenamiento; los derechos sobre material de terceros no se conceden.
- Riesgo de alucinación: inherente a los modelos de 1,7B, acentuado por la cuantización NF4, sin evaluación documental establecida.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: los idiomas soportados no están declarados en el repositorio.
- Limitaciones de contexto: la longitud de contexto no está especificada.
- En producción: los hashes y la instantánea de pesos fijada son la referencia para la inferencia basada en checkpoint, incluso cuando las actualizaciones de la documentación cambien la última revisión del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Naveen-1234/AXIOUM-M3
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de investigación: https://github.com/naveen1234558383838/axioum_m3
- Manifiesto y configuración del checkpoint: https://github.com/naveen1234558383838/axioum_m3/blob/main/configs/model_manifest.json
- Verificación estadística en CPU: https://github.com/naveen1234558383838/axioum_m3/blob/main/scripts/verify_public.py
- Script de carga del modelo: https://github.com/naveen1234558383838/axioum_m3/blob/main/scripts/load_model.py
- Ejemplo de inferencia: https://github.com/naveen1234558383838/axioum_m3/blob/main/scripts/inference.py
- Licencia upstream Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/LICENSE
