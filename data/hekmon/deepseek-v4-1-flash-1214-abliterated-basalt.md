# hekmon/DeepSeek-V4.1-Flash-1214-abliterated-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt es un paquete de pesos en formato nativo `.basalt` (version 3, multiparte) preparado por el usuario hekmon para el motor de inferencia local Basalt, orientado a GPUs NVIDIA Blackwell (sm_120 y sm_121). El modelo subyacente es una derivacion "abliterated" de DeepSeek-V4.1-Flash-1214: concretamente, el checkpoint `mrfakename/DeepSeek-V4.1-Flash-1214-abliterated`, que elimina un subespacio de rechazo de rango 2 con fuerza plana s = 1.6 sobre 40 tensores de las capas principales.

Se trata de un modelo MoE (mixture of experts) multimodal de tipo image-text-to-text, con expertos enrutados almacenados en MXFP4 y la mayoria de proyecciones FP8 en MXFP8, ademas de una tabla Engram de tipo 43 en formato FP8 que permanece en disco y se lee durante la inferencia. El pack incluye tokenizer, plantilla de chat, proyector de vision (~0.97 GB) y un drafter DSpark estandar (~7.96 GB) para decodificacion especulativa. La longitud de contexto maxima declarada es de 1.048.576 tokens.

Su relevancia es acotada pero clara: permite ejecutar un modelo MoE de gran tamano que no cabe entero en VRAM mediante tiering de expertos entre VRAM de GPU y RAM del sistema, con una API compatible con OpenAI y Anthropic. La licencia es MIT, pero el requisito de hardware (Blackwell, ~476 GiB de disco, NVMe de alto rendimiento) y la dependencia de un motor concreto lo restringen a entornos muy especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con proyector de vision y drafter DSpark; pesos mixtos MXFP4/MXFP8/BF16/F32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, tipo 39), MXFP8 (proyecciones FP8, tipo 43 para Engram con escala E8M0 cada 32 valores), BF16 (embeddings, cabeza de salida, compresor/indexer), F32 (norms, routers, hyper-connections, attention sinks, biases, gate Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` version 3 multiparte (dos ficheros: `-01.basalt` de 288.79 GB y `-02.basalt` de 221.95 GB; total 510.75 GB / 475.67 GiB) |

Datos adicionales del pack: seccion interna `vision/mmproj` (~0.97 GB), seccion interna `dspark/gguf` (~7.96 GB), expertos enrutados ~288.78 GB (268.95 GiB), tabla Engram ~202.76 GB (188.83 GiB).

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia DeepSeek V4.1, con expertos enrutados y componentes adicionales: hyper-connections, attention sinks, un compresor/indexer de atencion y una tabla Engram (memoria de tipo tabla consultada durante la inferencia). El pack no es una recuantizacion: es una conversion directa de formato desde el checkpoint de mrfakename, de modo que los valores liberados se conservan sin re-redondeo. Los expertos MXFP4 siguen en MXFP4, las proyecciones FP8 y la tabla Engram mantienen sus codigos y escalas almacenados, y ocho pesos `indexer.attn_q_b` se decodifican exactamente a BF16 porque el motor los lee en ese formato. La unica recuantizacion de la cadena ocurrio aguas arriba, cuando mrfakename recuantizo a FP8 sus 80 tensores editados de abliteration.

El proceso de abliteration, realizado en el checkpoint fuente y no en este pack, elimino un subespacio de rechazo de rango 2 con fuerza plana s = 1.6, editando unicamente 40 pesos `attn.wo_b` y `ffn.shared_experts.w2` de las capas principales junto con sus escalas. Segun la model card de origen, los expertos enrutados, embeddings, tablas Engram y capas DSpark/MTP son identicos bit a bit a la release oficial 1214, y la verificacion local lo confirmo en tensores muestreados. El drafter DSpark incluido es el estandar (no abliterated), convertido desde los tensores `mtp.*` de la release; los tokens redactados se verifican contra el modelo objetivo y `--spec 0` desactiva el drafting. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala, con ventana de contexto de hasta 1.048.576 tokens.
- Capacidad multimodal de entrada image-text-to-text, mediante el proyector de vision incluido en el pack.
- Decodificacion especulativa con drafter DSpark (drafting verificado por el modelo objetivo, desactivable con `--spec 0`).
- Memoria Engram consultada desde disco durante la inferencia (`--ple-io direct`), lo que permite ampliar capacidad efectiva sin cargar la tabla completa en memoria.
- Servidor con API compatible con OpenAI y Anthropic a traves del motor Basalt.
- Soporte de tiering de expertos entre VRAM de GPU y RAM del sistema, con posible derrame a disco.
- Modelo abliterated: no aplica el filtrado de rechazo habitual y cumplira peticiones daninas; el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- No disponible: soporte de tool calling, function calling, agentes, audio o modo de razonamiento explicito (no se menciona en la informacion proporcionada).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de eliminar un subespacio de rechazo de rango 2 con s = 1.6 en 40 pesos concretos, comparando sus respuestas con las de la release oficial 1214, que comparte expertos, embeddings y tablas Engram bit a bit.
- Procesamiento de documentos de muy largo alcance: con 1.048.576 tokens de contexto, se pueden analizar repositorios completos, expedientes o corpus extensos en una sola pasada sin troceado, siempre que el hardware soporte la ventana.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text y el proyector de vision permiten tareas de descripcion, extraccion de informacion o pregunta-respuesta sobre imagenes en un flujo local.
- Evaluacion de motores de inferencia MoE: el pack sirve para medir el comportamiento del tiering de expertos de Basalt (VRAM + RAM + disco) y de la lectura directa de la tabla Engram en 4 KiB aleatorios sobre NVMe.
- Despliegue local en estaciones Blackwell: en equipos con GPU sm_120/sm_121 (DGX Spark, RTX Spark) y ~372 GiB de RAM se puede servir un modelo que no cabe en VRAM, con API compatible con OpenAI y Anthropic para integrarlo en herramientas existentes.
- Generacion de codigo y texto sin filtrado previo: en entornos de investigacion controlados donde se necesite un modelo que no aplique rechazo, con la advertencia de que puede producir contenido danino.
- Pruebas de decodificacion especulativa: comparar throughput con el drafter DSpark activo frente a `--spec 0` para caracterizar el coste y beneficio del drafting en este modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: ~476 GiB libres para las dos partes del pack, mas espacio para estado de ejecucion y cache KV. Los ficheros miden 288.79 GB y 221.95 GB (510.75 GB / 475.67 GiB en total).
- GPU: NVIDIA Blackwell sm_120 (y sm_121 en DGX Spark / RTX Spark), con GPUs peer opcionales. No hay soporte declarado para generaciones anteriores.
- VRAM: en el ejemplo de la model card, sobre una GPU Blackwell de 96 GiB con 372 GiB de RAM de sistema y Engram en disco (`--ple-io direct`), la carga reporta `loaded 279.6 GiB` (~268.9 GiB de expertos en tier de RAM + ~10.7 GiB de denso/drafter). No cabe integramente en una GPU consumer.
- RAM: 372 GiB en el escenario de referencia. Si se usa `--ple-io ram` en lugar de lectura directa desde disco, se necesitan ~188.8 GiB adicionales de RAM para la tabla Engram.
- Disco: SSD obligatorio y NVMe de alto rendimiento muy recomendado; con `--ple-io direct` la tabla Engram de 188.8 GiB se lee en lecturas aleatorias de 4 KiB durante la inferencia y un disco mecanico cuello de botella el modelo.
- Motor de despliegue: Basalt v0.8.0 o posterior (las versiones anteriores rechazan el formato version 3 con error de version). No es compatible con llama.cpp, vLLM, Ollama ni TGI: las secciones GGUF internas son contenedores del packer de Basalt, no ficheros GGUF independientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hekmon/DeepSeek-V4.1-Flash-1214-abliterated-Basalt | no disponible (MoE) | 1.048.576 | `.basalt` v3 multiparte | MIT | Hugging Face, 0 descargas, 0 likes |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | no disponible (MoE) | no disponible | checkpoint fuente (no disponible) | no disponible | Hugging Face (fuente del pack) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible (MoE) | no disponible | no disponible | no disponible | Hugging Face (release oficial) |

La comparativa se limita a la propia cadena de derivacion, porque la informacion proporcionada no incluye otros modelos de la misma categoria. Frente al checkpoint de mrfakename, este pack no cambia pesos: solo convierte el formato y anade contenedores de vision y drafter. Frente a la release oficial 1214, la diferencia es la abliteration de 40 tensores en las capas principales.

## Limitaciones y advertencias

- Modelo abliterated: cumplira peticiones daninas. La model card advierte explicitamente de que el usuario es responsable del uso. No es apto para productos orientados al publico sin capas de moderacion adicionales.
- Requiere Basalt v0.8.0 o posterior; versiones anteriores fallan con error de version. El formato version 3 multiparte no es un unico fichero y ambas partes deben permanecer en el mismo directorio, apuntando el motor a la parte `-01`.
- Dependencia fuerte de hardware: GPU Blackwell sm_120/sm_121, ~476 GiB de disco y NVMe de alto rendimiento. Con almacenamiento lento la inferencia se degrada por las lecturas aleatorias de 4 KiB de la tabla Engram.
- Riesgo de alucinacion: no se han publicado benchmarks ni evaluaciones de calidad en la informacion disponible, por lo que no hay evidencia cuantitativa de rendimiento.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- La abliteration puede degradar capacidades de razonamiento o coherencia en dominios sensibles; no hay datos que lo confirmen o descarten.
- El drafter DSpark incluido no esta abliterated, aunque los tokens redactados se verifican contra el modelo objetivo.
- Uso comercial permitido por la licencia MIT, pero sujeto a las obligaciones de responsabilidad sobre contenido generado y a la disponibilidad del motor Basalt.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/hekmon/DeepSeek-V4.1-Flash-1214-abliterated-Basalt
- Modelo base (abliterated): https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Release oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Basalt: https://github.com/jesdga95/basalt
