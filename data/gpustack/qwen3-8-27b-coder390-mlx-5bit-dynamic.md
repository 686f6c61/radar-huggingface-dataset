# gpustack/Qwen3.8-27B-Coder390-MLX-5bit-dynamic

## Resumen

`gpustack/Qwen3.8-27B-Coder390-MLX-5bit-dynamic` es una cuantizacion dinamica de 5 bits, calibrada con AWQ, del modelo multimodal `nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2`, publicada por el equipo de GPUStack. El checkpoint esta empaquetado de forma nativa para MLX, el framework de Apple, y esta pensado para ejecutarse en Apple Silicon mediante Genie, el motor de inferencia de un solo binario del mismo autor. El modelo base pertenece a la familia Qwen 3.8 (arquitectura `qwen3_5`), con 27.356.728.560 parametros totales y capacidad image-text-to-text.

El objetivo de esta publicacion no es ofrecer un modelo nuevo, sino hacer viable en hardware de consumo Apple un modelo de ~27B con torre de vision completa en BF16. Para ello se aplica cuantizacion mixta por modulo: 8 bits en embeddings, `lm_head`, proyecciones de atencion y compuertas GDN; 6 bits en ciertas proyecciones de salida y en las capas MLP primera y ultima; 5 bits en el interior de las MLP y en las proyecciones `in_proj_qkv`/`in_proj_z`; y BF16 sin tocar en el codificador visual y en todos los pesos de normalizacion. El resultado son aproximadamente 19,80 GiB de pesos repartidos en 4 shards, frente a los 44,5 GB del repositorio completo (que incluye el drafter especulativo).

La relevancia actual es doble: por un lado, demuestra una receta de cuantizacion mixta con calibracion AWQ offline (256 muestras, `seq_len = 1024`, `group_size = 64`) sin operaciones extra en tiempo de ejecucion; por otro, incluye un borrador especulativo `DFlash2-FP8` empaquetado en `speculator/`, lo que permite decodificacion especulativa automatica en Genie. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `qwen3_5` con capas GDN (`linear_attn`) y atencion completa (`self_attn`) |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine `group_size = 64` con precision mixta: Q8G64, Q6G64, Q5G64 y BF16; calibracion AWQ offline |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, ~19,80 GiB; drafter `DFlash2-FP8` en `speculator/` |

## Arquitectura y entrenamiento

El modelo base combina atencion clasica (`self_attn.{q,k,v,o}_proj`) con capas de atencion lineal del tipo GDN (`linear_attn.in_proj_a/b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que sugiere una arquitectura hibrida orientada a eficiencia en contextos largos. Incluye una torre de vision (`model.visual.*`) que se ha preservado integramente en BF16 durante la cuantizacion, de ahi su pipeline `image-text-to-text`. El nombre del modelo base sugiere un entrenamiento por SFT seguido de RLOO (RL con estimador de ventaja leave-one-out) y el uso de MTP (multi-token prediction) y DFlash2 como mecanismo de decodificacion especulativa.

La cuantizacion aplicada por GPUStack usa calibracion AWQ offline sobre 256 muestras de `bartowski-v3` con `seq_len = 1024`, calibrando 128 de 128 grupos RMSNorm, y pliega las escalas en los pesos para no anadir operaciones en runtime. La asignacion de precision es deliberada: se mantienen en 8 bits los modulos mas sensibles (embeddings, `lm_head`, proyecciones de atencion y compuertas GDN), en 6 bits las proyecciones de salida de atencion lineal y las MLP de las capas 0 y 63, y en 5 bits el resto de MLP internas y las proyecciones `in_proj_qkv`/`in_proj_z`. Los 686 tensores correspondientes a la torre visual, RMSNorm, `A_log`, `dt_bias` y `conv1d.weight` se conservan en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" eficiente (el nombre del modelo base incluye `EfficientThink`).
- Generacion y razonamiento sobre codigo (`Coder390` en el nombre).
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`, torre visual en BF16).
- Decodificacion especulativa integrada mediante el drafter `DFlash2-FP8` incluido en `speculator/`.
- Inferencia nativa en Apple Silicon a traves de MLX y del motor Genie.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local en un Mac Apple Silicon: el modelo puede generar y razonar sobre codigo en Python y otros lenguajes desde la CLI de Genie (`genie generate`) o mediante el servidor local (`genie serve`), sin depender de la nube.
- Analisis de capturas de pantalla y diagramas: al conservar la torre visual en BF16, el modelo puede recibir imagenes junto con texto, lo que resulta util para explicar diagramas de arquitectura, revisar interfaces o transcribir codigo desde capturas.
- Prototipado de agentes de codigo en estaciones de trabajo macOS: Genie expone un endpoint local que se puede consumir desde scripts o IDEs, y el drafter especulativo reduce la latencia en generacion larga.
- Revision de codigo en pipelines locales de CI: el modelo puede integrarse como paso de pre-commit o de revision automatica en un Mac de desarrollo, aprovechando el contexto conversacional para explicar los cambios propuestos.
- Experimentacion en investigacion de cuantizacion: el checkpoint sirve como referencia reproducible de una receta AWQ mixta (Q8/Q6/Q5/BF16) sobre un transformer hibrido con vision, util para comparar calidad frente al modelo original en BF16.
- Educacion y demos offline: al ejecutarse en un solo equipo sin conexion, es adecuado para talleres o demos donde se quiere mostrar un modelo multimodal de ~27B en hardware de consumo.
- Evaluacion de decodificacion especulativa: el drafter `DFlash2-FP8` empaquetado permite medir ganancias de throughput frente a decodificacion autoregresiva clasica en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos cuantizados: ~19,80 GiB en 4 shards safetensors, mas el drafter `DFlash2-FP8` en `speculator/` (tamano del repo completo: 44,5 GB).
- Hardware objetivo: Apple Silicon (macOS 14.0+ compatible, macOS 26.0+ recomendado). No esta pensado para GPU NVIDIA ni CUDA.
- Memoria unificada: se necesita espacio para los ~19,80 GiB de pesos mas el contexto y el drafter; un Mac con 32 GB de memoria unificada es el minimo razonable, y 64 GB o mas deja margen para contextos largos y vision.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables, el formato es MLX y no se puede cargar en vLLM, TGI ni llama.cpp en su forma actual.
- Opciones de despliegue: Genie (recomendado, `npm install -g --ignore-scripts @gpustack/genie`), con modos `serve`, `start`, `ps`, `logs`, `stop` y `generate`. Tambien se puede usar directamente con MLX / mlx-vlm.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con el drafter `DFlash2-FP8` esta pensada para reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| gpustack/Qwen3.8-27B-Coder390-MLX-5bit-dynamic | ~27,36B | no disponible | MLX safetensors, Apple Silicon | Apache-2.0 | Cuantizacion mixta 5/6/8 bits + BF16 en vision; drafter incluido |
| nerkyor/Qwen3.8-27B-Coder390-EfficientThink-... (modelo base) | ~27,36B | no disponible | safetensors BF16 | Apache-2.0 | Version sin cuantizar; mayor calidad pero mucho mas pesada |
| Otros modelos de ~27B en MLX (p. ej. variantes Qwen de 27-32B) | variable | variable | MLX | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5 bits en el interior de las MLP puede degradar ligeramente la calidad frente al modelo base en BF16; no se aportan metricas de la perdida.
- El modelo base tiene un nombre compuesto que sugiere un entrenamiento muy especifico (SFT + RLOO + MTP + DFlash2); no hay informacion publica sobre su dataset, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos generativos; especialmente relevante en tareas de codigo y en descripciones de imagenes.
- Idiomas soportados no documentados: no se garantiza un rendimiento uniforme fuera del ingles y el chino, idiomas habituales en la familia Qwen.
- Longitud de contexto no documentada: conviene verificar experimentalmente el limite real antes de usarlo en produccion con documentos largos.
- Dependencia de Apple Silicon y de MLX: no es desplegable en CUDA, vLLM, TGI o llama.cpp en su formato actual, lo que limita su uso en infraestructura de servidores tradicional.
- El motor Genie requiere Node.js 18+ y macOS 14.0+ (recomendado 26.0+); la instalacion con `--ignore-scripts` es la indicada por el autor.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion al modelo original.
- El repositorio pesa 44,5 GB aunque los pesos cuantizados sean ~19,80 GiB, por lo que la descarga requiere espacio en disco considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpustack/Qwen3.8-27B-Coder390-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Repositorio de Genie: https://github.com/gpustack/genie
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
