# jjmm/Qwen3-Coder-30B-A3B-Instruct-abliterated

## Resumen

Qwen3-Coder-30B-A3B-Instruct-abliterated es una variante "abliterada" (sin mecanismos de rechazo) del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, publicada por el usuario jjmm en Hugging Face y derivada a su vez de la version de huihui-ai. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 30.532.122.624 parametros totales almacenados en el repositorio, orientado a generacion de texto y codigo, con soporte de modo de razonamiento (etiquetas think) y una licencia Apache 2.0.

La relevancia de esta publicacion radica en que aplica la tecnica de abliteration sobre un modelo coder de gran tamano para eliminar las negativas (refusals) del modelo original sin reentrenar. El resultado es un checkpoint que conserva la estructura del Qwen3-Coder base pero modifica las direcciones internas asociadas a rechazos, lo que lo hace interesante para investigacion de alineacion, evaluacion de seguridad y casos donde las restricciones del modelo original bloquean tareas legitimas de analisis.

La ficha se basa unicamente en los metadatos del Hub y en la model card proporcionada; no se dispone de datos detallados de entrenamiento, benchmarks ni especificaciones completas del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (modelo tipo transformer con mezcla de expertos, tag `qwen3_moe`) |
| Parametros totales | 30.532.122.624 (segun metadatos del Hub) |
| Parametros activos | no disponible (el identificador "30B-A3B" del modelo base sugiere del orden de 3B activos, aunque no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no detallada en la card; la card de referencia de huihui-ai incluye ejemplo con cuantizacion 4-bit via BitsAndBytes (`load_in_4bit`, doble cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 61.1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 MoE del checkpoint base Qwen/Qwen3-Coder-30B-A3B-Instruct. El repositorio declara la clase `qwen3_moe` y una libreria de carga mediante `transformers`, con pesos en formato safetensors. Al ser un derivado por abliteration, el procedimiento no realiza un nuevo preentrenamiento completo, sino que modifica los pesos mediante la tecnica de abliteration aplicada con un metodo "nuevo y mas rapido" (segun la card de huihui-ai), basado en el proyecto remove-refusals-with-transformers de Sumandora, que no depende de TransformerLens.

La model card indica que se trata de una implementacion "cruda, proof-of-concept" para eliminar rechazos de un LLM. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones adicionales del derivado distintas de la propia abliteration.

## Capacidades

- Generacion de texto y codigo en ingles (etiqueta de idioma `en`).
- Modo de razonamiento configurable: la card de huihui-ai muestra el uso de `enable_thinking` en el chat template, lo que permite activar o desactivar el bloque de razonamiento (etiquetas think).
- Conversacion multi-turno mediante `apply_chat_template`.
- Comportamiento "uncensored": la abliteration elimina los rechazos del modelo base, lo que permite responder a peticiones que el modelo original bloquearia.
- Inferencia con cuantizacion 4-bit via BitsAndBytes (ejemplo oficial con `bnb_4bit_compute_dtype=torch.bfloat16` y doble cuantizacion).
- Soporte de streaming de tokens con `TextStreamer` personalizado (incluido en la card de referencia).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision ni audio, aunque el modelo base Qwen3-Coder esta orientado a tareas de codigo.

## Casos de uso

- Investigacion de alineacion y seguridad: evaluar como cambia el comportamiento de un modelo coder al eliminar las direcciones de rechazo, comparando respuestas con el checkpoint base Qwen3-Coder-30B-A3B-Instruct.
- Red teaming y analisis de robustez: generar prompts adversarios y estudiar la tasa de cumplimiento del modelo abliterado frente al original en un marco controlado.
- Generacion de codigo sin filtros de rechazo: en entornos de desarrollo donde las negativas del modelo base interrumpen tareas legitimas (por ejemplo, analisis de vulnerabilidades o generacion de exploits en un contexto de pentest autorizado).
- Asistencia de programacion en ingles: completar funciones, explicar codigo y refactorizar mediante el chat template con modo think activado o desactivado segun la necesidad de razonamiento.
- Despliegue local con Ollama: la card de referencia indica que existe la variante `huihui_ai/qwen3-coder-abliterated` ejecutable con `ollama run`, util para prototipado rapido en estaciones de trabajo.
- Evaluacion comparativa de derivados: usar este checkpoint como referencia para medir el impacto de la abliteration en benchmarks de codigo frente al modelo original.
- Analisis de contenido sensible en investigacion academica: estudiar respuestas del modelo a temas restringidos en entornos de laboratorio con fines de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 30.532.122.624 parametros totales, en bfloat16 los pesos ocupan aproximadamente 61 GB; con cuantizacion 4-bit (BitsAndBytes) se reduce a aproximadamente 15-16 GB de pesos mas overhead de activaciones y KV cache.
- GPU recomendadas: para precision completa bf16, GPU con 80 GB (A100, H100) o reparto multigpu; para 4-bit, GPU consumer de gama alta con 24 GB (RTX 4090, RTX 3090) es plausible, aunque la informacion disponible no confirma requisitos minimos oficiales.
- Cabida en GPU consumer: si, previsiblemente en RTX 4090/3090 con cuantizacion 4-bit; no se dispone de mediciones oficiales.
- Opciones de despliegue: `transformers` con `BitsAndBytesConfig` y `device_map="balanced"` (ejemplo en la card); Ollama mediante `huihui_ai/qwen3-coder-abliterated`; otros motores (vLLM, llama.cpp, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; la card de referencia incluye codigo para medir tiempo hasta el primer token y tokens por segundo con un `TextStreamer` personalizado, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jjmm/Qwen3-Coder-30B-A3B-Instruct-abliterated | 30.532.122.624 | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la informacion) |
| huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated | no disponible en la informacion (mismo base) | no disponible | Apache 2.0 | Hugging Face y Ollama |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | no disponible en la informacion (mismo identificador 30B-A3B) | no disponible | Apache 2.0 | Hugging Face (modelo base oficial) |

Los tres comparten el mismo modelo base y licencia Apache 2.0; la diferencia principal es que los dos derivados aplican abliteration sobre el checkpoint oficial.

## Limitaciones y advertencias

- La abliteration es una tecnica "cruda, proof-of-concept" segun la propia card: puede degradar la calidad general del modelo y aumentar la generacion de contenido danino o falso.
- Riesgo elevado de alucinacion y de respuestas no seguras al haberse eliminado los mecanismos de rechazo; no se recomienda su uso en produccion orientada al publico sin filtros externos.
- Sesgos: no se documenta evaluacion de sesgos en la informacion disponible.
- Idioma: la etiqueta oficial es solo `en`; el rendimiento en castellano u otros idiomas no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor original (huihui-ai) recomienda tratar el modelo como experimental; verificar la licencia del modelo base Qwen antes de produccion.
- La card enlazada es la de huihui-ai, no una card propia de jjmm; faltan especificaciones de contexto, benchmarks y detalles de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en la informacion disponible, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jjmm/Qwen3-Coder-30B-A3B-Instruct-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Derivado de referencia (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated
- Licencia: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE
- Repositorio de la tecnica: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/qwen3-coder-abliterated
