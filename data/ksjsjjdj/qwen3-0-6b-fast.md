# Ksjsjjdj/Qwen3-0.6B-Fast

## Resumen

Qwen3-0.6B-Fast es un repositorio de pesos cuantizados en formato GGUF derivados de la familia Qwen3-0.6B, publicados por el usuario Ksjsjjdj. No introduce un modelo nuevo: reempaqueta los GGUF de unsloth/Qwen3-0.6B-GGUF (Q2_K, IQ4_XS, Q4_0, Q4_K_S y Q8_0) y añade un script de inferencia (`flash.py`) orientado a maximizar tokens por segundo en CPU mediante llama-cpp-python, flash attention y KV cache en q8_0.

El interés practico del repositorio es empirico: documenta una comparativa de perplejidad y throughput entre cuantizaciones sobre CPU de 4 hilos, y muestra que solo la variante Q8_0 (639 MB) es capaz de invocar herramientas correctamente, mientras Q4_0 y Q2_K alucinan llamadas. Es un caso de estudio util para quien despliega modelos pequenos en hardware sin GPU, no un checkpoint entrenado desde cero.

El modelo base tiene 596.049.920 parametros (aproximadamente 0,6B), arquitectura transformer densa de la familia Qwen3 y una ventana de contexto que la model card no explicita. El repositorio ocupa 1,0 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B), inferencia via llama.cpp |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ4_XS, Q4_0, Q4_K_S, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors originales no incluidos en el repo) |

## Arquitectura y entrenamiento

El checkpoint subyacente es Qwen3-0.6B, un transformer denso de ~0,6B parametros de la familia Qwen3. Este repositorio no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO: la model card solo documenta la conversion a GGUF y el script de ejecucion.

La contribucion tecnica del repo es el script `flash.py`, que activa flash attention, KV cache cuantizada en q8_0, mlock y un modo `--lookup` basado en n-gramas para reutilizar respuestas cuando el prompt se repite. Tambien expone un parametro `--reasoning` con niveles off, low, medium y high, que controla el uso de etiquetas think del modelo base. La model card reporta que la KV cache en q4_0 degrada gravemente la calidad (perplejidad 74,5 frente a 27,1 con q8_0) y por eso no se ofrece.

## Capacidades

- Generacion de texto conversacional en modo chat, con etiquetas think controlables por nivel de razonamiento.
- Razonamiento matematico basico (la model card prueba con "17*23?").
- Tool calling / function calling: solo funcional en la variante Q8_0, que resolvio correctamente 15 de 20 consultas de ciudades; Q4_0 y Q2_K devolvieron texto inventado.
- Modo `--lookup` con n-gramas para acelerar prompts repetitivos (120 tok/s frente a 64 en el mejor caso).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio y agentes multi-paso: no disponibles.

## Casos de uso

- Asistente conversacional en CPU sin GPU: con Q4_0 (382 MB) y 67 tok/s en 4 hilos, es viable para chatbots locales de baja latencia en portatiles o mini-PC.
- Clasificacion y extraccion de texto en edge: el modelo cabe en menos de 400 MB de RAM, adecuado para tareas de etiquetado o resumen corto en dispositivos embebidos.
- Pruebas de tool calling en pipelines ligeros: usando exclusivamente Q8_0 (639 MB), que es la unica cuantizacion que invoca funciones correctamente, para prototipos de agentes con herramientas simples.
- Benchmarking de cuantizaciones: el repo sirve como referencia reproducible para medir perplejidad y throughput entre Q2_K, IQ4_XS, Q4_0, Q4_K_S y Q8_0 en el mismo hardware.
- Razonamiento matematico elemental con control de esfuerzo: el flag `--reasoning` permite ajustar el coste de las etiquetas think segun la tarea, util en entornos con presupuesto de tokens limitado.
- Cacheo de respuestas en aplicaciones con prompts repetitivos: el modo `--lookup` casi duplica el throughput (120 frente a 64 tok/s) cuando las consultas se repiten, por ejemplo en sistemas de FAQ.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (CPU de 4 hilos, 150 tokens, KV q8_0, flash attention; perplejidad medida sobre 4 textos cortos):

| Archivo | Tamano | Perplejidad | tok/s | Tools (20 ciudades) |
|---|---:|---:|---:|---:|
| Q2_K (original, 2 hilos) | 296 MB | 47,6 | 35 | 0 |
| Q2_K, 4 hilos + flash | 296 MB | 47,6 | 71 | 0 |
| IQ4_XS | 368 MB | 12,3 | 61 | no disponible |
| Q4_0 | 382 MB | 11,8 | 67 | 0 |
| Q4_K_S | 383 MB | 14,6 | 67 | no disponible |
| Q8_0 | 639 MB | 10,7 | 46 | 15 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: entre 296 MB (Q2_K) y 639 MB (Q8_0) para los pesos; el repo completo ocupa 1,0 GB.
- GPU: no se requieren; las mediciones son en CPU de 4 hilos. No hay datos de rendimiento en GPU.
- Consumer GPU: cabe holgadamente en cualquier GPU con 2 GB o mas, aunque el autor no publica cifras en GPU.
- Despliegue: llama-cpp-python (dependencia declarada), con jinja2 para plantillas de chat. Compatible con el ecosistema GGUF (llama.cpp, Ollama, servidores compatibles con la API de endpoints).
- Latencia y throughput: 46-71 tok/s en CPU de 4 hilos segun cuantizacion; 120 tok/s con `--lookup` en texto repetitivo.
- Ajustes probados sin efecto: mlock, lotes menores, contexto menor y desactivar mmap no cambiaron la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-Fast (este repo) | 596 M | no disponible | no disponible | GGUF | Reempaquetado de unsloth con script `flash.py` |
| unsloth/Qwen3-0.6B-GGUF | 596 M | no disponible | no disponible | GGUF | Origen de los pesos; sin script de aceleracion |
| Qwen3-0.6B (original) | 596 M | no disponible | no disponible | safetensors | Checkpoint oficial de la familia Qwen3 |
| Llama 3.2 1B | ~1,2 B | no disponible | no disponible | GGUF/safetensors | Alternativa de tamano similar en el ecosistema local |

Los datos de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Tool calling roto en Q2_K, IQ4_XS (no evaluado) y Q4_0: el autor reporta 0 aciertos sobre 20 y respuestas inventadas. Solo Q8_0 es fiable para funciones.
- La KV cache en q4_0 degrada severamente la calidad (perplejidad 74,5 frente a 27,1 con q8_0); no se ofrece como opcion.
- Perplejidad muy alta en Q2_K (47,6), lo que indica perdida notable de calidad frente a Q4_0 (11,8) y Q8_0 (10,7).
- El modo `--lookup` solo mejora en texto repetitivo; en texto libre no aporta.
- Licencia no declarada en el repositorio: no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen3-0.6B.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Longitud de contexto no especificada en la model card.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha: sin validacion de la comunidad.
- Riesgo de alucinacion relevante en tareas de tool calling con cuantizaciones bajas y en razonamiento matematico complejo dado el tamano de 0,6B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ksjsjjdj/Qwen3-0.6B-Fast
- Pesos originales GGUF: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
