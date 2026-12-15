# alphaedge-ai/gemma-3-4b-it-asm-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-asm-32768` es una version podada (*trimmed*) del modelo multimodal `google/gemma-3-4b-it`, optimizada para el idioma asames (codigo ISO 639-1: `as`). El autor, alphaedge-ai, ha aplicado la tecnica de *trimming* de vocabulario descrita por Loick Bourdois y colaboradores en el blog de Hugging Face, reduciendo el vocabulario del tokenizador de 262.144 a 32.768 tokens y eliminando las filas correspondientes de la matriz de embeddings y de la cabeza de salida.

El resultado es un modelo un 13,66% mas pequeno en parametros (de 4.300.079.472 a 3.712.713.072) y con un repo de 7,4 GB en safetensors, manteniendo la arquitectura y los pesos del Gemma 3 4B instruct original. Es relevante porque demuestra una via practica de especializacion linguistica de bajo coste: se conserva el rendimiento del modelo base en el idioma objetivo con una huella de memoria notablemente menor, a cambio de degradar el rendimiento en el resto de idiomas.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de evaluacion especificos para esta variante podada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), derivada de `google/gemma-3-4b-it` |
| Parametros totales | 3.712.713.072 (original: 4.300.079.472) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo `32768` del nombre alude al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no publica variantes GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | asames (`as`) como idioma objetivo; el resto de idiomas degradados por la poda de vocabulario |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct: un transformer multimodal con capacidad de entrada imagen-texto (`image-text-to-text` en los tags del Hub), disenado para generacion de texto conversacional. La unica modificacion respecto al modelo base es la poda del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el asames, se conservaron 32.768 tokens (una reduccion del 87,50%) y se recortaron las filas correspondientes de los embeddings de entrada y de la capa de proyeccion de salida.

No se ha realizado un reentrenamiento completo ni un ajuste fino adicional segun la informacion disponible: la model card indica que el modelo podado "deberia comportarse de forma similar al original" en el idioma objetivo. No se detallan en la informacion proporcionada datos sobre el proceso de RLHF/DPO del modelo base, la composicion del dataset de entrenamiento original ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en asames, con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal imagen-texto heredada del modelo base (`image-text-to-text`), aunque no se documenta su calidad tras la poda.
- Razonamiento y generacion de codigo heredados del Gemma 3 4B instruct, con rendimiento no verificado en esta variante.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al asames; el autor advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- Modo *thinking*: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en asames: el modelo puede gestionar conversaciones multi-turno en asames con la plantilla de chat de Gemma 3, aprovechando que la poda de vocabulario reduce el coste de memoria sin afectar al idioma objetivo.
- Traduccion y resumen de documentos en asames: al conservar los tokens mas frecuentes del idioma, es adecuado para tareas de resumen y reescritura de textos en asames con menor huella de VRAM que el modelo base.
- Generacion de contenido editorial en asames: blogs, noticias y material divulgativo, con despliegue en infraestructura modesta gracias a los 3.712 millones de parametros.
- Procesamiento de formularios e imagenes con texto en asames: la capacidad imagen-texto heredada permite extraer y describir contenido de imagenes, aunque su calidad tras la poda no esta documentada.
- Asistente educativo en asames: explicaciones y tutoria en materias escolares, con un modelo de 4B que cabe en GPU de consumo.
- Prototipado de aplicaciones de IA en asames: ideal para entornos de investigacion o desarrollo con presupuesto de VRAM limitado, ya que el repo ocupa 7,4 GB en safetensors y puede cuantizarse a 4 bits para caber en GPUs de 8-12 GB.
- Integracion en pipelines de `text-generation-inference` y endpoints compatibles: los tags del Hub indican compatibilidad con TGI y `endpoints_compatible`, lo que facilita su despliegue como servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5-8 GB en FP16/BF16 para los 3.712 millones de parametros; alrededor de 2-3 GB con cuantizacion a 4 bits (no se publican cuantizaciones oficiales, pero el modelo es compatible con `bitsandbytes` y `torch_dtype="auto"`).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con TGI; RTX 4090 o RTX 3090 para inferencia en FP16.
- Cabe en GPU de consumo: si, en GPUs de 8-12 GB con cuantizacion a 4 bits (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB).
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-4b-it-asm-32768` | 3.712.713.072 | no disponible | asames (`as`) | Gemma Terms of Use | Hugging Face, 36 descargas |
| `google/gemma-3-4b-it` | 4.300.079.472 | no disponible en la informacion proporcionada | multilingue | Gemma Terms of Use | Hugging Face (modelo base) |
| Otras variantes trimmed de Gemma 3 4B | no disponible | no disponible | segun idioma objetivo | Gemma Terms of Use | Hugging Face (metodologia publicada por Loick Bourdois) |

La comparativa se limita al modelo base y a la familia de variantes podadas; no se dispone de datos de benchmarks para establecer diferencias de rendimiento cuantitativas.

## Limitaciones y advertencias

- La poda de vocabulario degrada el rendimiento en idiomas distintos del asames; el autor lo advierte explicitamente en la model card.
- Riesgo de alucinacion: inherente a los modelos de 4B y no cuantificado en esta variante.
- No se han publicado evaluaciones de calidad especificas para esta version podada; el rendimiento se asume similar al modelo base en asames, pero no esta verificado.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; el modelo no esta afiliado ni respaldado por Google.
- El modelo base es multimodal, pero no se documenta la calidad de la capacidad imagen-texto tras la poda.
- El contexto maximo no se especifica en la informacion proporcionada; el sufijo `32768` del nombre hace referencia al vocabulario, no a la ventana de contexto.
- El numero de descargas (36) y de likes (0) indica un uso muy limitado; no hay evidencia de comunidad ni soporte activo.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que obliga a generarlas manualmente para despliegues ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-asm-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv:2503.19786): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
