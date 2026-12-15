# ggufvault/LensVLM-9B-i1-GGUF

## Resumen

LensVLM-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal apple/LensVLM-9B, publicada por el usuario ggufvault. Se trata de un modelo vision-language de 9,41B parametros (8.953.803.264 parametros en los pesos completos segun metadatos del Hub) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, lo que lo emparenta con la familia Qwen3.5 de Alibaba. El modelo acepta entradas de imagen y texto y genera texto, por lo que su proposito es el razonamiento multimodal en local.

Esta ficha concreta corresponde a la edicion i1-GGUF con cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp e iMatrix, pensadas para despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La relevancia de esta publicacion radica en que permite ejecutar un VLM de casi 9B parametros en GPUs de consumo con 7-8 GB de VRAM, algo que el modelo original en precision completa no permite.

Es importante senalar que el repositorio es una cuantizacion de terceros (ggufvault) y no la publicacion oficial de Apple. La licencia heredada es apple-amlr, propietaria de Apple, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-language) |
| Parametros totales | 9,41B (8.953.803.264 parametros en pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecucion usan `-c 8192` |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw); los K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo ggufvault/LensVLM-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo image-text-to-text que combina un codificador visual con un decodificador de lenguaje basado en la linea Qwen3.5. El modelo base apple/LensVLM-9B tiene como linaje ascendente Qwen/Qwen3.5-9B, por lo que el backbone de lenguaje deriva de esa familia. Los tags de la model card mencionan "vision-language-model", "long-context" y "visual-text-compression", lo que sugiere tecnicas de compresion de tokens visuales para manejar contextos largos con imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se documenta en la model card ninguna innovacion tecnica concreta del entrenamiento. La unica informacion tecnica adicional disponible es sobre el proceso de cuantizacion: se usan cuantizaciones no lineales IQ* con proteccion de tensores de salida y embeddings en Q8_0, perfil "sota_protect" y corpus de referencia bartowski_v6.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (image-text-to-text).
- Capacidad de vision: el modelo procesa imagenes como entrada, segun el pipeline y los tags vision-language-model e image-text-to-text.
- Soporte de tool calling / function calling nativo, con formato ChatML y etiquetas `<tool_call>` documentadas en la model card.
- Soporte de conversaciones multi-turno con formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Capacidad de contexto largo declarada en los tags ("long-context"), aunque el valor exacto no se especifica.
- Compresion de texto visual ("visual-text-compression") segun los tags.
- Capacidades multilingues: no disponible.
- No se documenta modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Analisis de documentos escaneados en local: el modelo puede recibir imagenes de facturas, formularios o recibos y extraer texto estructurado, ejecutandose en una GPU de consumo con 7-8 GB de VRAM gracias a la cuantizacion IQ4_XS.
- Asistentes de accesibilidad: descripcion de imagenes y lectura de contenido visual para usuarios con discapacidad visual, desplegado via Ollama o LM Studio sin depender de APIs en la nube.
- Automatizacion de soporte con imagenes: atencion al cliente donde el usuario adjunta capturas de pantalla o fotos de productos y el modelo responde en conversaciones multi-turno con formato ChatML.
- Pipelines de agentes con tool calling: integracion en flujos donde el modelo decide invocar herramientas mediante `<tool_call>` y procesa resultados visuales intermedios, por ejemplo en automatizacion de tareas de escritorio.
- Clasificacion y etiquetado de imagenes en lotes: procesamiento offline de catalogos de productos o archivos fotograficos con un servidor llama-server compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Prototipado de aplicaciones VLM en entornos sin GPU de datacenter: investigadores que necesitan evaluar un VLM de 9B en un portatil o estacion de trabajo con RTX 4060/4070 antes de escalar a infraestructura mayor.
- Integracion en Open WebUI o Jan como asistente local con vision para uso personal o de equipo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,4 GB minimos con IQ4_XS (archivo de 6,08 GB) y ~7,7 GB con IQ4_NL (archivo de 6,25 GB), segun la tabla de la model card, que anade 1-2 GB de headroom para KV-cache.
- GPU recomendadas: no se especifican modelos concretos en la model card; por el rango de VRAM, encajan GPUs de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y GPUs profesionales como A10, L4 o A100/H100 con holgura.
- Cabe en GPU de consumo: si, en GPUs con al menos 8 GB de VRAM usando IQ4_XS o IQ4_NL.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap. La model card recomienda `-ngl 99` para offload completo a GPU y `--jinja` para tool calling nativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LensVLM-9B-i1-GGUF (este) | 9,41B | no disponible (ejemplos con 8192) | apple-amlr | GGUF en HF (cuantizacion de terceros) | Vision-language, tool calling, cuantizado IQ4 |
| apple/LensVLM-9B (base) | 9,41B | no disponible | apple-amlr | Pesos completos en HF | Modelo original sin cuantizar |
| Qwen/Qwen3.5-9B (linaje ascendente) | ~9B | no disponible | no disponible | HF | Backbone de lenguaje del que deriva LensVLM |
| ggufvault/LensVLM-9B-GGUF | 9,41B | no disponible | apple-amlr | GGUF K-quants (Q8_0 a Q4_K_M) | Misma base, cuantizacion estandar estatica |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia apple-amlr es propietaria de Apple; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El repositorio es una cuantizacion no oficial de terceros (ggufvault); no hay garantia de que el comportamiento coincida con el modelo original apple/LensVLM-9B.
- La cuantizacion a 4 bits (IQ4_NL, IQ4_XS) introduce perdida de precision respecto a los pesos completos; la model card no aporta metricas de degradacion.
- La longitud de contexto exacta no esta documentada; los ejemplos usan 8192 tokens, por lo que no debe asumirse un contexto mayor sin verificacion.
- Los idiomas soportados no estan documentados; el rendimiento multilingue es incierto.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas de vision cuando la imagen es de baja calidad o contiene texto pequeno.
- Sesgos conocidos: no disponible.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- El pipeline declarado en el Hub es text-generation, aunque el modelo es multimodal; conviene verificar el soporte real de imagenes en el runtime elegido (llama.cpp/Ollama pueden requerir versiones recientes con soporte VLM).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Linaje ascendente: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de K-quants: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
