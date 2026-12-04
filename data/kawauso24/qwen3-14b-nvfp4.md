# kawauso24/Qwen3-14B-NVFP4

## Resumen

Qwen3-14B-NVFP4 es una versión cuantizada a NVFP4 del modelo Qwen/Qwen3-14B, publicada por el usuario kawauso24 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de precisión reducida del modelo denso de 14.768.307.200 parámetros de la familia Qwen3 de Alibaba, orientada a reducir el espacio en disco y acelerar la inferencia en hardware NVIDIA Blackwell con soporte nativo de FP4.

La cuantización utiliza el preset NVFP4 (pesos FP4 en formato E2M1 y activaciones FP4 cuantizadas dinámicamente, con grupos de tamaño 16 y escalas FP8), producida con LLM Compressor 0.15.0 y almacenada en formato compressed-tensors. El checkpoint resultante ocupa 10,6 GB, frente al tamaño típico de un modelo de 14B en BF16 (unos 28-29 GB), lo que facilita su despliegue en GPUs con memoria limitada siempre que sean de arquitectura Blackwell.

El modelo hereda las capacidades del Qwen3-14B original: generación de texto, razonamiento con modo pensamiento, código, matemáticas y soporte multilingüe, además de tool calling. La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial. Es relevante ahora porque permite ejecutar un modelo de 14B con requisitos de VRAM notablemente reducidos en la generación más reciente de GPUs de NVIDIA, aunque con la restricción de que la ejecución FP4 exige dicha arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | NVFP4 (pesos FP4 E2M1, activaciones FP4 dinamicas, grupo 16, escalas FP8) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-14B es un transformer denso de 14.768.307.200 parámetros. Esta ficha se centra en la versión cuantizada, por lo que los detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO) no están incluidos en la información proporcionada y corresponden al modelo original de Alibaba.

La innovación técnica de esta publicación es la cuantización NVFP4 realizada con LLM Compressor 0.15.0 sobre la revisión `40c06982` del modelo base. Los pesos se almacenan en FP4 (formato E2M1) y las activaciones se cuantizan dinámicamente a FP4 con grupos de tamaño 16 y escalas en FP8. La calibración se realizó con 128 muestras de `allenai/c4` (inglés, revisión `1588ec45`), semilla 42 y hasta 2048 tokens por muestra. El proceso incluye verificación: el checkpoint fue guardado, recargado en un proceso separado, con confirmación de capas cuantizadas en tiempo de ejecución y una generación de prueba. Las librerías empleadas son compressed-tensors 0.20.1, datasets 5.1.0, llmcompressor 0.15.0, torch 2.14.1 y transformers 5.21.0.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del Qwen3-14B.
- Razonamiento en modo pensamiento (etiquetas think) y modo sin pensamiento, según el comportamiento del modelo base.
- Generación de código y resolución de problemas matemáticos.
- Soporte de tool calling y function calling, propio de la familia Qwen3.
- Capacidad para flujos de agentes y razonamiento multi-paso.
- Soporte multilingüe (heredado del modelo base; los idiomas concretos no se detallan en la información disponible).
- Ejecución con pesos FP4 en GPUs NVIDIA Blackwell.

## Casos de uso

- Despliegue de un asistente conversacional de 14B en GPUs Blackwell con VRAM limitada: el checkpoint de 10,6 GB permite servir el modelo donde un BF16 de 14B no cabría, manteniendo el comportamiento del Qwen3-14B.
- Servicio de inferencia con vLLM: el autor documenta `vllm serve kawauso24/Qwen3-14B-NVFP4`, lo que facilita integrarlo en infraestructuras de serving existentes con soporte de compressed-tensors.
- Generación de código en pipelines internos: al conservar las capacidades de código y tool calling del modelo base, puede integrarse en asistentes de desarrollo que necesiten ejecutar herramientas.
- Razonamiento multi-paso en entornos con restricciones de memoria: útil para tareas de análisis y planificación donde el ahorro de VRAM es prioritario frente a la máxima precisión numérica.
- Prototipado e investigación sobre cuantización FP4: sirve como referencia práctica de un checkpoint NVFP4 verificado para comparar calidad y rendimiento frente a otras precisiones.
- Evaluación de tool calling en producción: permite probar flujos de agentes con llamadas a funciones en hardware Blackwell sin necesidad de GPUs de mayor memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 10,6 GB; el consumo real de VRAM depende del runtime, la longitud de contexto y el tamaño de lote, pero parte de una base claramente inferior a la de un modelo de 14B en BF16.
- GPU recomendadas: NVIDIA Blackwell obligatoriamente para la ejecución FP4, según indica el autor.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; la restricción es la arquitectura Blackwell, no el tamaño del modelo.
- Opciones de despliegue: vLLM (documentado por el autor mediante `vllm serve`); compatible con el ecosistema transformers y compressed-tensors. Otros runtimes (llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kawauso24/Qwen3-14B-NVFP4 | 14.768.307.200 | No disponible | NVFP4 (compressed-tensors) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14.768.307.200 | No disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-14B (p. ej. GPTQ/AWQ/GGUF) | 14.768.307.200 | No disponible | Diversas | Apache 2.0 | Hugging Face |

La comparación principal es frente al modelo base sin cuantizar: misma arquitectura y parámetros, pero menor tamaño en disco (10,6 GB frente a ~28-29 GB en BF16) y requisito de hardware Blackwell para FP4. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La ejecución FP4 requiere una GPU NVIDIA Blackwell; en otras arquitecturas el modelo no puede ejecutarse en su formato nativo.
- La cuantización a FP4 puede introducir degradación de calidad respecto al modelo base en BF16; no se aportan métricas de dicha degradación.
- La calibración se realizó únicamente con muestras en inglés de `allenai/c4`, lo que puede afectar de forma desigual a otros idiomas.
- Los sesgos del modelo base Qwen3-14B se heredan; no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones específicas.
- No se detallan los idiomas soportados ni la longitud de contexto en esta publicación; deben consultarse en la model card del modelo base.
- Licencia Apache 2.0, igual que el modelo base, lo que permite uso comercial con las condiciones de dicha licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kawauso24/Qwen3-14B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
- LLM Compressor: no disponible en la informacion proporcionada
- compressed-tensors: no disponible en la informacion proporcionada
