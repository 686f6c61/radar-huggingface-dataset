# loopai-hq/Qwen4-35B-A3B-Pulsar

## Resumen

Qwen4-35B-A3B-Pulsar es un paquete de inferencia local para Apple Silicon que combina el modelo Qwen4-35B-A3B (una variante MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B) con un modelo borrador de decodificacion especulativa. Lo publica loopai-hq como tarjeta asociada a su motor Pulsar, un fork de Splash de Inco AI optimizado con kernels Metal propios. No es un modelo entrenado desde cero: es una conversion a 4 bits del checkpoint de mlx-community (Qwen4-35B-A3B-4bit-text) empaquetada junto al borrador RadixArk/Qwen4-35B-A3B-Dflash2 para su uso con el binario `pulsar`.

El objetivo es ofrecer la via mas rapida de ejecutar Qwen4-35B-A3B en un Mac. Segun la model card, en un MacBook Pro con M5 Max (GPU de 40 nucleos, 128 GB) alcanza 333 tok/s por peticion en un agente de codificacion (1,11x frente a Splash 1.7.6), 698 tok/s editando codigo (12x frente a MLX-LM) y 377 tok/s escribiendo una aplicacion (5,4x frente a MLX-LM). La decodificacion especulativa con el borrador DFlash2 permite que el modelo grande verifique cada token propuesto sin alterar la distribucion de salida.

Es relevante porque demuestra que un MoE de 35B en 4 bits (31,3 GB de pesos mas 0,8 GB del borrador) puede servirse con latencia interactiva en hardware de consumo Apple, exponiendo APIs compatibles con OpenAI y Anthropic. La licencia del repositorio es Apache-2.0, aunque el modelo base y el borrador conservan sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun la nomenclatura A3B del modelo base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), segun nomenclatura A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (unica conversion publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (repositorio); modelo base y borrador con sus propias licencias |
| Formato de pesos | Pesos MLX para Apple Silicon (libreria `pulsar`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, desarrollado por el equipo Qwen. Este repositorio no entrena el modelo: aplica una cuantizacion a 4 bits sobre el checkpoint de mlx-community y lo empareja con un borrador de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2). No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica esta en el motor de inferencia. Pulsar es un fork de Splash con kernels GPU Metal optimizados y decodificacion especulativa: el borrador DFlash2 propone varios tokens candidatos y el modelo completo los valida antes de aceptarlos, de modo que la salida es la del modelo grande pero generada con menos pasos. El servidor habla las APIs de OpenAI y Anthropic, lo que permite conectarlo a clientes existentes sin adaptadores.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat.
- Generacion y edicion de codigo, con rendimiento medido en tareas de escritura de aplicaciones y edicion de ficheros.
- Uso como backend de agentes de codificacion: la model card documenta integracion con OpenCode, Claude, Codex y Hermes mediante `./pulsar opencode`, `./pulsar claude`, `./pulsar codex` y `./pulsar hermes`.
- Soporte de tool calling a traves de las APIs compatibles con OpenAI y Anthropic que expone el servidor.
- Razonamiento multi-paso en el contexto de sesiones de agente (escribir ficheros, ejecutar tests, ejecutar herramientas y resumir).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo texto unicamente: la conversion 4-bit es text-only y requiere el flag `--language-only`; no hay vision ni audio.

## Casos de uso

- Agente de codificacion local: ejecutar OpenCode o Claude Code contra `http://127.0.0.1:8000` para que el agente escriba ficheros, lance tests y resuma resultados sin salir del Mac. Es adecuado porque el motor esta optimizado para sesiones de agente con herramientas y mantiene la salida del modelo completo gracias a la verificacion especulativa.
- Edicion de codigo en el editor: con 698 tok/s en edicion de un fichero pegado, sirve para reescrituras y refactorizaciones interactivas donde la latencia percibida es critica.
- Generacion de aplicaciones completas: 377 tok/s escribiendo una app permite prototipar proyectos pequenos en una sola sesion sin depender de la nube.
- Asistente de chat privado: el servidor local con API compatible con OpenAI permite conectar clientes de chat existentes manteniendo los datos en la maquina.
- Automatizacion de tareas de desarrollo en CI local: lanzar el servidor y usarlo desde scripts que llaman a la API para generar parches o documentacion sobre el codigo del repositorio.
- Evaluacion de modelos sin infraestructura GPU: investigadores con un Mac M3 o superior pueden reproducir conversaciones y comparar respuestas de Qwen4-35B-A3B sin aprovisionar servidores.
- Sustitucion de API en prototipos: al hablar los protocolos de OpenAI y Anthropic, permite desarrollar contra el modelo local y cambiar a un proveedor remoto sin reescribir el codigo cliente.

## Benchmarks y rendimiento

Datos de la model card, medidos en MacBook Pro con M5 Max (GPU de 40 nucleos, 128 GB) el 2026-12-05:

| Prueba | Motor de referencia | tok/s referencia | tok/s Pulsar | Ventaja |
|---|---|---:|---:|---:|
| Agente de codificacion (Pulsar 1.3.1) | Splash 1.7.6 | 299 | 333 | 1,11x |
| Chat (Pulsar 1.3.0) | Splash 1.7.6 | 197 | 205 | 1,04x |
| Codigo (Pulsar 1.3.0) | Splash 1.7.6 | 283 | 290 | 1,03x |
| Edicion de fichero pegado (Pulsar 1.3.0) | MLX-LM 0.32.3.dev27 | 58 | 698 | 12x |
| Escritura de una app (Pulsar 1.3.0) | MLX-LM 0.32.3.dev27 | 70 | 377 | 5,4x |

El resultado de agente es la media geometrica de 5 peticiones con herramientas, con intervalo de confianza del 95% de 1,07-1,16x por peticion. Las filas de chat y codigo comparan el mismo motor con y sin las optimizaciones de Pulsar, con tokens identicos. Las filas de MLX-LM son medianas de 3 ejecuciones. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio: 31,3 GB de pesos del modelo en 4 bits mas 0,8 GB del borrador DFlash2; en Apple Silicon la memoria unificada se comparte con la CPU.
- Mac compatible: Apple Silicon M3 o posterior; probado en M5 Max y M5 Pro. No se soportan Macs Intel.
- Sistema: macOS 26.4 o posterior; Python 3.12 a 3.14.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que depende de Metal y del binario de macOS arm64.
- Opciones de despliegue: binario `pulsar` (descarga `pulsar-1.3.1-macos-arm64.tar.gz`), servidor en `http://127.0.0.1:8000` con APIs OpenAI y Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 333 tok/s por peticion en agente de codificacion, 698 tok/s editando codigo y 377 tok/s escribiendo una app en M5 Max; el primer arranque compila los kernels GPU para la maquina y los posteriores arrancan en segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pulsar (este) | 35B totales / 3B activos, 4 bits | no disponible | 333 tok/s agente, 698 tok/s edicion (M5 Max) | Apache-2.0 (repo) | Hugging Face y Releases de Pulsar |
| Splash 1.7.6 con Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 299 tok/s agente, 283 tok/s codigo | Apache-2.0 (motor) | GitHub de Inco AI |
| MLX-LM 0.32.3.dev27 con Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 58 tok/s edicion, 70 tok/s escritura | no disponible | ecosistema MLX |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a motores de inferencia sobre el mismo modelo, ya que la informacion disponible no incluye resultados de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Solo Apple Silicon: requiere M3 o posterior, macOS 26.4+ y el binario arm64 de Pulsar; no es desplegable en GPU NVIDIA ni en servidores Linux con la informacion disponible.
- Solo texto: la conversion 4-bit es text-only y exige `--language-only`; no hay capacidades de vision ni audio.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue sin evaluacion propia.
- Contexto maximo no disponible; no se debe asumir una ventana concreta para produccion.
- La licencia Apache-2.0 del repositorio no cubre necesariamente el modelo base ni el borrador DFlash2, que mantienen sus propias licencias; verificar antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad ni de sesgos en la informacion disponible.
- Los benchmarks proceden del autor y estan medidos en un unico equipo (M5 Max); el rendimiento en M3 o M5 Pro puede diferir.
- Primer arranque lento por compilacion de kernels y descarga de 32,1 GB; requiere conexion estable y espacio en disco.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loopai-hq/Qwen4-35B-A3B-Pulsar
- Repositorio de Pulsar: https://github.com/loopai-hq/pulsar
- Releases de Pulsar: https://github.com/loopai-hq/pulsar/releases/latest
- Benchmarks detallados: https://github.com/loopai-hq/pulsar/blob/main/docs/BENCHMARKS.md
- Motor Splash de Inco AI: https://github.com/incoai/splash
- Conversion 4-bit del modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Borrador de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Demo en video (OpenCode): https://github.com/loopai-hq/pulsar/raw/main/docs/media/qwen4-opencode.mp4
