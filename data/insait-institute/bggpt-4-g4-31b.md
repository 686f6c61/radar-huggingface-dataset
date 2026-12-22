# INSAIT-Institute/BgGPT-4-G4-31B

## Resumen

BgGPT-4-G4-31B es un modelo de lenguaje multimodal de 31.273.088.876 parámetros desarrollado por INSAIT (Instituto de Ciencias de la Computación, Inteligencia Artificial y Tecnología de Sofía), afinado a partir de google/gemma-4-31B-it. Forma parte de la familia BgGPT 4, que incluye también una variante basada en Qwen3.8-27B, y está orientado específicamente al búlgaro: conversación, redacción y conocimiento en ese idioma, conservando las capacidades en inglés del modelo base.

El modelo hereda de Gemma 4 la entrada de imágenes, el formato de tool calling y una ventana de contexto de hasta 262.144 tokens. Añade un modo de razonamiento ("thinking") activable por petición, que por defecto está desactivado, y se acompaña de un drafter de predicción multi-token (BgGPT-4-G4-31B-assistant) para decodificación especulativa que, según el autor, multiplica por tres la velocidad de generación en búlgaro respecto a decodificar sin drafter.

Su relevancia radica en ser una de las pocas familias de modelos abiertos de gran tamaño con foco explícito en una lengua de baja representación como el búlgaro, con licencia Apache 2.0, pesos en BF16 y cuantizaciones GGUF publicadas para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 31B |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 (pesos publicados), FP8 en carga con vLLM, GGUF (repositorio BgGPT-4-G4-31B-GGUF) |
| Idiomas soportados | bg, en |
| Licencia | Apache 2.0 (enlace a licencia Gemma 4) |
| Formato de pesos | safetensors (repo de 62,6 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

BgGPT-4-G4-31B es un fine-tuning de google/gemma-4-31B-it, por lo que hereda la arquitectura transformer multimodal del modelo base: acepta texto e imágenes como entrada (pipeline image-text-to-text) y mantiene el formato de tool calling y la ventana de contexto de 262.144 tokens. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon RLHF o DPO.

La innovación técnica destacada es la decodificación especulativa mediante un drafter de predicción multi-token (MTP) específico, BgGPT-4-G4-31B-assistant, ajustado a este modelo. Según el autor, en búlgaro acepta aproximadamente el doble de tokens redactados que el drafter de Google y ofrece un flujo unas 3 veces más rápido que sin drafter. La decodificación con drafter no altera la distribución de salida del modelo. Además, el modelo incorpora un modo de razonamiento activable por petición mediante el argumento de plantilla de chat enable_thinking, con etiquetas think que el parser de razonamiento gemma4 separa de la respuesta final.

## Capacidades

- Generación de texto conversacional en búlgaro e inglés, con especial foco en calidad en búlgaro.
- Modo de razonamiento ("thinking") activable por petición; desactivado por defecto. Con thinking activado, el modelo razona antes de responder, mayoritariamente en búlgaro ante peticiones en búlgaro.
- Entrada de imágenes (image-text-to-text), heredada del modelo base.
- Tool calling / function calling con el formato del modelo base, soportado en vLLM mediante --enable-auto-tool-choice y --tool-call-parser gemma4.
- Razonamiento multi-paso y uso en agentes, apoyado en el modo thinking y en el contexto largo.
- Contexto largo de hasta 262.144 tokens.
- Decodificación especulativa con drafter emparejado para generación rápida.

## Casos de uso

- Atención al cliente en búlgaro: conversaciones multi-turno con hasta 262.144 tokens de contexto permiten mantener historial extenso y documentos de referencia; el modo thinking desactivado da respuestas rápidas y directas para consultas factuales.
- Redacción y corrección editorial en búlgaro: generación de textos, resúmenes y reescritura con calidad nativa en búlgaro, usando thinking desactivado para tareas de escritura.
- Asistentes con acceso a herramientas: integración en vLLM con tool calling para consultar APIs, bases de datos o sistemas internos en flujos de agentes.
- Procesamiento de documentos con imágenes: extracción y descripción de información a partir de capturas, escaneos o figuras gracias a la entrada multimodal.
- Razonamiento matemático y lógico en búlgaro: problemas de varios pasos resueltos con thinking activado y max_tokens amplio (hasta 16.384 en los ejemplos del autor).
- Servicio de inferencia de alto rendimiento: despliegue en vLLM con el drafter MTP y backend TRITON_ATTN para triplicar la velocidad de generación en búlgaro.
- Despliegue en entornos con recursos limitados: uso de las cuantizaciones GGUF publicadas para llama.cpp o de la cuantización FP8 en carga de vLLM para reducir a la mitad la memoria de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento disponible es la aceleración de la decodificación especulativa: con el drafter BgGPT-4-G4-31B-assistant, en búlgaro se aceptan aproximadamente el doble de tokens redactados que con el drafter de Google y un flujo se ejecuta unas 3 veces más rápido que sin drafter.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 de 31.273.088.876 parámetros, aproximadamente 62,6 GB solo para pesos, más memoria para caché KV y activaciones; con cuantización FP8 en carga, aproximadamente la mitad para los pesos.
- GPU recomendadas: GPU con soporte FP8 (Hopper, Ada o Blackwell) para la cuantización FP8; para BF16 se requiere memoria suficiente para alojar más de 62 GB de pesos.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo hace improbable su despliegue en GPU de consumo sin cuantización agresiva, y no se han publicado datos al respecto.
- Opciones de despliegue: vLLM (probado con la versión 0.34, recomendado por el autor), llama.cpp mediante las cuantizaciones GGUF del repositorio BgGPT-4-G4-31B-GGUF, e inferencia offline en Python con vLLM.
- Latencia y throughput estimados: no disponibles en cifras absolutas; se conoce la mejora relativa de aproximadamente 3x con el drafter frente a decodificar sin él.
- Nota de configuración: al usar el drafter en vLLM es obligatorio fijar --attention-backend TRITON_ATTN; sin ello la generación apenas se acelera y no se emite aviso.
- El argumento --max-model-len permite limitar la longitud de contexto (por ejemplo, 32.768) para ahorrar memoria.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BgGPT-4-G4-31B | Gemma 4 31B | 31.273.088.876 | 262.144 | bg, en | Apache 2.0 | Hugging Face, GGUF, vLLM |
| BgGPT-4-Q3.8-27B | Qwen3.8-27B | no disponible | no disponible | bg, en (segun ficha de la familia) | no disponible | Hugging Face, GGUF, vLLM |
| google/gemma-4-31B-it | modelo base | no disponible | 262.144 | no disponible | licencia Gemma 4 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar especializado en búlgaro, el comportamiento en otros idiomas distintos de bg y en puede degradarse.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como modelo generativo, es susceptible de alucinación, especialmente en conocimiento factual.
- Limitaciones de contexto o idioma: solo se declaran búlgaro e inglés; el contexto máximo es de 262.144 tokens, pero en la práctica se recomienda limitarlo con --max-model-len para ahorrar memoria.
- Restricciones de licencia: la ficha declara Apache 2.0, pero enlaza a la licencia de Gemma 4; conviene revisar los términos de esa licencia antes de uso comercial.
- Caveat de producción: el uso del drafter en vLLM exige TRITON_ATTN en ambos componentes (modelo y drafter); si no se configura, no hay error ni aviso, pero la aceleración se pierde casi por completo.
- La cuantización FP8 en carga requiere GPU con soporte FP8 (Hopper, Ada o Blackwell).
- Los pesos BF16 ocupan 62,6 GB, lo que exige hardware de gama alta para inferencia sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B
- Drafter MTP: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-assistant
- Cuantizaciones GGUF: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-GGUF
- Variante Qwen: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- GGUF de la variante Qwen: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF
- Blog de lanzamiento: https://models.bggpt.ai/blog/bggpt-4-release-en/
- INSAIT: https://insait.ai
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
