# loopai-hq/Qwen3.6-35B-A3B-Pulsar

## Resumen

Qwen3.6-35B-A3B-Pulsar es un paquete de inferencia local para Apple Silicon que combina el modelo Qwen3.6-35B-A3B (un transformer de mezcla de expertos con 35 000 millones de parametros totales y unos 3000 millones activos por token) con un modelo borrador de decodificacion especulativa denominado DFlash2. Lo publica el equipo loopai-hq como parte de su motor Pulsar, un fork del motor Splash de Inco AI con kernels de GPU Metal optimizados para macOS. El objetivo es ofrecer la via mas rapida conocida para ejecutar Qwen3.6-35B-A3B en un Mac, sin depender de servidores remotos.

El paquete integra la cuantizacion 4-bit de mlx-community, el borrador DFlash2 de Inco AI y la lista de tokens adivinados propia de Pulsar. La decodificacion especulativa permite que el modelo pequeno proponga varios tokens y el modelo completo los verifique en una sola pasada, de modo que la salida es identica a la del modelo original pero se produce antes. Segun la model card, en un MacBook Pro con M5 Max (GPU de 40 nucleos, 128 GB) se alcanzan 375,5 tok/s generando codigo y 289,2 tok/s en conversacion con Pulsar 1.2.2.

Es relevante ahora porque demuestra que un MoE de 35B puede servirse a velocidades de interactividad alta en hardware de consumo Apple, con APIs compatibles con OpenAI y Anthropic, y con integracion directa en agentes de programacion como opencode, Claude Code o Codex. La licencia Apache-2.0 cubre todos los componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), servido con decodificacion especulativa sobre motor Pulsar (fork de Splash) |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | Aproximadamente 3000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el paquete distribuido pesa 20,9 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (cuantizado 4-bit); paquete `pulsar-1.3.1-macos-arm64.tar.gz` |
| Modelo base | incoai/Qwen3.6-35B-A3B-Splash, mlx-community/Qwen3.6-35B-A3B-4bit, incoai/Qwen3.6-35B-A3B-DFlash2 |
| Libreria | pulsar |
| Plataforma | Apple Silicon, macOS 26.4 o superior, Python 3.12-3.14 |
| Tamano del repositorio | 20,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3.6-35B-A3B, es un transformer de mezcla de expertos desarrollado por el equipo Qwen: contiene 35 000 millones de parametros repartidos en muchos bloques de expertos pequenos, de los que solo unos 3000 millones se activan en cada token. Esa dispersion reduce el coste computacional por token y explica su velocidad relativa para su tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del paquete Pulsar no lo detalla.

La innovacion principal de este paquete no esta en el modelo base sino en el sistema de inferencia. Pulsar incorpora un modelo borrador DFlash2 que propone los siguientes tokens y el modelo completo los verifica antes de aceptarlos, de modo que la salida final es la del modelo grande pero generada con menos pasos secuenciales. El motor Pulsar es un fork de Splash de Inco AI con kernels de GPU Metal reescritos para Apple Silicon; la primera ejecucion compila los kernels para el Mac concreto y las posteriores arrancan en segundos. El servidor expone APIs compatibles con OpenAI (`/v1`) y Anthropic, lo que permite conectarlo a herramientas existentes sin adaptadores.

## Capacidades

- Generacion de texto y conversacion multi-turno en local, sin conexion a servicios remotos.
- Generacion de codigo: la model card reporta 375,5 tok/s en tareas de programacion, el caso de uso principal del paquete.
- Razonamiento y respuestas de chat a 289,2 tok/s en modo greedy.
- Decodificacion especulativa con verificacion: la salida conserva la distribucion del modelo completo.
- Integracion con agentes de programacion: `./pulsar opencode`, `./pulsar claude`, `./pulsar codex`, `./pulsar hermes`.
- Servidor compatible con las APIs de OpenAI y Anthropic, utilizable por la mayoria de aplicaciones cliente.
- Soporte de decodificacion greedy y muestreada (sampled).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: con 375,5 tok/s en generacion de codigo, el modelo es adecuado para autocompletado, refactorizacion y explicacion de codigo dentro de un IDE, sin enviar el codigo a la nube.
- Agente de terminal integrado: mediante `./pulsar opencode` o `./pulsar claude`, el modelo se conecta ya configurado a un agente de codificacion que puede leer archivos, ejecutar comandos y aplicar parches en el repositorio local.
- Chat de proposito general en el escritorio: el servidor en `http://127.0.0.1:8000` ofrece una interfaz web y APIs compatibles con OpenAI y Anthropic, de modo que cualquier cliente existente puede apuntar a el.
- Prototipado de aplicaciones LLM sin coste de API: los desarrolladores pueden probar prompts, flujos de tool calling y cadenas de razonamiento contra el endpoint local antes de migrar a un proveedor en la nube.
- Procesamiento de documentos sensibles: al ejecutarse completamente en el Mac, el modelo permite analizar contratos, informes o codigo propietario sin que los datos salgan del dispositivo.
- Evaluacion de modelos MoE en Apple Silicon: investigadores pueden medir latencia y throughput reales de un MoE de 35B con 3B activos en hardware de consumo, comparando configuraciones greedy y muestreadas.
- Desarrollo offline: en entornos sin conectividad o con restricciones de red, el paquete permite disponer de un asistente de codigo y chat completamente local tras la descarga inicial de 20,9 GB.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad de inferencia, no de calidad en benchmarks academicos.

| Metrica | Valor | Configuracion |
|---|---|---|
| Generacion de codigo | 375,5 tok/s | Pulsar 1.2.2, borrador DFlash2, greedy, mediana de 6 ejecuciones de 512 tokens (2026-12-04) |
| Chat | 289,2 tok/s | Pulsar 1.2.2, borrador DFlash2, greedy, mediana de 6 ejecuciones de 512 tokens (2026-12-04) |
| Splash 1.7.6, codigo | 368,2 tok/s | Misma sesion y hardware |
| Splash 1.7.6, chat | 286,6 tok/s | Misma sesion y hardware |
| Greedy sobre 12 prompts | 326,3 tok/s | Pulsar 1.1.9 con modelo 4-bit de mlx-community (2026-11-10) |
| Muestreado sobre 12 prompts | 309,5 tok/s | Pulsar 1.1.9 con modelo 4-bit de mlx-community (2026-11-10) |
| Mejora frente a Pulsar 1.1.8 | 1,068x (greedy) y 1,126x (muestreado) | Sobre el paquete Splash de Inco AI |

Hardware de referencia: MacBook Pro con M5 Max, GPU de 40 nucleos, 128 GB de memoria unificada. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Plataforma: Apple Silicon exclusivamente; se ha probado en M5 Max y M5 Pro. La model card exige M3 o superior.
- Sistema operativo: macOS 26.4 o posterior.
- Python: version 3.12 a 3.14.
- Memoria: el paquete descargado ocupa 20,9 GB; se recomienda un Mac con memoria unificada holgada para alojar el modelo 4-bit y el borrador, aunque la model card no especifica el minimo exacto.
- GPU: no aplica GPU discreta; el motor usa Metal sobre la GPU integrada de Apple Silicon.
- Despliegue: motor Pulsar (`./pulsar serve --model mlx-community/Qwen3.6-35B-A3B-4bit`), con servidor compatible con OpenAI y Anthropic en `http://127.0.0.1:8000`.
- Latencia y throughput: 375,5 tok/s en codigo y 289,2 tok/s en chat sobre M5 Max; no hay datos para otros chips.
- Primera ejecucion: descarga el modelo y el borrador y compila los kernels para el Mac; las siguientes arrancan en segundos.
- Nota: si el paquete se descarga con navegador o AirDrop, hay que ejecutar `/usr/bin/xattr -dr com.apple.quarantine .` en la carpeta `pulsar`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Pulsar (este) | 35B totales, 3B activos | no disponible | 375,5 tok/s codigo, 289,2 tok/s chat (M5 Max) | Apache-2.0 | Apple Silicon (macOS 26.4+) |
| incoai/Qwen3.6-35B-A3B-Splash | 35B totales, 3B activos | no disponible | 368,2 tok/s codigo, 286,6 tok/s chat (misma sesion) | Apache-2.0 | Apple Silicon |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35B totales, 3B activos | no disponible | 326,3 tok/s greedy, 309,5 tok/s muestreado (Pulsar 1.1.9) | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.6-35B-A3B (original) | 35B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Multiples backends |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye modelos de otros fabricantes con los que contrastar. Las diferencias de velocidad entre las tres variantes se deben al motor y al borrador utilizados, no a cambios en los pesos del modelo.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: requiere un Mac con M3 o superior y macOS 26.4 o posterior; no funciona en GPUs NVIDIA, AMD ni en Linux o Windows.
- La model card marca `inference: false` a nivel de repositorio, lo que indica que el paquete no esta pensado para cargarse directamente con librerias genericas de Hugging Face, sino a traves del motor Pulsar.
- No hay informacion sobre la longitud de contexto, los idiomas soportados ni las capacidades de tool calling, vision o audio del modelo subyacente.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no es posible evaluar su rendimiento frente a alternativas en tareas estandarizadas.
- Las mediciones de velocidad proceden de un unico hardware (M5 Max) y una unica sesion; el rendimiento en M3 o M4 puede ser sustancialmente menor y no esta documentado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card no documenta mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La primera ejecucion requiere descargar 20,9 GB y compilar kernels, lo que anade latencia inicial y consumo de disco.
- Licencia Apache-2.0 en todos los componentes, lo que permite uso comercial; conviene revisar los archivos LICENSE, NOTICE y THIRD_PARTY_NOTICES incluidos en la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loopai-hq/Qwen3.6-35B-A3B-Pulsar
- Repositorio del motor Pulsar: https://github.com/loopai-hq/pulsar
- Benchmarks detallados de Pulsar: https://github.com/loopai-hq/pulsar/blob/main/docs/BENCHMARKS.md
- Releases de Pulsar: https://github.com/loopai-hq/pulsar/releases/latest
- Modelo base Splash: https://huggingface.co/incoai/Qwen3.6-35B-A3B-Splash
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Motor Splash de Inco AI: https://github.com/incoai/splash
- Cuantizacion 4-bit de mlx-community: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
