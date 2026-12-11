# keras/ministral_3_14b_reasoning_2512_en

## Resumen

Ministral 3 14B Reasoning es un modelo de lenguaje multimodal de 13,95 mil millones de parámetros publicado por Mistral AI y empaquetado para KerasHub por el equipo de Keras. Forma parte de la familia Ministral 3 (3B, 8B y 14B), disenada para despliegue en el borde y en entornos con pocos recursos. Cada tamano combina un decodificador de texto con un codificador de vision Pixtral de 0,4B parámetros, de modo que el modelo acepta imagenes ademas de texto.

La variante *reasoning* esta entrenada para razonar paso a paso en tareas de matematicas, programacion y STEM, y admite system prompts, function calling nativo y salida JSON para uso agentico. La ventana de contexto alcanza los 256k tokens gracias a embeddings rotatorios escalados con YaRN, y la familia declara soporte para decenas de idiomas, entre ellos ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.

Este checkpoint concreto (`ministral_3_14b_reasoning_2512_en`) es la version servida por la arquitectura Mistral3 de KerasHub, lo que permite cargarlo con `keras_hub.models.Mistral3CausalLM.from_preset()` y ejecutarlo sobre JAX, TensorFlow o PyTorch. Su relevancia actual radica en que ofrece capacidades multimodales y de razonamiento en un tamano que cabe en una sola GPU de gama alta, con pesos publicados bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Mistral3 en KerasHub) con codificador de vision Pixtral y embeddings rotatorios escalados con YaRN |
| Parametros totales | 13,95B (13,5B decodificador de texto + 0,4B codificador de vision) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano, arabe y "decenas" adicionales segun la model card |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | Pesos KerasHub (repo de 28,8 GB); no se indica safetensors ni GGUF |
| Capas | 40 |
| Entrada multimodal | Texto e imagenes (marcador `[IMG]` por imagen en el prompt) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 40 capas con 13,5B parámetros en el decodificador de texto, acoplado a un codificador de vision Pixtral de 0,4B parámetros que proyecta las imagenes al espacio de embeddings del decodificador. La atencion usa embeddings rotatorios escalados con YaRN, tecnica que permite extender la ventana de contexto efectiva hasta los 256k tokens sin reentrenar desde cero. La implementacion en KerasHub expone la clase `Mistral3CausalLM`, que abstrae la carga de pesos, la tokenizacion y la generacion.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Si se explicita que la familia se distribuye en tres variantes por tamano: *base* (pretrained), *instruct* (ajustada a instrucciones) y *reasoning* (entrenada para pensar paso a paso). Esta ultima, la que nos ocupa, incorpora ademas soporte de system prompts, function calling nativo y salida JSON estructurada, lo que sugiere un post-entrenamiento orientado a agentes y a tareas de razonamiento verificable. No se han publicado detalles sobre la innovacion de decodificacion especulativa ni sobre tecnicas de atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento paso a paso en matematicas, programacion y disciplinas STEM.
- Comprension de imagenes: acepta una o varias imagenes por prompt mediante marcadores `[IMG]`, utiles para descripcion, VQA y extraccion de informacion visual.
- Function calling nativo y salida JSON, pensados para integracion con herramientas y APIs.
- Soporte de system prompts para definir rol, tono y restricciones del asistente.
- Razonamiento multi-paso y uso agentico en pipelines que requieren planificacion.
- Capacidades multilingues en decenas de idiomas, con enfasis en lenguas europeas y asiaticas principales.
- Generacion por lotes (`generate()` con listas de prompts) y muestreo configurable (greedy, top-k con temperatura).
- Ajuste fino ligero sobre lotes mediante `fit()` en KerasHub.

## Casos de uso

- **Atencion al cliente automatizada**: con 256k tokens de contexto, el modelo puede mantener conversaciones multi-turno con historiales largos y documentacion de producto adjunta sin truncar, y devolver respuestas en JSON para integrarlas en un CRM.
- **Tutoria STEM y resolucion de problemas**: la variante reasoning esta entrenada para descomponer problemas de matematicas y fisica en pasos intermedios, lo que la hace adecuada para asistentes educativos que muestran el razonamiento.
- **Generacion de codigo en produccion**: el soporte de function calling y JSON permite integrar el modelo en pipelines de CI/CD para autocompletar tests, generar parches o revisar diffs, con salida estructurada consumible por herramientas.
- **Analisis de documentos con imagenes**: al aceptar entradas visuales, puede procesar capturas de pantalla, facturas escaneadas o graficos y extraer datos estructurados junto con texto.
- **Agentes autonomos de investigacion**: el razonamiento multi-paso y el function calling permiten orquestar busquedas, llamadas a APIs y sintesis de resultados en un bucle agentico.
- **Despliegue en el borde o en una sola GPU**: con 13,95B parámetros, el modelo cabe en una GPU de 80 GB en precision completa y en GPUs de consumo con cuantizacion, lo que habilita asistentes locales con privacidad de datos.
- **Generacion de contenido multilingue**: la cobertura de idiomas declarada permite redactar y traducir contenido en espanol, frances, aleman, chino o arabe desde un unico checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card oficial de Mistral AI para consultar benchmarks, fuentes de datos y casos de uso previstos, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- **VRAM estimada en precision completa (FP16/BF16)**: aproximadamente 28 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda una GPU de 40-80 GB.
- **Cuantizacion**: al no indicarse tipos de cuantizacion en la model card, la VRAM en 8 bits o 4 bits no esta documentada; en 4 bits los pesos rondarian los 7-8 GB, pero no hay confirmacion oficial.
- **GPU recomendadas**: A100 40/80 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 (24 GB) viable solo con cuantizacion.
- **GPU de consumo**: no cabe en precision completa en ninguna GPU de consumo actual; con cuantizacion podria ejecutarse en RTX 4090 o RTX 3090.
- **Opciones de despliegue**: KerasHub sobre JAX, TensorFlow o PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 14B Reasoning (este) | 13,95B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | KerasHub / Hugging Face |
| Ministral 3 8B Reasoning | 8,92B | 256k | Si | Apache 2.0 | KerasHub / Hugging Face |
| Ministral 3 3B Reasoning | 3,85B | 256k | Si | Apache 2.0 | KerasHub / Hugging Face |
| Mistral 7B Instruct (generacion anterior) | 7,3B | 32k | No | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia Ministral 3 y a la generacion anterior de Mistral, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con modelos de otros fabricantes.

## Limitaciones y advertencias

- **Sesgos**: no se documentan evaluaciones de sesgo en la informacion disponible; como todo modelo entrenado con datos web, es probable que reproduzca sesgos de genero, raza o idioma.
- **Alucinacion**: el modo reasoning puede producir cadenas de razonamiento plausibles pero incorrectas; en tareas STEM conviene verificar resultados numericamente.
- **Cobertura linguistica**: aunque se declaran decenas de idiomas, el sufijo `_en` del checkpoint sugiere un enfasis en ingles; el rendimiento en espanol u otros idiomas puede ser inferior al declarado.
- **Contexto**: los 256k tokens dependen de YaRN; la calidad puede degradarse en ventanas muy largas y el coste de memoria de la cache KV crece de forma lineal con el contexto.
- **Vision**: cada imagen consume varios cientos de tokens, por lo que prompts con muchas imagenes agotan rapidamente el presupuesto de contexto.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar los terminos de Mistral AI para los pesos originales y las dependencias de KerasHub.
- **Produccion**: no hay benchmarks publicados en esta ficha ni datos de latencia; es necesario evaluar el modelo en el dominio concreto antes de desplegarlo.

## Enlaces

- [Modelo en Hugging Face (keras/ministral_3_14b_reasoning_2512_en)](https://huggingface.co/keras/ministral_3_14b_reasoning_2512_en)
- [Documentacion de la API Mistral3 en KerasHub](https://keras.io/keras_hub/api/models/mistral3/)
- [Model card oficial de Ministral 3 (Mistral AI)](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512)
- [Guia de inicio de KerasHub](https://keras.io/guides/keras_hub/getting_started/)
- [Guia de publicacion de modelos en KerasHub](https://keras.io/guides/keras_hub/upload/)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Licencia del codigo de KerasHub](https://github.com/keras-team/keras-hub/blob/master/LICENSE)
- [Sitio de Mistral AI](https://mistral.ai/)
