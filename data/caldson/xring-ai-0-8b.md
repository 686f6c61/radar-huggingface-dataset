# Caldson/xring-ai-0.8b

## Resumen
xring-ai-0.8b es un asistente de instrucciones en chino de 0,8B de parámetros desarrollado por Caldson (marca XRing XAI). Se obtiene mediante un ajuste fino LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, fusionando posteriormente los pesos y exportando el resultado en safetensors y GGUF. El objetivo declarado es disponer de un modelo local ligero, ejecutable en CPU y en GPUs de consumo, para el escritorio XAI Desktop.

El entrenamiento es deliberadamente mínimo: 40 pasos de LoRA (rank 8, alpha 16) sobre 393 muestras reales del dataset shibing624/alpaca-zh, ejecutado en CPU en fp32 durante unos 987 segundos. La pérdida bajó de 2,6204 a 2,0715. No se empleó RLHF ni entrenamiento desde cero; se trata de una demostración funcional más que de un modelo competitivo.

Su relevancia actual es acotada: sirve como ejemplo reproducible de pipeline completo (descarga del base, LoRA, fusión, conversión a GGUF y publicación en Ollama) y como base experimental para tareas de chat en chino en entornos con recursos muy limitados. El modelo base Qwen3.5-0.8B aporta arquitectura Qwen3.5 y unos 858 millones de parámetros; la longitud de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (base Qwen/Qwen3.5-0.8B), ajuste fino LoRA fusionado |
| Parametros totales | 858.097.728 (858,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en GGUF; el safetensors se publica en fp32 |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 (repositorio); los datos de entrenamiento son CC-BY-NC 4.0 |
| Formato de pesos | safetensors (fp32) y GGUF (Q8_0) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5 con unos 858 millones de parámetros. Sobre este base se aplicó LoRA con rank 8 y alpha 16, con AdamW y planificador coseno, durante 40 pasos. El ajuste se ejecutó en CPU en precisión fp32 y se fusionó con los pesos originales antes de exportar el checkpoint. Los parámetros entrenables fueron 5.111.808 sobre un total de 858.097.728.

Los datos provienen de shibing624/alpaca-zh (48.818 instrucciones en chino en el dataset completo), aunque el entrenamiento efectivo utilizó 393 muestras con max_length 256, lo que equivale a 160 pasos de muestra. No hubo RLHF ni DPO. El historial de entrenamiento y los metadatos están publicados en training_log.jsonl y xai_training_metadata.json. El chat template conserva el modo thinking del base Qwen3.5 con etiquetas think, que debe desactivarse para uso conversacional directo.

## Capacidades
- Generación de texto conversacional en chino, orientada a instrucciones cortas.
- Ajuste de identidad declarada: el system prompt original fuerza al modelo a presentarse como "xring-ai1.0:0.8b" y no como Qwen.
- Modo thinking heredado del base, desactivable con `enable_thinking=False` en la plantilla de chat.
- Ejecución local en Ollama y llama.cpp mediante el GGUF Q8_0 publicado.
- Compatibilidad con endpoints, según los tags del repositorio.
- Capacidad de tool calling y function calling: no disponible en la información proporcionada.
- Capacidad de agentes o razonamiento multi-paso: no disponible.
- Capacidad multilingüe más allá del chino: no disponible (solo se declara zh).
- Capacidad de visión: no soportada en este ajuste, aunque el base incluya torre de visión.

## Casos de uso
- Asistente de escritorio local en chino: el modelo se integra en XAI Desktop y responde con una ventana de contexto reducida, ejecutable incluso en CPU gracias a los 801 MB del GGUF Q8_0.
- Chat ligero en Ollama: con `ollama run minecraftcaldson/xring-ai1.0:0.8b` se obtiene un asistente de chino de baja latencia para consultas simples (resúmenes cortos, reescritura, preguntas factuales básicas).
- Pruebas de pipelines LoRA sobre Qwen3.5-0.8B: el repositorio incluye logs y metadatos que permiten reproducir el ajuste (5,1 M parámetros entrenables, 40 pasos en CPU) como plantilla para experimentos similares.
- Prototipado offline en entornos sin GPU: el GGUF Q8_0 compatible con llama.cpp permite ejecutar la inferencia en portátiles o servidores sin acelerador.
- Generación de texto auxiliar en aplicaciones en chino: sugerencias de respuesta cortas o plantillas dado que el modelo está afinado sobre alpaca-zh y responde a instrucciones directas.
- Referencia educativa de trazabilidad de entrenamiento: los archivos training_log.jsonl y xai_training_metadata.json sirven para auditar la curva de pérdida (2,6204 → 2,0715) y el coste (987 s en CPU) de un ajuste LoRA mínimo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,85 GB para el GGUF Q8_0 (801 MB en disco) y aproximadamente 3,5 GB para el safetensors fp32 (3,41 GB en disco).
- GPU recomendadas: no se requiere GPU; el modelo cabe con holgura en cualquier GPU de consumo (RTX 3050, RTX 4090, etc.) y en CPU con llama.cpp u Ollama.
- Cabe en GPU de consumo: sí, en cualquier modelo con más de 1 GB de VRAM para la variante Q8_0.
- Opciones de despliegue: Transformers (AutoModelForImageTextToText con trust_remote_code), llama.cpp (llama-cli), Ollama (modelfile y paquete oficial). No hay constancia de soporte en vLLM ni TGI para esta variante.
- Latencia y throughput: no disponible. El autor menciona un entrenamiento de 40 pasos en 987 s en CPU, dato que no equivale a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xring-ai-0.8b | 858 M | no disponible | apache-2.0 (datos CC-BY-NC 4.0) | Hugging Face + Ollama |
| Qwen/Qwen3.5-0.8B (base) | 858 M | no disponible | no disponible | Hugging Face |
| Mistral-7B-Instruct-v0.2 + LoRA xring-ai-zh (versión nube declarada por el autor) | 7B | no disponible | apache-2.0 | Cloudflare Workers AI |

No se dispone de datos comparativos de benchmarks ni de otros modelos de 0,8B afinados en chino facilitados en la información disponible.

## Limitaciones y advertencias
- Modelo experimental de demostración: el autor indica explícitamente que es un ajuste LoRA mínimo (393 muestras, 40 pasos) y que el rendimiento está limitado por el base de 0,8B.
- Sesgos y alucinaciones: el entrenamiento sobre alpaca-zh es muy reducido, por lo que la probabilidad de respuestas incorrectas o menguadas es alta; conviene evaluar calidad y seguridad antes de usar en producción.
- Restricción de licencia de datos: el dataset shibing624/alpaca-zh está bajo CC-BY-NC 4.0, por lo que el uso comercial directo de este ajuste puede estar restringido pese a la licencia apache-2.0 declarada en el repositorio. También aplica la licencia del base.
- Idioma: solo se declara chino (zh); no hay garantía de respuestas correctas en otros idiomas.
- Contexto: la longitud de contexto no está documentada en la información proporcionada.
- Identidad forzada: el system prompt insertado fuerza que el modelo se presente como xring-ai1.0:0.8b; puede producir conflictos si se reutiliza en conversaciones que esperan la identidad del base Qwen.
- Modo thinking: el GGUF publicado conserva la plantilla con etiquetas think del base; si se usa directamente con Ollama o llama.cpp hay que desactivarlo (--think=false) o regenerar el GGUF con el script make_ollama_gguf.py.
- Solo texto: no acepta entradas de imagen pese a que el base incluya torre de visión.
- El recuento de parámetros en el repositorio no está verificado y no debe usarse para inferir VRAM ni tamaño de pesos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Caldson/xring-ai-0.8b
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset shibing624/alpaca-zh: https://huggingface.co/datasets/shibing624/alpaca-zh
- Paquete en Ollama: minecraftcaldson/xring-ai1.0:0.8b (véase repositorio Ollama del autor)
- API en la nube declarada por el autor: https://xai.caldson.us.ci/v1/
- Registro de entrenamiento: training_log.jsonl (en el propio repositorio)
- Metadatos de entrenamiento: xai_training_metadata.json (en el propio repositorio)
