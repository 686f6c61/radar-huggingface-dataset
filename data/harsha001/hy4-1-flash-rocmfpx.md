# Harsha001/Hy4.1-flash-ROCmFPX

## Resumen

Hy4.1-flash ROCmFPX es una distribucion cuantizada en GGUF del modelo Hy4.1-flash de Tencent, creada por el usuario Harsha001 y optimizada especificamente para maquinas AMD Strix Halo (Radeon 8060S) con 64, 96 o 128 GB de memoria unificada. El modelo base es un MoE de 218.938.416.721 parametros orientado a agentes de codigo y tool calling, y esta version aplica recetas de cuantizacion ROCmIQ y StrixFast con un fichero de pesos de tipo imatrix.

La relevancia de esta ficha reside en que permite ejecutar localmente un MoE de gran tamano en hardware de consumo AMD mediante una tabla Engram (en torno a 36 GB) que permanece en SSD y no consume RAM, y mediante una receta que reduce el consumo a 43,2 GB en la build de 2 bits o 83,8 GB en la build de 4 bits. El repo pesa 590,9 GB y contiene dos variantes principales: IQ2_XXS_ROCMIQ (para 64 y 96 GB) y Q4_0_STRIXFAST (para 128 GB). La fecha de actualizacion es el 27 de diciembre de 2026, momento en que se migro de Hy4-flash a Hy4.1-flash.

Es una ficha de interes para desarrolladores que quieran desplegar agentes de codigo con tool calling en equipos sin GPUs de datacenter, siempre que acepten las restricciones de licencia tencent-hy-license y el uso de un fork de llama.cpp denominado ROCmFPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun etiquetas del repo; detalles internos no disponibles |
| Parametros totales | 218.938.416.721 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 65.536 tokens en la build Q4_0_STRIXFAST (128 GB); entre 8.192 y 16.384 en la build IQ2_XXS_ROCMIQ (64 GB); 65.536 en 96 GB con thinking activado |
| Tipos de cuantizacion | IQ2_XXS_ROCMIQ (aprox. 2 bits), Q4_0_STRIXFAST (4 bits); capas de atencion y shared en 5 y 6 bits en la receta actualizada del 27 de diciembre |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF (multi-shard: 2 ficheros en IQ2_XXS_ROCMIQ, 3 ficheros en Q4_0_STRIXFAST) |

## Arquitectura y entrenamiento

El modelo base es Hy4.1-flash de Tencent, un MoE con 218.938.416.721 parametros totales segun los metadatos del Hub. La model card no detalla el numero de expertos, los parametros activos por token ni la composicion del dataset de entrenamiento; estos datos figuran como no disponibles. Si se documenta la existencia de una tabla Engram de gran tamano (unos 36 GB) que se mantiene en SSD y de la que solo se leen las filas necesarias por token, lo que permite que el modelo no consuma RAM para ese componente.

La cuantizacion es el principal trabajo tecnico de esta ficha. Se usa una importance matrix (imatrix) derivada de texto agentico y no se elimino ningun experto. La receta del 27 de diciembre rebajo las capas de atencion y shared de 8 a 5 y 6 bits, lo que segun el autor aumenta la velocidad en torno al 25 % con una ligera perdida de calidad. Las builds se ejecutan sobre ROCmFPX, un fork de llama.cpp con soporte Vulkan o ROCm/HIP, con parametros especificos como `-lm dio -lzm on` y `-ot "per_layer_token_embd=CPU"` para mover la tabla Engram a CPU/SSD.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation).
- Razonamiento agentico: la model card documenta un modo thinking que puede consumir entre 33.000 y 49.000 tokens en tareas de generacion de una pagina web animada; se puede desactivar con `reasoning_effort: no_think`.
- Tool calling y function calling (etiquetas `tool-calling` y `agentic` del repo).
- Generacion de codigo, en particular HTML/JavaScript autocontenido segun la prueba del pelican.
- Razonamiento multi-paso en un contexto amplio (hasta 65.536 tokens en la build de 4 bits).
- Multilenguaje: no disponible.
- Capacidades de vision o audio: la model card indica explicitamente "Text only for now", por lo que no estan soportadas.

## Casos de uso

- Agentes de codigo en local sobre Strix Halo: usar la build Q4_0_STRIXFAST en maquinas de 128 GB con `-c 65536` para tareas que requieran razonamiento largo (por ejemplo, generar aplicaciones web autocontenidas con planes detallados de decenas de miles de tokens) y tool calling heredado del modelo base.
- Atencion al cliente con tool calling en 64 GB: con la build IQ2_XXS_ROCMIQ a `-c 16384` y modo `no_think`, el modelo puede gestionar conversaciones multi-turno con invocacion de funciones sin superar los 43,2 GB de memoria.
- Generacion de codigo asistida en pipelines de CI/CD: el soporte de tool calling y el formato GGUF permiten integrar el modelo detras de `llama-server` con `--jinja` y plantillas de chat, ejecutando agentes que editan y validan codigo en entornos sin GPU de datacenter.
- Pruebas de agentica offline en un portatil o mini-PC con GPU integrada AMD Radeon 8060S: gracias al mapeo del Engram a SSD con `-ot "per_layer_token_embd=CPU"` y `-lm dio -lzm on`, el modelo puede ejecutarse en al menos 43,2 GB de memoria.
- Evaluacion de cuantizaciones en produccion: el autor publica metricas KL y perplejidad frente al BF16 original sobre chats agenticos, por lo que sirve como referencia para decidir entre 2 y 4 bits segun presupuesto de memoria.
- Generacion de prototipos interactivos (paginas HTML animadas, demos de tutoriales) donde el modelo puede razonar con thinking durante decenas de miles de tokens y producir un resultado autocontenido funcional.

## Benchmarks y rendimiento

| Build | KL divergence (menor es mejor) | Acierto top token | Perplejidad |
|---|---|---|---|
| 8-bit referencia (no subida) | 0.042 | 98.4% | 1.962 |
| Q4_0_STRIXFAST (128 GB) | 0.081 | 97.1% | 1.820 |
| Q4_0_STRIXFAST, receta 8 bits antigua | 0.061 | 97.5% | 1.866 |
| IQ2_XXS_ROCMIQ (64 y 96 GB) | 0.207 | 94.1% | 1.787 |
| IQ2_XXS_ROCMIQ, receta 8 bits antigua | 0.185 | 93.8% | 1.836 |

Prueba del pelican (HTML animado, thinking activado, hasta 120.000 tokens):

| Build | Tokens usados | Paro por si mismo | Pagina funcional |
|---|---|---|---|
| 8-bit referencia, intento 1 | 43.920 | si | si |
| 8-bit referencia, intento 2 | 33.401 | si | si |
| IQ2_XXS_ROCMIQ, intento 1 | 48.764 | si | si, algo mas simple |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 43,2 GB para IQ2_XXS_ROCMIQ (64 o 96 GB de sistema) y 83,8 GB para Q4_0_STRIXFAST (128 GB). El contexto consume memoria adicional.
- Almacenamiento: mucho, ya que el repo ocupa 590,9 GB; se recomienda NVMe rapido para leer la tabla Engram (aprox. 36 GB) bajo demanda.
- GPU objetivo: AMD Strix Halo con Radeon 8060S. La velocidad estimada por el autor es de 28 tokens por segundo en la build de 2 bits y 24 tokens por segundo en la de 4 bits (calculada a partir de temporizaciones de kernel, no medida aun en este modelo).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en ninguna de las dos builds.
- Opciones de despliegue: llama.cpp (fork ROCmFPX de HV3002) con Vulkan o ROCm/HIP, usando `llama-server` con `--jinja`, `--temp 0.9`, `--top-p 1.0` y `-ngl 99`; los flags obligatorios son `-lm dio -lzm on` (no usar `-lm mmap`, que puede colgar el driver). En 64 GB conviene `-c 8192` o `-c 16384`; en 96 GB, `-c 65536`; en 128 GB, `-c 65536`.
- Latencia y throughput: 28 tok/s (2 bits) y 24 tok/s (4 bits) segun estimacion del autor en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante |
|---|---|---|---|---|
| Harsha001/Hy4.1-flash-ROCmFPX (IQ2_XXS_ROCMIQ) | 218,9 B totales | 8.192-16.384 en 64 GB | tencent-hy-license | KL 0.207 frente a 8-bit de referencia |
| Harsha001/Hy4.1-flash-ROCmFPX (Q4_0_STRIXFAST) | 218,9 B totales | 65.536 | tencent-hy-license | KL 0.081 frente a 8-bit de referencia |
| tencent/Hy4.1-flash (BF16 original) | 218,9 B totales | no disponible | tencent-hy-license | referencia KL 0.042 (con la 8-bit) |
| Hy4-flash (version anterior del mismo repo) | 218,9 B totales | no disponible | tencent-hy-license | numeros no comparables segun el autor |

Otras alternativas del mismo tamano y categoria cuantizada para hardware AMD no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- La licencia es tencent-hy-license (other); no se detalla en la ficha si permite uso comercial, por lo que conviene revisar el fichero LICENSE antes de desplegar en produccion.
- El modelo es solo texto ("Text only for now"); no hay soporte de vision ni audio.
- El razonamiento thinking puede consumir decenas de miles de tokens (caso documentado: 48.764 tokens en una generacion), por lo que en 64 GB con contexto de 16K sera necesario usar `no_think`.
- Riesgo de alucinacion: no hay datos especificos; el autor advierte de que "un pelican raro no significa un modelo malo", ya que las cuantizaciones bajas pueden degradar la ejecucion manteniendo el plan.
- En la build de 2 bits, la KL se duplica respecto a la de 4 bits (0.207 vs 0.081) y el porcentaje de acierto de top token baja al 94,1 %.
- Uso obligatorio de un fork de llama.cpp (ROCmFPX); `-lm mmap` puede colgar el driver de la GPU y debe sustituirse por `-lm dio -lzm on`.
- La tabla Engram (36 GB) se lee desde SSD; un almacenamiento lento degradara la latencia.
- Los datos de velocidad (28 y 24 tok/s) son estimaciones del autor, no mediciones sobre este modelo.
- La model card avisa de que las build de 4 bits no han realizado la prueba del pelican, solo la de 2 bits.
- El idioma de salida no esta documentado en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio ROCmFPX (fork de llama.cpp): https://github.com/HV3002/ROCmFPX
- Foro de discusion del repo: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/discussions
- Licencia: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/resolve/main/LICENSE
- GIF de prueba: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/resolve/main/pelican/pelican-2bit-vs-8bit.gif
