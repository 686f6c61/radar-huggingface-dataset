# achu-mohith/sys-one-qwen3.5-4b

## Resumen

System One Qwen3.5-4B es un paquete de pesos publicado por el usuario achu-mohith que preserva los pesos y la configuracion originales del modelo Qwen3.5-4B de Qwen, en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. No se trata de un ajuste fino ni de una modificacion de la arquitectura: la model card indica explicitamente que se conservan los pesos de vision y de lenguaje del modelo upstream, por lo que su comportamiento es el del modelo base.

El modelo es multimodal (pipeline `image-text-to-text`) y esta pensado para cargas de trabajo que combinan texto e imagen. La model card menciona un caso de uso concreto: una tarea de extraccion solo de texto en un contexto de concurso, para la que recomienda servirlo con vLLM 0.34.0 y la opcion `--language-model-only`, temperatura cero y salida en formato JSON segun un esquema de documento.

Por su tamano (unos 4.660 millones de parametros) y su licencia Apache 2.0, es un candidato razonable para despliegues en una sola GPU, aunque la informacion disponible sobre benchmarks, idiomas y detalles de entrenamiento es muy limitada: la model card no aporta esos datos y el repositorio no incluye resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + lenguaje), familia Qwen3.5; detalles no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors sin cuantizar; 9,3 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de la familia Qwen3.5 con pesos de vision y de lenguaje, empaquetados tal cual desde la revision upstream indicada. El pipeline declarado es `image-text-to-text`, lo que confirma la presencia de un codificador de imagen junto al modelo de lenguaje. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El unico detalle tecnico relevante que aporta la model card es de comportamiento en generacion: la plantilla de chat desactiva el modo de razonamiento (thinking) por defecto, aunque el llamante puede solicitarlo de forma explicita mediante las etiquetas think. Tambien se recomienda el uso de vLLM 0.34.0 con `--language-model-only` para cargas de trabajo puramente textuales, lo que sugiere que el modelo puede servirse omitiendo la torre de vision para reducir memoria y latencia.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text).
- Modo de razonamiento opcional: desactivado por defecto en la plantilla de chat, activable mediante las etiquetas think.
- Salida estructurada en JSON cuando se le indica un esquema de documento y temperatura cero, segun el caso de uso descrito en la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Extraccion de datos de documentos: el modelo puede recibir un documento (texto o imagen) y devolver un objeto JSON ajustado a un esquema predefinido, con temperatura cero para maximizar la determinacion de la salida. Es el caso de uso que la propia model card documenta.
- Procesamiento por lotes con vLLM: al poder servirse con `--language-model-only`, encaja en pipelines de extraccion masiva de texto donde no se necesita la parte de vision y se quiere minimizar el uso de VRAM.
- Digitalizacion de formularios y facturas: combinando la entrada de imagen con la salida JSON estructurada, puede emplearse para convertir documentos escaneados en registros procesables.
- Asistente conversacional de proposito general: el modelo base conserva su capacidad de dialogo multi-turno, aunque la longitud de contexto no esta documentada y debe verificarse antes de disenar conversaciones largas.
- Clasificacion y etiquetado de contenido mixto texto-imagen: util en tareas de moderacion o catalogacion donde se necesita una descripcion textual breve y controlada.
- Prototipado e investigacion: al ser un paquete con licencia Apache 2.0 y pesos en safetensors, sirve como punto de partida reproducible para experimentos que necesiten exactamente la revision upstream indicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (bf16/fp16): aproximadamente 9,3 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 11 y 14 GB segun longitud de contexto.
- Cuantizacion: no se ofrecen versiones cuantizadas en el repositorio; seria necesario generarlas (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- GPU recomendadas: A100 40 GB, H100 o L40S para despliegues de produccion; una RTX 4090 (24 GB) es suficiente para inferencia en bf16.
- GPU de consumo: cabe en tarjetas con 16 GB o mas en bf16; en tarjetas de 8-12 GB requeriria cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM 0.34.0 (recomendado por el autor, con `--language-model-only` para uso solo textual), transformers; otras opciones como llama.cpp, Ollama o TGI no estan confirmadas para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| System One Qwen3.5-4B | ~4,66 B | no disponible | Apache 2.0 | Paquete de pesos del Qwen3.5-4B upstream, multimodal |
| Qwen3.5-4B (upstream) | ~4,66 B | no disponible | Apache 2.0 | Modelo original del que deriva este paquete |
| Alternativas de ~4 B multimodales | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La unica comparacion fiable es con el propio modelo base: este repositorio no introduce cambios en los pesos, por lo que su rendimiento deberia coincidir con el de Qwen/Qwen3.5-4B en la revision indicada.

## Limitaciones y advertencias

- No es un ajuste fino: cualquier expectativa de comportamiento especializado respecto al Qwen3.5-4B original carece de base en la informacion disponible.
- Repositorio practicamente sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin resultados de evaluacion publicados.
- No se documentan sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion inherente al modelo base, no mitigado de forma especifica; la recomendacion de temperatura cero y esquema JSON ayuda a acotar la salida en tareas de extraccion.
- El modo de razonamiento esta desactivado por defecto; si se necesita, hay que solicitarlo explicitamente con las etiquetas think.
- Licencia Apache 2.0 permite uso comercial, pero la model card pide preservar la licencia original de Qwen; conviene revisar los terminos del modelo upstream.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de documentacion adicional hacen recomendable verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/achu-mohith/sys-one-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision upstream referenciada: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` (en el repositorio de Qwen)
- vLLM: https://github.com/vllm-project/vllm
