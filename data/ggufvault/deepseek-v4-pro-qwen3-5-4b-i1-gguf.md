# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF es una cuantización en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, publicada por el usuario ggufvault. El modelo base es un derivado destilado y ajustado (SFT) a partir de la familia Qwen3.5-4B de Alibaba, con linaje declarado en unsloth/Qwen3.5-4B, orientado a tareas de razonamiento, matemáticas, STEM y generación de código. El repositorio distribuye únicamente pesos cuantizados con el método iMatrix (perfil `IQ4_XS`), pensados para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que ofrece una variante de ~4,66 mil millones de parámetros (4.326.350.848 según metadatos del Hub) en un tamaño de repositorio de 2,8 GB, lo que permite ejecutar un modelo con capacidades de razonamiento y tool calling en hardware de consumo. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y soporte de entrada image-text-to-text según las etiquetas del repositorio. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parámetros totales | 4,66 B (4.326.350.848 según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (iMatrix, perfil `kaggle_27b_q8`, protección de tensores de salida/embedding en Q8_0); los K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en otro repositorio |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también etiquetado como transformers en el Hub) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration` de la familia Qwen3.5, un transformer denso de aproximadamente 4,66 B de parámetros. Según las etiquetas del repositorio, el modelo base incorpora destilación, ajuste supervisado (SFT), entrenamiento orientado a matemáticas y STEM, y una componente MTP (multi-token prediction). La plantilla de chat es ChatML con soporte de razonamiento (etiquetas think) y de tool calling mediante bloques `<tool_call>`. La plantilla Jinja2 embebida en el GGUF incluye lógica para contenido multimodal (imágenes y vídeos con tokens `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), coherente con la etiqueta image-text-to-text del repositorio.

La cuantización fue realizada por ggufvault con llama.cpp usando calibración iMatrix sobre el corpus `bartowski_v6`, una mezcla híbrida de chat multi-turno, tool calling, código y cadena de pensamiento. La composición declarada del dataset de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición completa del dataset de preentrenamiento ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think) y cadena de pensamiento.
- Matemáticas y problemas STEM, reforzados por el ajuste del modelo base.
- Generación de código, con calibración específica sobre instrucciones de Python.
- Tool calling / function calling mediante bloques `<tool_call>` en la plantilla ChatML.
- Soporte de agentes y razonamiento multi-paso, según las etiquetas reasoning y distillation.
- Capacidad multimodal image-text-to-text declarada en las etiquetas y en la plantilla Jinja2 (tokens de visión para imagen y vídeo).
- Multi-token prediction (MTP) como componente del modelo base.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el ecosistema llama.cpp/Ollama/LM Studio.

## Casos de uso

- Asistente local de razonamiento matemático: el modelo puede resolver problemas paso a paso usando el modo de pensamiento (etiquetas think), adecuado para estudiantes o desarrolladores que necesitan verificar cadenas de razonamiento sin enviar datos a la nube.
- Generación de código en estaciones de trabajo: con 4,66 B de parámetros y cuantización IQ4_XS (2,8 GB de repo), puede ejecutarse en portátiles con GPU de consumo para autocompletado y generación de funciones Python, aprovechando la calibración sobre `python_code_instructions_18k_alpaca`.
- Agentes con tool calling en local: la plantilla ChatML incluye bloques `<tool_call>` y `<tools>`, lo que permite integrar el modelo en flujos de agente que invocan APIs o funciones externas mediante llama.cpp u Ollama.
- Chat multi-turno bilingüe inglés-chino: útil para atención al cliente o soporte técnico en entornos con usuarios de ambos idiomas, aunque el contexto máximo no está documentado.
- Análisis de imágenes y vídeos en pipelines locales: la plantilla Jinja2 soporta tokens de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), lo que habilita tareas de image-text-to-text si el runtime y los proyectores multimodales están disponibles.
- Prototipado de investigación en destilación y SFT: al ser un derivado destilado de Qwen3.5-4B con ajuste SFT, sirve como referencia para estudiar el efecto de la destilación en modelos pequeños.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp/Ollama sin conexión, es apto para procesar documentación sensible en máquinas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye una imagen de referencia de benchmarks de `unsloth/Qwen3.5-4B` (figura `qwen3.5_small_size_score.png`), pero no se proporcionan valores textuales comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para el archivo IQ4_XS de 2,8 GB, más overhead de contexto KV; con contexto largo puede superar los 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el cuantizado IQ4_XS; para mayor precisión o contexto extendido, GPU de 8-12 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (GTX 1660 6 GB, RTX 2060, RTX 3060, RTX 4060, etc.), y también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF (este) | 4,66 B | no disponible | Apache 2.0 | GGUF IQ4_XS en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (base) | 4,66 B | no disponible | Apache 2.0 | Pesos completos en HF |
| unsloth/Qwen3.5-4B (linaje) | ~4 B | no disponible | Apache 2.0 | Pesos completos en HF |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF (K-Quants) | 4,66 B | no disponible | Apache 2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado principalmente en inglés y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: presente como en cualquier modelo de 4 B; el modo de razonamiento (etiquetas think) no elimina el riesgo y puede aumentar la longitud de las respuestas.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; el soporte multilingüe se limita a inglés y chino según las etiquetas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del linaje Qwen3.5.
- Caveats para producción: la cuantización IQ4_XS introduce pérdida de precisión frente a los pesos originales; la capacidad multimodal declarada depende de que el runtime (llama.cpp/Ollama) soporte los tokens de visión y los proyectores correspondientes, lo que no está garantizado por el repositorio. Las métricas de descargas y likes son cero en el momento de la consulta, lo que indica un repositorio recién creado y sin validación comunitaria.
- El repositorio se etiqueta como `transformers` pero distribuye GGUF; para usar los pesos con la librería transformers sería necesario el modelo base o convertirlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Linaje upstream: https://huggingface.co/unsloth/Qwen3.5-4B
- Variante K-Quants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
