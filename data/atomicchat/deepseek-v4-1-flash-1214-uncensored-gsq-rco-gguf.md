# AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF en formato de siete shards del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por AtomicChat. El paquete incorpora una edicion de tipo abliteration (eliminacion de la direccion de rechazo) fusionada en los pesos, de modo que el modelo responde sin las negativas tipicas del modelo original. La ficha corresponde a la revision del 14 de diciembre de 2026, actualizada el 21 de diciembre de 2026.

El repositorio ocupa 2194,3 GB e incluye seis builds cuantizados distintos, un adaptador LoRA de rango uno (que no debe cargarse de nuevo, ya que la edicion esta integrada en los pesos), un proyector de vision opcional y un modelo borrador DSpark para decodificacion especulativa. Los builds van desde 222,88 GB (IQ2_XXS con tabla Engram Q3_K) hasta 303,70 GB (Q2_K-Fast con tabla Engram IQ4_NL).

La relevancia del paquete es doble: por un lado, ofrece una via de ejecucion local de un modelo de la familia DeepSeek V4.1 Flash con cuantizacion agresiva (IQ1_M a Q2_K) para hardware de gama alta; por otro, documenta de forma transparente el proceso de fusion del adaptador (escala 2.0, 82 de 122 pares de tensores, 40 bloques, aritmetica FP32). La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; el paquete es una cuantizacion GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast; tablas Engram Q2_K, Q3_K e IQ4_NL |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build) |

Detalle de builds y tamanos (excluyen el proyector de vision opcional y el modelo borrador DSpark):

| Build (primer shard) | Tabla Engram | Tamano |
|---|---|---:|
| IQ2_XXS-Engram-Q3_K | Q3_K | 222,88 GB |
| IQ1_M | IQ4_NL | 231,47 GB |
| IQ2_XS-Engram-Q2_K | Q2_K | 246,09 GB |
| IQ2_XXS | IQ4_NL | 248,99 GB |
| IQ2_XS | IQ4_NL | 292,17 GB |
| Q2_K-Fast | IQ4_NL | 303,70 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en la documentacion proporcionada: no se detallan tipo de transformer, numero de capas, dimensiones, atencion, datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO. La model card del paquete cuantizado no aporta esos datos.

Lo que si documenta la model card es el proceso de edicion de pesos. Se fusiono un adaptador LoRA de rango uno (`DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre los pesos GSQ-RCO de AtomicChat con escala 2.0. Se aplicaron 82 de los 122 pares de tensores del adaptador en los 40 bloques del modelo: 40 tensores `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se realizo en aritmetica FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 son identicos al modelo base y los shards 4 a 7 contienen las ediciones. El repositorio incluye `cards/merge.json` con revisiones de origen y checksums de tensores, y un archivo `SHA256SUMS` que cubre los ficheros del modelo, el adaptador y los componentes opcionales.

La model card advierte de que cargar el adaptador completo sobre el modelo original tambien modifica esos tensores de expertos, por lo que no debe volver a cargarse el LoRA una vez aplicado.

## Capacidades

- Generacion de texto en formato GGUF, ejecutable con `llama-server` y con Atomic Engine.
- Capacidad multimodal declarada de forma indirecta: la model card menciona un proyector de vision opcional y el texto de presentacion indica ejecucion "with text and images", pero no se detalla el soporte visual.
- Decodificacion especulativa mediante un modelo borrador DSpark opcional incluido en el repositorio.
- Edicion de rechazo (abliteration) integrada en los pesos, orientada a reducir las negativas del modelo base.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni etiquetas think en la informacion disponible.
- Capacidades multilingues: no disponibles; la unica prueba de generacion reportada mostro que, ante un prompt inicial en ruso, el modelo respondio en ingles y se repitio.

## Casos de uso

- Ejecucion local de un modelo de la familia DeepSeek V4.1 Flash en estaciones de trabajo con GPU de 80 GB o superiores: los builds IQ1_M e IQ2_XXS (222,88-248,99 GB) reducen el peso lo suficiente para cargar el modelo con offload a CPU, como demuestra la prueba de AtomicChat con una A100 80 GB.
- Generacion de texto sin filtros de rechazo en entornos de investigacion sobre alineacion y seguridad: el paquete permite estudiar el efecto de la eliminacion de la direccion de rechazo comparando con el modelo base, ya que la model card documenta que tensores se editaron.
- Integracion en pipelines de inferencia con llama.cpp: el ejemplo oficial (`llama-server -m ... -ngl 99 --jinja -c 8192`) permite levantar un servidor HTTP compatible con la API de chat para prototipos y pruebas de integracion.
- Evaluacion de cuantizaciones extremas (IQ1_M, IQ2_XXS, IQ2_XS): los seis builds con distintos tamanos de tabla Engram permiten medir el compromiso entre tamano en disco y calidad de generacion en un mismo modelo.
- Despliegue con decodificacion especulativa: el modelo borrador DSpark incluido permite acelerar la generacion en configuraciones donde la latencia por token es critica.
- Pruebas de vision en local: el proyector de vision opcional habilita experimentos de descripcion de imagenes y preguntas visuales, siempre que se descargue el componente adicional.
- Uso comercial bajo licencia MIT: al heredar la licencia del modelo base, el paquete puede integrarse en productos propietarios sin obligaciones de copyleft, siempre que se cumplan las condiciones de atribucion de MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es cualitativa: con el build IQ2_XXS, Atomic Engine atomic-v0.1.66-r7 (Linux, CUDA 13, Maya DS4 1.2.16) y una A100 80 GB con offload a CPU, el modelo identifico correctamente Paris pero respondio en ingles a un prompt inicial en ruso y se repitio. Los otros cinco builds no tienen prueba de generacion en esta revision. Maya DS4 en esa version solo soporta tablas Engram IQ4_NL; para los builds con tablas Q2_K o Q3_K hay que usar llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; los builds pesan entre 222,88 GB y 303,70 GB en disco, por lo que no caben en una sola GPU de consumo ni en una A100 80 GB sin offload.
- GPU recomendadas: la unica configuracion probada es una A100 80 GB con offload a CPU y librerias de compatibilidad CUDA 13. Para carga completa en memoria harian falta multiples GPU de 80 GB (H100, A100) o un nodo con memoria agregada superior al tamano del build.
- GPU de consumo: no cabe en ninguna RTX 4090, 3090 ni similar; el build mas pequeno (222,88 GB) supera con creces los 24 GB de una RTX 4090.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 --jinja`) y Atomic Engine (atomic-v0.1.66-r7). Maya DS4 solo soporta tablas Engram IQ4_NL; para IQ2_XXS-Engram-Q3_K e IQ2_XS-Engram-Q2_K se indica llama.cpp.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | MIT | GGUF, 7 shards, 6 builds | Abliteration integrada, proyector de vision y borrador DSpark opcionales |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | MIT | GGUF | Version sin edicion de rechazo, mismo modelo base |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT | GGUF | Revision anterior del mismo linaje |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Modelo base original |

No se dispone de datos de parametros, contexto ni rendimiento de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a linaje, licencia y formato.

## Limitaciones y advertencias

- La edicion de rechazo (abliteration) elimina la direccion de rechazo del modelo base; esto puede aumentar la probabilidad de generar contenido danino o inapropiado y reduce la utilidad de las salvaguardas del modelo original.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en esta revision. La unica prueba cualitativa mostro repeticion de texto y cambio de idioma no solicitado (ruso a ingles).
- Idiomas: no se declara lista de idiomas soportados y la prueba reportada sugiere comportamiento irregular en prompts no ingleses.
- Contexto: no se documenta la longitud de contexto del modelo base; el ejemplo de ejecucion usa 8192 tokens, que no debe interpretarse como el maximo del modelo.
- Licencia MIT heredada del modelo base; no se indican restricciones adicionales, pero conviene verificar las condiciones del modelo original `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- El adaptador LoRA incluido en `./lora/` no debe cargarse de nuevo sobre estos pesos: la edicion ya esta fusionada y volver a aplicarla modificaria tambien los tensores de expertos enrutados.
- Los builds con tablas Engram Q2_K o Q3_K no son compatibles con Maya DS4 en la version probada; requieren llama.cpp.
- Los tamanos de los builds excluyen el proyector de vision y el modelo borrador DSpark, por lo que el espacio en disco necesario es mayor si se usan esas capacidades.
- Solo el build IQ2_XXS tiene prueba de generacion en esta revision; los otros cinco no han sido verificados.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Version sin edicion de rechazo: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Revision anterior: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Atomic Chat: https://atomic.chat/
- Atomic Engine (releases): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai-api
