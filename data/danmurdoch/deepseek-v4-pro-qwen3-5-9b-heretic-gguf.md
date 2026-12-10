# DanMurdoch/deepseek-v4-pro-qwen3.5-9b-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-Heretic-GGUF es una cuantizacion experimental en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un modelo multimodal de 9.197 millones de parametros que combina la identidad de la familia DeepSeek con la arquitectura Qwen 3.5. El autor de la cuantizacion es DanMurdoch, que aplica un proceso de "abliteracion" (eliminacion del comportamiento de rechazo) mediante la herramienta Heretic con la tecnica Arbitrary-Rank Ablation (ARA), y posteriormente cuantiza desde BF16 con llama.cpp.

El modelo base conserva la arquitectura transformer de Qwen 3.5 con 33 capas, una longitud de contexto de 262.144 tokens y soporte de Multi-Token Prediction (MTP) para decodificacion especulativa. Incluye un codificador de vision independiente (mmproj) que habilita el pipeline image-text-to-text, por lo que puede procesar imagenes ademas de texto. La version Heretic mantiene estas capacidades pero reduce sustancialmente las negativas a responder, lo que la orienta a experimentacion local y a casos donde se necesita un modelo sin filtros de rechazo convencionales.

La relevancia actual de esta ficha radica en que ejemplifica una tendencia creciente: modelos pequenos (9B) con contexto muy largo, vision integrada y variantes "uncensored" distribuidas en GGUF para inferencia local en hardware de consumo. No obstante, los benchmarks publicados por el autor muestran un rendimiento modesto en codigo (HumanEval 38,41%, MBPP 54%), lo que aconseja evaluarlo con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen 3.5), 33 capas, con Multi-Token Prediction (MTP) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; vision encoder en F16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen 3.5 con 33 capas y un contexto de 262.144 tokens, segun los metadatos GGUF (`qwen35.block_count = 33`, `qwen35.context_length = 262144`). Incorpora tensores MTP (`qwen35.nextn_predict_layers = 1`) que permiten decodificacion especulativa con llama.cpp mediante `--spec-type draft-mtp`. El pipeline es image-text-to-text: el repositorio incluye archivos `mmproj` extraidos del repositorio base que actuan como codificador de vision y se emparejan con cualquiera de las cuantizaciones de texto.

La modificacion Heretic aplica Arbitrary-Rank Ablation (ARA) sobre las capas 10 a 23, con pesos de preservacion de comportamiento bueno de 0,1595, de direccionamiento del mal comportamiento de 0,0016 y de sobrecorreccion relativa de 0,9949, con un vecindario de 2. El resultado reportado es una tasa de rechazo de 6 sobre 100 y una divergencia KL de 0,0421 respecto al modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens).
- Razonamiento y modo de pensamiento (el modelo base se etiqueta como "reasoning"; la model card no detalla el formato de las etiquetas think).
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text, requiere el archivo mmproj).
- Decodificacion especulativa mediante MTP, que acelera la inferencia en llama.cpp.
- Comportamiento de rechazo reducido (tasa reportada de 6/100), orientado a experimentacion sin filtros convencionales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.

## Casos de uso

- Experimentacion con modelos sin filtros de rechazo: el modelo permite estudiar el comportamiento de un LLM abliterado en entornos controlados de investigacion, comparando su tasa de rechazo (6/100) y su divergencia KL (0,0421) frente al modelo base.
- Procesamiento de documentos largos en ingles: con 262.144 tokens de contexto, puede resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Analisis de imagenes con descripcion textual: usando el archivo mmproj junto con la cuantizacion de texto, se pueden generar descripciones o responder preguntas sobre capturas, diagramas o fotografias.
- Asistente conversacional local: desplegado con llama-server, puede gestionar dialogos multi-turno en una estacion de trabajo con GPU de consumo, sin dependencia de la nube.
- Prototipado de pipelines de vision-lenguaje: util para validar integraciones image-text-to-text antes de migrar a modelos mayores, gracias a su tamano manejable (Q4_K_M de ~5,5 GB).
- Evaluacion de tecnicas de abliteracion: sirve como caso de estudio reproducible para investigadores que comparan metodos de eliminacion de rechazo (ARA frente a otras tecnicas) y su impacto en calidad (KL) y utilidad.
- Generacion de codigo en entornos de prueba: aunque su rendimiento en HumanEval es bajo (38,41%), puede usarse para generar borradores o ejemplos simples en ingles, siempre con revision humana.

## Benchmarks y rendimiento

| Dataset | Metrica | Muestras | Puntuacion |
|---|---|---:|---:|
| HumanEval | score | 164 | 38,41% |
| IFEval | score | 541 | 78,00% |
| MBPP | score | 500 | 54,00% |
| TruthfulQA | score | 817 | 66,22% |

El autor senala que el modelo fallo tareas de codigo por errores repetidos de `IndentationError: expected an indented block after 'for' statement`. No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,5 GB con Q4_K_M, ~7,1 GB con Q6_K, ~9,2 GB con Q8_0 y ~18 GB con BF16; el codificador de vision anade ~596 MB (Q8_0) o ~876 MB (F16).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o BF16 con vision; RTX 3090/4080 (16-24 GB) para Q6_K o Q8_0; A100 o H100 para despliegues concurrentes o contexto completo de 262.144 tokens.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M, y en 12-16 GB para Q6_K con vision.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y otros runners compatibles con GGUF; no se menciona soporte de vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible; el uso de MTP con `--spec-draft-n-max 4` puede reducir la latencia de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-Heretic-GGUF | ~9,2 B | 262.144 | Apache-2.0 | GGUF | Abliterado, vision, MTP |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | ~9,2 B | 262.144 | Apache-2.0 | safetensors | Modelo base sin abliterar |
| Alternativas de 9B con vision y contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- La abliteracion reduce el rechazo a un 6/100, lo que implica que el modelo puede generar contenido que los modelos convencionales rechazarian; el autor advierte que es para experimentacion y uso local bajo responsabilidad del usuario.
- Riesgo de alucinacion: el propio autor advierte que todos los LLM pueden producir resultados incorrectos con gran confianza; TruthfulQA se situa en 66,22%.
- Rendimiento debil en codigo: HumanEval 38,41% y MBPP 54,00%, con fallos por errores de indentacion, lo que lo desaconseja para generacion de codigo en produccion sin revision.
- Idiomas: solo ingles declarado; no hay soporte verificado de castellano ni de otros idiomas.
- Contexto: aunque se declaran 262.144 tokens, el ejemplo de uso de llama-server emplea `--ctx-size 8192`, y el contexto completo puede requerir mucha memoria y degradar la calidad.
- Licencia: Apache-2.0 permite uso comercial, pero la herramienta Heretic es AGPL-3.0; el autor recomienda revisar las licencias originales y cumplir las leyes aplicables.
- Es una cuantizacion experimental (creada en diciembre de 2026) con solo 2 likes y 4.058 descargas; no hay garantias de mantenimiento ni de estabilidad.
- El modelo base combina identidades DeepSeek y Qwen 3.5; conviene verificar la procedencia y los terminos del repositorio base antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/DanMurdoch/deepseek-v4-pro-qwen3.5-9b-heretic-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Heretic: https://github.com/p-e-w/heretic
- Heretic project: https://heretic-project.org/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Guia de gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/README.md
- Calibration data de Bartowski: https://huggingface.co/bartowski
- EvalScope: https://modelscope.github.io/evalscope/
- Jackrong Open Model Lab Guidance: https://huggingface.co/spaces/Jackrong/Jackrong-Open-Model-Lab-Guidance
- Paper IFEval (Zhou et al., 2023): https://arxiv.org/abs/2311.07911
