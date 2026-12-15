# JoaoZaokk/Realtime1-Mini-Thinker-Abliterated-W4A16

## Resumen
Realtime1-Mini-Thinker-Abliterated-W4A16 es una derivacion comunitaria cuantizada del modelo Fish Audio Realtime1-Mini-Thinker, un modelo de lenguaje audio-texto de arquitectura MoE disenado para agentes de voz en tiempo real. Lo publica el usuario JoaoZaokk aplicando una cuantizacion mixta W4A16/W8A16/BF16 sobre el modelo base de 35.000 millones de parametros totales con 3.000 millones activos, junto con una ablacion ortogonal de rango 2 orientada a eliminar direcciones de rechazo de politica y persona.

El resultado ocupa 20,39 GB en safetensors y esta dimensionado para caber en una unica GPU de 24 GB (RTX 3090, 4090 o 5090) con kernels Triton fusionados de decodificacion W4A16/W8A16. El modelo conserva el encoder de audio causal de 32 capas en BF16 sin perdida, mientras que los expertos enrutados del MoE se cuantizan a INT4 simetrico y las capas de atencion, el experto compartido y el LM head a INT8 por fila.

Su relevancia radica en ofrecer inferencia de un modelo de voz de gran escala en hardware de consumo, con soporte de entrada de audio directa a 16 kHz sin ASR intermedio, modo de razonamiento opcional y una variante experimental de runtime llamada Cassandra-Omni. Es un trabajo experimental, no oficial, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con encoder de audio causal de 32 capas (Speech-In) y cabeza MTP eliminada en la cuantizacion |
| Parametros totales | 19.471.493.760 (metadatos del Hub); la model card declara 35B totales / 3B activos |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta W4A16/W8A16/BF16: INT4 simetrico group_size=128 en expertos enrutados, INT8 por fila en atencion/linear-attn/experto compartido/embed/LM head, BF16 en encoder de audio, LayerNorms y routers |
| Idiomas soportados | en, zh, pt |
| Licencia | fish-audio-community-license-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base es un MoE de tipo transformer con atencion lineal en parte de las capas, un experto compartido y un encoder de audio causal de 32 capas que procesa audio de entrada a 16 kHz directamente como Speech-In. La model card indica 35B parametros totales y 3B activos, aunque los metadatos del Hub reportan 19.471.493.760 parametros de pesos completos; esta discrepancia no se aclara en la informacion disponible. El modelo base incluye una cabeza de prediccion multi-token (MTP) que en esta derivacion se elimina durante la cuantizacion.

La cuantizacion se realizo con el esquema `fish_omni_w4a16_mixed_v1`: 80 tensores de expertos enrutados (`gate_up_proj`, `down_proj`) a INT4 simetrico con group_size=128 (16,61 GB, error L2 relativo medio 0,1200), 312 tensores de atencion, atencion lineal, experto compartido, embeddings y LM head a INT8 por fila (2,45 GB, error 0,0119) y 826 tensores del encoder de audio, LayerNorms y routers en BF16 sin perdida (1,34 GB). El total es de 1.218 tensores y 20,39 GB. La decodificacion de token unico usa kernels GEMV fusionados en Triton en Linux con CUDA, con fallback automatico a PyTorch (`torch.bmm` / `F.linear`) en Windows o sin Triton.

Sobre el modelo base se aplico una ablacion ortogonal de rango 2 en BF16 antes de cuantizar, dirigida a los subespacios de rechazo de politica (capa 27, separacion de Fisher 2,9837) y de persona (capa 16, separacion de Fisher 2,7678, similitud coseno 0,2133). Se modificaron 84 tensores en las capas 10 a 37 con alpha1_policy=1,05 y alpha2_persona=1,0, dejando intactos el encoder de audio y las normalizaciones. La sonda interna de rechazo paso de 2/7 a 0/7. No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron RLHF o DPO.

## Capacidades
- Generacion de texto y respuesta conversacional multi-turno con historial.
- Entrada de audio directa a 16 kHz mono (Speech-In) sin necesidad de un sistema ASR separado.
- Modo de razonamiento opcional mediante etiquetas think, activable con `enable_thinking=True` y con streaming del bloque de pensamiento.
- Salida en streaming token a token con metricas de TTFT y tokens por segundo expuestas por la API.
- Capacidades multilingues en ingles, chino y portugues.
- Soporte experimental de runtime Cassandra-Omni con hooks de steering opcionales (desactivado por defecto).
- Modelo de voz orientado a agentes en tiempo real, con prompt de sistema configurable.
- No se documenta soporte de tool calling, function calling, vision ni salida de audio sintetizado.

## Casos de uso
- Agentes de voz en tiempo real en una unica GPU de 24 GB: el modelo procesa audio de 16 kHz directamente y genera respuestas en streaming, lo que permite montar un asistente conversacional de baja latencia sin pipeline ASR-TTS separado.
- Atencion al cliente automatizada multi-turno: el historial se pasa explicitamente en cada llamada a `stream_reply`, de modo que se pueden mantener conversaciones con contexto acumulado y prompt de sistema para definir tono y politicas.
- Investigacion sobre alineacion y rechazo: la ablacion de rango 2 con direcciones de politica y persona documentadas (capas 16 y 27, separaciones de Fisher) permite estudiar como cambia el comportamiento de rechazo tras proyectar subespacios concretos.
- Evaluacion de cuantizacion W4A16/W8A16 en MoE de gran escala: los errores L2 relativos por componente (0,1200 en expertos, 0,0119 en atencion) permiten comparar la degradacion frente al modelo base en BF16.
- Despliegue en hardware heterogeneo: los modos de colocacion permiten repartir el modelo en dos GPU de 12-16 GB, o en una GPU de 16 GB con 32 GB de RAM descargando 14 capas MoE, o en una GPU de 12 GB descargando 24 capas.
- Procesamiento de llamadas grabadas: con `example_run.py` o la API `stream_reply` se puede transcribir y responder sobre ficheros WAV de 16 kHz sin infraestructura adicional.
- Desarrollo de prototipos de agentes con modo de razonamiento: activando `enable_thinking=True` se obtiene el bloque de pensamiento en streaming para depurar la cadena de decision del modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica de cuantizacion | Valor |
|---|---|
| Error L2 relativo medio en expertos enrutados (INT4) | 0,1200 (maximo 0,1291) |
| Error L2 relativo medio en atencion/linear-attn/shared expert/embed/LM head (INT8) | 0,0119 |
| Error L2 relativo en encoder de audio, LayerNorms y routers (BF16) | 0,0000 |
| Sonda interna de rechazo | 2/7 antes, 0/7 despues de la ablacion |

No se proporcionan cifras de TTFT ni de tokens por segundo; la API las expone en tiempo de ejecucion en el evento `done`.

## Requisitos de hardware
- VRAM estimada: aproximadamente 20,6 GB residentes en GPU con el modelo completo; el repositorio ocupa 20,4 GB.
- GPU recomendadas: una RTX 3090, 4090 o 5090 de 24 GB con `gpu_spec="0", offload_moe_layers=0`.
- Configuracion en dos GPU de 12-16 GB: `gpu_spec="0,1", offload_moe_layers=0`, con unos 10,4 GB y 10,3 GB por GPU.
- Configuracion en una GPU de 16 GB con 32 GB de RAM: `offload_moe_layers=14`, unos 14,8 GB de VRAM y 5,8 GB de RAM fijada.
- Configuracion en una GPU de 12 GB con 32 GB de RAM: `offload_moe_layers=24`, unos 10,6 GB de VRAM y 10,0 GB de RAM fijada.
- Aceleracion: kernels GEMV fusionados en Triton para decodificacion de token unico en Linux con CUDA; sin Triton o en Windows se usa el fallback de PyTorch.
- Opciones de despliegue: el repositorio incluye el modulo `fish_omni_w4a16` con la clase `FishOmniThinkerW4A16` y el script `example_run.py`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras publicadas; se miden en ejecucion (TTFT y tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-Abliterated-W4A16 | 19,47B en metadatos (35B/3B activos segun model card) | no disponible | W4A16/W8A16/BF16 mixta | fish-audio-community-license-1.1 | Hugging Face, 0 descargas |
| fishaudio/realtime1-mini-thinker | no disponible | no disponible | BF16 original | fish-audio-community-license-1.1 | Modelo base en Hugging Face |
| JoaoZaokk/Realtime1-Mini-Thinker-W4A16 | no disponible | no disponible | W4A16 sin ablacion | fish-audio-community-license-1.1 | Variante estandar del mismo autor |

## Limitaciones y advertencias
- Es una obra derivada comunitaria: Fish Audio (39 AI, INC.) no patrocina, respalda ni publica oficialmente este repositorio.
- La licencia fish-audio-community-license-1.1 impone restricciones que deben revisarse antes de cualquier uso comercial; el repositorio incluye un fichero NOTICE con las condiciones.
- La ablacion elimina direcciones de rechazo de forma deliberada; el modelo puede producir contenido que el modelo base rechazaria, con implicaciones legales y de seguridad en produccion.
- La cuantizacion INT4 en expertos introduce un error L2 relativo medio de 0,1200, que puede degradar calidad en tareas sensibles frente al modelo en BF16.
- La cabeza MTP se elimina, por lo que no hay decodificacion especulativa multi-token.
- Solo se declaran tres idiomas (en, zh, pt); el rendimiento fuera de ellos no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- La discrepancia entre los 19,47B de parametros del Hub y los 35B/3B activos de la model card no se resuelve en la documentacion.
- El soporte de Cassandra-Omni es experimental y esta desactivado por defecto.
- El proyecto tiene 0 descargas y 0 likes, sin validacion externa conocida.
- El modo de pensamiento se controla con etiquetas think; su activacion incrementa la latencia de respuesta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/JoaoZaokk/Realtime1-Mini-Thinker-Abliterated-W4A16
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Variante sin ablacion: https://huggingface.co/JoaoZaokk/Realtime1-Mini-Thinker-W4A16
- Licencia: fichero LICENSE en el repositorio
- Aviso legal: fichero NOTICE en el repositorio
- Metadatos de ablacion: fichero abliteration_meta.json en el repositorio
- Direcciones de rechazo: fichero refusal_directions_v2.pt en el repositorio
