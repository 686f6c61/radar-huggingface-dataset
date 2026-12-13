# espetro/kev-4b-mistralrs

## Resumen

Kev-4B es un modelo de decisión derivado de Qwen/Qwen3.5-4B-Base, publicado por el usuario espetro como exportación en el formato que carga directamente kev-rs, el servidor Kev integrado en el fork espetro/mistral.rs. No se trata de un modelo generativo al uso: combina un checkpoint base de 4.000 millones de parámetros con una LoRA fusionada en bf16 y una cabeza de puntero adicional (head.safetensors) que emite decisiones sobre el contexto.

El repositorio contiene tres artefactos: el directorio model/ con el checkpoint HF plano (base Qwen3.5-4B-Base más la LoRA de Kev fusionada), head.safetensors con los tensores q y k de la cabeza de puntero, y kev.json con metadatos de configuración (base, head_dim, temperatura, dtype e identificadores de tokens especiales). El autor reporta paridad frente a la referencia en torch bf16 sobre el conjunto smoke-v1: 0/40 cambios de argmax y un error máximo de probabilidad de 0,055.

Su relevancia es acotada pero específica: permite desplegar el modelo de decisión Kev en el runtime mistral.rs sin conversión manual, con opción de cuantización in-situ en carga (--isq 8) y una rama fp32 alternativa. El tamaño del repositorio (25,3 GB) refleja que incluye pesos en bf16 y fp32, no una única variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B-Base) con cabeza de puntero adicional para decisión |
| Parametros totales | 4B (modelo base); parámetros de la cabeza no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (export principal), fp32 (rama fp32), cuantización in-situ en carga con --isq 8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF plano en model/, head.safetensors) más kev.json de configuración |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer decoder-only de 4.000 millones de parámetros, sobre el que se aplica una LoRA específica de la tarea Kev. En este repositorio la LoRA aparece ya fusionada en bf16 dentro del checkpoint, de modo que model/ es un checkpoint HF convencional y no requiere adaptadores separados en tiempo de carga. Sobre esa base se añade head.safetensors, que contiene los tensores q y k de una cabeza de puntero que produce la decisión final del modelo Kev; kev.json describe sus hiperparámetros (head_dim, temperatura, dtype) y los identificadores de tokens especiales.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor documenta el proceso de exportación (kev-rs/scripts/export_checkpoint.py --dtype bf16) y una validación de paridad numérica contra la implementación de referencia en torch bf16 sobre el conjunto smoke-v1, con 0/40 cambios de argmax y una desviación máxima de probabilidad de 0,055. Esta validación es la única innovación técnica documentada: garantiza que el export reproduce el comportamiento del checkpoint original dentro de tolerancias numéricas.

## Capacidades

- Decisión sobre contexto: la cabeza de puntero emite una selección (argmax) a partir de las representaciones del modelo base, orientada a tareas de enrutamiento o selección tipo Kev.
- Hereda las capacidades lingüísticas del base Qwen3.5-4B-Base para codificar el contexto de entrada, aunque el autor no documenta generación de texto libre como uso previsto.
- Carga directa en el servidor Kev del fork espetro/mistral.rs mediante el comando kev-rs serve.
- Cuantización in-situ al cargar (--isq 8) para reducir huella de memoria sin reexportar el checkpoint.
- Paridad numérica verificada frente a la referencia torch bf16 (smoke-v1).
- Soporte de tool calling, function calling, agentes multi-paso, visión, audio y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de peticiones en un servidor de inferencia: la cabeza de decisión selecciona la ruta o el modelo adecuado para cada consulta; el checkpoint se carga directamente con kev-rs serve sin conversión adicional.
- Clasificación y selección sobre contexto corto en pipelines internos: el modelo puntúa candidatos y devuelve el argmax, aprovechando la paridad verificada con la referencia para sustituir la implementación torch en producción.
- Despliegue en el fork mistral.rs: equipos que ya usan espetro/mistral.rs pueden incorporar el modelo de decisión con un único comando y cuantización in-situ (--isq 8) para ajustar memoria.
- Validación de regresiones numéricas: la rama fp32 y el conjunto smoke-v1 permiten comparar exports y detectar desviaciones en integraciones propias.
- Investigación sobre modelos de decisión: al ser Apache-2.0 y estar basado en un checkpoint abierto, sirve como punto de partida para experimentar con cabezas de puntero sobre Qwen3.5-4B.
- Reproducción del pipeline de exportación: el script export_checkpoint.py documentado permite regenerar el checkpoint en bf16 o fp32 y verificar la paridad con la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la validación de paridad del export: 0/40 cambios de argmax y max |dp| de 0,055 sobre smoke-v1 frente a la referencia torch bf16.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 25,3 GB e incluye bf16 y fp32; un checkpoint de 4B en bf16 requiere aproximadamente 8 GB solo para pesos, más overhead de la cabeza y del runtime.
- La variante cuantizada in-situ (--isq 8) reduce la huella de pesos a aproximadamente 4 GB, sujeta a la implementación del runtime.
- GPU recomendadas: A100 o H100 para despliegue en fp32 o con lotes grandes; RTX 4090 (24 GB) y GPU consumer de 16 GB o más para bf16.
- Cabe en GPU consumer: sí, en bf16 con 16-24 GB de VRAM; con --isq 8 en tarjetas de 8 GB, pendiente de verificar en el runtime concreto.
- Opciones de despliegue: kev-rs serve (fork espetro/mistral.rs), con --checkpoint y --run; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espetro/kev-4b-mistralrs | 4B + cabeza | No disponible | Decisión (cabeza de puntero) | Apache-2.0 | Hugging Face, formato kev-rs |
| jaredpalmer/kev-4b | 4B + LoRA | No disponible | Decisión (checkpoint fuente) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | Generación de texto base | Apache-2.0 | Hugging Face |

La comparación se limita a estas tres referencias porque no se dispone de datos de rendimiento ni de modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de decisión, no de generación: la salida es una selección por argmax de la cabeza de puntero; no debe esperarse texto libre de calidad.
- Sin datos publicados sobre sesgos, composición del dataset de entrenamiento ni evaluación multilingüe.
- Riesgo de alucinación no evaluado; la paridad numérica con la referencia no garantiza corrección semántica de las decisiones.
- Longitud de contexto no documentada; conviene validar el comportamiento con contextos largos antes de producción.
- Dependencia del runtime: el formato está pensado para kev-rs (fork espetro/mistral.rs); fuera de ese servidor requiere conversión manual.
- Repositorio de 25,3 GB por incluir bf16 y fp32; planificar el almacenamiento y el ancho de banda de descarga.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B-Base, que deben revisarse por separado.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación muy limitado, sin informes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espetro/kev-4b-mistralrs
- Checkpoint fuente: https://huggingface.co/jaredpalmer/kev-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Fork del runtime: https://github.com/espetro/mistral.rs
