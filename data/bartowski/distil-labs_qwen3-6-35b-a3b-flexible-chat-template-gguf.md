# bartowski/distil-labs_Qwen3.6-35B-A3B-flexible-chat-template-GGUF

## Resumen

Distil-labs_Qwen3.6-35B-A3B-flexible-chat-template es una variante del modelo Qwen3.6-35B-A3B de Alibaba, publicada por distil-labs con una modificacion en la plantilla de chat: permite renderizar mensajes de sistema que aparecen despues del primer mensaje de la conversacion. El proposito declarado es el ajuste fino (fine-tuning) de modelos estudiantes sobre conversaciones de agentes en las que se insertan mensajes de sistema a mitad del dialogo, un escenario habitual en pipelines agente que inyectan instrucciones dinamicamente.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.505.251.456 parametros totales, de los cuales aproximadamente 3.000 millones estan activos por token (de ahi la designacion A3B). Es multimodal: acepta texto e imagen como entrada, con soporte de decodificacion especulativa mediante MTP (multi-token prediction).

Esta ficha documenta la version cuantizada en GGUF publicada por bartowski, generada con llama.cpp b12843 e imatrix, con licencia Apache 2.0. Es relevante para desarrolladores que necesitan desplegar el modelo en hardware de consumo o en entornos con llama.cpp, Ollama o interfaces compatibles con endpoints, manteniendo el comportamiento de plantilla flexible para experimentos de destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 35.505.251.456 (36B segun model card) |
| Parametros activos | ~3B (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M y siguientes variantes Q de la familia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Incorpora capacidad multimodal de entrada texto-imagen, que en GGUF requiere un archivo mmproj adicional para procesar imagenes. Soporta decodificacion especulativa mediante MTP, lo que permite acelerar la generacion en llama.cpp y otros runtimes compatibles.

La variante de distil-labs modifica exclusivamente la plantilla de chat para admitir mensajes de sistema intercalados despues del primer turno, con el objetivo de entrenar modelos estudiantes sobre trayectorias de agentes que inyectan instrucciones de sistema en mitad de la conversacion. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion de bartowski se genero con llama.cpp b12843 usando una matriz de importancia (imatrix) para preservar los pesos mas sensibles.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla compatible con el formato ChatML de Qwen.
- Entrada multimodal de imagen junto con texto (requiere archivo mmproj en el despliegue GGUF).
- Razonamiento con modo thinking, invocado mediante etiquetas think en la plantilla.
- Tool calling y function calling con formato XML estructurado (bloques tool_call y function).
- Soporte de agentes y razonamiento multi-paso, incluida la insercion de mensajes de sistema a mitad de conversacion.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ajuste fino de modelos estudiantes sobre conversaciones de agentes (uso previsto por el autor).

## Casos de uso

- Destilacion de modelos estudiantes para agentes: el modelo sirve como profesor para generar trayectorias con mensajes de sistema intercalados, que luego se usan para entrenar modelos mas pequenos en tareas de agente con instrucciones dinamicas.
- Agentes con instrucciones dinamicas: en pipelines donde se inyectan nuevas directrices de sistema a mitad de la conversacion (por ejemplo, cambios de politica o de herramientas disponibles), la plantilla flexible evita tener que reconstruir todo el historial.
- Automatizacion de atencion al cliente con tool calling: el modelo puede invocar funciones (consultas de pedidos, precios, estado) mediante el formato XML documentado y mantener conversaciones multi-turno.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, formularios o graficos y combinarla con texto en un mismo turno.
- Asistente de codigo en local: con cuantizaciones Q4_K_M (22,80 GB) o Q5_K_M (27,46 GB) se puede desplegar en estaciones de trabajo con GPU de consumo y usarlo para generacion y revision de codigo.
- Experimentacion e investigacion en MoE multimodal: la disponibilidad de pesos GGUF con imatrix y decodificacion especulativa facilita reproducir experimentos en hardware modesto sin depender de infraestructura de datacenter.
- Evaluacion de plantillas de chat flexibles: util para comparar el comportamiento del modelo con y sin mensajes de sistema intercalados antes de adoptar la variante en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: bf16 ~71 GB; Q8_0 ~37,8 GB; Q6_K_L ~32,8 GB; Q6_K ~31,2 GB; Q5_K_M ~27,5 GB; Q4_K_M ~22,8 GB; Q4_K_L ~24,6 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16 y Q8_0; RTX 4090 (24 GB) para Q4_K_M y Q4_K_L; RTX 3090 (24 GB) para Q4_K_M; GPUs con 32 GB o mas (A6000, RTX 5090 si aplica) para Q5 y Q6.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q4_K_L; las cuantizaciones Q6 y Q8 requieren 32 GB o mas.
- Opciones de despliegue: llama.cpp (version b12843 o superior), Ollama, interfaces compatibles con endpoints, y otros runtimes que acepten GGUF.
- Para entrada de imagen se necesita ademas el archivo mmproj correspondiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| distil-labs_Qwen3.6-35B-A3B-flexible-chat-template (esta ficha) | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen3.6-35B-A3B (base) | 35,5B | ~3B | no disponible | Apache 2.0 | safetensors, GGUF |
| Alternativas MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica diferencia funcional documentada frente al modelo base es la plantilla de chat flexible; el resto de caracteristicas (arquitectura, parametros, licencia) se heredan. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; se recomienda evaluar el modelo en el dominio concreto antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; el modo thinking no garantiza correccion factual.
- La longitud de contexto no esta disponible en la informacion, por lo que no se puede garantizar el comportamiento en conversaciones muy largas.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y chino es incierto.
- La plantilla de chat modificada puede no ser compatible con herramientas que asumen el formato estandar de Qwen; hay que verificar el renderizado antes de integrarla.
- La entrada de imagen requiere el archivo mmproj y un runtime que lo soporte; sin el, el modelo solo procesa texto.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del checkpoint base y de los pesos originales de Qwen.
- Las cuantizaciones Q4 y superiores pueden degradar ligeramente la calidad respecto a bf16, especialmente en tareas de razonamiento y tool calling.
- El modelo esta pensado por el autor para fine-tuning de estudiantes; su uso directo en produccion no ha sido validado por la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/distil-labs_Qwen3.6-35B-A3B-flexible-chat-template-GGUF
- Modelo base (distil-labs): https://huggingface.co/distil-labs/Qwen3.6-35B-A3B-flexible-chat-template
- Modelo original Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12843: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
