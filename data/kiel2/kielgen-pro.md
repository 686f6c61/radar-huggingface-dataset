# kiel2/KielGen-Pro

## Resumen

KielGen-Pro (denominado Kiel-2.1-Omni en su model card) es un modelo multimodal de doble modalidad derivado de deepseek-ai/Janus-Pro-1B, publicado por el usuario kiel2 en Hugging Face. Combina generacion de texto, comprension de imagenes (vision-chat) y generacion de imagenes texto-a-imagen en una unica arquitectura, tras un ajuste fino con LoRA fusionado sobre el modelo base.

El modelo parte de Janus-Pro-1B, una arquitectura multimodal que desacopla la codificacion visual para comprension y para generacion mediante dos codificadores independientes, lo que evita conflictos entre ambas tareas. KielGen-Pro conserva esa base y anade un curriculo de entrenamiento propio, con pesos publicados en safetensors y soporte para carga en 16 bits y en 4 bits mediante BitsAndBytes (nf4 con doble cuantizacion).

Es relevante porque ofrece generacion y comprension de imagenes en un modelo de ~2.000 millones de parametros con licencia Apache 2.0, lo que permite desplegarlo en GPU de consumo y modificarlo sin restricciones comerciales, a diferencia de alternativas multimodales de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer (base Janus-Pro-1B, con codificadores visuales desacoplados para comprension y generacion) |
| Parametros totales | 2.089.297.547 (~2,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16-bit (float16) y 4-bit (BitsAndBytes nf4 con doble cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, trust_remote_code) |

## Arquitectura y entrenamiento

KielGen-Pro se construye sobre Janus-Pro-1B de DeepSeek. Janus-Pro es un modelo multimodal que separa la ruta de comprension visual de la ruta de generacion de imagenes: emplea un codificador de vision para entender imagenes y un tokenizador de imagenes discretas para generarlas de forma autoregresiva. Esta separacion permite que ambas capacidades convivan sin interferirse, algo que en modelos unificados con un unico codificador suele degradar una de las dos tareas.

El ajuste de KielGen-Pro se realizo mediante LoRA fusionado (lora-merged) sobre el modelo base, seguido de un curriculo de entrenamiento personalizado segun indica la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card documenta el uso de `MultiModalityCausalLM` y `VLChatProcessor` con `trust_remote_code=True`, lo que implica que la inferencia depende de codigo remoto del repositorio.

## Capacidades

- Generacion de texto autoregresiva en modo chat multi-turno.
- Comprension de imagenes: descripcion detallada de escenas, estilos arquitectonicos, iluminacion y contenido visual.
- Generacion de imagenes texto-a-imagen mediante tokens de imagen autoregresivos.
- Conversacion multimodal: el usuario puede intercalar imagenes y texto en la conversacion.
- Modo de cuantizacion 4-bit para reducir huella de memoria en inferencia.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de audio.

## Casos de uso

- Descripcion automatica de imagenes para catalogos: el modelo puede generar descripciones detalladas de productos, escenas o ilustraciones, util para enriquecer fichas de e-commerce con texto accesible.
- Generacion de ilustraciones bajo demanda: integrado en una aplicacion web, permite crear imagenes a partir de prompts textuales sin depender de APIs externas de pago, gracias a la licencia Apache 2.0.
- Moderacion y analisis visual: analizar imagenes subidas por usuarios para extraer contenido textual o verificar caracteristicas de la escena en pipelines de moderacion.
- Prototipado de interfaces multimodales: al requerir solo ~2 GB en 4-bit, es adecuado para desarrollar y probar flujos de vision-chat en equipos de desarrollo con GPU de consumo.
- Accesibilidad: generar descripciones textuales de imagenes para lectores de pantalla en aplicaciones educativas o de documentacion.
- Investigacion en modelos multimodales: servir como punto de partida para experimentos de ajuste fino con LoRA en tareas especificas de vision o generacion, al ser un modelo pequeno y de licencia permisiva.
- Generacion de recursos creativos en local: crear ilustraciones para prototipos, presentaciones o contenido editorial sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en 16-bit: aproximadamente 4-5 GB para los pesos (~2,09 mil millones de parametros a 2 bytes) mas overhead de activaciones y cache.
- VRAM estimada en 4-bit (nf4): aproximadamente 1,5-2,5 GB para los pesos mas overhead.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para 16-bit (RTX 3060, RTX 4060, RTX 4070); para 4-bit basta con GPUs de 4 GB o incluso CPU con suficiente RAM.
- Cabe en GPU de consumo: si, en la mayoria de RTX modernas e incluso en GPUs de gama de entrada con cuantizacion 4-bit.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia |
|---|---|---|---|---|
| KielGen-Pro (Kiel-2.1-Omni) | ~2,09 B | no disponible | Texto, vision-chat, texto-a-imagen | Apache 2.0 |
| Janus-Pro-1B (modelo base) | ~2 B | no disponible | Texto, vision-chat, texto-a-imagen | Apache 2.0 (segun model card del base) |
| Janus-Pro-7B | ~7 B | no disponible | Texto, vision-chat, texto-a-imagen | Apache 2.0 (segun model card del base) |
| LLaVA-1.5-7B | ~7 B | no disponible | Texto, vision-chat (sin generacion de imagen) | Apache 2.0 |

KielGen-Pro se posiciona como una variante ajustada del Janus-Pro-1B, con la misma arquitectura y licencia permisiva, pero con un curriculo de entrenamiento propio del autor. Frente a Janus-Pro-7B ofrece menor huella de memoria a costa de capacidad; frente a LLaVA-1.5-7B anade generacion de imagenes, aunque no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- No se han publicado benchmarks que respalden las mejoras del ajuste respecto al modelo base; el rendimiento real es desconocido.
- La model card no documenta los datos de entrenamiento ni su composicion, por lo que no se pueden evaluar sesgos conocidos ni la cobertura linguistica.
- Los idiomas soportados no estan declarados; no hay garantia de buen rendimiento en castellano.
- Riesgo de alucinacion en descripciones visuales y en generacion de texto, comun en modelos de este tamano.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- El modelo base Janus-Pro-1B tiene una ventana de contexto limitada; no se especifica la longitud exacta en la informacion disponible.
- Aunque la licencia es Apache 2.0, el modelo base y sus componentes pueden tener condiciones adicionales; conviene revisar la model card de deepseek-ai/Janus-Pro-1B.
- El repositorio ocupa 49,7 GB, lo que sugiere la presencia de multiples formatos o artefactos; verificar que se descarga solo lo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/KielGen-Pro
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
- Repositorio Janus (DeepSeek): https://github.com/deepseek-ai/Janus
