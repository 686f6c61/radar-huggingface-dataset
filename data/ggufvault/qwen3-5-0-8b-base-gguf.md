# ggufvault/Qwen3.5-0.8B-Base-GGUF

## Resumen

Qwen3.5-0.8B-Base-GGUF es una distribución cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B-Base, publicada por el usuario ggufvault el 15 de diciembre de 2026. El modelo original es un modelo multimodal de Qwen (etiqueta de pipeline `image-text-to-text`) con arquitectura `Qwen3_5ForConditionalGeneration`, 872 millones de parámetros y licencia Apache 2.0, orientado a generación de texto e imagen-texto en entornos de recursos limitados.

La aportación de este repositorio es la conversión estática a cuantizaciones K-Quant mediante llama.cpp en cuatro niveles (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`), lo que permite ejecutar el modelo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gama alta. El repositorio ocupa 3,0 GB e incluye archivos `mmproj` para el componente de visión.

Es relevante ahora porque los modelos multimodales sub-1B cuantizados a 4-6 bits caben en memoria de equipos de consumo y permiten prototipar pipelines de visión-lenguaje en local, con un template de chat ChatML compatible con llamadas a herramientas y con etiquetas think para modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformador multimodal texto-imagen) |
| Parametros totales | 772.845.888 (metadatos del Hub); la model card indica 873M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en el repositorio i1-GGUF separado |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivos mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base es un transformador multimodal de 0,8B parámetros de la familia Qwen3.5, con cabeza de generación condicional (`Qwen3_5ForConditionalGeneration`) que procesa entradas de texto e imagen mediante etiquetas especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`. El repositorio no documenta detalles del preentrenamiento del modelo original (número de tokens, composición del corpus, uso de RLHF o DPO); esa información corresponde a la model card de Qwen/Qwen3.5-0.8B-Base, no incluida en la información disponible.

La cuantización se realizó con llama.cpp mediante conversión K-Quant estática. El corpus de calibración empleado es `bartowski_v6` en su variante "GGUFVault v6 Hybrid", una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, diseñada para cubrir chat multi-turno, llamadas a funciones, razonamiento matemático paso a paso y código. El template de chat ChatML de Qwen está incrustado en el GGUF (`tokenizer.chat_template`, compatible con `--jinja`) y los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto conversacional con formato ChatML y soporte de modo de razonamiento mediante etiquetas think.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con tokens de visión `<|vision_start|>`/`<|image_pad|>`/`<|vision_end|>`.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con el esquema JSON descrito en el template.
- Ejecución en agentes y razonamiento multi-paso gracias al formato de llamadas a herramientas y al modo de razonamiento.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Cuantizaciones adicionales de tipo iMatrix (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado.

## Casos de uso

- Asistente local de visión para escritorio: el modelo puede describir capturas de pantalla o imágenes adjuntas en una conversación ChatML, ejecutándose en LM Studio o Jan sobre un portátil con 8 GB de RAM.
- Clasificación y etiquetado de imágenes en pipelines de datos: usar los archivos `mmproj` para generar descripciones en lote de conjuntos de imágenes y alimentar un buscador o índice vectorial.
- Chatbot de atención al cliente en el borde: con una ventana de contexto no documentada, es adecuado para conversaciones cortas con tool calling para consultar estado de pedidos mediante funciones definidas en `<tools>`.
- Automatización de agentes sencillos: el formato `<tool_call>` del template permite integrar el modelo en un orquestador que ejecute funciones locales (lectura de archivos, consultas a API) con un presupuesto de memoria mínimo.
- Generación de código asistida en el IDE: el corpus de calibración incluye instrucciones de código Python (`python_code_instructions_18k_alpaca`) y matemáticas (`gsm8k`), lo que lo hace utilizable para autocompletado y explicación de fragmentos cortos.
- Prototipado de asistentes multimodales en Raspberry Pi o dispositivos de borde: la cuantización Q4_K_M reduce el peso a unos cientos de megabytes, permitiendo inferencia CPU en entornos sin GPU.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo para medir la degradación de calidad frente a tamaño en tareas de chat e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 3,0 GB en total, por lo que Q4_K_M debería rondar los 500-600 MB y Q8_0 alrededor de 900 MB (estimación basada en el número de parámetros, no en datos del repositorio).
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con 2-4 GB de VRAM es suficiente en teoría.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria compartida, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-Base-GGUF | 772.845.888 (873M segun model card) | No disponible | apache-2.0 | GGUF | Hugging Face |
| ggufvault/Qwen3.5-0.8B-Base-i1-GGUF | Igual (cuantizaciones iMatrix IQ4_NL, IQ4_XS, IQ3_M) | No disponible | apache-2.0 | GGUF | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | Igual (pesos originales) | No disponible | apache-2.0 | Safetensors (presumible) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio; al ser una cuantización del modelo base, hereda los sesgos del mismo, que no se detallan.
- Riesgo de alucinación: presente como en cualquier modelo de 0,8B; la cuantización K-Quant puede incrementar ligeramente los errores en tareas sensibles a precisión.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información; no asumir cobertura multilingüe completa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-0.8B-Base por si añade condiciones adicionales.
- Caveat de producción: el modelo es un "base" (no instruct), por lo que puede requerir ajuste fino o instrucciones de sistema cuidadosas para seguir instrucciones; el template ChatML está incrustado pero el modelo base no ha sido necesariamente entrenado para seguirlo de forma estricta.
- El repositorio no documenta el proceso de cuantización con métricas de perplejidad ni evaluaciones de calidad post-cuantización.
- Los archivos `mmproj` deben descargarse junto a los GGUF principales para habilitar la parte de visión; sin ellos el modelo solo procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibración `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibración `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
