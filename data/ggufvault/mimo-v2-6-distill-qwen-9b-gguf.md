# ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal MiMo-V2.6-Distill-Qwen-9B, desarrollado por Xiaomi (repositorio oficial XiaomiMiMo) y destilado a partir de la familia Qwen3.5. Esta publicacion concreta la mantiene el usuario ggufvault y pone a disposicion pesos estaticos K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para ejecutarse en llama.cpp, Ollama, LM Studio y otros runtimes locales compatibles con GGUF.

El modelo combina entrada de texto e imagen (pipeline image-text-to-text) con capacidades orientadas a agentes, uso de herramientas (tool calling) y generacion de codigo, lo que lo hace adecuado para despliegues de IA local en entornos donde no es viable depender de una API en la nube. Con aproximadamente 9.410 millones de parametros segun la model card y 8.953.803.264 parametros de pesos completos segun los metadatos del Hub, se situa en la franja de modelos de 9B que pueden ejecutarse en GPU de consumo con cuantizaciones agresivas.

La relevancia inmediata reside en el ecosistema: al estar cuantizado en GGUF con plantilla ChatML y soporte de `think` (etiquetas think), puede integrarse directamente en stacks como Ollama o LM Studio sin reentrenamiento ni conversion adicional, manteniendo la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 9,41B (model card); 8.953.803.264 parametros de pesos completos en metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estaticos) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para la parte de vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa texto e imagenes en entrada y genera texto. La componente de vision se distribuye mediante un fichero `mmproj` separado en el repo GGUF, lo que permite a llama.cpp proyectar caracteristicas visuales al espacio del modelo de lenguaje. La model card indica que el modelo deriva de `XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B`, a su vez basado en `Qwen/Qwen3.5-9B`. El prompt usa plantilla ChatML con tokens EOS `[|im_end|]` e `[|im_start|]`, compatible con modos de razonamiento (etiquetas think).

Respecto al entrenamiento, la model card de esta cuantizacion no detalla tokens de entrenamiento, composicion del dataset del modelo base ni si hubo RLHF o DPO. Si menciona que el proceso incluye destilacion y supervised fine-tuning (etiquetas `distillation`, `supervised-fine-tuning`) y que la calibracion de las cuantizaciones se realizo sobre el corpus `bartowski_v6` (mezcla de chat, tool calling, codigo y chain-of-thought) con `--chunks 40` y `--chunk 512`, esto es, unos 20.480 tokens de calibracion. Los parametros de muestreo por defecto en `generation_config.json` son temperatura 0.6, top_p 0.95 y top_k 20.

## Capacidades

- Generacion de texto conversacional multi-turno compatible con plantilla ChatML.
- Comprension de imagenes (pipeline image-text-to-text), con soporte de `mmproj` para llama.cpp.
- Uso de herramientas (tool calling / function calling) segun el ejemplo de plantilla incluido en la model card.
- Orientado a tareas agenticas (etiqueta `agentic`) y razonamiento multi-paso mediante etiquetas think.
- Generacion de codigo (etiquetas `code` y dataset de calibracion con instrucciones Python).
- Capacidad de razonamiento matematico (calibracion con `openai/gsm8k`).
- Posible soporte multimodal adicional de audio y video segun la plantilla Jinja2, que contempla `audio`, `input_audio`, `video`, aunque la informacion sobre su disponibilidad efectiva no esta detallada.
- Compatibilidad con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente local con vision: el modelo puede recibir capturas de pantalla o fotografias junto con instrucciones de texto para describir contenido, extraer informacion o responder preguntas sobre la imagen, ejecutandose en local via llama.cpp u Ollama.
- Automatizacion de agente de codigo con tool calling: gracias al formato de herramientas de la plantilla ChatML, puede invocar funciones definidas por el desarrollador (por ejemplo, ejecutar consultas a APIs internas) en flujos multipaso dentro de un IDE o CI/CD.
- Atencion al cliente offline: la plantilla ChatML y la ventana de contexto permiten mantener conversaciones multi-turno en sistemas embebidos o entornos con requisitos de privacidad, aunque la longitud exacta de contexto no esta publicada.
- Analisis de documentos con imagenes: al aceptar entradas mixtas texto/imagen, sirve para extraer datos de facturas, tickets o formularios escaneados en un pipeline local.
- Generacion y revision de codigo en local: las etiquetas `code` y el entrenamiento sobre `python_code_instructions_18k_alpaca` sugieren buen rendimiento en tareas de generacion de codigo Python, adecuado para ONGs o proyectos con presupuesto limitado de API.
- Tutor o asistente de razonamiento paso a paso: el modo think permite descomponer problemas matematicos o logicos, util en contextos educativos o documentacion tecnica.
- Prototipado de agentes multimodales en investigacion: la combinacion de vision, tool calling y GGUF facilita experimentar con arquitecturas de agentes sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB para Q8_0, 8 GB para Q6_K, 6,5 GB para Q5_K_M y 5,5 GB para Q4_K_M, mas el fichero `mmproj` (adicional, del orden de cientos de MB a 1-2 GB segun version).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080/4070 Ti Super para Q8_0; RTX 3090 o A100/H100 si se busca mayor margen y contextos largos.
- Cabe en GPU de consumo: si, en GPUs de 8-12 GB con cuantizaciones Q4_K_M o Q5_K_M; en 16-24 GB con comodidad para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye pesos GGUF y `mmproj` para vision.
- Latencia y throughput: no disponibles; dependen fuertemente del hardware y de la cuantizacion elegida.
- Tamano del repo: 30,9 GB en total, al contener multiples cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-GGUF (este) | 9,41B (8.953.803.264 pesos completos en Hub) | No disponible | MIT | GGUF (Hugging Face, llama.cpp) |
| Qwen/Qwen3.5-9B | ~9B (linea base) | No disponible | No disponible en la informacion | Pesos y GGUF en Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,41B | No disponible | MIT | Safetensors originales |
| Versiones IQ (ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF) | 9,41B | No disponible | MIT | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M...) |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada, por lo que no se incluyen resultados numericos.

## Limitaciones y advertencias

- La model card no detalla la composicion del dataset ni los sesgos conocidos del modelo base; se recomienda evaluacion especifica antes de produccion.
- Riesgo de alucinacion inherente a modelos de 9B en tareas abiertas; la cuantizacion puede agravarlo en Q4_K_M.
- La longitud de contexto no esta documentada en la informacion disponible.
- No se especifican los idiomas soportados; aunque la plantilla ChatML es compatible con multitud de idiomas, no hay confirmacion oficial.
- La licencia MIT es permisiva para uso comercial, pero el modelo base incluye componentes (Qwen3.5) cuya licencia puede tener condiciones adicionales; se recomienda revisar la licencia del modelo base.
- El repo pesa 30,9 GB; la descarga completa es costosa en ancho de banda, conviene seleccionar solo la cuantizacion deseada.
- El soporte de audio/video en la plantilla puede ser experimental; no hay confirmacion de que el checkpoint este entrenado para esas modalidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Lineage Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Version iQuant: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
