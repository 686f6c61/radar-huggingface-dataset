# MrFadiAi/qwen4-35b-a3b-16gb-recipe

## Resumen

El repositorio `MrFadiAi/qwen4-35b-a3b-16gb-recipe` no contiene pesos de un modelo, sino una receta de despliegue (sirveng recipe) empaquetada como repositorio de Hugging Face. Su objetivo es documentar y reproducir la ejecución de Qwen4-35B-A3B —un modelo MoE de Alibaba con 35B parámetros totales, ~3B activos, visión nativa y 1M de contexto— sobre una única GPU RTX 40 de 16 GB de VRAM, empleando el motor comunitario Basalt-RTX40 y un pack cuantizado de terceros a 3.0 bits por peso.

El interés del repositorio reside en las mediciones que aporta: latencia, throughput de decodificación, escalado de contexto (128K / 512K / 1M) y consumo de VRAM, todo medido sobre una RTX 4080 de 16 GB con ficheros de resultados enlazados. El contexto completo de 1.048.576 tokens se logra con KV cache en NVFP4 y una ventana residente de 20.480 tokens, desbordando el resto a RAM fijada. El proyecto se publica bajo licencia MIT, aunque el modelo base subyacente pertenece a Alibaba con licencia Apache 2.0.

Conviene subrayar que, en el momento de redactar esta ficha, el repositorio registra 0 descargas y 0 likes, y tiene una actividad muy reciente (creado el 28 de diciembre de 2026 y actualizado el 30 de diciembre de 2026). Además, no se han facilitado los datos completos de la ficha: el pipeline y los idiomas figuran como no disponibles, y la model card se interrumpe en la tabla de la batería Swift42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base Qwen4-35B-A3B; el repositorio es una receta de despliegue, no un modelo completo |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B (modelo base, MoE) |
| Longitud de contexto | 1.048.576 tokens nativos (configuración de producción); 262.144 tokens en variante relajada |
| Tipos de cuantizacion | Pack STQ a 3.000 bpw (`Qwen4-35B-A3B-STQ-3.000bpw-16GB.basalt`, 26.56 GiB); KV cache en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (el repositorio); Apache 2.0 para el modelo base Qwen4-35B-A3B |
| Formato de pesos | `.basalt` (pack específico del motor Basalt-RTX40); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, visión nativa y una ventana de contexto nativa de 1.048.576 tokens. El autor atribuye la autoría del modelo a Alibaba y su licencia a Apache 2.0. No se proporcionan detalles del entrenamiento en el material disponible: no se indica el corpus, el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de post-entrenamiento.

El repositorio describe la pila de ejecución completa: el motor Basalt-RTX40, un fork comunitario con licencia MIT (versión v0.3.19, actualizada desde v0.3.12 tras un A/B en el mismo arnés), un drafter especulativo integrado (`--drafter dflash2`) y el pack cuantizado de terceros (florian862-art en HF) que conserva la torre de visión. La configuración de servicio combinada —KV en NVFP4, ventana residente de 20.480 tokens, `--ple-io direct`, visión dinámica y esfuerzo de razonamiento xhigh— es lo que permite sostener 1M de contexto en 16 GB de VRAM sin crecimiento de memoria, con un pico estable de 15,3 GB. Según el autor, la KV cache en NVFP4 ocupa unos 2 KB por token, de modo que 1M de tokens equivalen a unos 2 GB gestionados en RAM fijada por `--kv-resident 20480`.

## Capacidades

- Generación de texto en formato conversacional y prosa, con decodificación a 294 tok/s de media en el mix Probe4 y 220,8 tok/s en prosa.
- Generación de código y salida estructurada (JSON), con hasta 601,8 tok/s en modo estructurado.
- Razonamiento con esfuerzo configurable (`--reasoning-effort xhigh`), orientado a agentes y bucles de terminal.
- Comprensión de imágenes (visión nativa con torre de visión conservada), con descripción de formas, colores y texto incrustado en ~1 s a través de un proxy inverso.
- Recuperación de información en contexto muy largo: prueba de aguja en 1M con 3 de 3 aciertos en posiciones de 27.066, 54.123 y 107.079 tokens.
- Contexto escalable a 128K, 512K y 1M con degradación gradual del throughput sin colapso.
- Decodificación especulativa integrada mediante el drafter `dflash2`.
- No se documenta en el material disponible soporte explícito de tool calling, function calling ni de idiomas concretos.

## Casos de uso

- Servicio local de asistente de código con contexto de 1M tokens: la ventana nativa y el throughput de 130 tok/s a contexto completo permitirían cargar un repositorio entero en un solo prompt. Requiere aceptar un TTFT de ~2 minutos para prefills fríos de 1M.
- Procesamiento documental de gran volumen: el modelo puede consolidar informes, contratos o expedientes extensos manteniendo la información clave en la ventana de 1M sin troceado, con recall verificado por la prueba de aguja.
- Análisis multimodal de capturas y diagramas en un entorno de escritorio: el soporte de visión con descripción en ~1 s ofrece un caso práctico para catalogar imágenes o revisar capturas de interfaz.
- Evaluación de modelos y ajuste de parámetros de servicio: la batería Swift42 y los resultados crudos de throughput permiten comparar configuraciones de decodificación frente a un baseline reproducible.
- Prototipado de agentes de terminal: el esfuerzo de razonamiento xhigh y el bucle sobre bash documentado en Swift42 encajan con tareas automatizadas de administración o CI.
- Despliegue en un equipo de sobremesa con RTX 4080: la receta de una sola tarjeta permite servir el modelo en local para investigación y desarrollo sin infraestructura cloud.

## Benchmarks y rendimiento

| Metrica | v0.3.12 | v0.3.19 | Delta |
|---|---|---|---|
| Lectura de prompt 32K | 9.208,6 tok/s | 9.873,5 tok/s | +7,2 % |
| Decodificación de chat | 240,2 ±9,5 tok/s | 270,3 ±15,5 tok/s | +12,5 % |
| Salida estructurada / JSON | 535,3 ±8,2 tok/s | 601,8 ±5,9 tok/s | +12,4 % |
| Decodificación de prosa | 195,3 ±5,3 tok/s | 220,8 ±10,9 tok/s | +13,1 % |

Mix Probe4 a 1M de contexto: ensayo 161,8, código 212,2, lista 370,6, matemáticas 433,5, con una media de 294,5 tok/s.

| Contexto | TTFT | Decodificacion a ctx completo | VRAM pico | Recall |
|---|---|---|---|---|
| 128K | 15,3 s | 244 tok/s | 15,3 GB | Correcto |
| 512K | 2 min 03 s | 178 tok/s | 15,3 GB | Correcto |
| 1M | 2 min 12 s (reproducido dos veces) | 130 tok/s | 15,3 GB (sin crecimiento) | Correcto |

Ancla externa citada en la model card: 35,7 en el índice Artificial Analysis Intelligence Index y 32,8 en Terminal-Bench 4.1 para la familia de modelos. La tabla de la batería propia Swift42 está truncada en el material disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~15,3 GiB en la configuración de producción de 1M. El pack ocupa 26,56 GiB, por lo que el desbordamiento a RAM es obligatorio.
- RAM: ~3,4 GiB de suelo más la ventana `--kv-resident 20480` (~2 GB de KV). El autor recomienda 5 GiB de margen: el motor se autopreserva con 2 GiB libres y puede salir bajo presión de memoria.
- GPU recomendada: una RTX 4080 de 16 GB como referencia documentada; se indica "RTX 40-class" de 16 GB. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de gama de consumidor: sí, en una RTX 4080 de 16 GB.
- Opciones de despliegue: motor Basalt-RTX40 (v0.3.19) con `basalt.exe serve`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: carga de 40-50 s; TTFT de 15,3 s a 128K, 2 min 03 s a 512K y 2 min 12 s a 1M. Throughput de decodificación entre 130 y 433 tok/s según contexto y tarea.
- Variante relajada: `--max-context 262144` sin `--kv-resident`, más exigente pero menos ajustada en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M nativo | Ancla: 35,7 AAII, 32,8 Terminal-Bench 4.1 | Apache 2.0 | Modelo público de Alibaba |
| Receta `qwen4-35b-a3b-16gb-recipe` | Igual que el base con cuantización STQ 3 bpw | 1M en servicio | 294,5 tok/s medio en mix Probe4 | MIT (receta) | Repositorio de Hugging Face con 0 descargas al redactar |
| `strata-sm89-sdraft` (Muse-Glimmer) | no disponible | no disponible | Comparativa enlazada en la card | no disponible | Repositorio casero del mismo autor, también en HF |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una receta de despliegue, no un modelo autónomo: sin el motor Basalt-RTX40 y el pack comunitario de terceros no hay ejecución.
- La configuración de 1M es ajustada en RAM; el motor puede terminar bajo presión de memoria de procesos ajenos.
- Licencia dual: MIT para la receta, Apache 2.0 para el modelo base. Debe verificarse la compatibilidad al redistribuir el pack cuantizado y el motor.
- Sin cobertura declarada de idiomas: los datos de idiomas figuran como no disponibles, pese a que el modelo base es multilingüe en origen.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparación independiente.
- La batería Swift42 está incompleta en la model card; el baseline y los resultados completos no están disponibles en el material.
- Repositorio recién creado con 0 descargas y 0 likes: sin validación comunitaria.
- La dependencia de una cuantización de 3 bpw y de un drafter especulativo puede degradar la calidad frente al modelo base sin cuantizar; no hay datos de evaluación de calidad en el material.
- Riesgo de alucinación no cuantificado en la documentación; se recomienda validar en producción.
- No se documenta tool calling ni integración con frameworks de agentes estándar; la integración depende de la interfaz del motor Basalt-RTX40.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrFadiAi/qwen4-35b-a3b-16gb-recipe
- Repositorio relacionado del autor (estrato-Muse): https://github.com/MrFadiAi/strata-sm89-sdraft
- Versión HF del repositorio relacionado: https://huggingface.co/MrFadiAi/strata-sm89-sdraft
- Motor Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Documentación de configuración (`docs/SETUP.md`), escalado de contexto (`docs/CONTEXT-SCALING.md`) y comparativa Muse (`docs/swift-vs-muse.html`): referencias internas del repositorio, sin URL pública en el material.
