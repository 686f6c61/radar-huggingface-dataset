# FlagRelease/MiniCPM5-15B-A2.5B-W4A8-arm-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura MoE (mixture of experts) dispersa desarrollado por ModelBest, orientado especificamente al despliegue en dispositivos de borde como smartphones y PCs. Con 15.000 millones de parametros totales y solo 2.500 millones activos por token, el modelo busca ofrecer capacidades avanzadas de razonamiento y de agente en hardware con recursos limitados, sin depender de la nube.

La version recogida en esta ficha, publicada por la comunidad FlagRelease bajo el identificador `MiniCPM5-15B-A2.5B-W4A8-arm-FlagOS`, es una adaptacion cross-chip realizada con el stack unificado FlagOS. Empaqueta los pesos en formato W4A8 (pesos INT4 simetricos, activaciones INT8) para ejecucion en CPU Arm, concretamente en Apple M5 Pro y en la placa CIX P1, e integra el runtime vLLM con el plugin vLLM-plugin-FL, FlagGems y FlagTree-CPU.

El modelo declara una ventana de contexto de 524.288 tokens en el checkpoint, aunque la guia de despliegue de esta version recomienda trabajar con 2.048 tokens. Su relevancia actual radica en que demuestra un flujo de despliegue real de un LLM de 15B en CPU Arm con cuantizacion de 4 bits, con ganancias medidas frente a llama.cpp Q4_0, y en que la familia MiniCPM5 apunta a un uso agéntico local con soporte de tool calling y frameworks como Codex o Claude Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MiniCPM5MoEForCausalLM` (`minicpm5_moe`), transformer MoE, solo texto; 28 capas, hidden size 2.048, 32 cabezas de atencion, 2 cabezas KV, gated query output |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 524.288 tokens declarados en el checkpoint; la guia de esta version usa 2.048 tokens |
| Tipos de cuantizacion | W4A8 G32 (pesos INT4 simetricos empaquetados, grupos de 32 pesos con una escala BF16 por fila de salida; activaciones INT8 dinamicas por token); embeddings y cabeza de salida en BF16; router en BF16 con scoring FP32 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` con `compressed-tensors` y `pack-quantized`; 29 shards indexados (28 de capas y uno para el resto de tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 28 capas. La primera capa decodificadora emplea una red feed-forward densa; las 27 restantes seleccionan 16 de 160 expertos enrutados por token y evaluan ademas un experto compartido. El router almacena sus pesos en BF16 y los prepara para scoring en FP32, con un sesgo de correccion que afecta a la seleccion de expertos, mientras que los pesos de mezcla proceden de las puntuaciones sigmoid originales. La atencion usa 32 cabezas con solo 2 cabezas KV, lo que reduce el coste de la cache de clave/valor.

En cuanto a la cuantizacion, el cuerpo del modelo se empaqueta en INT4 simetrico con grupos de 32 pesos a lo largo de la dimension de entrada y una escala BF16 por fila de salida. Las activaciones se cuantizan dinamicamente a INT8 por token; el checkpoint declara A8 simetrico, pero los kernels optimizados de Arm KleidiAI usan A8 asimetrico en ejecucion. Hay 13.156 capas lineales cuantizadas, de las cuales 12.960 corresponden a capas lineales de expertos enrutados. Los embeddings se ejecutan en BF16 y la cabeza de salida se prepara para W8A8 en el arranque.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se documenta el uso de una estrategia de test-time scaling de tipo "generar-verificar-refinar", con la que el modelo habria alcanzado 123 de 126 puntos en la final del CMO 2026 y 32 puntos en la autoevaluacion del IMO 2026, por encima del corte de oro de 29 puntos.

## Capacidades

- Generacion de texto y chat en chino e ingles.
- Razonamiento avanzado, con resultados reportados en competiciones de matematicas (CMO 2026 e IMO 2026) usando test-time scaling.
- Capacidades de agente: interfaz con frameworks como Codex y Claude Code.
- Tool calling y function calling para tareas de multiples pasos.
- Desarrollo de codigo y analisis de documentos en inferencia local.
- Ejecucion en dispositivo de borde (smartphones, PCs, placas Arm) sin dependencia de la nube.
- Modo de decodificacion especulativa no documentado; la model card no menciona thinking mode, vision ni audio.

## Casos de uso

- Asistente de codigo local en portatiles Apple Silicon: con el paquete RC4 para M5 Pro se miden 253,22 tok/s frente a 205,16 tok/s de llama.cpp Q4_0 con un prompt de 512 tokens y 128 tokens generados, lo que permite integrar el modelo en editores o terminales sin conexion.
- Agente de automatizacion en placa CIX P1: con 42,09 tok/s frente a 23,85 tok/s de llama.cpp, el modelo puede ejecutar tareas multi-paso de analisis de documentos o gestion de ficheros en un dispositivo de 32 GB, usando tool calling.
- Procesamiento de documentos largos en local: el checkpoint declara 524.288 tokens de contexto, adecuado para resumir o consultar expedientes extensos siempre que el runtime soporte esa longitud (la guia de esta version se limita a 2.048).
- Atencion al cliente en dispositivo: conversaciones multi-turno en chino o ingles ejecutadas en CPU, sin enviar datos a servidores externos, gracias a la licencia Apache-2.0 y al despliegue con vLLM.
- Razonamiento matematico asistido: el modelo puede usarse con la estrategia generar-verificar-refinar para resolver problemas de competicion, como muestran los resultados reportados en CMO 2026 e IMO 2026.
- Evaluacion y prototipado de modelos MoE en hardware Arm: el paquete incluye vLLM 0.24.0+cpu, vLLM-plugin-FL, FlagGems y FlagTree-CPU, lo que facilita reproducir el pipeline de cuantizacion W4A8 en placas Arm.
- Integracion en pipelines de CI/CD para revision de codigo: el soporte de tool calling y la interfaz con Codex permiten incorporar el modelo como paso de analisis estatico o generacion de parches en entornos sin GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index (AA-Index) | 11 (primero entre modelos de menos de 20B parametros, segun ModelBest) |
| CMO 2026 (final) | 123 de 126 puntos, medalla de oro oficial |
| IMO 2026 (autoevaluacion) | 32 puntos (corte de oro: 29) |

Rendimiento de inferencia medido en la model card (prompt de 512 tokens, 128 tokens generados, frente a llama.cpp Q4_0):

| Plataforma | RC4 W4A8 (tok/s) | llama.cpp Q4_0 (tok/s) | Mejora |
|---|---|---|---|
| Apple M5 Pro | 253,22 | 205,16 | +23,4% |
| CIX P1 | 42,09 | 23,85 | +76,5% |

En procesamiento de prompt la mejora fue de 1,76x en M5 Pro y 2,79x en CIX P1; la decodificacion fue un 1,0% mas lenta en M5 Pro y un 2,1% mas rapida en P1. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 9,2 GB; el modelo esta pensado para ejecucion en CPU, no en GPU.
- Plataformas probadas: Apple M5 Pro (Mac17,9) con macOS 27.0 arm64 y 64 GiB de memoria unificada; CIX P1 con Linux aarch64, placa de clase 32 GB y ocho nucleos Cortex-A720.
- Cabe en hardware de consumo: si, en Apple Silicon (M5 Pro) y en placas Arm de borde; no se documenta soporte para GPU de consumo como RTX 4090.
- Despliegue: vLLM 0.24.0+cpu con vLLM-plugin-FL, FlagGems (`96029bf9aa16`) y FlagTree-CPU; paquetes separados para macOS arm64 y Linux aarch64 (imagen Docker Harbor). Los pesos se distribuyen aparte.
- Rendimiento: 253,22 tok/s en M5 Pro y 42,09 tok/s en CIX P1 en el escenario medido; generacion de una secuencia a la vez, con decodificacion ordinaria por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B W4A8 (esta ficha) | 15B totales, 2,5B activos | 524.288 declarados | Apache-2.0 | Hugging Face, ModelScope (FlagRelease) |
| MiniCPM5-15B-A2.5B BF16 | 15B totales, 2,5B activos | 524.288 declarados | Apache-2.0 | Ocho plataformas de chips de IA via FlagOS |
| llama.cpp Q4_0 (referencia de rendimiento) | no aplica (runtime) | no disponible | no disponible | Usado como linea base en la model card |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (MoE de borde de aproximadamente 15B) para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Solo texto: no hay soporte de vision ni de audio documentado.
- Idiomas limitados a chino e ingles; no se garantiza calidad en castellano.
- La guia de despliegue de esta version limita el contexto a 2.048 tokens, muy por debajo de los 524.288 declarados en el checkpoint.
- Generacion de una secuencia a la vez y decodificacion ordinaria por defecto, lo que limita el throughput en escenarios de servidor.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los resultados en CMO e IMO son autoevaluaciones o cifras publicadas por el fabricante, no verificadas de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero la model card no detalla sesgos conocidos ni restricciones adicionales.
- La cuantizacion W4A8 puede degradar la precision respecto a la version BF16; el checkpoint declara A8 simetrico mientras los kernels KleidiAI usan A8 asimetrico, una discrepancia a tener en cuenta en produccion.
- El modelo requiere mantener el directorio completo (configuracion, tokenizer, chat template, codigo y shards) para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-W4A8-arm-FlagOS
- ModelScope (portal FlagRelease): no disponible como URL directa en la informacion proporcionada
- Repositorio de vLLM: no disponible en la informacion proporcionada
- FlagGems: no disponible en la informacion proporcionada
- Paper o blog de ModelBest sobre MiniCPM5: no disponible en la informacion proporcionada
