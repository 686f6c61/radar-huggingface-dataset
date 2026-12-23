# Jorlen/Amuse-Glummer-30B-v1-oQ6e

## Resumen

Amuse-Glummer-30B-v1-oQ6e es una cuantización en formato MLX (oQ6e, aproximadamente 7,3 bits por peso) del fine-tune TheDrummer/Amuse-Glummer-30B-v1, orientado a escritura creativa y roleplay. El modelo original deriva de la arquitectura densa Muse Glimmer 1.5 (30B) de Meta, con codificador de visión preservado, lo que habilita entradas multimodales de tipo imagen-texto a texto. Esta versión ha sido cuantizada con la herramienta oMLX para ejecutarse en Apple Silicon.

Su relevancia radica en que permite desplegar localmente un modelo de 30B con capacidades multimodales y de conversación en equipos con memoria unificada de Apple, manteniendo intactos los pesos de visión y la plantilla de chat. El repositorio ocupa 27,2 GB y la cuantización resultante ronda los 25,3 GB.

Se trata de un artefacto derivado de otro modelo, no de un entrenamiento original: las capacidades y el comportamiento heredan del fine-tune de TheDrummer y, en última instancia, del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de vision (Muse Glimmer 1.5, 30B) |
| Parametros totales | 30B (segun nomenclatura del modelo base; no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ6e (~7,3 bpw, 6 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con terminos del modelo base de Meta) |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del fine-tune Amuse-Glummer-30B-v1, construido sobre Meta Muse Glimmer 1.5 (30B, denso con vision). La cuantizacion oQ6e conserva el codificador de vision, por lo que el pipeline `image-text-to-text` sigue operativo. No se han publicado detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

Como innovacion tecnica destacable, la model card indica que el modelo no incluye cabezas MTP en los pesos, pero al compartir arquitectura con Muse Glimmer 1.5 puede emparejarse con drafters DFlash/DFlash2 en oMLX para decodificacion especulativa, con una aceleracion estimada de 1,8x a 2x sin perdida de calidad. La plantilla de chat corresponde a Muse Glimmer / Llama 4 e incluida en `tokenizer_config.json`.

## Capacidades

- Generacion de texto conversacional y escritura creativa (fine-tune orientado a creative writing y roleplay).
- Entrada multimodal imagen-texto a texto mediante el codificador de vision preservado.
- Conversacion multi-turno con plantilla de chat Muse Glimmer / Llama 4.
- Compatible con `oMLX` y `mlx-vlm` para inferencia multimodal.
- Soporte de decodificacion especulativa mediante drafters externos DFlash/DFlash2.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion.

## Casos de uso

- Escritura creativa asistida en local: el modelo esta fine-tuneado especificamente para creative writing, por lo que puede generar relatos, dialogos y descripciones con estilo consistente en equipos Apple Silicon sin depender de la nube.
- Roleplay y personajes conversacionales: su orientacion a roleplay permite mantener personajes con plantilla de chat Muse Glimmer / Llama 4 en sesiones multi-turno.
- Analisis de imagenes con descripcion textual: al conservar el codificador de vision, puede recibir una imagen y producir descripciones, resumenes o dialogos sobre ella mediante `mlx-vlm`.
- Prototipado de asistentes multimodales en macOS: util para desarrolladores que quieran validar pipelines imagen-texto a texto en local antes de escalar a infraestructura de servidor.
- Generacion de contenido para juegos y narrativa interactiva: el fine-tune de roleplay encaja en motores de dialogo con personajes y tramas ramificadas.
- Experimentacion con decodificacion especulativa: sirve como banco de pruebas para medir aceleraciones de 1,8x a 2x con drafters DFlash/DFlash2 en oMLX.
- Evaluacion de cuantizaciones oMLX: caso de uso tecnico para comparar calidad y tamano de oQ6e frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 25,3 GB de pesos en oQ6e, mas overhead de contexto y vision; se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: equipos Apple Silicon con memoria unificada amplia (M-series Pro/Max/Ultra de 32 GB o mas). No es un formato pensado para GPU NVIDIA, ya que la libreria es `mlx`.
- Cabe en GPU consumer: si, en Apple Silicon con 32 GB o mas de memoria unificada; en GPUs NVIDIA consumer no aplica este formato.
- Opciones de despliegue: `oMLX` y `mlx-vlm` (multimodal). vLLM, llama.cpp, Ollama y TGI no son compatibles con pesos MLX.
- Latencia y throughput: no disponibles; la model card solo indica una aceleracion estimada de 1,8x a 2x con decodificacion especulativa DFlash/DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-oQ6e (este) | 30B (no verificado) | No disponible | Si (vision) | Apache 2.0 | MLX oQ6e |
| TheDrummer/Amuse-Glummer-30B-v1 | 30B (no verificado) | No disponible | Si (vision) | Apache 2.0 | Safetensors (original) |
| Muse Glimmer 1.5 (Meta) | 30B | No disponible | Si (vision) | Terminos del modelo base | No disponible |

La comparativa se limita a la cadena de derivacion conocida; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion de un fine-tune de terceros: la calidad final depende del modelo base de Meta y del trabajo de TheDrummer, no de un entrenamiento propio de este repositorio.
- La licencia Apache 2.0 del repositorio debe compatibilizarse con los terminos del modelo base de Meta; la model card pide adherirse a la licencia original del modelo base.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo orientado a roleplay y escritura creativa, puede priorizar coherencia narrativa sobre precision factual.
- No hay datos publicados sobre sesgos, idiomas soportados ni longitud de contexto.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- La decodificacion especulativa requiere un drafter externo DFlash/DFlash2, que no viene incluido en los pesos.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jorlen/Amuse-Glummer-30B-v1-oQ6e
- Modelo base (fine-tune): https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Perfil del autor del fine-tune: https://huggingface.co/TheDrummer
