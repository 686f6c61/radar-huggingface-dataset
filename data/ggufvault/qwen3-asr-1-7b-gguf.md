# ggufvault/Qwen3-ASR-1.7B-GGUF

## Resumen

Qwen3-ASR-1.7B-GGUF es la versión cuantizada en formato GGUF del modelo Qwen/Qwen3-ASR-1.7B, un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta corresponde al repositorio publicado por el usuario ggufvault, que ha convertido los pesos originales a cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp, con el objetivo de permitir su despliegue local en entornos con recursos limitados.

El modelo base emplea la arquitectura `Qwen3ASRForConditionalGeneration` (identificador `qwen3_asr`), con aproximadamente 2.350 millones de parámetros según la model card del cuantizador (2.031.739.904 pesos según los metadatos del Hub), y está orientado a tareas de transcripción de audio a texto. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para integrar ASR en pipelines locales sin depender de servicios en la nube.

La versión GGUF mantiene el formato de prompt ChatML del modelo original e incluye soporte declarado para tool calling. El repositorio ocupa 7,2 GB en total e incluye los cuatro archivos cuantizados, siendo Q4_K_M (1,51 GB) la opción recomendada por el autor para uso diario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (`qwen3_asr`) |
| Parametros totales | 2,35B (model card) / 2.031.739.904 pesos (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo conditional generation especializado en reconocimiento automático del habla, identificado en la model card como `Qwen3ASRForConditionalGeneration` con arquitectura `qwen3_asr`. La versión aquí descrita no es un entrenamiento nuevo, sino una conversión de los pesos originales de Qwen a formato GGUF mediante cuantización estática K-Quant con llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La contribución técnica de este repositorio es la propia cuantización: los archivos K-Quant (Q4_K_M, Q5_K_M, Q6_K, Q8_0) están optimizados para ejecutarse tanto en CPU como en GPU (Metal, CUDA, Vulkan, AVX2/AVX512). La model card menciona además que las variantes I-Quant (IQ4_NL, IQ4_XS, IQ3_M, IQ2_M) ofrecen mejor calidad por bit a ≤4,5 bpw mediante matrices de importancia, aunque este repositorio no las incluye. El formato de prompt es ChatML, con soporte documentado para tool calling mediante bloques `<tools>` y `<tool_call>`.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, tarea principal del modelo base.
- Generación de texto conversacional mediante formato ChatML.
- Soporte de tool calling / function calling, según el formato documentado en la model card.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y KoboldCpp.
- Compatibilidad con endpoints OpenAI a través de `llama-server`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio nativo adicional: no disponible en la información proporcionada.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo puede ejecutarse en un portátil con GPU de consumo usando Q4_K_M (1,51 GB) y convertir audio a texto sin enviar datos a la nube.
- Subtitulado automático de vídeos: integración en pipelines de postproducción donde se requiere transcripción por lotes con un modelo ligero que quepa en VRAM modesta.
- Asistentes de voz en dispositivos edge: despliegue con Ollama o llama.cpp en equipos con 2-3 GB de memoria disponible, adecuado para prototipos de interfaces conversacionales.
- Generación de actas y resúmenes a partir de audio: combinación del ASR con el formato ChatML para encadenar transcripción y generación de texto en un mismo runtime.
- Automatización de atención al cliente por voz: uso del soporte de tool calling para enrutar consultas transcritas hacia funciones externas (CRM, bases de conocimiento).
- Investigación en ASR: evaluación de cuantizaciones K-Quant sobre un modelo de 2,35B para estudiar la degradación de calidad entre Q8_0 y Q4_K_M en tareas de transcripción.
- Prototipado rápido con LM Studio o Jan: búsqueda del repositorio dentro de la interfaz y ejecución con offload completo a GPU sin configuración manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta `eval-results` pero no presenta tablas con métricas (WER, MMLU, etc.) en el contenido proporcionado. Tampoco se ofrecen cifras de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM mínima estimada según cuantización: Q8_0 ~2,8 GB; Q6_K ~2,4 GB; Q5_K_M ~2,3 GB; Q4_K_M ~2,1 GB (cifras de la model card, incluyendo margen para KV-cache).
- Tamaño de archivo: Q8_0 2,17 GB; Q6_K 1,82 GB; Q5_K_M 1,66 GB; Q4_K_M 1,51 GB.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 3 GB de VRAM puede ejecutar Q4_K_M con offload completo; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes.
- GPU recomendadas para mayor velocidad: RTX 4090, A100, H100 (con `-ngl 99` para offload completo), aunque el modelo es lo bastante pequeño para no requerirlas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/Qwen3-ASR-1.7B-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp, Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Aceleración: Metal, CUDA, Vulkan, AVX2/AVX512 según la model card; se recomienda Flash Attention cuando el runtime lo soporte.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de ASR (como Whisper de OpenAI) que permitan una comparación rigurosa. Se puede señalar únicamente que, frente a Whisper large-v3 (1,55B parámetros, licencia MIT), este modelo ofrece un tamaño similar y licencia Apache 2.0, pero sin datos de WER publicados en esta ficha no es posible establecer una comparación de calidad.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (WER u otras) para las cuantizaciones; se desconoce la degradación real respecto al modelo base en BF16.
- El pipeline declarado en el Hub es `text-generation`, lo que puede generar confusión al buscar el modelo para tareas de ASR; conviene verificar la integración con el runtime antes de usarlo en producción.
- Los idiomas soportados no están documentados en la información disponible; no se puede garantizar cobertura multilingüe.
- La longitud de contexto no está especificada; el ejemplo de la model card usa 8192 tokens, pero no se confirma como máximo.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en audio con ruido o acentos no representados en el entrenamiento original.
- Sesgos: no disponibles en la información proporcionada; se recomienda evaluar sobre el dominio objetivo antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de terceros conviene conservar la atribución al modelo base Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la calidad de la conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
