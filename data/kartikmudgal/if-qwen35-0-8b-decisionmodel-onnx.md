# KartikMudgal/IF-Qwen35-0.8B-DecisionModel-ONNX

## Resumen

IF-Qwen35-0.8B-DecisionModel-ONNX es una exportación a formato ONNX de 4 bits del modelo KartikMudgal/IF-Qwen35-0.8B-DecisionModel, un clasificador de decisión construido sobre el backbone de texto Qwen3.5-0.8B. El modelo original combina ese backbone con una cabeza de lectura lineal calibrada de 255 códigos, de modo que en lugar de generar texto libre produce una distribución de probabilidad sobre un conjunto de opciones discretas. Esta versión ONNX está pensada para ejecutarse en ONNX Runtime y ONNX Runtime Web (WebGPU y WASM), lo que permite desplegar clasificación zero-shot en el navegador o en entornos sin PyTorch.

La relevancia de esta ficha es acotada y conviene ser explícito: no es un modelo generativo de propósito general, sino un artefacto de inferencia especializado y muy pequeño (unos 451 MB de pesos cuantizados más 1,15 MB de grafo) con una única salida de 255 logits. Su interés técnico está en la cuantización weight-only de 4 bits aplicada a matrices y embeddings, en la preservación de una cabeza en float32 con temperatura calibrada, y en la verificación de paridad frente a PyTorch fp32 que reporta el autor, con diferencias absolutas máximas entre 0,0011 y 0,0142 en las distribuciones de salida.

El modelo cuenta con 0 descargas y 0 likes en el momento de redactar esta ficha, fue creado el 3 de diciembre de 2026 y se distribuye bajo licencia Apache 2.0. No hay información sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto Qwen3.5-0.8B) con cabeza de lectura lineal calibrada de 255 códigos |
| Parametros totales | 0,8B en el backbone (aproximado, según nomenclatura del modelo base); total exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits weight-only, simétrica, block-wise con block_size=32 (MatMulNBits y GatherBlockQuantized); cabeza de decisión en float32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_q4.onnx + model_q4.onnx.data); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Qwen3.5 de 0,8B parámetros que actúa como extractor de representaciones, sobre el que se monta una cabeza lineal de 255 códigos que produce logits de clasificación. La salida del modelo es un tensor float32 de forma [batch, 255]; el consumidor debe recortar logits[:, :num_options] y aplicar softmax para obtener probabilidades sobre las opciones planteadas en el prompt. La temperatura de calibración (T = 1.400817) está incorporada directamente en los logits de salida, de modo que no es necesario aplicarla en postproceso.

La innovación técnica de esta exportación es la cuantización: las matrices MatMul y las operaciones Gather de embeddings y del backbone se cuantizan a 4 bits simétricos en bloques de 32, mientras que la cabeza de decisión se mantiene en float32 (unos 0,5 MB) para no degradar la calibración. El autor reporta una verificación de paridad frente a PyTorch fp32 con tres prompts de ejemplo (62, 93 y 80 tokens), con una diferencia absoluta máxima de 0,0011, 0,0095 y 0,0142 respectivamente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Clasificación zero-shot sobre un conjunto de opciones definido en el prompt, devolviendo una distribución de probabilidad sobre hasta 255 códigos.
- Clasificación de seguridad: el ejemplo de la model card lo usa para distinguir entre intento de ataque (prompt injection) y mensaje benigno.
- Clasificación de intención o categoría en dominios acotados, como demuestran los ejemplos "inbox" (cuatro opciones) y "flappy" (dos opciones).
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU o WASM, sin dependencia de backend Python.
- Inferencia en CPU con CPUExecutionProvider en ONNX Runtime.
- No soporta generación de texto libre: la salida es siempre una distribución sobre códigos predefinidos.
- No hay evidencia de soporte de tool calling, agentes, visión, audio ni modo thinking; la plantilla de chat se invoca con enable_thinking=False.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Moderación de contenido y detección de prompt injection: el modelo recibe el texto sospechoso junto con opciones como "intento de ataque" o "mensaje benigno" y devuelve una probabilidad calibrada, tal como muestra el ejemplo de la model card con una confianza de 0,9883 para la clase de ataque.
- Enrutado de consultas en un pipeline RAG: clasificar la pregunta del usuario en un conjunto cerrado de intenciones (consulta factual, petición de código, small talk) antes de decidir qué herramienta o índice invocar, aprovechando que la salida es directamente una distribución normalizada.
- Triaje de correo o tickets de soporte: el ejemplo "inbox" con cuatro opciones ilustra el uso para asignar un mensaje entrante a una categoría predefinida con probabilidades interpretables.
- Clasificación en el navegador para aplicaciones web privacy-first: al ejecutarse con ONNX Runtime Web sobre WebGPU o WASM, permite clasificar texto en el cliente sin enviar datos a un servidor, útil en formularios o extensiones.
- Validación de entrada en gateways de API: ejecutar el modelo en CPU como filtro previo de bajo coste (451 MB de pesos, 4 bits) antes de llamar a un LLM mayor, descartando peticiones maliciosas o fuera de dominio.
- Experimentación con cuantización ONNX: sirve como referencia reproducible para evaluar la pérdida de precisión de MatMulNBits y GatherBlockQuantized frente a fp32 en un modelo pequeño, gracias a la tabla de paridad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cuantitativa es la tabla de paridad frente a PyTorch fp32 incluida en la model card:

| Prompt | Tokens | PyTorch fp32 | ONNX 4-bit | Diferencia absoluta maxima |
|---|---:|---|---|---:|
| injection | 62 | [0,9894, 0,0106] | [0,9883, 0,0117] | 0,0011 |
| inbox | 93 | [0,871, 0,0736, 0,0286, 0,0268] | [0,8615, 0,0685, 0,0351, 0,0349] | 0,0095 |
| flappy | 80 | [0,8889, 0,1111] | [0,9031, 0,0969] | 0,0142 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos cuantizados a 4 bits; el consumo real depende del runtime y del tamaño de lote y secuencia.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime, incluidas A100, H100, RTX 4090 y RTX 3090; también funciona en CPU con CPUExecutionProvider.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1650, RTX 3050 o superiores.
- Despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime Web con WebGPU o WASM, y ONNX Runtime GenAI si se integra en aplicaciones nativas.
- Latencia y throughput: no disponibles; el tamaño reducido sugiere latencias de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| IF-Qwen35-0.8B-DecisionModel-ONNX | 0,8B (backbone) | No disponible | ONNX 4 bits | Apache 2.0 | Clasificador de 255 códigos, cabecera calibrada |
| IF-Qwen35-0.8B-DecisionModel (base) | 0,8B (backbone) | No disponible | PyTorch | Apache 2.0 | Mismo modelo sin cuantizar ni exportar a ONNX |
| Qwen3.5-0.8B (backbone original) | 0,8B | No disponible | Safetensors, GGUF | Apache 2.0 | Modelo generativo de propósito general, no clasificador |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve una distribución sobre hasta 255 códigos; cualquier uso generativo requiere el modelo base completo.
- La salida debe recortarse a logits[:, :num_options] antes del softmax; usar los 255 logits completos produce probabilidades incorrectas.
- La temperatura de calibración está incorporada en los logits, por lo que aplicar softmax con temperatura adicional altera la calibración.
- No hay información sobre sesgos, idiomas soportados ni composición del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo o cobertura lingüística.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración defectuosa fuera de la distribución de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación independiente por parte de terceros.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- La fecha de creación (diciembre de 2026) y la nomenclatura Qwen3.5 no permiten verificar la procedencia exacta del backbone; conviene auditar el modelo base antes de usarlo en producción.

## Enlaces

- Repositorio ONNX: https://huggingface.co/KartikMudgal/IF-Qwen35-0.8B-DecisionModel-ONNX
- Modelo base: https://huggingface.co/KartikMudgal/IF-Qwen35-0.8B-DecisionModel
- Documentación de ONNX Runtime: https://onnxruntime.ai/
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Repositorio de ONNX Runtime en GitHub: https://github.com/microsoft/onnxruntime
