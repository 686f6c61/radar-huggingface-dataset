# balllvin/dory-2.0-SDL-OBLITERATED-FITQ

## Resumen

Dory 2 Super Dynamic Looping FITQ es un checkpoint cuantizado en precisión mixta (formato FITQ, 8 bits) derivado de Dory2.0-4B-OBLITERATED, un modelo de la familia Dory 2 del autor balllvin. El modelo se apoya en una arquitectura de transformer con bucles dinámicos (looped transformer) denominada Super Dynamic Looping (SDL), que permite ajustar la profundidad de bucle por token durante la inferencia, combinada con una variante "abliterated" que elimina mecanismos de rechazo del modelo base. Sobre disco ocupa aproximadamente 3 GB y sus pesos completos declarados en los metadatos del Hub suman 1.522.804.832 parámetros.

Incluye el mismo probe de disparo (`sdl_trigger_probe.d2sp`) que la versión BF16 del modelo SDL, lo que permite controlar la profundidad de bucle por token en Apple Silicon (Metal) y compartir el binario de probe entre los runtimes CUDA y Metal. Según la model card, la variante FITQ hybrid mantiene una salida de código 100% idéntica carácter a carácter frente a 4 bucles fijos mientras reduce la profundidad de bucle tras cerrarse el bloque de razonamiento; en BF16 con el mismo probe, las variantes SDL full bidirectional y SDL hybrid resuelven 6 de 8 tareas retenidas de BigCodeBench frente a 5 de 8 con 4 bucles fijos.

Su relevancia actual es acotada: es un modelo de nicho (0 descargas, 0 likes en el momento de la consulta, publicado el 30 de diciembre de 2026) orientado a desarrolladores que experimentan con transformers con bucles dinámicos y despliegue local en Apple Silicon o GPU NVIDIA vía CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con Super Dynamic Looping (SDL); base Nemotron |
| Parametros totales | 1.522.804.832 (metadatos del Hub); el autor lo etiqueta como variante de un modelo "4B" |
| Parametros activos | No disponible (no es MoE; el ajuste por token se hace por profundidad de bucle, no por enrutado de expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ (precisión mixta, 8 bits); modelo base también disponible en BF16 en su repositorio origen |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW-1.1 (`other`) |
| Formato de pesos | `safetensors` + probe binario `sdl_trigger_probe.d2sp` |
| Tamano del repositorio | 3,2 GB |
| Pipeline | `text-generation` (conversacional) |
| Modelo base | `balllvin/Dory2.0-4B-OBLITERATED` |

## Arquitectura y entrenamiento

El modelo es un transformer con bucles dinámicos: en lugar de una profundidad fija de capas, ejecuta pasadas repetidas (4 bucles en la referencia) cuya profundidad por token puede variar en tiempo de inferencia mediante Super Dynamic Looping. El checkpoint FITQ cuantiza los pesos a 8 bits en precisión mixta y carga un probe binario (`sdl_trigger_probe.d2sp`) con doble verificación de checksum que decide la profundidad de bucle en cada token. En modo `hybrid_k2`, tras cerrarse el bloque de razonamiento (etiquetas think) la profundidad baja de 4 a 2 bucles para la emisión de la respuesta final, lo que reduce pasadas innecesarias sin alterar la salida de código.

La model card no detalla el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo RLHF o DPO. La denominación "abliterated" indica que el modelo derivado del base ha sido modificado para eliminar la dirección de rechazo, práctica habitual en modelos sin censura. El probe es compartido byte a byte entre las versiones BF16 (CUDA) y FITQ (Metal), de modo que las mejoras del probe se aplican por igual en ambos runtimes.

## Capacidades

- Generación de texto y conversación en inglés.
- Generación de código orientada a razonamiento (evaluada con BigCodeBench, 8 tareas retenidas).
- Modo de razonamiento con bloque think y emisión posterior de la respuesta final; SDL puede reducir la profundidad de bucle tras ese bloque.
- Control dinámico de profundidad de bucle por token mediante el probe `sdl_trigger_probe.d2sp`.
- Variante "abliterated": sin mecanismos de rechazo del modelo base, útil para investigación o generación sin filtros.
- Inferencia local en Apple Silicon (Metal) y en GPU NVIDIA (CUDA) usando el mismo probe.

No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Generación de código en local en Mac con Metal: el runtime `dory2-mac` carga el repack de 3 GB y, en modo `hybrid_k2`, produce el mismo código que 4 bucles fijos ahorrando pasadas profundas tras el bloque think, lo que reduce el coste de decodificación en Apple Silicon.
- Experimentación con transformers con bucles dinámicos: investigadores que quieran comparar profundidad de bucle fija frente a SDL pueden ejecutar el mismo probe y reproducir las trazas publicadas en el dataset de evaluación SDL.
- Evaluación de cuantización FITQ: sirve para validar si la precisión mixta de 8 bits preserva la paridad de salida frente al BF16, comparando la salida carácter a carácter en tareas de código.
- Servidor HTTP de inferencia local: el binario expone un puerto (ejemplo `--port 18220`) y hasta 16 slots (`--max-slots 16`), lo que permite atender peticiones concurrentes de una aplicación de escritorio o script de automatización en una estación de trabajo con GPU o Mac.
- Prototipado de asistentes conversacionales sin filtros: por su variante abliterated y su formato conversacional, se puede usar en demos de chatbots de investigación donde no se requieran políticas de rechazo, siempre validando la salida.
- Reproducción de benchmarks en CI: con 6 de 8 tareas de BigCodeBench resueltas frente a 5 de 8 con 4 bucles, es un candidato para pruebas de regresión de infraestructuras de inferencia (checks de paridad y de error de estado oculto).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (variables entre SDL full bidirectional, SDL hybrid y 4 bucles fijos):

| Metrica | SDL full bidirectional | SDL hybrid | 4 bucles (referencia) |
|---|---|---|---|
| Paridad de salida FITQ vs 4 bucles | Probe compartido | 100% identica caracter a caracter | Referencia |
| BF16 BigCodeBench (8 tareas retenidas) | 6 / 8 (75%) | 6 / 8 (75%) | 5 / 8 (63%) |
| Continuidad de estado oculto BF16 | 100% match greedy exacto (14x menos error de estado) | 100% match greedy exacto | Referencia |
| Tokens de salida | 25.653 | 25.358 | 21.170 |
| Pasos efectivos de bucle | 100.428 | 99.288 | 84.680 |
| Tokens de backfill | 48 | 0 | 0 |
| Paradas por bucle de repeticion | 0 | 0 | 0 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. Las trazas por tarea en BF16 están en el dataset `balllvin/dory-2-sdl-eval-results`.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 3,2 GB en FITQ de 8 bits; la inferencia completa requiere aproximadamente 3,5-4 GB de memoria de dispositivo si se mantienen activaciones y caché, lo que cabe en GPU de consumo de gama media (RTX 3060 12 GB, RTX 4070, RTX 4090) y en Mac con memoria unificada de 16 GB o más.
- GPU recomendadas: Apple Silicon (el autor publica un servidor Metal específico), GPU NVIDIA con CUDA (se menciona runtime BF16 CUDA) y cualquier GPU con soporte de 8 bits.
- Opciones de despliegue: el stack oficial es `dory2-infer` del autor (`metal` para Apple Silicon, con flags `--sdl-mode hybrid_k2`, `--sdl-probe`, `--max-slots`, `--port`); no se declara integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reporta 99.288 pasos efectivos de bucle para 25.358 tokens en el modo hybrid BF16 frente a 84.680 para 4 bucles, lo que indica más trabajo computacional por token a cambio de mayor calidad en código.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados con la misma combinación de arquitectura de bucle dinámico, variante abliterated y cuantización FITQ; la comparativa se limita a las variantes del propio autor.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| `balllvin/dory-2.0-SDL-OBLITERATED-FITQ` (este) | ~1.522 M en pesos (etiquetado 4B) | No disponible | `en` | OpenMDW-1.1 | 6/8 BigCodeBench BF16 con probe compartido; paridad 100% en FITQ |
| `balllvin/Dory2.0-4B-OBLITERATED` (base BF16) | No disponible | No disponible | No disponible | No disponible | Referencia de calidad del repack cuantizado |
| Dory 2 SDL BF16 (release del autor) | No disponible | No disponible | `en` | No disponible | 6/8 BigCodeBench en SDL bidirectional y hybrid; 5/8 en 4 bucles |

## Limitaciones y advertencias

- Modelo solo en inglés; no se declara cobertura multilingüe.
- El rendimiento evaluado se limita a 8 tareas retenidas de BigCodeBench en BF16; no hay datos de MMLU, razonamiento general ni matemáticas, y los benchmarks de FITQ se verifican mayoritariamente como paridad frente a 4 bucles, no como evaluación independiente.
- Variante abliterated: la eliminación de mecanismos de rechazo aumenta el riesgo de generar contenido inapropiado o sensible; requiere filtros o validación propios en producción.
- Riesgo de alucinación no cuantificado por el autor; el modo de razonamiento (bloque think) puede ampliar la longitud de salida (hasta ~25.000 tokens en las tareas evaluadas).
- Licencia OpenMDW-1.1 (`other`): las condiciones de uso comercial no están detalladas en la información disponible y deben revisarse antes de desplegar en producción.
- Dependencia de un runtime propio (`dory2-infer`) y de un probe binario específico; no hay compatibilidad declarada con runtimes estándar de la industria.
- Repositorio recién creado (30 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta: ausencia de validación comunitaria independiente.
- Discrepancia entre el tamaño etiquetado ("4B" en el nombre del base) y los parámetros declarados en los metadatos del Hub (1.522.804.832); conviene verificar la carga real de pesos antes de dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/dory-2.0-SDL-OBLITERATED-FITQ
- Modelo base: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Repositorio de inferencia: https://github.com/Balllvin/dory2-infer
- Dataset de evaluación SDL: https://huggingface.co/datasets/balllvin/dory-2-sdl-eval-results
