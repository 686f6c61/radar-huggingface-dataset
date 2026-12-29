# ggufvault/OCC-4B-GGUF

## Resumen

OCC-4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal OCC-4B, desarrollado por occ-ai y empaquetado por el repositorio ggufvault. Se trata de un modelo de tipo image-text-to-text, es decir, capaz de procesar imagenes junto con texto, con aproximadamente 4,3-4,66 miles de millones de parametros y una arquitectura derivada de Qwen3.5 (`Qwen3_5ForConditionalGeneration`). Su proposito es permitir el despliegue local de un modelo multimodal conversacional en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio o Jan.

La relevancia de esta publicacion radica en que ofrece versiones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) del modelo base de 4B, lo que reduce el peso de los pesos del orden de 10,4 GB del repositorio completo a ficheros individuales aptos para GPU de consumo. El repositorio incluye tambien el proyector multimodal (`mmproj`), necesario para el procesamiento de imagenes, y una plantilla de chat ChatML compatible con el modo de razonamiento del modelo original.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines propios. Al ser una cuantizacion de un modelo base reciente (diciembre de 2026), aun no cuenta con descargas ni valoraciones publicas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 4.326.350.848 segun metadatos del Hub (la model card indica 4,66B; discrepancy no aclarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, una arquitectura multimodal de tipo vision-lenguaje derivada de la familia Qwen3.5 de 4B. Incluye un componente de vision que procesa imagenes (y potencialmente video, segun la plantilla de chat) mediante tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y un decodificador de lenguaje con plantilla ChatML y soporte de modo de razonamiento (thinking) con etiquetas think.

La cuantizacion se realizo mediante conversion K-Quant estatica en llama.cpp, usando como corpus de calibracion `bartowski_v6`, un mix hibrido que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5` (chat multirronda), `openai/gsm8k` (matematicas con cadena de pensamiento) e `iamtarun/python_code_instructions_18k_alpaca` (codigo). No se dispone de informacion sobre el numero de tokens de entrenamiento original del modelo base, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes e integracion de texto e imagen en la misma conversacion (pipeline image-text-to-text).
- Soporte de video en la plantilla de chat (tokens `<|video_pad|>`), aunque no se detalla su disponibilidad efectiva.
- Modo de razonamiento (thinking) heredado del modelo base, con etiquetas think.
- Soporte de function calling / tool calling con bloques `<tool_call>` y seccion de herramientas en el prompt de sistema.
- Capacidad de cadena de pensamiento en matematicas (evidenciada por el corpus de calibracion con GSM8K).
- Generacion y comprension de codigo Python (corpus de calibracion con instrucciones de codigo).
- Compatibilidad con Jinja2 (`--jinja`) y plantillas con conteo de imagenes y videos.

## Casos de uso

- **Asistente multimodal local**: el modelo puede responder preguntas sobre capturas de pantalla, documentos escaneados o fotos desde un portatil con GPU de consumo, usando las cuantizaciones Q4_K_M o Q5_K_M y el proyector mmproj en llama.cpp u Ollama.
- **Atencion al cliente con soporte visual**: gestion de conversaciones multi-turno donde el cliente adjunta imagenes de productos o errores; la plantilla ChatML y el historial permiten mantener contexto aunque la longitud exacta no este documentada.
- **Automatizacion de procesos documentales**: extraccion de informacion de facturas o tickets a partir de imagenes, combinando vision con generacion de texto estructurado y tool calling para volcar resultados a una base de datos.
- **Agentes con herramientas locales**: integracion en entornos tipo Open WebUI o LM Studio donde el modelo decide invocar funciones (`<tool_call>`) para consultar APIs, calculadoras o sistemas internos sin salir del entorno local.
- **Asistencia a programadores en local**: generacion y revision de codigo Python con explicaciones, apoyandose en el corpus de calibracion orientado a codigo y en el modo de razonamiento para depuracion paso a paso.
- **Prototipado academico e investigacion**: evaluacion de modelos multimodales de ~4B sin depender de servicios en la nube, gracias a la licencia Apache 2.0 y a los ficheros GGUF listos para ejecutar en estaciones de trabajo.
- **Tutor de matematicas y estudio**: resolucion de problemas con cadena de pensamiento visible (etiquetas think) para explicar el razonamiento al usuario, adecuado para herramientas educativas autoalojadas.

## Benchmarks y rendimiento

La model card enlaza imagenes del modelo base (`OCC-4B_instruct_benchmarks.png` y `OCC-4B_thinking_benchmarks.png`), pero no presenta valores numericos textuales en la informacion disponible. No se han publicado resultados de benchmarks cuantitativos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada (aproximada, segun tamano de ~4,3B parametros y cuantizacion)**:
  - Q8_0: ~4,5-5 GB de pesos, ~6 GB en inferencia con margen para contexto y vision.
  - Q6_K: ~3,5-4 GB de pesos, ~5 GB en inferencia.
  - Q5_K_M: ~3 GB de pesos, ~4-4,5 GB en inferencia.
  - Q4_K_M: ~2,6-3 GB de pesos, ~4 GB en inferencia.
  - El proyector `mmproj` anade memoria adicional no cuantificada con la misma escala; su tamano exacto no esta disponible.
- **GPU recomendadas**: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y RTX 4090; tambien en A10G, L4, A100 y H100 con amplio margen para batching.
- **Consumer GPU**: si, las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de 6-8 GB, y Q6_K/Q8_0 en GPU de 8-12 GB, siempre considerando el margen del proyector de vision y el contexto.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la libreria indexada en el Hub es transformers.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| OCC-4B-GGUF (este) | ~4,3-4,66B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) + mmproj | Multimodal, base Qwen3.5 |
| occ-ai/OCC-4B (modelo base) | ~4,3-4,66B | no disponible | Apache 2.0 | Safetensors (transformers) | Precision completa, requiere mas VRAM |
| ggufvault/OCC-4B-i1-GGUF | ~4,3-4,66B | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Variante iMatrix con cuantizacion mas agresiva para VRAM muy limitada |
| Otros modelos Qwen3.5-4B cuantizados | ~4B | no disponible | Apache 2.0 (herencia) | GGUF | No disponibles detalles especificos en la informacion proporcionada |

## Limitaciones y advertencias

- **Discrepancia de parametros**: los metadatos del Hub indican 4.326.350.848 parametros mientras la model card declara 4,66B; conviene verificarlo antes de dimensionar hardware.
- **Idiomas no documentados**: la ficha no especifica que idiomas soporta; el rendimiento fuera del ingles y del chino (tipicos de la familia Qwen) no esta garantizado.
- **Longitud de contexto desconocida**: no se publica la ventana maxima, lo que dificulta planificar usos con documentos o conversaciones largas.
- **Riesgo de alucinacion**: como modelo de ~4B, es propenso a errores factuales y a descripciones imprecisas de imagenes, especialmente en tareas de detalle fino o texto dentro de imagenes.
- **Cuantizacion sin evaluacion publicada**: no hay benchmarks de las versiones GGUF; la perdida de calidad respecto al modelo base no esta cuantificada.
- **Proyector multimodal**: el uso de vision requiere cargar el `mmproj` junto con el GGUF; olvidarlo degrada o desactiva la capacidad visual.
- **Licencia**: Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion y aviso de cambios; verificar tambien las condiciones del modelo base upstream Qwen3.5-4B.
- **Repo reciente y sin validacion comunitaria**: 0 descargas y 0 likes a la fecha de publicacion; no hay feedback de terceros sobre la calidad de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OCC-4B-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante iMatrix: https://huggingface.co/ggufvault/OCC-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks (modo instruct): https://huggingface.co/occ-ai/OCC-4B/resolve/main/figures/OCC-4B_instruct_benchmarks.png
- Imagen de benchmarks (modo thinking): https://huggingface.co/occ-ai/OCC-4B/resolve/main/figures/OCC-4B_thinking_benchmarks.png
