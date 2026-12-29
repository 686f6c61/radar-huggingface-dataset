# ggufvault/Ornith-1.5-9B-i1-GGUF

## Resumen

Ornith-1.5-9B-i1-GGUF es una reedición cuantizada en formato GGUF del modelo multimodal Ornith-1.5-9B, publicado por ornith-ai y distribuida por el usuario ggufvault. El repositorio no contiene pesos originales, sino versiones comprimidas con cuantización IQ4_XS generadas mediante llama.cpp con una matriz de importancia (imatrix) calibrada sobre un corpus híbrido de chat, tool calling, código y razonamiento. El objetivo es permitir la ejecución local del modelo en equipos de consumo, con soporte para Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base ocupa unos 9.650 millones de parámetros (9.197.093.888 según los metadatos del Hub) y se apoya en la arquitectura Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamadas a herramientas. La cuantización IQ4_XS reduce el tamaño del repositorio a aproximadamente 6,2 GB, lo que lo hace desplegable en GPUs de gama alta para consumo y en configuraciones con 8-12 GB de VRAM.

Su relevancia actual reside en dos factores: la licencia MIT, que permite uso comercial sin restricciones, y la disponibilidad de archivos GGUF con imatrix, que preservan mejor la calidad en cuantizaciones de 4 bits que los K-quants estándar. Al pertenecer a la familia Qwen3.5, el modelo hereda capacidad multimodal (imagen y vídeo en la plantilla) y un ecosistema maduro de herramientas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9.650 millones (9.197.093.888 según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio ggufvault/Ornith-1.5-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado), compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Qwen3_5ForConditionalGeneration, una familia de transformers multimodales de Qwen. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset original ni si se emplearon técnicas de RLHF o DPO sobre el modelo base. La plantilla de chat es ChatML con etiquetas de razonamiento (think) y tokens de parada `<|im_end|>` y `<|im_start|>`. La plantilla incluye lógica explícita para contenido de imagen y vídeo mediante los tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que confirma el soporte multimodal declarado en los tags.

La innovación del repositorio está en la cuantización. Se ha aplicado una cuantización ponderada por matriz de importancia (imatrix) a IQ4_XS, con la matriz calibrada sobre `kaggle_27b_q8` y el corpus `bartowski_v6`, definido como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT). La composición del corpus de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de conversación multi-turno, llamadas a funciones, razonamiento matemático y código. El archivo `imatrix.dat` se incluye en el repositorio para reproducibilidad. La plantilla Jinja2 del chat está embebida en `tokenizer.chat_template` con 7.756 caracteres y es compatible con la opción `--jinja` de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno con formato ChatML y soporte de modo de razonamiento mediante etiquetas think.
- Comprensión de imágenes y vídeo según la plantilla multimodal (`image-text-to-text` en los tags), con conteo opcional de imágenes y vídeos en el prompt.
- Llamada a herramientas y funciones (`tool calling` / `function calling`) con formato `<tool_call>` y bloque de definición `<tools>`.
- Razonamiento matemático de cadena de pensamiento, evidenciado por la inclusión de `openai/gsm8k` en el corpus de calibración.
- Generación de código, con `python_code_instructions_18k_alpaca` también presente en la calibración.
- Integración con agentes y razonamiento multi-paso, dado que la plantilla admite system prompt, herramientas y turnos encadenados.
- Capacidades multilingües: no disponibles (no documentadas en la información proporcionada).

## Casos de uso

- Asistente de atención al cliente en local: el modelo se despliega con Ollama y gestiona conversaciones multi-turno con ChatML, manteniendo un system prompt persistente y respuesta en streaming; la licencia MIT permite uso comercial sin fricción.
- Agente con acceso a herramientas en un flujo interno: el soporte nativo de `<tool_call>` permite orquestar consultas a APIs, bases de datos o sistemas internos sin necesidad de fine-tuning adicional.
- Generación de código asistida en IDE o pipeline: la calibración sobre instrucciones de Python y su arquitectura Qwen3.5 lo hacen utilizable con extensiones tipo Continue o en tareas de revisión de código.
- Análisis de documentos e imágenes en entornos sin nube: la plantilla multimodal con tokens de imagen permite enviar capturas, diagramas o páginas escaneadas junto al prompt de texto; encaja en flujos de extracción de información sensible que no deben salir de la organización.
- Despliegue en estación de trabajo con GPU de consumo: con IQ4_XS y ~6,2 GB de repo, se ejecuta en GPUs de 8-12 GB, ideal para prototipado y desarrollo local sin coste de API.
- Evaluación de razonamiento matemático: el modo de razonamiento con etiquetas think permite comparar cadenas de pensamiento frente a otros modelos cuantizados del mismo tamaño en tareas tipo GSM8K.
- Chat embebido en herramientas de escritorio (Jan, LM Studio): usuarios no técnicos pueden cargar el GGUF y conversar o usar plantillas con herramientas directamente desde la interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card del repositorio remite a una imagen de resultados del modelo base (`assets/ornith_9b_eval.png`) alojada en ornith-ai/Ornith-1.5-9B, pero los valores concretos no se detallan en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: en torno a 5,5-6,5 GB de pesos efectivos más overhead de KV cache; con contexto corto y batch pequeño cabe en 8 GB, con margen para 12 GB.
- GPUs recomendadas: NVIDIA RTX 4070/4080/4090 (12-24 GB) para uso cómodo con contexto largo; A100, H100 o L40 para producción multiusuario.
- GPU de consumo: sí cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y Apple Silicon con 16 GB unificados o más.
- Opciones de despliegue: llama.cpp con `--jinja`, Ollama, LM Studio, Jan, Open WebUI. Para servidores con batch alto, vLLM o TGI no documentados en el repositorio; el formato GGUF está pensado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles (no se reportan cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-9B-i1-GGUF (IQ4_XS) | 9,65B | no disponible | MIT | GGUF, Ollama, llama.cpp, LM Studio |
| Ornith-1.5-9B-GGUF (K-quants) | 9,65B | no disponible | MIT | GGUF, Q8_0 a Q4_K_M |
| ornith-ai/Ornith-1.5-9B (base) | 9,65B | no disponible | MIT | safetensors, transformers |

No se dispone de información sobre otros modelos comparables de terceros en la búsqueda proporcionada; la única comparativa fiable es frente a sus propias variantes de cuantización.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni la composición lingüística del dataset original de entrenamiento; el soporte de idiomas no está confirmado.
- Riesgo de alucinación inherente a modelos de 9B en tareas de razonamiento complejo; la cuantización IQ4_XS introduce además pérdida de precisión frente a pesos completos, más apreciable en matemáticas y código.
- La cuantización imatrix está calibrada sobre un corpus concreto (bartowski_v6 con OpenHermes, GSM8K y código Python); dominios distantes de esa mezcla pueden degradarse más.
- La plantilla declarada admite imágenes y vídeo, pero el repositorio no detalla qué componentes de visión están incluidos en los archivos GGUF ni si el runtime los soporta en todas las plataformas; verificar antes de confiar en el modo multimodal.
- No se indica longitud de contexto máxima: en producción conviene fijarla empíricamente y validar con pruebas de aguja en pajar.
- Licencia MIT: sin restricciones comerciales, pero el usuario asume la responsabilidad de cumplimiento normativo (datos personales, propiedad intelectual) en los despliegues.
- Uso de etiquetas think: requiere que el plantilla/renderer del runtime las procese correctamente; algunos clientes sin soporte pueden mostrar el razonamiento como texto visible.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF
- Repositorio K-quants estándar: https://huggingface.co/ggufvault/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Matriz de calibración: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF/resolve/main/imatrix.dat
- Imagen de benchmarks del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/resolve/main/assets/ornith_9b_eval.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
