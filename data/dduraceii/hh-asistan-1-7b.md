# dduraceii/HH-Asistan-1.7B

## Resumen
HH Asistan 1.7B es un ajuste fino supervisado del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario dduraceii como proyecto de fin de bootcamp de inteligencia artificial aplicada (Tech Istanbul). Se trata de un asistente de atención al cliente en turco para la tienda de artesanía Hatay Handmade, especializado en responder preguntas sobre productos, producción, precios, envíos y procesos de soporte.

El modelo no almacena el conocimiento en sus pesos: la información proviene de un sistema RAG sobre una guía de 14 secciones y de un catálogo de productos consultado mediante herramientas (tool calling). El ajuste fino se realizó con QLoRA sobre el modelo base, con una arquitectura transformer densa de 1.720.574.976 parámetros y licencia Apache 2.0.

Su relevancia radica en el enfoque de ingeniería: el autor documenta con detalle las métricas antes y después del entrenamiento, el equilibrio del dataset de agentes y las limitaciones observadas. Es un caso práctico de cómo un modelo pequeño (1.7B) puede desplegarse en CPU de 2 núcleos con latencias de 5 a 25 segundos según el modo de interacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; GGUF q8_0 publicado |
| Idiomas soportados | Turco (tr); capacidades multilingües heredadas del modelo base no documentadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado), GGUF q8_0, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-1.7B, un transformer denso con soporte de mensajes de sistema. El ajuste se realizó con QLoRA (cuantización 4-bit) y PEFT sobre una GPU T4 gratuita de 16 GB, donde el modelo cargado en 4-bit ocupó 1,7 GB de memoria. El autor descartó modelos de 7B o superiores por limitaciones de memoria y Qwen2.5-3B-Instruct por su licencia restrictiva (qwen-research) y por ser aproximadamente el doble de lento en el hardware de despliegue.

El dataset de entrenamiento (dduraceii/hh-asistan-veri) combina ejemplos de conversación, RAG y agentes. El autor documenta un proceso iterativo de equilibrio de datos: con 22 ejemplos de búsqueda en la guía, el agente fallaba en preguntas naturales (3 de 15 con JSON válido); al convertir 131 ejemplos RAG a formato de agente (155 búsquedas), la herramienta de guía dominaba y la precisión de selección de herramienta caía a 0,26–0,29. El equilibrio final se logró incluyendo todos los ejemplos "no está en la guía" y un máximo de 3 ejemplos por sección (91 búsquedas). Se observó que el modelo sabía qué hacer pero fallaba en el formato: al iniciar la respuesta del agente con un prefijo JSON (prefill), se obtuvo JSON válido en 15/15 preguntas y herramienta correcta en el primer paso en 15/15.

## Capacidades
- Generación de texto conversacional en turco orientada a atención al cliente.
- Respuesta a preguntas sobre productos, producción, precios, embalaje, envío y soporte mediante RAG sobre una guía de 14 secciones.
- Tool calling con dos herramientas definidas: consulta de producto (`urun_bilgisi`) y cálculo de total del carrito (`sepet_toplami_hesapla`).
- Razonamiento de agente en un paso con salida JSON estructurada (campo de pensamiento y llamada a herramienta).
- Derivación a soporte humano cuando la respuesta no está en la fuente o requiere evaluación humana.
- Soporte de mensajes de sistema.
- Modo de pensamiento de Qwen3 que debe desactivarse explícitamente (etiquetas think).

## Casos de uso
- Atención al cliente de e-commerce en turco: el modelo responde consultas sobre catálogo, envíos y procesos, derivando a soporte humano cuando la información no está en la guía RAG.
- Despliegue en infraestructura mínima: con latencias medidas de ~5 s (chat), ~15 s (RAG) y ~25 s (agente) en una CPU de 2 núcleos, es adecuado para tiendas pequeñas sin GPU.
- Asistente con catálogo actualizable sin reentrenamiento: al cambiar los datos de productos en la fuente RAG o en las herramientas, el modelo sigue funcionando sin nuevo ajuste fino.
- Cálculo de totales de carrito mediante tool calling: integrable en un flujo de compra donde el modelo invoca `sepet_toplami_hesapla` con los ítems indicados por el usuario.
- Prototipo educativo de pipeline RAG + agentes: el repositorio incluye notebook de Colab, dataset, métricas y adaptador LoRA, útil como referencia docente.
- Filtrado de preguntas fuera de dominio: con un umbral de similitud en la recuperación, el autor bloqueó 12/12 preguntas irrelevantes (con 3/103 falsos bloqueos en preguntas de la guía), lo que permite usarlo como primera capa de triaje.

## Benchmarks y rendimiento
Métricas internas publicadas por el autor (evaluación propia, no benchmarks estándar):

| Metrica | Antes | Despues |
|---|---|---|
| Identidad (decir su nombre) | 0,00 | 0,70 |
| Formato/marca | 0,00 | 1,00 |
| Herramienta correcta | 0,59 | 0,78 |
| JSON valido | 0,93 | 0,89 |
| Consulta de producto (aciertos) | 9/10 | 10/10 |
| Calculo de carrito (aciertos) | 4/8 | 8/8 |
| Busqueda en guia (aciertos) | 3/8 | 3/8 |
| Calidad RAG (juez) | 0,77 | 0,62 (primera iteracion); 0,73 tras umbral de similitud |
| Respuestas sin contexto (juez) | — | 0,18 |
| Respuestas con RAG (juez) | — | 0,59 |

Con enrutamiento por tipo de pregunta (RAG para guía y preguntas fuera de dominio, agente para tablas y herramientas): media 0,80. Con las 15 preguntas enviadas al agente: 0,63. Comparación de recuperación: Chroma 11/11 aciertos frente a TF-IDF 9/11.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Inferencia en 4-bit: ~1,7 GB de VRAM (medido en T4 durante el entrenamiento).
- GGUF q8_0 disponible para llama.cpp; el tamaño del repo (31 GB) incluye múltiples artefactos, no solo los pesos del modelo.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, etc.) en cuantización de 4-8 bits.
- Despliegue en CPU viable: el autor lo ejecuta en un servidor de 2 núcleos con latencias de ~5 s (chat), ~15 s (RAG) y ~25 s (agente).
- Opciones de despliegue: transformers, llama.cpp (GGUF), text-generation-inference (tag endpoints_compatible), PEFT para el adaptador LoRA.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HH-Asistan-1.7B | 1,72B | no disponible | Apache 2.0 | Ajuste fino en turco para atención al cliente con RAG y tool calling |
| Qwen3-1.7B (base) | 1,72B | no disponible | Apache 2.0 | Modelo generalista; sin especialización en turco ni herramientas de dominio |
| Qwen2.5-3B-Instruct | ~3B | no disponible | qwen-research | Descartado por el autor: licencia restrictiva y ~2x más lento en su hardware |

## Limitaciones y advertencias
- No puede crear pedidos, procesar pagos, iniciar devoluciones ni consultar el estado de un pedido.
- Responde cada mensaje de forma independiente: no recuerda mensajes anteriores (sin memoria conversacional multi-turno).
- Su conocimiento está limitado a la guía de 7 páginas y 14 secciones; fuera de ella tiende a alucinar o a devolver la pregunta al usuario (calidad 0,18 sin contexto).
- Los precios y el stock son datos sintéticos de demostración; no es el asistente oficial de Hatay Handmade.
- Riesgo de alucinación documentado (por ejemplo, afirmar envíos internacionales); se mitiga con un umbral de similitud en la recuperación, que bloqueó erróneamente 3/103 preguntas válidas.
- Selección de herramienta variable entre ejecuciones; requiere prefijo JSON (prefill) para garantizar formato válido en el agente.
- El modo de pensamiento de Qwen3 debe desactivarse explícitamente.
- Idioma principal turco; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de seguridad recae en quien integra el sistema.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dduraceii/HH-Asistan-1.7B
- Adaptador LoRA: https://huggingface.co/dduraceii/HH-Asistan-1.7B-LoRA
- GGUF y archivos del sitio: https://huggingface.co/dduraceii/HH-Asistan-1.7B-GGUF
- Dataset de entrenamiento y test: https://huggingface.co/datasets/dduraceii/hh-asistan-veri
- Notebook de Colab del proyecto: https://colab.research.google.com/drive/1aOVeHvCHFLsf0QQTW12SZ2r_uxeidOlM?usp=sharing
- Métricas completas: https://huggingface.co/dduraceii/HH-Asistan-1.7B/blob/main/hh_olcum.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
