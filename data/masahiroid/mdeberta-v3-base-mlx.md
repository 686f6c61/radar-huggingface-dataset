# masahiroid/mdeberta-v3-base-mlx

## Resumen

mdeberta-v3-base-mlx es una conversión al runtime MLX de Apple del modelo microsoft/mdeberta-v3-base, un encoder multilingüe de la familia DeBERTa-v3 desarrollado originalmente por Microsoft Research. El autor de la conversión es masahiroid, que publica el checkpoint con los nombres de tensor originales del modelo de inferencia y un runtime propio en MLX, pensado para ejecutarse en Macs con Apple Silicon. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión de formato con paridad numérica verificada frente a la implementación original en PyTorch.

El modelo base es un encoder de 278.218.752 parámetros en precisión F32, sin cabeza de tarea añadida. Devuelve estados ocultos a nivel de token, por lo que requiere fine-tuning posterior para cualquier tarea concreta (clasificación, NER, retrieval, etc.). Es relevante para desarrolladores que quieran ejecutar este encoder multilingüe en hardware Apple sin depender de PyTorch, ya sea en MLX, Core ML, Core AI o GGUF, y que necesiten verificar que la conversión reproduce fielmente las salidas del original.

La conversión incluye validación numérica sobre 6 casos deterministas, con una diferencia absoluta máxima de 0,0010339618 y una similitud coseno mínima de 0,99999876. El repo ocupa 1,1 GB y la licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (encoder transformer, checkpoint convertido a MLX) |
| Parametros totales | 278.218.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el runtime MLX preserva el máximo del modelo original; las exportaciones Core ML/Core AI usan 128 tokens) |
| Tipos de cuantizacion | F32 (baseline); el autor indica explícitamente que no es una cuantización de 4 bits |
| Idiomas soportados | multilingüe (sin lista detallada en la información disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime MLX); también existen exportaciones Core ML, Core AI y GGUF en repos separados |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa-v3, un encoder transformer con atención disentada y un mecanismo de embedding de posiciones relativas, en su variante base multilingüe. El checkpoint convertido mantiene los nombres de tensor del modelo de inferencia original y se ejecuta mediante un runtime MLX nativo incluido en el repo (`runtime_mlx.py`), que no es un modelo de generación de texto de mlx-lm. La conversión se realizó desde la revisión `a0484667b22365f84929a935b5e50a51f71f159d` de microsoft/mdeberta-v3-base.

No se aportan datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información disponible; esa información correspondería a la model card del modelo base de Microsoft. La innovación técnica de esta publicación es la conversión y el runtime: se incluyen scripts de conversión, ficheros de procedencia (`provenance.json`) y de validación (`validation.json`), y se documenta el entorno exacto de reproducción (PyTorch 2.14.1, Transformers 4.57.3, MLX 0.32.4, NumPy 1.26.4, coremltools 9.0, GGUF 0.19.0). La validación cubre textos en inglés (emociones, retrieval neutro), japonés, entrada vacía y truncamiento.

## Capacidades

- Extracción de representaciones a nivel de token (hidden states) para texto multilingüe.
- Base para fine-tuning en tareas downstream: clasificación de secuencias, NER, similitud semántica, retrieval, reranking.
- No incluye cabeza de tarea: no genera texto ni produce predicciones de tarea sin fine-tuning.
- No soporta tool calling ni function calling (es un encoder, no un modelo instructivo).
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión ni audio.
- Ejecución en Apple Silicon mediante MLX; también hay exportaciones Core ML y Core AI con formas fijas (batch 1, longitud 128) y una versión GGUF que preserva el contexto máximo original.

## Casos de uso

- Clasificación de texto multilingüe en producción: tras fine-tuning sobre el checkpoint, se puede desplegar en Macs Apple Silicon vía MLX para tareas como moderación de contenido o categorización de tickets, evitando dependencias de PyTorch en el entorno de inferencia.
- Búsqueda semántica y reranking: usar los hidden states del encoder para generar embeddings de frases y alimentar un sistema de retrieval; la naturaleza multilingüe permite indexar documentos en varios idiomas con un único modelo.
- Extracción de entidades (NER): fine-tuning sobre el encoder para identificar entidades en textos legales, médicos o de atención al cliente, ejecutando la inferencia localmente en hardware Apple.
- Análisis de sentimiento y emociones: el autor valida casos de emociones en inglés, lo que sugiere su uso directo como base para clasificadores de sentimiento tras el fine-tuning correspondiente.
- Prototipado rápido en local: investigadores que trabajan en Mac pueden validar pipelines de NLP con este encoder sin montar un entorno CUDA, gracias al runtime MLX incluido y a la paridad numérica verificada.
- Despliegue en apps iOS/macOS: las exportaciones Core ML y Core AI con formas fijas (batch 1, 128 tokens) permiten integrar el encoder en aplicaciones nativas de Apple para tareas de clasificación o embeddings en el dispositivo.
- Reproducibilidad de conversiones: equipos que necesiten auditar conversiones de checkpoints pueden reutilizar los scripts y ficheros de procedencia incluidos para replicar la conversión con las versiones de librería documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, GLUE, etc.) en la información disponible. La única validación reportada es de paridad numérica frente a la implementación PyTorch original:

| Metrica | Valor |
|---|---|
| Casos de validacion | 6 (deterministas) |
| Diferencia absoluta maxima | 0,0010339618 |
| Similitud coseno minima | 0,99999876 |

El autor advierte explícitamente que estas son comprobaciones de paridad de conversión, no benchmarks de calidad de tarea ni de latencia.

## Requisitos de hardware

- Hardware obligatorio para el runtime MLX: Mac con Apple Silicon (el autor lo indica como requisito del runtime incluido).
- VRAM/memoria estimada: el repo pesa 1,1 GB en F32; la inferencia en MLX requiere al menos esa cantidad de memoria unificada, más overhead del runtime y del tokenizador. No se publican cifras de latencia ni throughput.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está pensado para GPU integradas de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon con memoria unificada suficiente (8 GB o más, orientativo).
- Opciones de despliegue: runtime MLX propio (`runtime_mlx.py`), exportaciones Core ML y Core AI (formas fijas batch 1 × 128 tokens) y versión GGUF en repos separados. No se menciona compatibilidad con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| masahiroid/mdeberta-v3-base-mlx | 278 M | no disponible (max. del original) | safetensors + runtime MLX | MIT | Conversion con paridad verificada; solo Apple Silicon |
| microsoft/mdeberta-v3-base | 278 M | no disponible en la informacion | safetensors (PyTorch) | MIT | Modelo original; requiere PyTorch |
| masahiroid/mdeberta-v3-base-gguf | 278 M | max. del original | GGUF | MIT | Misma conversion en formato GGUF |
| masahiroid/mdeberta-v3-base-coreml | 278 M | 128 tokens (forma fija) | Core ML | MIT | Exportacion para apps Apple con formas fijas |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la paridad numérica reportada.

## Limitaciones y advertencias

- No es un modelo de generación: es un encoder sin cabeza de tarea; no produce texto ni respuestas.
- Requiere fine-tuning downstream para cualquier aplicación práctica de clasificación o extracción.
- El runtime MLX solo funciona en Apple Silicon; no hay soporte documentado para otras plataformas.
- Las exportaciones Core ML y Core AI usan formas fijas (batch 1, 128 tokens): hay que hacer padding/truncamiento a 128 y no admiten longitudes variables.
- La compatibilidad de versiones fuera del entorno probado (PyTorch 2.14.1, Transformers 4.57.3, MLX 0.32.4, etc.) no está garantizada.
- No se han publicado evaluaciones de sesgo, alucinación ni seguridad; el autor indica que no se implica certificación de seguridad ni licencia comercial adicional.
- La licencia MIT se hereda del modelo original; los términos upstream están en `LICENSE`.
- No hay información sobre la lista completa de idiomas soportados ni sobre el contexto máximo exacto del modelo original en esta ficha.
- El modelo tiene 0 likes y 73 descargas en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Repositorio MLX: https://huggingface.co/masahiroid/mdeberta-v3-base-mlx
- Version Core ML: https://huggingface.co/masahiroid/mdeberta-v3-base-coreml
- Version Core AI: https://huggingface.co/masahiroid/mdeberta-v3-base-coreai
- Version GGUF: https://huggingface.co/masahiroid/mdeberta-v3-base-gguf
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Revision de origen: https://huggingface.co/microsoft/mdeberta-v3-base/tree/a0484667b22365f84929a935b5e50a51f71f159d
