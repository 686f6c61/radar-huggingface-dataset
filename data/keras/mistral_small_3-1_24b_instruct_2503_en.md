# keras/mistral_small_3.1_24b_instruct_2503_en

## Resumen

Mistral Small 3.1 24B Instruct (2503) es un modelo multimodal de tipo decoder-only publicado originalmente por Mistral AI y redistribuido por el equipo de Keras en KerasHub bajo el nombre de arquitectura Mistral3. Combina un decoder de texto Mistral de 24.010 millones de parametros y 40 capas con un encoder de vision de estilo Pixtral, lo que permite aceptar entradas de texto e imagen y generar texto. Esta pensado para agentes conversacionales, function calling, salida en JSON, comprension de documentos largos, programacion, razonamiento matematico y comprension visual.

El checkpoint que nos ocupa es la version instruction-tuned (`mistral_small_3.1_24b_instruct_2503_en`) empaquetada para KerasHub, lo que permite cargarla y ejecutarla con `keras_hub.models.Mistral3CausalLM.from_preset()` sobre backends JAX, TensorFlow o PyTorch. Soporta una ventana de contexto de 128.000 tokens y utiliza el tokenizador Tekken con un vocabulario de 131.000 entradas, con cobertura de decenas de idiomas (entre ellos castellano, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi).

Su relevancia actual radica en que ofrece capacidades multimodales y de contexto largo en un tamano de 24B que puede desplegarse en hardware relativamente asequible, y en que los pesos se publican bajo licencia Apache 2.0, lo que facilita su uso comercial. Esta ficha se centra en el checkpoint de KerasHub; los datos de benchmarks y composicion del dataset de entrenamiento no estan incluidos en la informacion proporcionada y se remiten a la model card original de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (Mistral3): decoder de texto Mistral + encoder de vision Pixtral |
| Parametros totales | 24,01 mil millones (24.01B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (la model card recomienda cargar en bfloat16) |
| Idiomas soportados | Decenas de idiomas, incluidos ingles, frances, aleman, castellano, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi |
| Licencia | Apache 2.0 (pesos); codigo de Keras bajo Apache 2.0 |
| Formato de pesos | Pesos Keras/KerasHub (tamano del repo: 48,9 GB); no se indica GGUF ni safetensors |
| Tokenizador | Tekken, vocabulario de 131.000 tokens |
| Capas del decoder | 40 |
| Entrada | Texto e imagen (marcador `[IMG]` por imagen) |

## Arquitectura y entrenamiento

La arquitectura Mistral3 es un transformer decoder-only para texto acoplado a un encoder de vision de estilo Pixtral. El decoder de texto cuenta con 40 capas y 24.010 millones de parametros, y el encoder de vision procesa las imagenes que se inyectan en el prompt mediante un marcador `[IMG]` por cada imagen. Cada imagen se expande a varios cientos de tokens, por lo que conviene reservar una `max_length` amplia cuando se trabaja con entradas visuales. El modelo emplea el tokenizador Tekken con un vocabulario de 131.000 entradas.

En cuanto al entrenamiento, la informacion proporcionada no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la model card original de Mistral AI para consultar los benchmarks, las fuentes de datos y los casos de uso previstos. La version 3.2 (2506) se describe como una actualizacion menor de la 3.1 con mejor seguimiento de instrucciones, menos generaciones repetitivas y una plantilla de function calling mas robusta. El formato de prompt instruction-tuned envuelve el turno del usuario en `[INST]` … `[/INST]`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128.000 tokens.
- Comprension visual: acepta imagenes junto al texto para tareas de descripcion, analisis y respuesta basada en imagen.
- Function calling y salida estructurada en JSON, orientados a agentes y automatizacion.
- Razonamiento multi-paso y uso como agente conversacional.
- Comprension de documentos largos gracias a la ventana de contexto extendida.
- Programacion y generacion de codigo.
- Razonamiento matematico.
- Capacidades multilingues en decenas de idiomas, incluido el castellano.
- Carga y ejecucion en KerasHub sobre backends JAX, TensorFlow y PyTorch, con samplers configurables (greedy, Top-K, etc.).
- Ajuste fino mediante `fit()` sobre lotes de datos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128.000 tokens de ventana, manteniendo el hilo de la conversacion y consultando historiales extensos sin truncar.
- Agentes con function calling: su soporte de llamadas a funciones y salida JSON permite integrarlo en orquestadores de agentes que consultan APIs, bases de datos o servicios externos y encadenan pasos.
- Comprension de documentos largos: analisis de contratos, informes o manuales extensos que caben en la ventana de contexto, con extraccion de datos y resumenes.
- Analisis de imagenes en flujos de trabajo: descripcion y extraccion de informacion de capturas, diagramas o fotografias usando el encoder Pixtral y el marcador `[IMG]`.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD o asistentes de desarrollo para generar, revisar y completar codigo, apoyandose en el razonamiento y el formato estructurado.
- Razonamiento matematico y resolucion de problemas: util para herramientas educativas o de analisis que requieren pasos intermedios de calculo.
- Asistencia multilingue: atencion y generacion de contenido en castellano y otras decenas de idiomas soportados.
- Prototipado e investigacion: al publicarse bajo Apache 2.0 y estar disponible en KerasHub, sirve como base para fine-tuning y experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de KerasHub remite a la model card original de Mistral AI (`mistralai/Mistral-Small-3.1-24B-Instruct-2503`) para consultar los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 24.010 millones de parametros, la carga en bfloat16 requiere del orden de 48 GB solo para los pesos, a lo que hay que sumar la cache KV para contexto largo.
- El tamano del repositorio es de 48,9 GB, coherente con pesos en bfloat16.
- GPU recomendadas: no especificadas en la informacion. Por tamano, se necesitarian GPUs con 48 GB o mas de memoria para bfloat16 sin cuantizar (por ejemplo, A100 80 GB, H100, o configuraciones multi-GPU).
- Cabe en GPU de consumo: no de forma directa en bfloat16; requeriria cuantizacion, cuyos formatos no se detallan en la informacion disponible.
- Opciones de despliegue: KerasHub (`keras_hub.models.Mistral3CausalLM.from_preset()`), con backends JAX, TensorFlow y PyTorch. No se confirman en la informacion otros runners como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Small 3.1 24B Instruct (2503) | 24,01B | 128k | Texto + imagen | Apache 2.0 | KerasHub / Hugging Face |
| Mistral Small 3.2 24B Instruct (2506) | 24,01B | 128k | Texto + imagen | Apache 2.0 | KerasHub / Hugging Face |
| Mistral Small 3.1 24B Base (2503) | 24,01B | 128k | Texto + imagen | Apache 2.0 | KerasHub / Hugging Face |

Las tres variantes comparten arquitectura, tamano y contexto; las diferencias principales son el ajuste de instrucciones (instruct frente a base) y la version 3.2, que mejora el seguimiento de instrucciones, reduce la repeticion y refuerza la plantilla de function calling. No se dispone en la informacion proporcionada de datos de rendimiento para comparar con modelos de otros autores.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la informacion proporcionada; como modelo entrenado con datos a gran escala, es previsible que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion inherente a los modelos generativos; conviene validar las salidas en produccion, especialmente en tareas factuales y de codigo.
- La version 3.1 puede presentar generaciones repetitivas; la 3.2 corrige parcialmente este problema, por lo que se recomienda evaluar la version 3.2 si la repeticion es critica.
- El contexto maximo es de 128.000 tokens; las imagenes consumen varios cientos de tokens cada una, lo que reduce el espacio disponible para texto.
- La informacion no detalla el rendimiento por idioma; aunque se listan decenas de idiomas, la calidad puede variar entre ellos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de la model card original de Mistral AI para cualquier condicion adicional.
- El checkpoint esta empaquetado para KerasHub; el despliegue en otros runners no esta confirmado en la informacion disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/keras/mistral_small_3.1_24b_instruct_2503_en
- Model card original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Documentacion de la API Mistral3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos de KerasHub: https://keras.io/guides/keras_hub/upload/
- Pagina de inicio de Keras: https://keras.io/getting_started/
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de Mistral AI: https://mistral.ai/
- Notebook de inicio rapido de Mistral 3: proximamente (segun la model card)
