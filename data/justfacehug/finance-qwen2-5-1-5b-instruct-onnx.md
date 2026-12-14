# justfacehug/finance-qwen2.5-1.5b-instruct-onnx

## Resumen

Finance Qwen2.5-1.5B-Instruct ONNX es una exportación cuantizada a 4 bits en formato ONNX del modelo Qwen2.5-1.5B-Instruct de Alibaba, a la que se ha fusionado un adaptador LoRA orientado a preguntas financieras de carácter educativo. El resultado está empaquetado para ejecutarse directamente en el navegador mediante transformers.js sobre el backend WASM, lo que permite desplegar un asistente de finanzas sin servidor y sin dependencias de GPU. El autor es el usuario de Hugging Face justfacehug y el repositorio ocupa aproximadamente 1,0 GB.

La relevancia de esta ficha reside en su enfoque de despliegue: no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de inferencia en el cliente que combina un modelo base de 1.500 millones de parámetros con un adaptador de dominio. Frente a otras alternativas de modelos pequeños, la propuesta destaca por su portabilidad (un único archivo ONNX con cuantización simétrica de 4 bits por bloques de 32) y por su integración con el ecosistema transformers.js, aunque carece de benchmarks publicados y de datos verificables sobre la calidad tras la cuantización.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con 1.500 millones de parámetros, ventana de contexto de 32.768 tokens y entrenamiento multilingüe. Esta exportación hereda esa arquitectura, pero la model card no documenta los idiomas soportados ni la licencia aplicable al artefacto final, lo que limita su evaluación para uso comercial sin verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), exportado a grafo ONNX |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | 4 bits simetrica por bloques de 32, con activaciones float32 y cache key/value |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que se incluye la licencia del modelo base, sin especificarla) |
| Formato de pesos | ONNX (variante unica q4) |
| Tamano del repositorio | 1,0 GB (descarga inicial de unos 990 MB) |
| Libreria de inferencia | transformers.js (backend WASM) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Adaptador fusionado | justfacehug/finance-qwen2.5-1.5b-instruct-lora |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm y activaciones SwiGLU, tal como define la familia Qwen2.5. Sobre ese modelo base se ha aplicado un adaptador LoRA de dominio financiero (denominado Finance Qwen LoRA), cuyas 196 actualizaciones de proyección se fusionaron en las matrices originales de Qwen en precisión float32 antes de la cuantización. Posteriormente se aplicó una cuantización simétrica de 4 bits en bloques de 32, y el token embedding y la proyección de salida comparten una única matriz empaquetada, lo que reduce el tamaño del grafo.

El grafo y el tokenizer provienen de la exportación comunitaria onnx-community/Qwen2.5-1.5B-Instruct. Una innovación técnica menor es que el grafo descomprime únicamente las filas de entrada necesarias para cada prompt, lo que ahorra memoria en tiempo de ejecución. No se documentan en la model card los datos de entrenamiento del adaptador LoRA (número de tokens, composición del dataset) ni si hubo RLHF o DPO adicionales; tampoco se especifica el proceso de alineación del modelo base más allá de lo que publica Alibaba para Qwen2.5.

## Capacidades

- Generación de texto conversacional en formato chat multi-turno, con plantilla de mensajes compatible con transformers.js.
- Respuesta a preguntas financieras de carácter educativo (diversificación, conceptos básicos, explicaciones), gracias al adaptador LoRA fusionado.
- Razonamiento básico y explicaciones en lenguaje natural, heredado del modelo base Qwen2.5-1.5B-Instruct.
- Generación de código y matemáticas elementales, dentro de los límites de un modelo de 1.500 millones de parámetros.
- Capacidades multilingües del modelo base (Qwen2.5 soporta varios idiomas), aunque la model card no las enumera para esta exportación.
- Inferencia en el navegador mediante WASM, sin necesidad de GPU ni de servidor.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en esta exportación.

## Casos de uso

- Asistente educativo financiero embebido en una web: el modelo se carga con transformers.js en el navegador del usuario y responde preguntas sobre conceptos como diversificación o interés compuesto sin enviar datos a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- Demostraciones interactivas y prototipos: al ocupar unos 990 MB y ejecutarse sobre WASM, permite publicar un chatbot financiero de ejemplo en una página estática o en un notebook sin backend dedicado.
- Formación interna en finanzas: se puede integrar en portales de e-learning corporativo para que los empleados consulten definiciones y explicaciones básicas, con la advertencia de verificar cifras contra fuentes primarias.
- Preprocesado y resumen de documentación financiera: el modelo puede resumir notas o artículos breves en el cliente antes de enviarlos a un sistema posterior, aprovechando la ventana de contexto del modelo base.
- Clasificación y etiquetado ligero de consultas: en un pipeline de atención al cliente, se puede usar para categorizar preguntas financieras frecuentes y derivarlas al equipo adecuado, siempre con revisión humana.
- Aplicaciones offline o de baja conectividad: al ejecutarse íntegramente en el navegador, es adecuado para entornos con red limitada o para escenarios donde no se permite el envío de datos a la nube.
- Generación de borradores de respuestas en soporte financiero: el modelo puede redactar primeras versiones de respuestas a consultas rutinarias, que un agente humano revisa y corrige antes de enviarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la precisión tras la cuantización no ha sido evaluada ("Accuracy after quantization has not been benchmarked"), por lo que no se pueden presentar cifras de MMLU, HumanEval, GSM8K ni de tareas financieras para esta exportación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado (WASM en navegador); la descarga inicial es de unos 990 MB y el uso de memoria en tiempo de ejecución es superior, según la model card.
- GPU recomendadas: no se documentan; el backend WASM no requiere GPU. Para ejecución en servidor con ONNX Runtime se podría usar CPU o GPU, pero no hay datos publicados.
- Cabe en GPU de consumo: el artefacto de 990 MB cabría en cualquier GPU con al menos 2 GB de memoria si se ejecutara con un runtime ONNX con aceleración, aunque no se ha validado.
- Opciones de despliegue: transformers.js con `device: 'wasm'` y `dtype: 'q4'` es la vía documentada; también podría cargarse con ONNX Runtime Web o Node.js, pero no se proporcionan instrucciones.
- Latencia y throughput estimados: no disponibles; dependen del navegador, del hardware del cliente y del tamaño del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finance Qwen2.5-1.5B-Instruct ONNX (este) | 1.500 M | no disponible (base: 32.768) | ONNX q4 | no disponible | Hugging Face, transformers.js |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | 32.768 | safetensors, GGUF, ONNX | Apache 2.0 (según el modelo base) | Hugging Face, Ollama, vLLM |
| Qwen2.5-0.5B-Instruct | 500 M | 32.768 | safetensors, GGUF, ONNX | Apache 2.0 | Hugging Face, Ollama |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamaño similar porque no se dispone de benchmarks de esta exportación. Frente al modelo base, este artefacto añade el adaptador financiero y la cuantización 4 bits, pero pierde la licencia explícita y la documentación de idiomas. Frente a SmolLM2-1.7B-Instruct, ofrece mayor contexto heredado y un enfoque de despliegue en navegador, aunque con menos transparencia sobre su licencia.

## Limitaciones y advertencias

- La model card advierte de que las salidas pueden contener cifras o explicaciones incorrectas y deben contrastarse con fuentes primarias.
- El modelo no tiene acceso a datos en tiempo real y no debe usarse para decisiones de trading.
- La precisión tras la cuantización a 4 bits no ha sido evaluada; el rendimiento real puede degradarse respecto al modelo base en float32.
- La licencia no está especificada en el repositorio; la model card solo indica que se incluye la licencia del modelo base, sin nombrarla, lo que impide confirmar el uso comercial sin verificación adicional.
- No se documentan los idiomas soportados ni el comportamiento multilingüe tras la fusión del adaptador y la cuantización.
- Riesgo de alucinación inherente a un modelo de 1.500 millones de parámetros, especialmente en cálculos financieros y cifras concretas.
- El adaptador LoRA se ha fusionado en los pesos, por lo que no es posible desactivarlo ni ajustar su intensidad en tiempo de inferencia.
- El despliegue documentado es únicamente en navegador con WASM; no hay instrucciones para servidores, vLLM, llama.cpp u Ollama, y el formato ONNX q4 no es directamente compatible con esos runtimes sin conversión.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de su funcionamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justfacehug/finance-qwen2.5-1.5b-instruct-onnx
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Adaptador LoRA financiero: https://huggingface.co/justfacehug/finance-qwen2.5-1.5b-instruct-lora/tree/133f899614a10ff5ff31c4645169b4e09cccc0c7
- Grafo y tokenizer ONNX de origen: https://huggingface.co/onnx-community/Qwen2.5-1.5B-Instruct/tree/d54957e3af1be04546436e874a60fe386041b244
- Librería transformers.js: https://www.npmjs.com/package/@huggingface/transformers
