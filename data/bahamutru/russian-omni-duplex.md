# BahamutRU/russian-omni-duplex

## Resumen
OMNIVIA (Omni-Modal Neural Interactive Voice & Intelligence Assistant) es un sistema omnimodal full-duplex para ruso desarrollado por el equipo ai-forever (vinculado a Sberbank). El modelo resuelve el problema de la conversacion de voz natural: escucha y habla simultaneamente en tramas de audio de 80 ms, gestiona interrupciones y sintetiza voz clonada a partir de una grabacion de referencia, mientras un LLM "Thinker" intercambiable razona, invoca herramientas y decide cuando enviar imagenes al usuario.

La arquitectura se divide en dos componentes en tandem: un Talker que procesa audio y controla turnos de habla y sintesis, y un Thinker que consume la transcripcion de GigaAM v4 y emite respuestas en streaming. Esta separacion permite cambiar el backbone LLM sin reentrenar el modelo de voz. Los checkpoints publicados ocupan 8,35 GB en BF16 y 5,68 GB en INT8, con un repositorio total de 14,5 GB.

Es relevante porque se presenta como el primer sistema omnimodal full-duplex abierto para ruso, con soporte de clonacion de voz, comprension visual en tiempo real y tool calling. El modelo se distribuye bajo una licencia propia denominada russian-omni-duplex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema en tandem Talker + Thinker; Transformer compartido en el Talker con dos cabezas de salida (control de turno y sintesis de voz), codec de audio y encoder de hablante |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (8,35 GB) e INT8 (5,68 GB; solo pesos de proyeccion del transformer compartido del Talker) |
| Idiomas soportados | Ruso (ru) |
| Licencia | russian-omni-duplex (licencia propia, enlace en la model card) |
| Formato de pesos | Checkpoint PyTorch (.ckpt y .pt); ONNX listado en los tags del repositorio |

## Arquitectura y entrenamiento
El Talker procesa audio en tramas de 80 ms. Dos cabezas de salida cumplen funciones distintas: una decide cuando empieza y termina de hablar el asistente (control de turno full-duplex) y la otra sintetiza voz en el timbre de una grabacion de referencia. El Thinker lee la transcripcion generada por GigaAM v4, invoca herramientas cuando es necesario y envia su respuesta al Talker en streaming. Con un Thinker con capacidades de vision, un clasificador se encarga de decidir cuando incorporar una imagen a la pregunta del usuario.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es la arquitectura en tandem con backbone LLM intercambiable (Qwen, GigaChat u otros via OpenRouter) sin reentrenar el modelo de voz, junto con el procesamiento full-duplex a 80 ms por trama y la clonacion de voz por referencia.

## Capacidades
- Dialogo natural full-duplex con escucha y habla simultaneas e interrupciones naturales.
- Clonacion de voz mediante audio de referencia.
- Comprension visual en tiempo real de video (con un Thinker de vision y el clasificador incluido).
- Tool calling y soporte de herramientas personalizadas.
- System prompts para controlar estilo de habla y comportamiento conversacional.
- Streaming de respuestas del Thinker hacia el Talker.
- Reconocimiento de voz en ruso mediante GigaAM v4.
- Arquitectura modular en tandem con LLM backbone intercambiable.

## Casos de uso
- Asistente de voz en ruso para atencion al cliente: el sistema mantiene conversaciones multi-turno con interrupciones naturales gracias al procesamiento full-duplex a 80 ms por trama, adecuado para telefonía y kioscos.
- Clonacion de voz para marcas y accesibilidad: se puede generar la voz del asistente a partir de una grabacion de referencia, util para personas con discapacidad del habla o identidad vocal corporativa.
- Asistente con vision en videollamadas: con un Thinker de vision, el clasificador decide cuando incorporar imagenes del flujo de video, permitiendo asistencia en soporte tecnico remoto o guiado visual.
- Agente conversacional con herramientas: el tool calling permite integrar busquedas, reservas o consultas a APIs dentro de un flujo de voz multi-step.
- Demo web interactiva: el repositorio de GitHub incluye un quick start con demo de navegador y backends locales Qwen, GigaChat u OpenRouter para validacion rapida.
- Aplicaciones integradas en Python: los ejemplos de audio, video y tool calling facilitan incorporar la conversacion de voz en productos propios.
- Sistemas de interaccion en tiempo real orientados a ruso: al ser un modelo especializado en ru, cubre escenarios donde los sistemas multilingues generales tienen peor cobertura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Talker BF16: 8,35 GB en disco; se recomienda GPU NVIDIA con al menos 12-16 GB de VRAM para el checkpoint y buffers de audio.
- Talker INT8: 5,68 GB en disco; requiere menos VRAM (aproximadamente 8 GB estimados) y mantiene cabezas de salida y codec en BF16.
- Thinker alojado: el Talker corre en GPU local aunque el Thinker sea remoto (Qwen, GigaChat u OpenRouter).
- Thinker local (por ejemplo Qwen) via vLLM: VRAM adicional segun el tamano del LLM elegido, no disponible en la informacion.
- Sistema operativo y drivers: Linux x86-64 y GPU NVIDIA con driver compatible con CUDA 13.
- Opciones de despliegue: libreria NeMo (tags), formato ONNX, checkpoints PyTorch, vLLM para el Thinker y demo de navegador del repositorio GitHub.
- Latencia y throughput: no disponibles; el Talker opera a 80 ms por trama.

## Comparativa con modelos similares
No hay datos comparativos en la informacion disponible para establecer una tabla de benchmarks frente a alternativas.

| Modelo | Parametros | Contexto | Full-duplex | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OMNIVIA (russian-omni-duplex) | no disponible | no disponible | Si | Ruso | russian-omni-duplex (propia) | Hugging Face y GitHub de ai-forever |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Cobertura idiomatica limitada al ruso segun la metadata; no se documenta soporte multilingue.
- No hay benchmarks publicados que acrediten calidad frente a alternativas.
- La licencia es propia ("russian-omni-duplex") y no se detalla en esta informacion si permite uso comercial; es necesario consultar el enlace de licencia.
- El Thinker depende de GigaAM v4 para transcripcion y de un LLM externo o local; la calidad final puede depender del backbone elegido.
- Requiere Linux x86-64 y GPU NVIDIA con CUDA 13, lo que descarta entornos solo CPU o hardware no compatible.
- Riesgo de alucinacion inherente al Thinker LLM y posible deriva en la clonacion de voz; no se documentan mitigaciones.
- Al tratarse de un repositorio reciente (0 descargas, 0 likes), no hay evidencia de uso en produccion ni soporte de comunidad.
- En INT8 solo se cuantizan las proyecciones del transformer compartido del Talker; el resto permanece en BF16.

## Enlaces
- Hugging Face: https://huggingface.co/BahamutRU/russian-omni-duplex
- Checkpoints oficiales: https://huggingface.co/ai-forever/russian-omni-duplex
- Repositorio GitHub: https://github.com/ai-forever/russian-omni-duplex
- Informe tecnico arXiv: https://arxiv.org/abs/2612.45296
- Demo: https://mlrnd.ru/?technology=omnivia
- Articulo en Habr: https://habr.com/ru/companies/sberbank/articles/1126616/
- Licencia: https://huggingface.co/ai-forever/russian-omni-duplex/blob/main/LICENSE
- GigaAM v4: https://huggingface.co/ai-sage/GigaAM-v4
