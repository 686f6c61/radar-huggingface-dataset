# jpivarski/Llama-3.2-3B-base-q4f32_1-MLC

## Resumen

`jpivarski/Llama-3.2-3B-base-q4f32_1-MLC` es una conversión del modelo base (preentrenado, sin ajuste por instrucciones) Llama-3.2-3B de Meta al formato MLC LLM, con cuantización q4f32_1 (pesos de 4 bits agrupados de 32 en 32, aritmética en coma flotante de 32 bits). El objetivo declarado por el autor, Jim Pivarski, es ejecutar el modelo directamente en el navegador mediante WebLLM, sin necesidad de servidor ni backend de inferencia.

La relevancia de esta ficha es doble: por un lado, ilustra el flujo de conversión de pesos a un formato ejecutable en WebGPU; por otro, la variante q4f32_1 está pensada como alternativa de respaldo para navegadores que no exponen el soporte de `shader-f16` en WebGPU, donde la variante q4f16_1 (más pequeña y rápida) no funcionaría. El modelo se empleó en la demo few-shot de la charla *How Chatbots Work*, en la que un modelo base completa texto siguiendo patrones de ejemplos, sin comportarse como un asistente conversacional.

Se trata de un artefacto de despliegue, no de un modelo nuevo: la arquitectura, los pesos y la licencia son los de Llama-3.2-3B, y el repositorio ocupa 1,8 GB. No incluye ajuste por instrucciones ni alineación adicional, por lo que su comportamiento es el de un modelo de continuación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según el modelo base |
| Parámetros totales | 3B (heredados de meta-llama/Llama-3.2-3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración de WebLLM del ejemplo; la del modelo base no se especifica en la información disponible |
| Tipos de cuantización | q4f32_1 (4 bits, grupos de 32, aritmética fp32) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | MLC LLM (biblioteca `mlc-llm`, ejecutable en WebGPU vía WebLLM) |

## Arquitectura y entrenamiento

El modelo es una conversión de los pesos bfloat16 de Llama-3.2-3B, un transformer decoder-only de Meta, realizada en numpy siguiendo el esquema de cuantización por grupos de MLC LLM. El autor documenta que, comparado con la conversión propia de MLC de Llama-3.2-1B-Instruct, las escalas son idénticas y los pesos de 4 bits difieren en un paso en menos del 0,2 % de los casos, correspondientes a fronteras de redondeo. El script de conversión es `training/convert_to_webllm.py` del repositorio de la charla.

No se aporta información sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) más allá de lo inherente al modelo base de Meta. La innovación técnica relevante aquí es la cuantización q4f32_1 orientada a WebGPU: mantiene la aritmética en fp32 para funcionar en navegadores sin soporte de `shader-f16`, a costa de un tamaño mayor y menor velocidad que q4f16_1. La integración con WebLLM requiere indicar explícitamente una biblioteca compilada de la variante Instruct (misma arquitectura) y fijar `context_window_size` a 4096.

## Capacidades

- Continuación de texto y compleción de documentos: es un modelo base, por lo que predice la continuación más probable dado un prefijo.
- Aprendizaje few-shot por patrón: puede imitar el formato y el estilo de ejemplos incluidos en el prompt, como en la demo de la charla.
- Generación de texto en inglés y otros idiomas presentes en los datos de preentrenamiento de Llama 3.2 (no se detalla la cobertura en la información disponible).
- Ejecución en navegador mediante WebLLM y WebGPU, sin backend de servidor.
- No soporta de forma fiable instrucciones, preguntas directas ni formato conversacional, al no estar ajustado por instrucciones.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta conversión.

## Casos de uso

- Demos educativas de funcionamiento de chatbots: el modelo completa texto a partir de un prefijo y permite explicar en vivo la diferencia entre un modelo base y uno ajustado por instrucciones, como en la charla *How Chatbots Work*.
- Aplicaciones web sin backend de inferencia: al ejecutarse en WebLLM sobre WebGPU, permite prototipos de generación de texto que corren íntegramente en el navegador del usuario, sin coste de servidor ni envío de datos a terceros.
- Pruebas de compatibilidad de WebGPU: sirve como caso de respaldo para validar que una aplicación funciona en navegadores sin `shader-f16`, usando q4f32_1 en lugar de q4f16_1.
- Generación de texto asistida por patrón: tareas de autocompletado de plantillas o documentos donde se proporcionan ejemplos few-shot y se espera una continuación coherente con el formato.
- Experimentación con cuantización en el navegador: útil para investigadores que quieran comparar el comportamiento de q4f32_1 frente a otras cuantizaciones MLC sobre el mismo modelo base.
- Prototipado de interfaces de escritura: editores o herramientas de redacción que ofrezcan sugerencias de continuación en local, aceptando la latencia y el tamaño propios de una ejecución WebGPU en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,8 GB, lo que da una idea del peso de los artefactos descargados en el navegador.
- Requiere un navegador con WebGPU habilitado; la variante q4f32_1 está pensada para entornos sin soporte de `shader-f16`.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos (4 bits) y la aritmética fp32, se sitúa en el orden de unos pocos GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; la ejecución es en el navegador del cliente, no en servidor.
- Opciones de despliegue: WebLLM (biblioteca `mlc-llm`) sobre WebGPU; se usa la biblioteca compilada `Llama-3.2-3B-Instruct-q4f32_1_cs1k-webgpu.wasm` con `context_window_size: 4096`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jpivarski/Llama-3.2-3B-base-q4f32_1-MLC | 3B | 4096 (config. WebLLM) | q4f32_1 | Llama 3.2 Community | Hugging Face, WebLLM |
| Llama-3.2-3B-base-q4f16_1-MLC | 3B | No disponible | q4f16_1 | Llama 3.2 Community | Hugging Face, WebLLM |
| meta-llama/Llama-3.2-3B (original) | 3B | No disponible | bfloat16 | Llama 3.2 Community | Hugging Face |
| Llama-3.2-1B-Instruct (conversión MLC de referencia) | 1B | No disponible | q4f32_1 | Llama 3.2 Community | Hugging Face, WebLLM |

La comparación con q4f16_1 es la más directa: misma arquitectura y mismo origen, pero menor tamaño y mayor velocidad donde el navegador soporta `shader-f16`. Frente al modelo original de Meta, esta conversión sacrifica precisión de pesos a cambio de ejecución en navegador.

## Limitaciones y advertencias

- Es un modelo base: no responde preguntas ni sigue instrucciones de forma fiable; su uso esperado es la continuación de texto.
- Riesgo de alucinación y de continuaciones incoherentes, especialmente fuera de los patrones few-shot del prompt.
- Sesgos heredados de los datos de preentrenamiento de Llama 3.2; no se documenta ningún filtrado o mitigación adicional en esta conversión.
- La licencia Llama 3.2 Community impone restricciones de uso comercial y obligaciones de atribución; debe revisarse el LICENSE y la Acceptable Use Policy antes de cualquier despliegue en producción.
- La cuantización q4f32_1 introduce pérdida de precisión respecto a los pesos bfloat16 originales, con diferencias documentadas en menos del 0,2 % de los pesos de 4 bits.
- La integración con WebLLM exige indicar manualmente una biblioteca compilada de la variante Instruct y añadir el token de inicio de texto (`<|begin_of_text|>`) en el prompt, ya que las compleciones en bruto de WebLLM lo omiten.
- El contexto se fija a 4096 tokens en la configuración de ejemplo; no se garantiza un contexto mayor en este formato.
- No hay información sobre idiomas soportados ni sobre rendimiento medido; no debe asumirse un comportamiento multilingüe equilibrado.
- Repositorio con muy pocas descargas y sin likes: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpivarski/Llama-3.2-3B-base-q4f32_1-MLC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- MLC LLM: https://llm.mlc.ai
- WebLLM: https://github.com/mlc-ai/web-llm
- Repositorio de la charla *How Chatbots Work*: https://github.com/jpivarski-talks/ai-in-5-demos
- Biblioteca compilada usada en WebLLM: https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/main/web-llm-models/v0_2_87/base/Llama-3.2-3B-Instruct-q4f32_1_cs1k-webgpu.wasm
