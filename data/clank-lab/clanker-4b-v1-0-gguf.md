# Clank-Lab/Clanker-4B-v1.0-GGUF

## Resumen
Clanker-4B v1.0 (GGUF) es un ajuste fino de Qwen/Qwen3.5-4B orientado a llamadas a herramientas (tool calling) y vision, desarrollado por Clank-Lab y publicado bajo licencia Apache-2.0. El modelo resuelve el problema de disponer de un asistente multimodal fiable en equipos locales modestos: los pesos cuantizados ocupan entre 2,25 GB (IQ3_M) y 2,82 GB (Q4_K_M), con un proyector visual opcional de 0,67 GB en F16, lo que permite ejecutarlo en portatiles con 8-16 GB de memoria unificada o VRAM.

El entrenamiento se hizo sobre Qwen3.5-4B mediante ToolACE con GRPO on-policy, manteniendo intacta la torre de vision, y la cuantizacion se genero con llama-imatrix para reducir la perdida de perplejidad a igual tamano. El objetivo declarado es un asistente local con tool calling fiable, inferencia rapida y soporte de imagenes, empaquetado en GGUF para su uso directo en Ollama y llama.cpp sin necesidad de infraestructura de servidor.

El modelo es relevante ahora porque el author reporta mejoras medibles frente al Qwen3.5-4B base en BFCL v4 y MMMU con el mismo tamano de pesos, y porque la decodificacion especulativa DFlash (z-lab) lo lleva a 89 tok/s en Apple M4. Existen, no obstante, advertencias de evaluacion: 522 de las 1.200 tareas de BFCL se solapan con ejecuciones previas de seleccion, y en la particion estrictamente disjunta (678 tareas) la mejora cae a 80,8% -> 83,2% (p = 0,052).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal Qwen3.5-4B (transformer con torre de vision), ajustado por GRPO on-policy; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 4.326.350.848 (dato de metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (imatrix, 2,82 GB), IQ3_M (imatrix, 2,25 GB), proyector visual F16 (0,67 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); metadatos en BF16 para benchmarks, pero no se ofrecen pesos BF16 en el repo |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de ~4,33B parametros, y se ajusta por ToolACE con GRPO on-policy. La torre de vision se mantiene sin cambios tras el ajuste, de modo que el proyector visual (clanker-4b-v1-mmproj-f16.gguf) corresponde al del modelo base y solo es necesario cuando se procesan imagenes.

Los datasets utilizados son open-r1/OpenR1-Math-220k y Team-ACE/ToolACE. La cuantizacion emplea llama-imatrix: el Q4_K_M resultante mide 2,82 GB con una perplejidad en held-out de 2,4305 frente a 2,4503 del Q4_K_M plano, y el IQ3_M ocupa 2,25 GB (un 20,1% menos) con una perplejidad de 2,5042. En Apple M4 con decodificacion especulativa DFlash de z-lab el modelo alcanza 89 tok/s de mediana, 2,4 veces la decodificacion estandar y sin perdida de calidad. No se detalla el numero de tokens de entrenamiento ni las fases de RLHF/DPO, y la ficha no confirma si el modelo conserva un modo de razonamiento explicito con etiquetas think del modelo base.

## Capacidades
- Generacion de texto conversacional en multiples turnos, orientada a uso local.
- Llamadas a funciones y herramientas (tool calling), reforzado especificamente con ToolACE y la familia de benchmarks BFCL v4.
- Razonamiento de pasos multiples para tareas que combinan lecturas de herramientas y respuestas encadenadas.
- Capacidades de vision en modo image-text-to-text: descripcion y comprension de imagenes al usar el proyector mmproj.
- Codigo: evaluado con HumanEval+ (72,5% pass@1, 82,5% pass@4 verificado en tests).
- Matematicas y conocimiento tipo MMLU-Pro: evaluado en el conjunto Hard + MMLU-Pro de 180 tareas.
- Despliegue local en Ollama (etiqueta Q4_K_M) y llama.cpp (llama-mtmd-cli con --image).
- Decodificacion especulativa compatible con DFlash en Apple M4.
- Capacidad mulingue: no se documenta en la informacion disponible.

## Casos de uso
- Asistente de escritorio con vision en portatiles de 8-16 GB: ejecutar Clanker con Q4_K_M (2,82 GB) o IQ3_M (2,25 GB) y, si se necesitan imagenes, cargar el proyector mmproj de 0,67 GB; el footprint total cabe en un Mac con memoria unificada o en una GPU consumer, sin coste de API.
- Agentes locales con tool calling: el ajuste por ToolACE y los resultados en BFCL v4 (86,1% en el conjunto expandido de 1.200 tareas) lo hacen adecuado para pipelines de agente que seleccionan y encadenan herramientas en un entorno controlado.
- Automatizacion con capturas de pantalla: usar la ruta image-text-to-text para describir UI, revisar imagenes en flujos de soporte o clasificar documentos escaneados antes de pasarlos a un agente con herramientas.
- Generacion de codigo asistida en editor o CI: con 72,5% pass@1 y 82,5% pass@4 en HumanEval+, es util para completar tests unitarios o patrones sencillos; conviene validar con tests dado que un 4B queda a distancia de modelos mas grandes en coding.
- Razonamiento matematico de dificultad media en local: el rendimiento en MATH-500 Hard + MMLU-Pro (75,0%, practicamente igual que el base con 75,6%) lo hace util para cuadernos locales de resolucion de problemas sin depender de la nube.
- Servicio de conversacion privado en edge: con licencia Apache-2.0 y pesos GGUF es desplegable en equipos sin GPU dedicada (via llama.cpp CPU en un portatil de 8 GB) para escenarios con restricciones de privacidad.
- Prototipado rapido de aplicaciones multimodales: lanzar con `ollama run hf.co/Clank-Lab/Clanker-4B-v1.0-GGUF:Q4_K_M` para montar un agente de vision sin descargar cientos de GB ni orquestar servidores.

## Benchmarks y rendimiento
Los benchmarks corresponden a BF16, con thinking off, y se presentan resultados emparejados frente al Qwen3.5-4B base.

| Benchmark | Qwen3.5-4B base | Clanker-4B v1.0 | p emparejada |
|---|---:|---:|---:|
| BFCL v4 expandido (1.200 tareas) | 84,3% | 86,1% | 0,030 |
| BFCL v4 subconjunto (300 tareas) | 89,3% | 91,3% | 0,238 |
| MMMU vision (100 tareas @768) | 51,0% | 58,0% | 0,065 |
| MATH-500 Hard + MMLU-Pro (180 @4096) | 75,6% | 75,0% | 1,000 |
| HumanEval+ (80 tareas @4096) | 71,3% | 72,5% | 1,000 |

Notas del author: el BFCL v4 subconjunto de 300 tareas supera a Gemma 4 E4B (89,3%) y a un modelo de 9B de referencia; en MMMU, Gemma 4 E4B alcanza 44,0% (p = 0,007). En la particion estrictamente disjunta de 678 tareas de BFCL la mejora pasa de 80,8% a 83,2% (p = 0,052), y la precision en funciones multiples en vivo cae de 72,5% a 69,5%. Gemma 4 E4B (5,0 GB, 8B totales / 4,5B efectivos) supera a Clanker en coding en un solo pase (82,5% frente a 72,5%) y en matematicas/conocimiento dificiles (82,5% frente a 75,0%) a costa de aproximadamente el doble de tamano. La ganancia en MMMU-100 se atribuye a menos cortes a 768 tokens (26 frente a 36 del base y 42 de Gemma 4 E4B).

## Requisitos de hardware
- VRAM o memoria unificada estimada: 2,25 GB (IQ3_M) y 2,82 GB (Q4_K_M) para pesos; 0,67 GB adicionales si se usa el proyector visual F16; el repo completo son 5,7 GB, pero no hace falta descargarlo entero.
- GPUs recomendadas: los pesos cuantizados caben en GPUs consumer de gama media y en portatiles con 8 GB de VRAM; en 8 GB conviene IQ3_M y en 16 GB Q4_K_M. GPUs de centro de datos (A100, H100) solo tienen sentido para servir en lote, y el author no aporta cifras de throughput para ellas.
- Compatibilidad con consumer: si. El author describe el objetivo como portatiles de 8-16 GB; IQ3_M esta explicitamente pensado para portatiles de 8 GB.
- Despliegue: Ollama (`ollama run hf.co/Clank-Lab/Clanker-4B-v1.0-GGUF:Q4_K_M`), llama.cpp (`llama-mtmd-cli` con `--image` y el mmproj), y cualquier runtime GGUF-compatible; tambien incluye un `Modelfile` para crear el modelo en Ollama.
- Latencia y throughput: 89 tok/s de mediana en Apple M4 con decodificacion especulativa DFlash de z-lab, 2,4 veces la decodificacion estandar. No hay cifras para GPU NVIDIA ni para CUDA.
- Almacenamiento y verificacion: los archivos se acompanan de `SHA256SUMS`, util para pipelines de despliegue.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clanker-4B v1.0 | 4,33B (4,33B totales) | no disponible | BFCL v4 86,1%; MMMU 58,0%; HumanEval+ 72,5% | Apache-2.0 | GGUF en HF, Ollama |
| Qwen/Qwen3.5-4B (base) | 4,33B | no disponible | BFCL v4 84,3%; MMMU 51,0%; HumanEval+ 71,3% | no disponible en la ficha | BF16 en HF |
| Gemma 4 E4B | 8B totales / 4,5B efectivos | no disponible | BFCL v4 89,3%; MMMU 44,0%; coding 82,5%; mate 82,5% | no disponible en la ficha | 5,0 GB |
| Modelo de 9B de referencia | 9B | no disponible | Inferior a Clanker en BFCL v4 (subconjunto 300) | no disponible | no disponible |

Lectura practica: frente a su base gana en tool calling y vision con el mismo tamano; frente a Gemma 4 E4B pierde en coding y matematicas, gana en BFCL y vision, y pesa aproximadamente la mitad.

## Limitaciones y advertencias
- La mejora en BFCL v4 esta condicionada: 522 de las 1.200 tareas se solapan con ejecuciones previas de seleccion; en las 678 estrictamente disjuntas la mejora es de 80,8% a 83,2% con p = 0,052, no significativa al 5%.
- La precision en funciones multiples en vivo empeoro de 72,5% a 69,5%; no conviene asumir que el ajuste mejora tool calling en todos los regimenes.
- MMMU-100 se evaluo con 100 tareas a 768 tokens; el propio author atribuye la ganancia a que hay menos cortes de imagen (26 frente a 36 del base), no solo a mejor percepcion. Con imagenes de mas resolucion o mas contenido el resultado puede variar.
- En texto, el modelo iguala pero no supera al base en MATH-500 Hard + MMLU-Pro (75,0% frente a 75,6%), y la diferencia son 1 acierto de 180.
- Frente a Gemma 4 E4B pierde claramente en coding de un solo pase (72,5% frente a 82,5%) y en matematicas/conocimiento dificiles (75,0% frente a 82,5%); si la carga principal es codigo, compensa un modelo mayor.
- Los benchmarks se reportaron en BF16 con thinking off, pero el repo solo ofrece GGUF: la calidad de inferencia dependera de la cuantizacion elegida (PPL 2,4305 en Q4_K_M y 2,5042 en IQ3_M).
- Riesgo de alucinacion: no hay datos especificos publicados; el tamano (4,33B) y la temperatura de uso recomiendan validacion en tareas factuales y de codigo antes de produccion.
- Idiomas soportados no documentados: no hay garantia de rendimiento fuera de los idiomas que cubre el modelo base.
- La torre de vision no se reentreno: la calidad de vision depende del modelo base y del proyector mmproj; es necesario cargar el mmproj para tareas con imagen y este anade 0,67 GB.
- Licencia Apache-2.0 permisiva para uso comercial, con obligacion de conservar avisos y la licencia (ver `LICENSE-APACHE-2.0.txt` en el repo); el archivo `LICENSE-APACHE-2.0.txt` y `SHA256SUMS` estan incluidos en el repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Clank-Lab/Clanker-4B-v1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmarks y metodologia: https://clank.online/benchmarks
- Dataset de matematicas: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de tool calling: https://huggingface.co/datasets/Team-ACE/ToolACE
