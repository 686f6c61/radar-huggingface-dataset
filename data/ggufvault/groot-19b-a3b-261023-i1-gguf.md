# ggufvault/Groot-19B-A3B-261023-i1-GGUF

## Resumen

Groot-19B-A3B-261023-i1-GGUF es una cuantización en formato GGUF del modelo Groot-19B-A3B-261023, publicada por el usuario ggufvault. El modelo base, desarrollado por GrootTeam, es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con nomenclatura A3B (aproximadamente 19.000 millones de parámetros totales y alrededor de 3.000 millones activos por token, según la convención del nombre), construido sobre la arquitectura `Qwen3_5MoeForConditionalGeneration` (`qwen3_5_moe`). El repositorio ofrece únicamente variantes cuantizadas con Importance Matrix (`IQ4_NL` e `IQ4_XS`), pensadas para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de casi 19.000 millones de parámetros en hardware de consumo, reduciendo el peso del repositorio a 22,3 GB. La model card indica además que el modelo base admite entrada de imagen y vídeo (etiqueta `image-text-to-text` y plantilla de chat con marcadores de visión), plantilla ChatML compatible con modo de razonamiento y soporte de llamadas a herramientas.

La información disponible procede exclusivamente de los metadatos del Hub y de la model card del cuantizador; no se han publicado en esta ficha datos detallados de entrenamiento, longitud de contexto ni resultados numéricos de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (`qwen3_5_moe`), transformer Mixture-of-Experts |
| Parámetros totales | 18.985.723.008 (~19,0 B según metadatos del Hub; la model card indica 19,43 B) |
| Parámetros activos | ~3 B (inferido de la nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_NL, IQ4_XS (cuantización con Importance Matrix / imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio complementario con Q8_0, Q6_K, Q5_K_M y Q4_K_M en ggufvault/Groot-19B-A3B-261023-GGUF) |

Datos adicionales de la model card: plantilla de chat ChatML (estilo Qwen, preparada para razonamiento), con tokens de parada `<|im_end|>` y `<|im_start|>`; configuración de muestreo por defecto `temperature=1.0`, `top_p=0.95`, `top_k=20`; archivo `imatrix.dat` incluido en el repositorio; corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid: chat, herramientas, código y cadena de pensamiento).

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts de la familia Qwen3.5 (`qwen3_5_moe`), con aproximadamente 19.000 millones de parámetros totales y un subconjunto activo por token del orden de 3.000 millones según la convención de nombres A3B. La plantilla de chat incluida en el GGUF contiene lógica para contenido multimodal (imágenes y vídeos mediante los marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`) y bloques `<tool_call>` para invocación de funciones, lo que confirma soporte de visión y de llamadas a herramientas en el modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas del modelo base. La información relativa al proceso de cuantización sí está documentada: se realizó con llama.cpp mediante cuantización ponderada por Importance Matrix, con matriz de calibración de nombre `kaggle_27b_q8` y corpus `bartowski_v6`, que combina el dataset de calibración de Bartowski v5, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multiturno, llamadas a herramientas, razonamiento matemático y código.

## Capacidades

- Generación de texto conversacional multiturno con plantilla ChatML.
- Razonamiento en modo "thinking" (la plantilla se describe como Thinking-Ready; no se detalla el formato exacto de las etiquetas think).
- Soporte de llamadas a herramientas y funciones mediante bloques `<tool_call>` con argumentos en JSON.
- Entrada multimodal de imagen y vídeo en el modelo base (etiqueta `image-text-to-text` y marcadores de visión en la plantilla); no se especifica si la cuantización GGUF conserva el proyector visual.
- Capacidades de código y matemáticas inferidas del corpus de calibración (GSM8K y Python Code Instructions), aunque no hay evaluación publicada del modelo cuantizado.
- Compatibilidad con agentes y razonamiento multi-paso a través del modo de razonamiento y de las llamadas a herramientas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local de programación: el modelo puede ejecutarse con Ollama o llama.cpp en un equipo con GPU de consumo y usarse como copiloto de código en el editor, aprovechando su soporte de bloques `<tool_call>` para invocar herramientas de edición o ejecución y su calibración con instrucciones de Python.
- Atención al cliente automatizada en local: la plantilla ChatML y el soporte de conversaciones multiturno permiten desplegar un chatbot con historial de conversación; la ventana de contexto real debe validarse antes de producción porque no está documentada.
- Automatización con agentes y function calling: el formato de herramientas en el prompt de sistema (`<tools>...</tools>`) permite integrar el modelo en flujos que requieran seleccionar funciones, consultar APIs y encadenar varios pasos.
- Análisis de documentos e imágenes en local: el modelo base admite entrada de imagen y vídeo, por lo que puede emplearse para descripción de capturas o extracción de información de imágenes siempre que el runtime GGUF elegido soporte el proyector multimodal.
- Razonamiento matemático asistido: la calibración con GSM8K y el modo de razonamiento lo hacen adecuado para resolver problemas paso a paso en entornos sin conexión, por ejemplo en educación o análisis técnico.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ser una cuantización IQ4 de un MoE de ~19 B, cabe en tarjetas de 12-16 GB de VRAM o incluso en CPU con llama.cpp, lo que facilita prototipos y pruebas offline.
- Servidor de inferencia ligero con LM Studio u Open WebUI: el repositorio está etiquetado como compatible con endpoints y con estas interfaces, lo que permite exponer el modelo como API local para aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card del cuantizador remite a dos figuras del modelo base (gráficas de dispersión tamaño-capacidad y de barras de benchmarks) alojadas en el repositorio `GrootTeam/Groot-19B-A3B-261023`, pero no incluye los valores.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4 (4 bits por peso), el peso del modelo ronda los 10-11 GB; sumando caché KV y overhead del runtime, se estiman unos 12-14 GB de VRAM para contextos moderados. El repositorio completo ocupa 22,3 GB porque incluye varias variantes.
- GPU recomendadas: RTX 3090, RTX 4080, RTX 4090 o RTX 5080 para ejecución íntegra en GPU; A100, H100 o L40S para servidores con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con IQ4_XS y contexto reducido; en 8 GB sería necesario descargar capas a CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card); también es posible servir con vLLM si existe soporte para la arquitectura `qwen3_5_moe` en GGUF, aunque no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3 B de parámetros activos, se espera un throughput notablemente superior al de un modelo denso de 19 B, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023-i1-GGUF | ~19 B totales, ~3 B activos | No disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantización imatrix de un MoE multimodal; repo de 22,3 GB |
| Groot-19B-A3B-261023-GGUF | ~19 B totales, ~3 B activos | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base con cuantizaciones K-quant estándar |
| GrootTeam/Groot-19B-A3B-261023 | ~19 B totales, ~3 B activos | No disponible | Apache 2.0 | Pesos originales (safetensors, presumiblemente) | Modelo base sin cuantizar |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otras familias (por ejemplo, otros MoE de ~20 B) en parámetros activos, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada del modelo cuantizado que permita cuantificarlo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en esta ficha; deben consultarse en la model card del modelo base antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no se han documentado restricciones adicionales.
- La cuantización IQ4 introduce pérdida de precisión frente a los pesos originales; para tareas sensibles a la exactitud (matemáticas, código crítico) conviene validar frente al modelo base o usar Q6_K/Q8_0 del repositorio complementario.
- El soporte multimodal (imagen y vídeo) depende del runtime: muchos clientes GGUF no cargan el proyector visual; verificar antes de asumir capacidades de visión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicación reciente sin validación comunitaria.
- El nombre del archivo de calibración (`kaggle_27b_q8`) sugiere una matriz procedente de otro modelo; aunque es una práctica habitual en cuantización imatrix, conviene tenerlo en cuenta al evaluar la fidelidad de la cuantización.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF
- Repositorio con K-quants estándar: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Matriz de calibración: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
