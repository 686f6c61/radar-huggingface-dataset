# ggufvault/Qwen3.5-9B-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-9B-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo Qwen3.5-9B de Alibaba (Qwen), generadas por el usuario ggufvault mediante llama.cpp con cuantización ponderada por matriz de importancia (imatrix). El repositorio ofrece los formatos `IQ4_NL` e `IQ4_XS`, orientados a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base cuenta con 9.650 millones de parámetros (los metadatos del Hub informan de 9.197.093.888 pesos) y una arquitectura `Qwen3_5ForConditionalGeneration`, que la plantilla de chat y los tags del repositorio asocian a entrada multimodal de imagen y vídeo (`image-text-to-text`, tokens `vision_start`/`image_pad`/`video_pad`). El repositorio ocupa 13 GB e incluye la plantilla de chat ChatML de Qwen y el fichero de calibración `imatrix.dat`.

Su relevancia ahora es práctica: permite ejecutar un modelo de 9,65 B con capacidades conversacionales, de tool calling y de razonamiento en hardware de consumo, reduciendo el peso a formatos de 4 bits con protección de tensores críticos. La licencia Apache 2.0 elimina fricción para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForConditionalGeneration` (Qwen3.5); multimodal imagen y vídeo según la plantilla de chat |
| Parametros totales | 9,65 B (9350 M según el modelo; 9.197.093.888 pesos en los metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con imatrix); el mismo autor publica Q8_0, Q6_K, Q5_K_M y Q4_K_M en un repositorio separado |
| Idiomas soportados | No disponible (la ficha del repositorio cuantizado no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también etiquetado como `transformers` por la librería declarada |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea la arquitectura `Qwen3_5ForConditionalGeneration`, de tipo transformer y multimodal: la plantilla Jinja2 incrustada en el GGUF contempla bloques `image` y `video` convertidos en `vision_start`/`image_pad`/`vision_end` y `vision_start`/`video_pad`/`vision_end`, lo que confirma el soporte de entrada de imagen y vídeo. No se dispone de datos sobre número de capas, dimensiones ocultas, mecanismo de atención ni ventana de contexto en la información proporcionada. El modelo deriva de `Qwen/Qwen3.5-9B-Base` y el procedimiento de post-entrenamiento (RLHF, DPO u otros) no disponible.

Esta variante concreta es una cuantización de 4 bits realizada con llama.cpp mediante importancia de matriz (`imatrix`), con `sota_protect` sobre tensores críticos. La calibración usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, código y cadena de pensamiento), construido a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 fragmentos de 512 tokens (unos 20.480 tokens de calibración). El GGUF incrusta la plantilla de chat ChatML de Qwen (7.756 caracteres), lista para modos de razonamiento con etiquetas think, y define como tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto conversacional multi-turno con formato ChatML.
- Razonamiento con modo de pensamiento (etiquetas think), según la plantilla de chat etiquetada como "Thinking-Ready".
- Tool calling y function calling: la plantilla admite un bloque `# Tools` con JSON y respuestas `<tool_call>` con nombre y argumentos.
- Entrada multimodal de imagen y vídeo, inferida de la plantilla de chat y de los tags `image-text-to-text`.
- Generación de código y matemáticas, inferido del corpus de calibración (Python y GSM8K) y de los tags del repositorio.
- Compatibilidad con endpoints y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local de atención al cliente: el modelo mantiene conversaciones multi-turno con formato ChatML y permite fijar un prompt de sistema; encaja en equipos con GPU de consumo donde se quiera evitar enviar datos a la nube.
- Agentes con llamadas a herramientas: el soporte nativo de `<tool_call>` permite construir agentes que consulten APIs, bases de datos o funciones internas con el bloque `# Tools` en el prompt de sistema.
- Análisis de capturas y vídeo corto: la plantilla de chat admite entradas de imagen y vídeo, útil para extracción de información de documentos escaneados o revisión de fotogramas.
- Automatización de revisión de código: con 9,65 B en 4 bits, el modelo puede desplegarse en portátiles o estaciones de trabajo para sugerencias de Python y explicación de parches dentro de flujos de desarrollo.
- Resolución de problemas matemáticos con razonamiento: el modo de pensamiento con etiquetas think permite trabajar con problemas tipo GSM8K en local, con el prompt y tokens de parada ya incrustados en el GGUF.
- Chat embebido en aplicaciones de escritorio: la integración directa con llama.cpp, Ollama y LM Studio facilita incrustar una experiencia de chat en herramientas internas sin infraestructura GPU dedicada.
- Experimentación con cuantizaciones: el repositorio incluye `imatrix.dat` y una descripción completa de la metodología, lo que permite auditar y reproducir la cuantización.

## Benchmarks y rendimiento

La model card no reproduce resultados numéricos propios; remite a una imagen externa de puntuaciones del modelo base (`qwen3.5_small_size_score.png`) y etiqueta el repositorio con `eval-results`, sin valores tabulados disponibles.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `IQ4_NL`/`IQ4_XS`: el repositorio completo ocupa 13 GB; los ficheros de 4 bits rondan, de forma estimada a partir de 9,65 B parámetros, unos 5-6 GB de pesos más overhead de contexto KV.
- GPU recomendadas: no disponible en la documentación; el tamaño de 4 bits permite inferencia en GPU de consumo de gama alta (12-24 GB) y en GPUs de datacenter (A100, H100) para mayor margen de contexto.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más según el tamaño de contexto elegido; la documentación no lo confirma.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la propia model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-i1-GGUF (IQ4) | 9,65 B | No disponible | Apache 2.0 | GGUF para llama.cpp, Ollama, LM Studio |
| ggufvault/Qwen3.5-9B-GGUF (K-Quants) | 9,65 B | No disponible | Apache 2.0 | GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3.5-9B (base original) | 9,65 B | No disponible | Apache 2.0 | Pesos sin cuantizar en Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9,65 B | No disponible | No disponible | Modelo upstream sin ajuste conversacional |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce pérdida de precisión frente al modelo original; el alcance de la degradación en IQ4_NL e IQ4_XS no está cuantificado en la documentación.
- Los benchmarks del modelo base solo se enlazan como imagen; no hay cifras verificables en el repositorio.
- La ventana de contexto y la lista de idiomas no están documentadas en esta ficha.
- El modelo puede alucinar; conviene validar salidas en tool calling y en razonamiento multietapa antes de automatizar.
- El uso de la entrada de vídeo depende de los límites de tokens de visión del runtime y de la plantilla incrustada; no se documenta el límite de imágenes o fotogramas.
- Licencia Apache 2.0 en el repositorio cuantizado; los derechos sobre el modelo base no se detallan en la ficha.
- El repositorio registra 2.809 descargas y 0 likes a fecha de 28 de diciembre de 2026, con lo que existe poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero de calibración: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF/resolve/main/imatrix.dat
- Cuantizaciones K-Quants del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
