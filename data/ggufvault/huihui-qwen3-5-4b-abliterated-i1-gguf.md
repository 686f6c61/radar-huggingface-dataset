# ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF

## Resumen

`ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF` es una reedición en formato GGUF del modelo `huihui-ai/Huihui-Qwen3.5-4B-abliterated`, una variante "abliterated" (sin mecanismos de rechazo aprendidos) del `Qwen/Qwen3.5-4B` original de Alibaba Qwen. El repositorio lo publica ggufvault y ofrece pesos cuantizados con la técnica IQ4_XS mediante `llama.cpp`, orientados al despliegue local en Ollama, LM Studio, Jan y Open WebUI.

El modelo base tiene 4,54B parámetros (los metadatos del Hub registran 4.205.751.296 pesos) y arquitectura `Qwen3_5ForConditionalGeneration`, que en la plantilla de chat incorpora marcadores de visión (imágenes y vídeo) además de texto. El repo ocupa 2,7 GB, coherente con una cuantización de 4 bits con protección de tensores de salida y embedding en Q8_0.

Su relevancia radica en combinar un modelo multilingüe de tamaño medio, ejecutable en GPU de consumo, con una variante sin censura de fábrica y cuantización de tipo iMatrix, pensada para ajustar calidad frente a tamaño en un perfil de 4 bits. La licencia declarada es Apache 2.0. Los idiomas no están listados en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer; la plantilla de chat contempla imagen y vídeo) |
| Parámetros totales | 4,54B según la model card; 4.205.751.296 según metadatos del Hub |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS con protección Q8_0 en tensores de salida/embedding (perfil i1-GGUF / iMatrix); los K-quants estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M están en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen3_5ForConditionalGeneration` del Qwen3.5-4B, con plantilla de chat ChatML "Thinking-Ready" (7.756 caracteres, compatible con `--jinja`). La plantilla incluye macros para procesar contenido multimodal con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que indica soporte previsto de imágenes y vídeo en la familia base, aunque el pipeline declarado en este repo es `text-generation`.

La modificación "abliterated" proviene de huihui-ai y consiste en suprimir la dirección de rechazo del modelo, de modo que el modelo no aplique negativas por defecto ante peticiones sensibles. No se proporcionan detalles del método ni del entrenamiento en la información disponible. La cuantización IQ4_XS se generó con `llama.cpp` usando un corpus de calibración `bartowski_v6` (mezcla de chat multi-turno, tool calling, CoT matemático y código), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización aplica protección `kaggle_27b_q8` en tensores críticos. No se especifican datos sobre RLHF/DPO ni sobre el número de tokens de entrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional en formato ChatML.
- Modo de razonamiento "thinking" previsto por la plantilla (etiquetas think).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON.
- Capacidades multimodales declaradas en los tags (`image-text-to-text`) y en la plantilla (imágenes y vídeo), aunque el pipeline del repo es text-generation.
- Conversación multi-turno con rol de sistema, usuario y asistente.
- Comportamiento sin rechazo (uncensored) derivado de la modificación abliterated.
- Compatibilidad con ecosistema GGUF: Ollama, llama.cpp, LM Studio, Jan, Open WebUI.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente local: el modelo puede gestionar conversaciones multi-turno con rol de sistema y plantilla ChatML, ejecutándose en portátiles o estaciones sin GPU dedicada gracias a su tamaño de 4,54B en 4 bits.
- Asistentes de código integrados en IDE: la cuantización se calibró con código Python (`iamtarun/python_code_instructions_18k_alpaca`) y el modelo admite plantilla para tool calling, útil en plugins tipo Open WebUI o extensiones locales.
- Agentes con function calling: el formato `<tool_call>` permite encadenar llamadas a APIs locales o remotas desde un runtime como llama.cpp u Ollama.
- Análisis de imágenes en local: la plantilla soporta entrada de imagen (`image_pad`) y el modelo declara tag `image-text-to-text`; útil para clasificación o descripción de capturas en entornos con privacidad.
- Investigación sobre seguridad y alineación: la variante abliterated es útil para estudiar comportamiento sin rechazo, medir sesgos y comparar con el modelo original.
- Generación de contenido creativo sin restricciones de fábrica: guiones, narrativa o diálogo donde el modelo base aplicaría filtros, con la cautela de licencia y responsabilidad de uso.
- Despliegue en entornos sin conexión: 2,7 GB en GGUF permiten llevar el modelo en un USB y ejecutarlo en Ollama o llama.cpp sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye una figura con resultados del modelo base Qwen3.5-4B pre-cuantización, pero no se aportan números textuales verificables en esta ficha.

## Requisitos de hardware

- VRAM estimada: ~2,5-3 GB con IQ4_XS (peso del repo 2,7 GB); ~4-5 GB con overhead de contexto y KV cache en longitudes moderadas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, GTX 1660 6 GB y similares; también en Apple Silicon con 8 GB unificados o más.
- GPU profesionales: A100, H100 y L40S no son necesarias, pero pueden servir para lotes grandes.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF` | 4,54B | no disponible | Apache 2.0 | IQ4_XS con iMatrix, sin censura, GGUF |
| `huihui-ai/Huihui-Qwen3.5-4B-abliterated` | ~4,54B | no disponible | Apache 2.0 | Modelo base completo (no cuantizado) |
| `Qwen/Qwen3.5-4B` | ~4,54B | no disponible | Apache 2.0 | Original de Alibaba, con filtros de fábrica |
| `ggufvault/Huihui-Qwen3.5-4B-abliterated-GGUF` | ~4,54B | no disponible | Apache 2.0 | K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

## Limitaciones y advertencias

- La modificación abliterated elimina los rechazos aprendidos: el modelo puede generar contenido sensible sin filtrar, con implicaciones legales y éticas en producción.
- Riesgo de alucinación inherente a modelos de 4B; el modo de razonamiento no está verificado en las pruebas.
- No hay datos sobre sesgos, idiomas soportados ni longitud de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante abliterated puede requerir revisión legal según el caso de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- Aunque la plantilla incluye marcadores de visión, el pipeline declarado es text-generation y el soporte multimodal real no está documentado en el repo.
- El formato GGUF impide usar directamente el modelo con `transformers` sin reconversión; está pensado para llama.cpp y derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-abliterated-GGUF
- Perfil de ggufvault en Hugging Face: https://huggingface.co/ggufvault
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
- Open WebUI: https://openwebui.com
