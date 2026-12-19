# GCSA-AiLab/LFM3-1.7B-Uncensored

## Resumen

LFM3-1.7B-Uncensored es una variante comunitaria del modelo LiquidAI/LFM3-1.7B, desarrollada por GCSA-AiLab y publicada como archivo de pesos en Hugging Face. Se trata de un modelo de generacion de texto de 1,73 mil millones de parametros con una arquitectura hibrida que combina convoluciones cortas con compuerta (13 capas), atencion de ventana deslizante (5 capas) y atencion global (6 capas), distribuida en 24 capas totales. El modelo base fue disenado por Liquid AI para agentes locales y aplicaciones especializadas, con soporte para 16 idiomas y entrenamiento especifico en uso de herramientas y salida estructurada.

La modificacion principal introducida por GCSA-AiLab consiste en la aplicacion de Abliterix sobre las proyecciones de atencion del modelo base, una tecnica de edicion de pesos orientada a reducir los comportamientos de rechazo. El resultado es un modelo con una ventana de contexto de 262.144 tokens (compartida entre entrada y salida) y licencia LFM Open License v1.0, pensado para despliegue en el borde y aplicaciones conversacionales.

Su relevancia actual radica en que ofrece una alternativa de bajo coste computacional (1,73B parametros) con contexto muy largo para tareas de agentes y generacion estructurada, aunque la eliminacion de salvaguardas implica riesgos adicionales que deben evaluarse antes de su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | BF16, FP8, INT8, INT4, NVFP4 (variantes publicadas como repositorios separados) |
| Idiomas soportados | El modelo base soporta 16 idiomas, incluidos ingles, chino y japones; la model card de esta variante declara zh y en |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (BF16 / compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura hibrida que sustituye parte de las capas de atencion clasica por convoluciones cortas con compuerta, lo que reduce el coste computacional y de memoria en comparacion con un transformer puro. De las 24 capas, 13 son convoluciones cortas con compuerta, 5 son capas de atencion de ventana deslizante y 6 son capas de atencion global. Esta combinacion permite manejar un contexto de 262.144 tokens manteniendo un tamano de modelo de solo 1,73B parametros.

El entrenamiento original de Liquid AI incluyo datos especificos para uso de herramientas, llamadas a funciones y generacion de salida estructurada, lo que permite extraer campos de conversaciones y generar argumentos compatibles con definiciones de funciones. La variante de GCSA-AiLab aplica Abliterix sobre las proyecciones de atencion, una tecnica de edicion de pesos que modifica las direcciones de rechazo aprendidas durante el ajuste. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino (el modelo base soporta 16 idiomas).
- Razonamiento y generacion de codigo, heredados del modelo base.
- Soporte de tool calling y function calling, con entrenamiento especifico para generar argumentos que coinciden con definiciones de funciones.
- Generacion de salida estructurada (datos estructurados, JSON, extraccion de campos).
- Capacidad para agentes locales y razonamiento multi-paso.
- Contexto muy largo (262.144 tokens) adecuado para documentos extensos y conversaciones multi-turno.
- Comportamiento de rechazo reducido mediante la edicion Abliterix de las proyecciones de atencion.
- No se declara soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el historial completo de la interaccion sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar funciones, argumentos y llamadas a APIs a partir de definiciones de funciones.
- Extraccion de datos estructurados: a partir de conversaciones o documentos, el modelo puede extraer campos y devolver JSON compatible con un esquema definido, util para procesos de ingestion de datos.
- Agentes locales en el borde: con 1,73B parametros y cuantizacion INT4/INT8, puede desplegarse en dispositivos con recursos limitados para tareas de asistente personal o automatizacion local.
- Procesamiento de documentos extensos: la ventana de 256K tokens permite resumir, analizar o responder preguntas sobre documentos largos sin necesidad de tecnicas de chunking agresivas.
- Generacion de contenido sin restricciones de rechazo: en aplicaciones donde el filtrado excesivo del modelo base es un problema (por ejemplo, investigacion sobre seguridad o generacion de contenido creativo), la variante Abliterix reduce las negativas injustificadas.
- Fine-tuning sobre datos de dominio: el modelo base esta disenado para ajustarse a terminologia y formatos especificos, por lo que puede adaptarse a sectores como legal, medico o financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en BF16 (1,73B parametros x 2 bytes), alrededor de 1,8 GB en INT8 y en torno a 1 GB en INT4.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares. Para despliegue en servidor, cualquier GPU con al menos 4 GB de VRAM es suficiente en BF16; A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: si, en cualquier GPU con 2-4 GB de VRAM segun la cuantizacion elegida.
- Opciones de despliegue: transformers (libreria declarada), vLLM, llama.cpp, Ollama y TGI son compatibles con el formato safetensors/GGUF segun la variante. La model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored (este) | 1,73B | 262.144 | LFM Open License v1.0 | Variante Abliterix del LFM3-1.7B |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 | LFM Open License v1.0 | Modelo base original, con salvaguardas |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Alternativa de tamano similar, contexto mucho menor |
| Llama-3.2-1B | 1,2B | 131.072 | Llama 3.2 Community License | Alternativa de tamano similar, contexto menor |

## Limitaciones y advertencias

- La edicion Abliterix sobre las proyecciones de atencion puede alterar el comportamiento de rechazo y las salvaguardas del modelo base; es necesario validar el formato y las respuestas en la tarea concreta antes de usarlo en produccion.
- Riesgo de alucinacion inherente a modelos de 1,73B parametros, especialmente en tareas que requieren conocimiento factual extenso.
- La model card declara soporte de zh y en para esta variante, aunque el modelo base soporta 16 idiomas; el rendimiento en idiomas no declarados puede degradarse.
- La licencia LFM Open License v1.0 impone restricciones especificas para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar el modelo en productos comerciales.
- El modelo se publica como archivo comunitario con 35 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion extensa por parte de la comunidad.
- El repositorio ocupa 10,7 GB porque agrupa multiples variantes de cuantizacion; es necesario seleccionar el repositorio especifico de la variante deseada para evitar descargas innecesarias.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad de esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Variante INT4: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/en.md
- Documentacion tecnica en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/LICENSE
