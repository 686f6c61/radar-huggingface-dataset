# ggufvault/LensVLM-9B-i1-GGUF

## Resumen

LensVLM-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo vision-language LensVLM-9B de Apple, publicada por el usuario ggufvault. Se trata de un modelo multimodal de tipo image-text-to-text que combina un backbone de lenguaje basado en la familia Qwen3.5 con un codificador visual, y que ha sido convertido a GGUF mediante llama.cpp con cuantizacion iMatrix (IQ4_NL e IQ4_XS) para su despliegue local en entornos como Ollama, LM Studio o llama.cpp.

El modelo base tiene 8.953.803.264 parametros segun los metadatos del Hub (la model card indica 9,41B, probablemente incluyendo el componente visual), una arquitectura declarada como Qwen3_5ForConditionalGeneration y capacidades de contexto largo y compresion visual de texto. Esta orientado a tareas de comprension de imagenes y conversacion multimodal, y su relevancia actual radica en que permite ejecutar un VLM de ~9B en hardware de consumo mediante cuantizacion de 4 bits.

La licencia es apple-amlr, una licencia propia de Apple que debe revisarse antes de cualquier uso comercial. El repositorio ocupa 12,3 GB e incluye ficheros GGUF junto con el proyector multimodal (mmproj) necesario para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 8.953.803.264 (metadatos Hub); 9,41B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer multimodal de tipo vision-language, con un backbone de lenguaje derivado de Qwen/Qwen3.5-9B y un codificador visual acoplado mediante un proyector (mmproj en el formato GGUF). La plantilla de chat es ChatML con soporte de razonamiento (etiquetas think) y de llamadas a herramientas, con tokens de parada `<|im_end|>` y `<|im_start|>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta cuantizacion describe el proceso de calibracion iMatrix: corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, matemáticas CoT y codigo), con 40 chunks de 512 tokens (~20.480 tokens de calibracion) y perfil de proteccion de tensores `sota_protect`. Esta calibracion afecta unicamente a la cuantizacion, no al entrenamiento del modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato ChatML.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj.
- Soporte de razonamiento con modo thinking (etiquetas think en la plantilla).
- Soporte de tool calling / function calling con formato `<tool_call>`.
- Capacidades de contexto largo (segun los tags del repositorio, sin cifra concreta).
- Compresion visual de texto (tag `visual-text-compression`).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidad de video: la plantilla Jinja contempla entradas de video (`<|video_pad|>`), aunque no se detalla el soporte efectivo.

## Casos de uso

- Asistente multimodal local: ejecutar el modelo en un portatil o estacion de trabajo con GPU de consumo para responder preguntas sobre imagenes sin enviar datos a la nube, gracias a la cuantizacion de 4 bits y al formato GGUF.
- Analisis de documentos escaneados: extraer y resumir texto de capturas o PDFs renderizados como imagen, aprovechando la capacidad de compresion visual de texto.
- Automatizacion de atencion al cliente con imagenes: gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, con soporte de tool calling para consultar sistemas internos.
- Agentes con vision en pipelines de automatizacion: integrar el modelo en flujos que requieran interpretar imagenes y ejecutar funciones (por ejemplo, clasificar tickets con adjuntos y llamar a APIs de gestion).
- Prototipado e investigacion en vision-language: evaluar un VLM de ~9B en local con llama.cpp u Ollama antes de escalar a infraestructura mayor, gracias a la disponibilidad de cuantizaciones IQ4.
- Generacion asistida de codigo con contexto visual: describir diagramas o interfaces en imagenes y obtener codigo o explicaciones, combinando las capacidades de codigo del backbone Qwen3.5 con la entrada visual.
- Despliegue en entornos con requisitos de privacidad: usar LM Studio, Jan u Open WebUI para procesar imagenes confidenciales en local sin salida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el proceso de calibracion de la cuantizacion (corpus, chunks y perfil de proteccion de tensores), sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB para los ficheros IQ4_XS/IQ4_NL de ~9B, mas el proyector mmproj y el espacio de contexto (no se proporcionan cifras oficiales).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs de consumo de 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 8 GB o mas de VRAM usando cuantizacion IQ4; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); el repositorio es compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LensVLM-9B-i1-GGUF (este) | ~8,95B (9,41B segun card) | no disponible | apple-amlr | GGUF (IQ4_NL, IQ4_XS) |
| LensVLM-9B-GGUF (K-quants) | ~8,95B | no disponible | apple-amlr | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| apple/LensVLM-9B (base) | ~8,95B | no disponible | apple-amlr | Pesos originales (transformers) |
| Qwen/Qwen3.5-9B (lineage) | ~9B | no disponible | no disponible | no disponible |

La comparativa con otros VLM de tamano similar (por ejemplo, modelos de 7-9B con vision) no esta disponible en la informacion proporcionada; solo se conocen las variantes del propio LensVLM-9B y su modelo de origen Qwen3.5-9B.

## Limitaciones y advertencias

- Licencia apple-amlr: es una licencia propia de Apple cuyos terminos deben revisarse con detalle antes de uso comercial o redistribucion.
- Sesgos conocidos: no disponible; no se documentan sesgos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y vision-language; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto concreta, lo que dificulta planificar despliegues multilingues o de contexto largo.
- La cuantizacion IQ4 introduce perdida de precision respecto al modelo original; para tareas sensibles conviene comparar con las versiones K-quants del repo ggufvault/LensVLM-9B-GGUF.
- El modelo requiere el fichero mmproj adicional para el procesamiento de imagenes; sin el, solo funcionaria como modelo de texto.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas multimodales no esta verificado.
- La model card indica 9,41B parametros mientras los metadatos del Hub indican 8.953.803.264; la discrepancia no se explica en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Variante K-quants: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Lineage Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
