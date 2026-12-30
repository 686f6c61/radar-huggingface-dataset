# KrynexAI/KrynexAI-1.1.5-10M-Instruct

## Resumen

KrynexAI 1.1.5 10M Instruct es un modelo de lenguaje en inglés de tipo decoder-only Transformer, entrenado desde cero por KrynexLabs con una implementación propia en NumPy sobre CPU. Con 10.787.712 parámetros (6 capas, dimensión oculta 384, 6 cabezas de atención y MLP de 1536), está diseñado como experimento educativo y como ejemplo de LLM ligero ejecutable en dispositivo local. Su ventana de contexto es de solo 128 tokens y emplea un tokenizador a nivel de byte con un vocabulario de 261 entradas.

El modelo se distribuye en formato instruct/chat con plantilla de diálogo basada en los tokens especiales `|user|`, `|assistant|` y `|end|`, y se ofrece bajo licencia Apache 2.0 tanto en safetensors como en formato NumPy nativo. Su interés práctico es limitado frente a modelos similares, pero resulta relevante como referencia didáctica: muestra el ciclo completo de entrenamiento desde cero (preparación de datos, trainer propio, checkpointing y script de chat) sin depender de PyTorch ni de Transformers.

No hay datos publicados de benchmarks, y el propio autor advierte de que el modelo puede producir respuestas corruptas o repetitivas y que su alineamiento de identidad y seguridad no es robusto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT), atención causal, GELU MLP, LayerNorm, embedding y LM head atados |
| Parametros totales | 10.787.712 (~10,79 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y NumPy (`model.npz`) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con atención propia causal, 6 capas, tamaño oculto de 384, 6 cabezas de atención y MLP de 1536 con activación GELU. Usa LayerNorm y comparte los pesos del embedding de tokens con la cabeza de lenguaje. El tokenizador es a nivel de byte (256 bytes más 5 tokens especiales: `|pad|`, `|unk|`, `|user|`, `|assistant|` y `|end|`), lo que da un vocabulario de 261 entradas y permite codificar cualquier byte en inglés sin vocabulario subword.

El entrenamiento se realizó con un trainer propio en NumPy optimizado con AdamW, batch size 1 y contexto de 128 tokens, seguido de ejecuciones adicionales de ajuste y reanudación documentadas en `train.log`. Los datos son un conjunto sintético pequeño en inglés de instrucciones y diálogos generado localmente por `prepare.py`, que incluye ejemplos básicos de pregunta-respuesta y algunos ejemplos de rechazo. No se documenta número total de tokens, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés en formato instruct y chat, con plantilla `|user|` / `|assistant|` / `|end|`.
- Respuestas muy básicas de pregunta-respuesta y diálogo corto sobre el dominio sintético de entrenamiento.
- Codificación y decodificación a nivel de byte, lo que evita tokens fuera de vocabulario.
- Ejecución desde scripts de Python propios (`chat.py`), sin dependencias de PyTorch/Transformers.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento; no consta soporte multilingüe fuera del inglés.
- Ajuste fino y reanudación del entrenamiento mediante el script incluido `train.py` con las opciones `--resume`, `--steps`, `--batch`, `--lr`, `--save-every` y `--sample-every`.

## Casos de uso

- Experimentación educativa sobre entrenamiento de LLM desde cero: permite estudiar de principio a fin la tokenización a nivel de byte, la atención causal y el bucle de entrenamiento con un trainer en NumPy sin dependencias pesadas, en un portátil sin GPU.
- Elaboración de material didáctico y prácticas de asignatura: el repo incluye `prepare.py`, `train.py`, `chat.py`, `train.log` y el fichero de configuración `model_config.json`, lo que facilita reproducir el proceso completo y comparar hiperparámetros.
- Demostración de inferencia local interpretable: al ser un checkpoint de 10,79 M parámetros en formatos NumPy y safetensors, se puede inspeccionar cada tensor y calcular operaciones a mano y comparar resultados con la salida de `chat.py`.
- Banco de pruebas para medir la calidad y las limitaciones de modelos por debajo de 50 M parámetros: sirve para documentar saturación de capacidad, repeticiones y respuestas corruptas antes de escalar un pipeline de entrenamiento propio.
- Prototipado del pipeline de datos sintéticos: `prepare.py` genera el dataset de instrucciones y diálogos, de modo que se puede cambiar esa fuente y ver el efecto en la pérdida y en las muestras guardadas en `train.log`.
- Validación de infraestructura de entrenamiento y checkpoints: el flujo `--resume`, `--save-every` y `--sample-every` permite probar reanudación desde checkpoint, historial de pérdida y guardado periódico en un entorno muy reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: viable en cualquier ordenador moderno; con pesos en FP32 de unos 43 MB (10.787.712 parámetros, 0,0 GB de repo en Hub), la memoria necesaria es mínima.
- VRAM: no aplica para el runtime incluido; ejecutado en GPU con un port a PyTorch, cabría en cualquier GPU con más de 1 GB de memoria libre, incluidos iGPU y GPU integradas.
- GPU recomendadas: no se_listan; el modelo está pensado para CPU y no requiere A100, H100 ni RTX 4090.
- Complementos de CPU: 128 tokens de contexto implican tablas de atención de 128x128, lo que no exige hardware especial.
- Opciones de despliegue: scripts propios `chat.py` y `train.py` basados en NumPy. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber formato GGUF ni integración con Transformers, su despliegue en esos servidores no está soportado.
- Latencia y throughput: el autor indica que la inferencia es lenta en el runtime puro de NumPy; no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KrynexAI 1.1.5 10M Instruct | 10,79 M | 128 tokens | Apache-2.0 | Hub: safetensors y NPZ | Entrenado desde cero en NumPy, solo inglés |
| SmolLM2-135M-Instruct | 135 M (segun ficha pública del autor) | 8.192 tokens (segun ficha pública del autor) | Apache-2.0 | Hugging Face Transformers | No es cifra tomada de esta ficha; disponible en librerías estándar |
| Qwen2.5-0.5B-Instruct | 0,5 B (segun ficha pública del autor) | 32.768 tokens (segun ficha pública del autor) | Apache-2.0 | Hugging Face Transformers | No es cifra tomada de esta ficha; multilingüe y con tool calling |
| GPT-2 small | 124 M (segun ficha pública del autor) | 1.024 tokens (segun ficha pública del autor) | MIT (segun ficha pública del autor) | Hugging Face Transformers | No es cifra tomada de esta ficha; base, no instruct |

Los datos de los tres modelos alternativos provienen de sus fichas públicas y no de la información suministrada para esta ficha; la comparativa con KrynexAI se apoya en sus propios parámetros y contexto documentados. No hay benchmarks del modelo principal que permitan una comparación de rendimiento numérica.

## Limitaciones y advertencias

- Capacidad muy reducida: 10,79 M parámetros y datos sintéticos estrechos implican conocimiento casi nulo fuera del dominio de entrenamiento.
- Ventana de contexto de 128 tokens: insuficiente para documentos, diálogos largos o instrucciones extensas.
- El autor advertía de respuestas corruptas, repetitivas o incorrectas; el riesgo de alucinación es alto incluso en preguntas simples.
- Alineamiento de identidad y de comportamiento poco robusto, aunque se incluyeron ejemplos básicos de rechazo en el entrenamiento.
- Tokenizador a nivel de byte con vocabulario de 261 entradas: se puede generar cualquier byte, pero la calidad del texto depende enteramente del entrenamiento.
- Licencia Apache-2.0, sin restricciones específicas documentadas para uso comercial; aun así, el modelo no es apto para producción.
- No adecuado para consejo médico, legal o financiero ni para ningún escenario de alto riesgo.
- Ecosistema restringido: sin integración con Transformers, GGUF ni servidores de inferencia habituales; el uso depende de los scripts incluidos.
- Inferencia lenta en el runtime NumPy y sin cuantizaciones documentadas, lo que limita su uso en despliegues con requisitos de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.1.5-10M-Instruct
- Ficheros del repo (`model.safetensors`, `model.npz`, `model_config.json`, `model_card.yaml`, `data/tokenizer.json`, `train.py`, `prepare.py`, `chat.py`, `train.log`): https://huggingface.co/KrynexAI/KrynexAI-1.1.5-10M-Instruct/tree/main
- Paper, blog, repositorio de código externo o demo: no disponible.
