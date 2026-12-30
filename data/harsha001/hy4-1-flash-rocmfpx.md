# Harsha001/Hy4.1-flash-ROCmFPX

## Resumen

Hy4.1-flash-ROCmFPX es una cuantizacion del modelo Hy4.1-flash de Tencent, publicada por el usuario Harsha001 en Hugging Face. Se trata de una familia de pesos GGUF optimizada para equipos con GPU integradas AMD Strix Halo (Radeon 8060S) con 64, 96 o 128 GB de memoria, con el objetivo de ejecutar un modelo MoE de gran tamano (218.938.416.721 parametros en los metadatos del Hub, ~590.9 GB de repo) en hardware de consumo con memoria unificada.

El modelo base esta orientado a agentes de codigo, tool calling y razonamiento multi-paso. La cuantizacion incluye dos variantes: `IQ2_XXS_ROCMIQ` (para 64 y 96 GB, con 43.2 GB en memoria y una velocidad prevista de 28 tokens/s) y `Q4_0_STRIXFAST` (para 128 GB, 83.8 GB en memoria, 24 tokens/s previstos). Ambas emplean un esquema ROCmFPX/ROCMIQ con imatrix y mantienen la tabla de lookup Engram (~36 GB) en SSD, fuera de la RAM del sistema.

Es relevante porque demuestra que un modelo MoE de ~219B parametros puede ejecutarse con cuantizacion 2 bits y un esquema de offload especifico en una GPU integrada de 64-128 GB, manteniendo una divergencia KL de 0.207 frente al BF16 original en el build de 2 bits y 0.081 en el de 4 bits, medidos en chats agenticos held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags del repositorio; arquitectura transformer detallada no disponible |
| Parametros totales | 218.938.416.721 (~219B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 65.536 tokens en el build Q4_0_STRIXFAST (128 GB); 16.384 recomendado en IQ2_XXS_ROCMIQ (64/96 GB), ampliable a 65.536 en 96 GB |
| Tipos de cuantizacion | IQ2_XXS_ROCMIQ (2 bits), Q4_0_STRIXFAST (4 bits); capas de atencion y compartidas a 5 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un MoE segun los tags del repositorio, con 218.938.416.721 parametros totales. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO; esa informacion no esta disponible en la informacion proporcionada. El modelo ha sido actualizado por el autor el 27 de diciembre de 2026 desde Hy4-flash a Hy4.1-flash, manteniendo los nombres de fichero con el prefijo `Hy4-flash` por compatibilidad con scripts existentes.

La innovacion tecnica destacable esta en el esquema de cuantizacion ROCmFPX/ROCMIQ: un fork de llama.cpp (github.com/HV3002/ROCmFPX) con soporte Vulkan y ROCm/HIP que sustituye el offload a mmap por un modo `-lm dio -lzm on` (las instrucciones originales indican que `-lm mmap` puede provocar cuelgues del driver de GPU). La tabla de lookup Engram (~36 GB) permanece en SSD y solo se leen las filas necesarias por token, con lo que no computa contra la memoria del sistema. La receta de cuantizacion se aligero el 27 de diciembre: atencion y capas compartidas pasan de 8 a 5 y 6 bits, un ~25% mas rapido segun calculos del autor con una perdida pequena de calidad. Para el build de 2 bits se usa imatrix.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento con modo de pensamiento (etiquetas think) activable; el autor indica que el pensamiento puede consumir entre 33.000 y 49.000 tokens en una tarea de generacion de pagina HTML animada.
- Tool calling / function calling, con la etiqueta explicita `tool-calling` y ejemplo de configuracion `--jinja`.
- Modo agente con razonamiento multi-paso (`agentic`), con chats agenticos usados para la evaluacion de calidad.
- Generacion de codigo (el test del pelican genera HTML/CSS/JS autocontenido con animacion 2D).
- Solicitud de esfuerzo de razonamiento configurable mediante `--chat-template-kwargs '{"reasoning_effort":"no_think"}'`.
- Capacidades multilingues no documentadas (campo de idiomas no disponible).
- Solo texto: la model card indica explicitamente "Text only for now".

## Casos de uso

- Agentes de codigo en local sobre Strix Halo: el modelo soporta tool calling y razonamiento multi-paso, y con el build IQ2_XXS_ROCMIQ ocupa 43.2 GB, lo que permite ejecutarlo en un portatil o mini-PC con 64 GB de memoria unificada sin GPU dedicada.
- Generacion de paginas HTML/CSS/JS autocontenidas: la model card demuestra este flujo con el test del pelican, donde el modelo planifica y luego escribe codigo funcional en una sola respuesta; adecuado para prototipos de frontend generativos en local.
- Asistentes de terminal y automatizacion de shell: con `-c 8192` y `reasoning_effort=no_think` se obtienen respuestas rapidas sin el coste de los 30-50K tokens de pensamiento, util para autocompletar comandos o corregir errores en scripts.
- Automatizacion de tareas largas de analisis de repositorio: en equipos de 96 GB o 128 GB se puede activar un contexto de 65.536 tokens con pensamiento habilitado, apropiado para refactorizaciones y revisiones de varios ficheros.
- Despliegue en entornos con privacidad estricta: todo el modelo corre en local con llama-server; los datos y el codigo no salen de la maquina, lo que encaja en entornos donde no se puede usar un API externo.
- Evaluacion comparativa de cuantizaciones por desarrolladores e investigadores: el autor publica metricas de KL, acierto del top token y perplejidad para los builds de 2 y 4 bits frente al BF16, lo que permite decidir que cuantizacion usar segun la memoria disponible.
- Fines educativos y experimentacion con cuantizacion agresiva: el repositorio documenta la receta (5-6 bits en atencion, offload Engram a SSD), reutilizable como referencia para cuantizar otros modelos MoE.

## Benchmarks y rendimiento

Metricas de calidad frente al modelo BF16 original en chats agenticos held-out, solo tokens del asistente, medidas en CPU (KL menor es mejor):

| Build | Divergencia KL | Mismo top token | Perplejidad |
|---|---:|---:|---:|
| Referencia 8 bits (no subida) | 0.042 | 98.4% | 1.962 |
| Q4_0_STRIXFAST (128 GB) | 0.081 | 97.1% | 1.820 |
| Mismos expertos, receta antigua de 8 bits | 0.061 | 97.5% | 1.866 |
| IQ2_XXS_ROCMIQ (64 y 96 GB) | 0.207 | 94.1% | 1.787 |
| Mismos expertos, receta antigua de 8 bits | 0.185 | 93.8% | 1.836 |

Test de pagina web ("Generate a single self-contained HTML file with a 2D animation of a pelican riding a bicycle", pensamiento activado, hasta 120.000 tokens):

| Build | Tokens usados | Se detuvo solo | La pagina funciona |
|---|---:|---:|---:|
| Referencia 8 bits, intento 1 | 43.920 | si | si |
| Referencia 8 bits, intento 2 | 33.401 | si | si |
| IQ2_XXS_ROCMIQ, intento 1 | 48.764 | si | si, algo mas simple |
| IQ2_XXS_ROCMIQ, intento 2 | 33.210 | si | si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las velocidades previstas (28 tokens/s en IQ2_XXS_ROCMIQ y 24 tokens/s en Q4_0_STRIXFAST) estan calculadas a partir de tempos de kernel en una Radeon 8060S, no medidas con este modelo.

## Requisitos de hardware

- Memoria: 43.2 GB para IQ2_XXS_ROCMIQ (64 y 96 GB de RAM unificada) y 83.8 GB para Q4_0_STRIXFAST (128 GB). La tabla Engram (~36 GB) se queda en SSD y no cuenta contra la memoria; el contexto anade memoria adicional.
- GPU objetivo: AMD Strix Halo con Radeon 8060S. El fork ROCmFPX se compila con Vulkan (`-DGGML_VULKAN=ON`) o ROCm/HIP.
- Almacenamiento: NVMe rapido obligatorio, ya que las filas de Engram se leen de SSD por token.
- No hay informacion sobre ejecucion en A100, H100 o RTX 4090; el modelo base de ~219B parametros no cabe en GPUs de consumo de 24 GB.
- Despliegue: llama-server del fork ROCmFPX con `-ngl 99 -lm dio -lzm on -ot "per_layer_token_embd=CPU"` y contexto `-c 16384` (64 GB) o `-c 65536` (96/128 GB). En 64 GB se recomienda cerrar otras aplicaciones y dar el maximo de VRAM al modelo.
- Rendimiento esperado: 28 tokens/s (IQ2_XXS_ROCMIQ) y 24 tokens/s (Q4_0_STRIXFAST), valores calculados; la tercera iteracion de la receta es un ~25% mas rapida que la antigua segun el autor.
- El autor solicita a los usuarios que publiquen mediciones reales en la pestana Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-ROCmFPX (esta ficha) | 218.938.416.721 | hasta 65.536 (build de 128 GB) | IQ2_XXS_ROCMIQ, Q4_0_STRIXFAST | tencent-hy-license | Hub, 7.978 descargas |
| tencent/Hy4.1-flash (base) | 218.938.416.721 | no disponible | BF16 (original) | tencent-hy-license | Hub |
| Referencia 8 bits del autor | no disponible | no disponible | 8 bits (no subida) | tencent-hy-license | No disponible |

El autor indica que las cifras de KL de esta version no son comparables con las de la version anterior Hy4-flash porque cambiaron la referencia de evaluacion. No se dispone de otros modelos comparables de misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la model card indica "Text only for now", sin vision, audio ni otras modalidades.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue equivalente al de modelos con datos explicitos.
- Riesgo de alucinacion no cuantificado; las metricas publicadas miden solo la fidelidad respecto al BF16, no la correccion factual.
- El modo de pensamiento puede consumir 33.000-49.000 tokens en tareas complejas; con contexto de 16K hay que usar `no_think`, con la consiguiente perdida de calidad en razonamiento.
- La cuantizacion a 2 bits implica una divergencia KL de 0.207 y un 94.1% de mismo top token; el autor recomienda el build de 4 bits si se dispone de 128 GB.
- Uso de `-lm mmap` puede colgar el driver de GPU; hay que usar `-lm dio -lzm on`.
- La licencia es `tencent-hy-license` (no Apache ni MIT); las condiciones de uso comercial deben revisarse en el fichero LICENSE, no se detallan en la model card.
- El modelo depende de un fork no oficial de llama.cpp (ROCmFPX); el ecosistema de soporte y actualizaciones es reducido.
- El repositorio ocupa 590.9 GB, lo que exige almacenamiento abundante y descarga selectiva por subcarpeta.
- Las velocidades son estimaciones por tempos de kernel y no mediciones reales del modelo; el test del pelican se ejecuto en CPU, no en la Radeon 8060S.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio del fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Pestana Community / discusiones: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/discussions
- GIF comparativo intento 1: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/resolve/main/pelican/pelican-2bit-vs-8bit.gif
- GIF comparativo intento 2: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/resolve/main/pelican/pelican-2bit-try2-vs-8bit.gif
