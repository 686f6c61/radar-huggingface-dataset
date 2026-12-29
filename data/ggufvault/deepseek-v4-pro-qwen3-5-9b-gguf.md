# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, publicado por ggufvault. Se trata de un modelo de 9,65B parametros con arquitectura Qwen3_5ForConditionalGeneration que combina vision y texto (pipeline image-text-to-text) y que admite despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La cuantizacion es estatica (K-quants: Q8_0, Q6_K, Q5_K_M y Q4_K_M) e incluye el proyector multimodal mmproj necesario para el procesamiento de imagenes.

El modelo base es un derivado de la linea Qwen3.5-9B de Alibaba, refinado por Jackrong mediante destilacion, SFT y RL con GSPO, con etiquetas think para razonamiento explicito. Su relevancia practica reside en que ofrece capacidades de razonamiento, tool calling y vision en un tamano de 9B que cabe en GPU de consumo con cuantizaciones de 4 y 5 bits, bajo licencia Apache 2.0 y con soporte para seis idiomas (ingles, chino, coreano, japones, espanol y ruso).

El repositorio pesa 32,3 GB en total, lo que incluye todas las variantes de cuantizacion y los ficheros mmproj, no una unica descarga. La plantilla de chat es ChatML compatible con modo thinking y con llamadas a herramientas mediante bloques tool_call.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto+vision) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quants); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de texto e imagen y genera texto. El modelo incorpora un proyector multimodal (mmproj) que traduce las representaciones visuales al espacio del modelo de lenguaje; la plantilla Jinja2 incluida gestiona marcadores vision_start, image_pad, vision_end, video_pad y vision_end para insertar imagenes y videos en la conversacion. El modelo base procede de la familia Qwen3.5-9B de Alibaba, segun la linea indicada en la model card (unsloth/Qwen3.5-9B).

El entrenamiento del modelo base Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B combina destilacion, SFT y RL con GSPO, segun las etiquetas de la model card. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo DPO. La cuantizacion GGUF se realizo con llama.cpp usando un corpus de calibracion hibrido denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientado a chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y modo thinking (etiquetas think) para razonamiento explicito.
- Procesamiento de imagenes y video (pipeline image-text-to-text) mediante el proyector mmproj y los marcadores vision_start/image_pad/vision_end.
- Tool calling y function calling con bloques tool_call en JSON, integrados en la plantilla de chat.
- Razonamiento multi-paso y agentes, segun las etiquetas reasoning y distillation del modelo base.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de cuantizacion para ejecucion local en CPU y GPU con llama.cpp.

## Casos de uso

- Asistente local multimodal: el modelo puede responder preguntas sobre imagenes (capturas, diagramas, fotos) en un portatil con GPU de consumo usando Q4_K_M y el fichero mmproj, sin enviar datos a la nube.
- Atencion al cliente automatizada: conversaciones multi-turno con tool calling para consultar pedidos o abrir tickets, aprovechando la plantilla ChatML con bloques tool_call y el soporte multilingue en espanol, ingles y chino.
- Generacion de codigo asistida: el modelo base se entreno con datos de codigo (python_code_instructions_18k_alpaca en la calibracion) y admite function calling, lo que permite integrarlo en editores o pipelines de CI/CD para sugerencias y revisiones.
- Razonamiento matematico y analisis de problemas: el modo thinking con etiquetas think y la inclusion de gsm8k en la calibracion lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de analisis.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados combinando vision y generacion de texto estructurado.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse con llama.cpp/Ollama, puede usarse en instalaciones on-premise sin dependencia de APIs externas.
- Agentes automatizados multi-paso: con tool calling y razonamiento explicito, el modelo puede orquestar llamadas a herramientas en flujos de automatizacion.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada de unsloth/Qwen3.5-9B (figuras de referencia previas a la cuantizacion), pero no se proporcionan los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible con cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia (9,65B parametros): aproximadamente 10-11 GB en Q8_0, 7-8 GB en Q6_K, 6-7 GB en Q5_K_M y 5-6 GB en Q4_K_M, mas el coste adicional del proyector mmproj para vision.
- GPU recomendadas: A100, H100 o L40S para produccion y contexto largo; RTX 4090 (24 GB) para uso profesional local; RTX 3090/4080 (16-24 GB) para Q6_K/Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 3090 y 4070 Ti con Q4_K_M o Q5_K_M; en GPUs de 8 GB con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye plantilla Jinja2 lista para --jinja.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-GGUF (este) | 9,65B | no disponible | Si (mmproj) | Apache 2.0 | GGUF en HF, llama.cpp/Ollama |
| unsloth/Qwen3.5-9B | 9B (aprox.) | no disponible | Si (linea Qwen3.5) | Apache 2.0 (segun repo) | Pesos originales en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9,65B | no disponible | Si | Apache 2.0 | Pesos base en HF |

La comparativa se limita a la linea Qwen3.5-9B y su derivado DeepSeek-V4-Pro; no se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Qwen3.5-9B y entrenarse con datasets publicos (OpenHermes, gsm8k, codigo Python), es previsible sesgo hacia ingles y chino y hacia dominios de codigo y matematicas.
- Riesgo de alucinacion: como todo modelo generativo de 9B, puede inventar hechos, citas o resultados; el modo thinking no elimina este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a los seis idiomas declarados (en, zh, ko, ja, es, ru) y no hay garantias para otros.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B y de la linea Qwen3.5-9B por si anaden terminos adicionales.
- Caveats para produccion: la cuantizacion Q4_K_M/Q5_K_M introduce perdida de precision frente a los pesos originales; para vision es imprescindible cargar el fichero mmproj correspondiente; el repo pesa 32,3 GB en total, por lo que hay que descargar solo la variante y el mmproj necesarios; no hay datos publicados de benchmarks tras la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Linea upstream Qwen3.5-9B: https://huggingface.co/unsloth/Qwen3.5-9B
- Variantes iMatrix iQuant: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
