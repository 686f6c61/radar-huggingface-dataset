# ck0x/friday-2-350m-base

## Resumen

Friday-2-350m-base es un modelo de lenguaje publicado en Hugging Face por el usuario ck0x bajo el identificador `ck0x/friday-2-350m-base`. Por sus etiquetas y su estructura de pesos, se trata de un modelo de la familia Qwen3 con aproximadamente 347 millones de parámetros (347.136.256 según el recuento de safetensors), lo que lo sitúa en la gama de modelos pequeños orientados a inferencia eficiente en hardware modesto. La nomenclatura "base" sugiere un checkpoint preentrenado sin ajuste fino de instrucciones, aunque esta circunstancia no se confirma en la información disponible.

El modelo resulta relevante por su tamaño contenido y su compatibilidad declarada con la arquitectura Qwen3, lo que permite reutilizar tooling existente (transformers, llama.cpp, vLLM) para su despliegue. No obstante, la información pública es muy limitada: no se especifican licencia, idiomas soportados, longitud de contexto ni detalles del entrenamiento, y el repositorio ocupa 218,4 GB, un tamaño desproporcionado para 347 millones de parámetros que sugiere la presencia de múltiples checkpoints o artefactos adicionales.

Dado el escaso soporte documental, esta ficha se limita a reflejar los datos verificables y marca explícitamente como "no disponible" todo aquello que no puede confirmarse, evitando inferencias no respaldadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (según etiqueta del repositorio) |
| Parametros totales | 347.136.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta `qwen3` del repositorio indica que el modelo emplea la arquitectura de la familia Qwen3, es decir, un transformer decoder-only con atención por cabezas y mecanismos propios de dicha familia (posible uso de atención con RoPE y normalización RMSNorm, aunque no se detalla en la información disponible). Con 347 millones de parámetros, se trata de un modelo compacto, adecuado para experimentación y despliegue en entornos con recursos limitados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se confirma si el checkpoint "base" ha recibido ajuste de instrucciones. El tamaño del repositorio (218,4 GB) es anómalo para un modelo de este número de parámetros en precisión estándar, lo que podría deberse a la inclusión de múltiples versiones de pesos, optimizadores u otros artefactos no documentados.

## Capacidades

- Generación de texto autoregresiva, propia de un modelo de lenguaje base.
- Razonamiento y código: no confirmados explícitamente por falta de documentación; su viabilidad depende del entrenamiento recibido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación e investigación: al ser un modelo pequeño (347 M de parámetros) con pesos en safetensors, es adecuado para probar técnicas de ajuste fino (LoRA, QLoRA) en una sola GPU consumer y validar pipelines de entrenamiento.
- Prototipado rápido de aplicaciones de texto: permite levantar un servicio de generación de texto en local con llama.cpp o transformers para validar ideas antes de escalar a modelos mayores.
- Fine-tuning específico de dominio: su tamaño reducido facilita el ajuste sobre corpus pequeños (documentación técnica, atención al cliente) con requisitos de cómputo modestos.
- Despliegue en entornos con recursos limitados: puede ejecutarse en CPU o en GPU de gama baja, útil para demos offline o dispositivos con poca VRAM.
- Evaluación comparativa de arquitecturas Qwen3: sirve como referencia de la familia para estudiar el comportamiento de modelos pequeños frente a versiones mayores.
- Generación de texto en pipelines de preprocesamiento: tareas de resumen, etiquetado o expansión de texto donde la latencia y el coste importan más que la calidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 347 M de parámetros, en fp16 se requieren aproximadamente 0,7 GB solo para pesos; en fp32, unos 1,4 GB. La VRAM total dependerá de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; también cabe en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), llama.cpp/Ollama si se generan pesos GGUF (no confirmados en el repositorio), vLLM y TGI si la arquitectura Qwen3 es compatible.
- Latencia y throughput: no disponibles; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Friday-2-350m-base | 347 M | no disponible | no disponible | Hugging Face |
| Qwen3-0.6B (familia Qwen) | ~600 M | no disponible en esta ficha | según Qwen | Hugging Face |
| SmolLM2-360M | ~360 M | no disponible en esta ficha | según autor | Hugging Face |

La comparación cuantitativa de rendimiento no es posible por falta de benchmarks publicados para Friday-2-350m-base. La alternativa más directa por tamaño sería un modelo de la propia familia Qwen3 en su variante pequeña, si bien no se dispone de datos para contrastar.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: no hay model card con detalles de entrenamiento, datos, licencia ni idiomas, lo que dificulta evaluar su idoneidad para producción.
- Licencia no especificada: no puede confirmarse el uso comercial; se recomienda contactar con el autor antes de integrarlo en productos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin datos de alineación (RLHF/DPO) no puede estimarse su magnitud.
- Sesgos: desconocidos por falta de información sobre el corpus de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles.
- Tamaño del repositorio anómalo (218,4 GB para 347 M de parámetros): conviene revisar los archivos antes de descargar para evitar consumos de almacenamiento y ancho de banda innecesarios.
- Estado del checkpoint: al tratarse de un modelo "base", es probable que no siga instrucciones de forma fiable; requeriría ajuste fino para tareas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/ck0x/friday-2-350m-base
- Repositorio de la familia Qwen3 (referencia de arquitectura): https://huggingface.co/Qwen
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
