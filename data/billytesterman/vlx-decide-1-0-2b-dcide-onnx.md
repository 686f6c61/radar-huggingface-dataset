# billytesterman/VLX-Decide-1.0-2B-dcide-ONNX

## Resumen

VLX-Decide-1.0-2B-dcide-ONNX es una conversión a ONNX cuantizado del modelo de decisión omlab/VLX-Decide-1.0-2B, realizada por el usuario billytesterman para el runtime dcide. No es un modelo generativo de texto libre: es un modelo de decisión que, dada una pregunta y un conjunto de opciones, devuelve una distribución de probabilidad (softmax) sobre las opciones, es decir, selecciona la respuesta más probable. Este repositorio contiene únicamente la ruta de texto: imágenes y vídeo no están incluidos.

El modelo base deriva de la arquitectura de Qwen3.5-2B (Alibaba Cloud), con 2.000 millones de parámetros, y utiliza capas de atención completa no causal más capas Gated DeltaNet implementadas como un operador `Scan` de ONNX. La conversión añade dos readouts propios de VLX: uno de código y otro de puntero al último token, y cuantiza los pesos con `MatMulNBits` y `GatherBlockQuantized` en bloques de 32 (asimétrico), dejando las proyecciones gate y up del MLP en 4 bits y el resto de matrices y el embedding en 8 bits.

Su relevancia radica en que permite ejecutar un modelo de decisión de 2B en entornos con runtime ONNX (dcide) sin necesidad de PyTorch, con un tamaño de repositorio de 1,9 GB y una degradación de precisión medida y documentada frente a la versión fp32 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención completa no causal + Gated DeltaNet (operador `Scan` de ONNX), derivada de Qwen3.5-2B |
| Parametros totales | 2B (según nombre del modelo y base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (proyecciones gate y up del MLP), 8 bits (resto de matrices y embedding), fp32 (readouts); bloques de 32, asimétrico |
| Idiomas soportados | no disponible |
| Licencia | omai-model-license-1.0 (uso comercial permitido solo con ingresos anuales inferiores a 10.000.000 USD) |
| Formato de pesos | ONNX (onnxruntime), grafo único para preguntas de texto |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-2B, un transformer de 2.000 millones de parámetros, y sustituye parte de las capas por Gated DeltaNet, un mecanismo de atención lineal recurrente que en ONNX se ejecuta como un `Scan`. Las capas de atención completa se modifican para ser no causales, ya que VLX lee la secuencia completa en lugar de generar token a token. Sobre esa base se añaden dos readouts específicos: un readout de código y un readout de puntero al "último token", que producen los logits por opción a partir de `input_ids` y `option_positions`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. La conversión a ONNX se realiza con el script `internal/tools/quantize/export_vlx_decide.py` de dcide, en cinco pasos: partir del grafo decodificador de onnx-community/Qwen3.5-2B, insertar los pesos de VLX, hacer no causales las capas de atención completa, añadir los readouts de VLX y cuantizar con `MatMulNBits` y `GatherBlockQuantized` siguiendo el esquema de cuantización de LiquidAI d1. La precisión de la cuantización se midió contra el runtime PyTorch fp32 en CPU sobre los casos de `internal/d1/testdata/reference_vlx.json`: antes de cuantizar, el mayor desplazamiento de probabilidad fue inferior a 1e-4 sin cambios de respuesta; con el grafo cuantizado, el mayor desplazamiento fue de 0,093 y cambió una respuesta en un empate cercano (0,44 frente a 0,41 en PyTorch; 0,42 frente a 0,45 en ONNX).

## Capacidades

- Selección de respuestas entre opciones mediante softmax de los logits por opción (temperatura 1).
- Modelo de decisión, no de generación libre de texto: no produce respuestas abiertas.
- Ruta de texto únicamente; imágenes y vídeo no están soportados en este repositorio.
- Entrada en dos tensores: `input_ids` ([1, seq]) y `option_positions` ([options]).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación de preguntas de opción múltiple en pipelines ONNX: el modelo recibe un prompt y las posiciones de las opciones y devuelve la probabilidad de cada una, integrándose directamente en un runtime onnxruntime sin dependencias de PyTorch.
- Enrutado de decisiones en aplicaciones ligeras: usar la distribución de probabilidad sobre opciones para elegir entre alternativas (por ejemplo, categorías o acciones) en entornos con recursos limitados, aprovechando el tamaño de 1,9 GB del repositorio.
- Evaluación de modelos de decisión en investigación: servir como referencia cuantizada para comparar el comportamiento del runtime dcide frente al runtime PyTorch fp32 de VLX sobre el mismo conjunto de casos.
- Despliegue en CPU: al estar en ONNX y cuantizado en 4/8 bits, puede ejecutarse en servidores sin GPU para tareas de decisión de baja latencia.
- Integración en herramientas de código abierto que ya usan dcide: el modelo está convertido específicamente para ese runtime, por lo que se puede incorporar sin adaptaciones adicionales.
- Filtrado y priorización de candidatos: dado un conjunto de opciones generadas por otro sistema, usar los logits del modelo para reordenarlas o descartar las de menor probabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la precisión de la cuantización frente al runtime PyTorch fp32 en CPU:

| Grafo | Mayor desplazamiento de probabilidad | Respuestas cambiadas |
|---|---|---|
| Antes de cuantizar | inferior a 1e-4 | ninguna |
| Grafo cuantizado (este repositorio) | 0,093 | una, en un empate cercano (0,44 frente a 0,41 en PyTorch; 0,42 frente a 0,45 en ONNX) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,9 GB, lo que da una cota inferior del espacio de pesos en memoria.
- GPU recomendadas: no disponible; el modelo está pensado para onnxruntime y puede ejecutarse en CPU.
- Cabe en GPU de consumo: no disponible; por tamaño de pesos (1,9 GB) es compatible con GPUs de consumo con suficiente memoria, pero no se documenta.
- Opciones de despliegue: onnxruntime (librería declarada) y el runtime dcide; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLX-Decide-1.0-2B-dcide-ONNX (este) | 2B | no disponible | ONNX cuantizado (4/8 bits) | omai-model-license-1.0 (comercial solo por debajo de 10 M USD de ingresos) | Hugging Face, 0 descargas, 0 likes |
| omlab/VLX-Decide-1.0-2B (base) | 2B | no disponible | no disponible | omai-model-license-1.0 | Hugging Face |
| onnx-community/Qwen3.5-2B | 2B | no disponible | ONNX | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de decisión, no un modelo generativo: no puede producir texto libre ni mantener conversaciones.
- Solo cubre la ruta de texto; imágenes y vídeo no están incluidos en este repositorio.
- La cuantización introduce un desplazamiento de probabilidad de hasta 0,093 y puede invertir respuestas en empates cercanos, como se documenta en la tabla de precisión.
- La licencia omai-model-license-1.0 restringe el uso comercial a ingresos anuales inferiores a 10.000.000 USD; por encima se requiere una licencia separada de OmAI.
- El modelo está basado en Qwen3.5-2B, Copyright 2026 Alibaba Cloud, según el aviso del repositorio.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 18 de diciembre de 2026; no hay evidencia de uso en producción.
- No se documenta longitud de contexto ni requisitos de hardware, lo que dificulta planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/billytesterman/VLX-Decide-1.0-2B-dcide-ONNX
- Modelo base: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Runtime dcide: https://github.com/xen0bit/dcide
- Grafo de referencia onnx-community/Qwen3.5-2B: no disponible como enlace directo en la información proporcionada
- Licencia OmAI Model License v1.0: archivo LICENSE dentro del repositorio
