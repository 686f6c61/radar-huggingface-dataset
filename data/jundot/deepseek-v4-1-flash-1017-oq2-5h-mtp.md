# Jundot/DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp es una cuantizacion mixta de precision del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Jundot dentro del ecosistema oMLX. El modelo base es un mixto de expertos (MoE) multimodal de tipo vision-lenguaje desarrollado por DeepSeek, con 552B parametros en el backbone de lenguaje, 197B adicionales en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14B, lo que suma 763.205B pesos logicos en el checkpoint cuantizado.

La aportacion principal de esta ficha es el formato oQh, una variante de cuantizacion que aplica una transformada de Hadamard a los pesos de los expertos antes de cuantizarlos. Segun el autor, esto reduce la divergencia KL respecto al checkpoint original en torno a un tercio en los niveles oQ2 y oQ2.5, manteniendo el mismo tamano de fichero que el formato oQe equivalente. El checkpoint completo ocupa 342.4 GB y promedia 3.590 bits por peso.

Es relevante porque demuestra que es posible comprimir un MoE multimodal de gran escala hasta unos 3 bits por peso efectivos sin renunciar al encoder de vision, al cabezal MTP ni a las tablas Engram, y ejecutarlo en el stack MLX de Apple. Requiere oMLX 0.8.0 o superior con soporte de oQh, por lo que no es cargable en versiones anteriores ni en motores MLX genericos que no implementen este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-lenguaje con tablas Engram y cabezal MTP |
| Parametros totales | 763.205B pesos logicos en el checkpoint (552B backbone de lenguaje + 197B Engram + 14B MTP + 0.485B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 3-bit y 2-bit con escala por fila, affine 4-bit grupo 32, affine 8-bit grupo 64, MXFP4 y MXFP8 grupo 32 (formatos origen), BF16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |
| Bits efectivos por peso | 3.049 en el backbone de lenguaje, 3.590 en el checkpoint completo |
| Tamano del repositorio | 342.4 GB (318.927 GiB) |
| Requisito de runtime | oMLX 0.8.0 o superior con soporte oQh |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con un backbone de lenguaje de 551.566B pesos logicos, un encoder de vision de 0.485B y un cabezal de prediccion multi-token (MTP) de 14.225B. Ademas incorpora tablas Engram de n-gramas con 196.929B pesos logicos, que actuan como memoria asociativa externa al transformer. La cuantizacion preserva los cuatro componentes: lenguaje, Engram, vision y MTP.

La distribucion de bits es selectiva. El 64.7% de los pesos logicos (493.753B) se almacena en oQh 3-bit con escala por fila a 3.00 bits efectivos; el 25.8% (196.614B, las tablas Engram) en affine 4-bit con grupo 32 a 5.00 bits; el 5.9% (45.298B) en oQh 2-bit a 2.00 bits. Las proyecciones de atencion y los expertos compartidos se mantienen en affine 8-bit con grupo 64, y el embedding de tokens, el cabezal de salida, el router y la proyeccion de salida de atencion wo_a permanecen en BF16. El encoder de vision se conserva integro en BF16 y el cabezal MTP mantiene los formatos FP4 y FP8 del modelo original.

La innovacion tecnica del formato oQh es la rotacion de Hadamard aplicada a los pesos de los expertos antes de la cuantizacion. Al rotar los pesos, el rango dinamico se reduce y hacen falta menos escalas, liberando espacio que se reinvierte en codigos mas anchos para los tensores enrutados mas sensibles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es una actualizacion de DeepSeek-V4.1-Flash con mejoras declaradas en razonamiento, codigo, tareas agenticas y vision.
- Procesamiento de imagen y texto: pipeline image-text-to-text, con encoder de vision en BF16.
- Generacion de codigo: el autor incluye conjuntos de evaluacion de codigo (fuente Python) en su analisis de divergencia KL.
- Capacidades multilingues: las pruebas de calidad del autor usan FLORES+ y Aya con prompts en 7 idiomas, aunque no se detalla la lista de idiomas soportados.
- Prediccion multi-token (MTP): el cabezal MTP permite decodificacion especulativa y generacion de varios tokens por paso.
- Memoria Engram: tablas de n-gramas que amplian el conocimiento asociativo sin aumentar el coste de atencion.
- Tool calling y agentes: el modelo base declara mejoras en tareas agenticas; no se detalla el mecanismo concreto en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento y analisis documental en local: el modelo puede procesar documentos largos y tareas de razonamiento multi-paso en hardware Apple Silicon con el stack MLX, sin depender de APIs externas, gracias a la licencia MIT y al formato abierto.
- Asistencia de codigo en el editor: con soporte de generacion de codigo y decodificacion especulativa via MTP, se puede integrar como servidor local en flujos de autocompletado y refactorizacion sobre Python y otros lenguajes.
- Procesamiento de imagenes y texto combinados: al conservar el encoder de vision en BF16, es adecuado para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta a preguntas visuales.
- Investigacion sobre cuantizacion: sirve como banco de pruebas para estudiar el impacto de la rotacion de Hadamard y la asignacion mixta de bits en la calidad de un MoE de gran escala, comparando KL frente al checkpoint original.
- Despliegue en estaciones de trabajo con memoria unificada: con 318.927 GiB de checkpoint, encaja en equipos Apple con memoria unificada muy alta (Mac Studio o Mac Pro con configuraciones maximas), para prototipos y evaluacion interna.
- Evaluacion multilingue: las tablas Engram y el backbone permiten probar tareas de traduccion y generacion en varios idiomas, usando FLORES+ y Aya como referencia de calidad.
- Fine-tuning y experimentacion con adaptadores: al estar en safetensors y licencia MIT, se puede usar como base para experimentos de ajuste sobre el backbone de lenguaje, aunque el formato oQh limita las herramientas compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica divergencia KL respecto al checkpoint original, que mide fidelidad de cuantizacion, no capacidad del modelo.

| Nivel | Tamano | KL FLORES+ (oQe -> oQh) | KL Aya (oQe -> oQh) | KL codigo (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 284.0 GiB | 0.59 -> 0.40 (-32%) | 0.20 -> 0.14 (-31%) | 0.16 -> 0.11 (-32%) |
| oQ2.5 | 311.4 GiB | 0.43 -> 0.28 (-34%) | 0.14 -> 0.084 (-38%) | 0.11 -> 0.068 (-38%) |
| oQ3 | 347.3 GiB | 0.26 -> 0.23 (-9%) | 0.060 -> 0.051 (-15%) | 0.056 -> 0.047 (-16%) |

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint completo ocupa 318.927 GiB; se necesita un equipo con al menos esa capacidad mas margen para el contexto y las activaciones.
- GPU recomendadas: no es un checkpoint pensado para CUDA; requiere el runtime oMLX sobre Apple Silicon. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido habitual; solo en configuraciones Apple de memoria unificada muy alta (Mac Studio o Mac Pro con el maximo de memoria).
- Opciones de despliegue: exclusivamente oMLX 0.8.0 o superior con soporte oQh. No es cargable en versiones anteriores de oMLX ni, segun la model card, en otros motores MLX que no implementen el formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp | 763.205B logicos (552B lenguaje + 197B Engram + 14B MTP) | no disponible | safetensors MLX oQh | MIT | Hugging Face, requiere oMLX 0.8.0+ |
| DeepSeek-V4.1-Flash-1017 (original) | 552B lenguaje + 197B Engram + 14B MTP | no disponible | safetensors, FP4/FP8 | MIT | Hugging Face |
| Variante oQe oQ2.5 del mismo modelo base | mismos pesos logicos | no disponible | safetensors MLX estandar | MIT | Hugging Face, compatible con cualquier motor MLX que soporte el modelo |

## Limitaciones y advertencias

- Requiere oMLX 0.8.0 o superior con soporte oQh; las versiones anteriores no pueden cargar el checkpoint y otros motores MLX genericos tampoco.
- El autor marca este checkpoint como legacy (oQh v1) y anuncia una migracion al formato oQh trellis (oQh v2), por lo que puede quedar obsoleto.
- La cuantizacion a 3 bits efectivos introduce divergencia respecto al modelo original; la KL es menor que en oQe, pero no es cero, y el impacto en tareas concretas no esta medido con benchmarks.
- El tamano de 318.927 GiB limita el despliegue a equipos con memoria unificada muy alta; no es viable en GPU de consumo convencionales.
- No se detalla la lista de idiomas soportados ni el contexto maximo, lo que dificulta planificar despliegues multilingues o con ventanas largas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje de gran escala.
- Sesgos conocidos: no documentados en la model card.
- Licencia MIT: permite uso comercial, pero conviene revisar el fichero LICENSE y la licencia del modelo base antes de distribuirlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
