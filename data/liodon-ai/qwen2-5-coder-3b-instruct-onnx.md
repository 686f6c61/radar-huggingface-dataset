# liodon-ai/Qwen2.5-Coder-3B-Instruct-ONNX

## Resumen

Esta ficha describe `liodon-ai/Qwen2.5-Coder-3B-Instruct-ONNX`, una exportación al formato ONNX del modelo Qwen2.5-Coder-3B-Instruct desarrollado por el equipo Qwen de Alibaba Cloud. El trabajo de conversión y publicación lo firma Liodon AI, que distribuye los grafos listos para su ejecución con ONNX Runtime en lugar de los pesos originales en safetensors. El modelo base es un transformer decoder-only de 3.000 millones de parámetros, especializado en generación y razonamiento de código, afinado por instrucciones para su uso conversacional.

La relevancia de esta variante no reside en el modelo en sí, sino en el formato: al exponer el grafo con entradas y salidas de past-key-values (`text-generation-with-past`), permite decodificación autorregresiva con caché KV gestionada por el runtime, lo que facilita el despliegue en entornos donde ONNX Runtime es la infraestructura estándar (aplicaciones .NET, C++, edge, Windows ML) y no se dispone de PyTorch o de una GPU con CUDA. Es, por tanto, una pieza de integración más que un modelo nuevo.

El repositorio ocupa 20,7 GB e incluye dos ficheros principales: `model.onnx` en FP32 (13,59 GB) y `model_fp16.onnx` en FP16 (7,10 GB). La model card menciona además un `model_quantized.onnx` en el ejemplo de uso, aunque no lo lista en la tabla de ficheros, lo que conviene verificar antes de desplegar. La licencia figura como "other", heredada del modelo base Qwen, y no se especifican idiomas soportados en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), exportado a ONNX con past-key-values |
| Parámetros totales | 3.000 millones (modelo base Qwen2.5-Coder-3B-Instruct) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens según su model card original) |
| Tipos de cuantización | FP32 (`model.onnx`, 13,59 GB) y FP16 (`model_fp16.onnx`, 7,10 GB); la model card referencia un `model_quantized.onnx` no listado en la tabla de ficheros |
| Idiomas soportados | no disponible en los metadatos del repo |
| Licencia | other (heredada de Qwen/Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | ONNX (grafo `text-generation-with-past`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atención por ventanas deslizantes combinada con atención completa, normalización RMSNorm, activación SwiGLU y embeddings RoPE. La exportación a ONNX se realizó con `optimum.exporters.onnx.main_export` usando la tarea `text-generation-with-past`, de modo que el grafo expone explícitamente las entradas y salidas de past-key-values necesarias para la decodificación autorregresiva con caché KV. No se ha aplicado ninguna modificación arquitectónica: es una conversión de formato, no un reentrenamiento.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni las fases de alineación (RLHF, DPO) del modelo base. Esos datos corresponden a la model card original de Qwen, que no se ha incluido aquí. La innovación técnica de esta variante es exclusivamente operativa: la exposición del caché KV en el grafo ONNX permite que ORTModelForCausalLM de Optimum gestione automáticamente la contabilidad de las past-key-values, evitando reimplementar esa lógica en cada integración.

## Capacidades

- Generación de texto y código en múltiples lenguajes de programación, heredadas del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento de código: explicación, refactorización, depuración y generación de tests.
- Relleno de código (fill-in-the-middle) según las capacidades del modelo base, aunque no se confirma explícitamente en esta exportación.
- Conversación multi-turno con rol de instrucciones (Instruct).
- Ejecución con caché KV mediante past-key-values, lo que reduce el coste por token en generación larga.
- Compatibilidad con ONNX Runtime en CPU y en GPU mediante execution providers (CUDA, DirectML, TensorRT, etc.).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta variante.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible en este modelo (corresponde a la familia Qwen3, no a Qwen2.5).

## Casos de uso

- Integración en aplicaciones .NET o C++: al estar en ONNX, el modelo puede cargarse con ONNX Runtime desde C#, C++ o Rust sin dependencia de PyTorch, lo que encaja en bases de código empresariales donde el stack de IA no es Python.
- Asistente de código en IDE de escritorio: la variante FP16 (7,10 GB) permite ejecución en GPU de consumo con DirectML o CUDA, ofreciendo autocompletado y explicación de fragmentos sin enviar código a la nube.
- Despliegue en Windows ML: el formato ONNX es el nativo de Windows ML, por lo que el modelo puede empaquetarse en aplicaciones de escritorio Windows con aceleración por hardware.
- Servicio de revisión de código en CI/CD: el modelo puede invocarse desde un runner para generar resúmenes de diffs, sugerir correcciones o detectar patrones problemáticos, con la ventaja de que el runtime ONNX es ligero y fácil de contenerizar.
- Prototipado en CPU sin GPU: con la variante cuantizada (si se confirma su disponibilidad) el modelo puede ejecutarse en CPU para tareas de generación de código de baja latencia en entornos de desarrollo o pruebas.
- Generación de documentación técnica: a partir de firmas de funciones o bloques de código, el modelo puede producir docstrings y explicaciones en varios idiomas, aprovechando su naturaleza Instruct.
- Educación y formación: despliegue en entornos con recursos limitados para asistir a estudiantes en ejercicios de programación, con la ventaja de que ONNX Runtime funciona en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta exportación no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos. Los benchmarks del modelo base Qwen2.5-Coder-3B-Instruct pueden consultarse en su model card original, pero no se reproducen aquí para no atribuir datos no verificados a esta variante ONNX.

## Requisitos de hardware

- VRAM estimada para FP32: aproximadamente 13,6 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU de 24 GB o superior para contexto largo.
- VRAM estimada para FP16: aproximadamente 7,1 GB para pesos, más overhead; cabe en GPU de 12-16 GB con contexto moderado.
- GPU recomendadas: A100, H100 o L40S para FP32 y producción; RTX 4090, RTX 4080 o RTX 3090 para FP16 en consumo.
- GPU de consumo: sí, la variante FP16 cabe en RTX 4090 (24 GB) y RTX 4080 (16 GB); en tarjetas de 8 GB solo cabría una versión cuantizada a int8 o int4, cuya disponibilidad no se confirma.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, DirectMLExecutionProvider, TensorRTExecutionProvider), Optimum ORTModelForCausalLM, y servidores compatibles con ONNX como Triton Inference Server.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del execution provider, del hardware y de la longitud de contexto.
- Almacenamiento: el repo completo ocupa 20,7 GB; conviene descargar solo el fichero necesario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Qwen2.5-Coder-3B-Instruct-ONNX | 3B | no disponible | ONNX (FP32/FP16) | other | Hugging Face, 73 descargas |
| Qwen/Qwen2.5-Coder-3B-Instruct (original) | 3B | 32.768 tokens | safetensors | other (Qwen) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | safetensors | other (Qwen) | Hugging Face |
| deepseek-ai/DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 tokens | safetensors | DeepSeek License | Hugging Face |

La comparativa directa con el modelo original es la más relevante: misma arquitectura y pesos, distinto formato. Frente a alternativas de mayor tamaño como Qwen2.5-Coder-7B, esta variante sacrifica capacidad por ligereza y portabilidad de runtime. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" y hereda las condiciones de Qwen/Qwen2.5-Coder-3B-Instruct; es imprescindible revisar la licencia original antes de cualquier uso comercial.
- La model card referencia un `model_quantized.onnx` en el ejemplo de código que no aparece en la tabla de ficheros; verificar su existencia antes de desplegar.
- No se especifican idiomas soportados en los metadatos; el modelo base está orientado principalmente a inglés y chino, con soporte limitado de otros idiomas.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o código de dominios poco representados.
- El contexto máximo no se documenta en esta exportación; asumir el del modelo base (32.768 tokens) sin garantía de que el grafo ONNX lo soporte en todos los execution providers.
- El rendimiento en CPU puede ser bajo para generación larga; la variante FP32 en CPU es especialmente lenta.
- No se confirma soporte de tool calling ni function calling en esta variante.
- El repositorio tiene 0 likes y 73 descargas, lo que indica poca validación comunitaria; conviene probar exhaustivamente antes de producción.
- La fecha de creación (2026-11-29) es posterior a la fecha actual en muchos entornos; verificar la integridad de los ficheros descargados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/Qwen2.5-Coder-3B-Instruct-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Organización Liodon AI: https://huggingface.co/liodon-ai
- Optimum (exportador ONNX): https://github.com/huggingface/optimum
- ONNX Runtime: https://onnxruntime.ai/
- Documentación de ORTModelForCausalLM: https://huggingface.co/docs/optimum/onnxruntime/usage_guides/models
