# mlboydaisuke/Qwen3-0.6B-LiteRT

## Resumen

Qwen3-0.6B-LiteRT es una conversión cuantizada a 8 bits de Qwen/Qwen3-0.6B, empaquetada en el formato `.litertlm` que consume Google LiteRT-LM para inferencia en dispositivo (on-device). El modelo lo publica el usuario mlboydaisuke en Hugging Face y mantiene la licencia Apache 2.0 del modelo original de Qwen (Alibaba). El objetivo no es otro que servir como alternativa más rápida a las exportaciones existentes de LiteRT para Qwen3-0.6B, con un archivo único de 0,6 GB que cabe fácilmente en la memoria de un móvil o de un portátil.

La relevancia de esta ficha es acotada pero clara: se trata de un artefacto de despliegue, no de un modelo nuevo. Conserva la arquitectura transformer densa de Qwen3-0.6B con 0,6 mil millones de parámetros, pero las pesas se almacenan en int8 dinámico con activaciones en fp32 (`dynamic_wi8_afp32`), lo que reduce el uso de memoria respecto a la versión en punto flotante de 32 bits y permite ejecutar el modelo por GPU en móviles Android de gama alta con LiteRT-LM 0.21.0 o superior.

El autor reporta mejoras de velocidad sustanciales frente al archivo de referencia de litert-community: 74 tok/s frente a 28 tok/s en un Galaxy S26 y 359 tok/s frente a 144 tok/s en un Mac Studio con M4 Max. La precisión declarada en una muestra parcial de GSM8K (300 preguntas) es equivalente a la del modelo original en fp32, aunque el propio autor advierte que la muestra es demasiado pequeña para extraer conclusiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 0,6 miles de millones (base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en `cache_length` de exportacion; el benchmark se midio con contexto de 4.096 en Mac y 2.048 en el Galaxy S26 |
| Tipos de cuantizacion | Pesos int8 dinamico con activaciones fp32 (`dynamic_wi8_afp32`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (single-file bundle LiteRT-LM, con pesos externalizados) |

## Arquitectura y entrenamiento

La ficha describe una exportacion, no un entrenamiento nuevo. El modelo subyacente es Qwen/Qwen3-0.6B, un transformer denso con 0,6 mil millones de parametros, capacidad de razonamiento en modo thinking y una longitud de contexto de 32.768 tokens en la configuracion de exportacion (`--cache_length=32768`). No se proporcionan detalles sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original de Qwen3-0.6B en la informacion disponible.

La exportacion se realizo con LiteRT Torch 0.11.1 mediante el comando `litert_torch.generative.export_hf`, con los parametros `--quantization_recipe=dynamic_wi8_afp32`, `--prefill_lengths=128,1024`, `--cache_length=32768`, `--apply_gpu_composites=True`, `--externalize_weights=True` y `--bundle_litert_lm=True`. Los metadatos de chat template, tokens de parada y sampler se tomaron del archivo `dynamic_wi4b32_afp32` publicado por litert-community para Qwen3-0.6B, y se inyectaron via `--litert_lm_llm_metadata_override=LlmMetadataProto.pbtext`. El SHA-256 del archivo final se publica en la model card (`aacd912b...3e5327a`).

No se documenta en la informacion disponible si Qwen3-0.6B original recibio RLHF, DPO u otro tipo de alineamiento; el repositorio solo atestigua el proceso de cuantizacion y empaquetado.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) activado por defecto; el flag `--thinking false` lo desactiva para respuestas directas.
- Razonamiento aritmetico y problemas de palabras: el autor evalua con GSM8K, lo que indica capacidad de razonamiento basica, aunque con la precision esperable en un modelo de 0,6 B.
- Ejecucion en dispositivo en Android (Galaxy S26), macOS (M4 Max) y Linux mediante LiteRT-LM.
- Soporte de backend GPU y CPU en LiteRT-LM (`--backend gpu` / `--backend cpu`).
- Chat multi-turno soportado via chat template embebido en `LlmMetadataProto.pbtext`.
- No se declaran capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistentes en dispositivo en moviles Android concretos: integrar el `.litertlm` en una app que use LiteRT-LM para consultas de texto sin salida a red. Encaja por su tamano de 0,6 GB y por los 74 tok/s medidos en Galaxy S26 GPU.
- Prototipado rapido de agentes locales en portatiles Mac: el rendimiento de 359 tok/s en M4 Max y 8.860 tok/s de prefill permite ciclos de prueba-error con latencias bajas, apto para desarrollo de prompts y evals locales.
- Generacion de texto offline en entornos sin conexion: aplicaciones de notas, correo o resumen que requieran procesado privado en PC o movil, ya que el modelo no depende de API externa.
- Evaluacion comparativa de cuantizaciones: usar el archivo como base para comparar precision y velocidad frente a las variantes de litert-community (por ejemplo, `dynamic_wi4b32_afp32`), algo util para decision de despliegue.
- Inferencia en CPU para entornos Linux sin GPU: el autor confirma ejecucion en Linux CPU con LiteRT-LM, utilizable en estaciones de trabajo sin acelerador para tareas de baja concurrencia.
- Ensenanza y laboratorio de despliegue on-device: como ejemplo reproducible de pipeline LiteRT Torch -> LiteRT-LM, el comando de exportacion publicado sirve como plantilla para estudiantes que quieran cuantizar otros modelos de Qwen.
- Filtrado ligero de texto estructurado en pipelines embebidos: aunque no hay benchmarks especificos, el modelo esta pensado para tareas sencillas de extraccion o clasificacion en cliente donde la latencia importa mas que la precision.

## Benchmarks y rendimiento

| Metrica | Este archivo | litert-community / Qwen3-0.6B | Contexto |
|---|---:|---:|---|
| GSM8K, primeras 300 preguntas, CPU, greedy, thinking off | 171 correctas | 171 (modelo original fp32) / 178 (litert-community) | El autor advierte que 300 preguntas son insuficientes para concluir |
| Prefill (Galaxy S26, Snapdragon 8 Elite Gen 5) | 3.570 tok/s | 735 tok/s | Prompt de 1.355 tokens, reply de 128, contexto 2.048 |
| Generacion (Galaxy S26) | 74 tok/s | 28 tok/s | Media de dos arranques, primer arranque descartado |
| Prefill (Mac Studio M4 Max) | 8.860 tok/s | 2.940 tok/s | Prompt de 1.359 tokens, reply de 256, contexto 4.096 |
| Generacion (Mac Studio M4 Max) | 359 tok/s | 144 tok/s | Media de dos arranques, primer arranque descartado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 0,6 GB, lo que da una cota superior del espacio de pesos en memoria en el formato `.litertlm` con pesos int8 externalizados.
- Caben con holgura en cualquier GPU de consumo, moviles Android de gama alta y Apple Silicon. No se requiere una GPU dedicada: el autor documenta ejecucion en CPU en Mac y Linux, y en CPU y GPU en Galaxy S26.
- Backends soportados por LiteRT-LM: `--backend gpu` y `--backend cpu`.
- Software requerido: LiteRT-LM 0.21.0 o superior y Python 3.11 o superior (en Python 3.10 pip instala una version anterior que puede no funcionar con este archivo).
- Latencia y throughput: segun tabla de benchmarks anterior (74 tok/s en Galaxy S26 GPU, 359 tok/s en Mac Studio M4 Max GPU). El autor no publica medidas en CPU, solo confirma que se ejecuto.
- Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan soportados por este formato `.litertlm`; el ecosistema destino es LiteRT-LM.
- Plataformas verificadas: Galaxy S26 (Snapdragon 8 Elite Gen 5) en GPU y CPU, Mac (GPU y CPU) y Linux (CPU), con LiteRT-LM 0.21.0 el 24 de diciembre de 2026. Version y iPhone no probados.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Generacion (S26 GPU) | Generacion (M4 Max GPU) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| mlboydaisuke/Qwen3-0.6B-LiteRT | `.litertlm` | int8 dinamico / fp32 activaciones | 74 tok/s | 359 tok/s | apache-2.0 | Hugging Face |
| litert-community/Qwen3-0.6B (`Qwen3-0.6B.litertlm`) | `.litertlm` | cuatro bits (`dynamic_wi4b32_afp32`) | 28 tok/s | 144 tok/s | apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen3-0.6B (fp32) | safetensors | sin cuantizar | no comparable directamente | no comparable directamente | apache-2.0 | Hugging Face |

Puntos de comparacion clave: mismo modelo base y misma licencia en los tres casos; la diferencia esta en el esquema de cuantizacion (8 bits frente a 4 bits) y en el rendimiento medido por el autor (mejora de aproximadamente 2,6x en generacion en movil y Mac). En precision, el propio autor indica que las puntuaciones GSM8K son indistinguibles con la muestra actual. No hay otros modelos de 0,6 B en formato `.litertlm` documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Tamaño modico (0,6 B): probablemente insuficiente para tareas complejas de razonamiento, codigo o seguimiento de instrucciones largas. Los benchmarks disponibles no avalan usos avanzados.
- Muestra de evaluacion muy pequena: 300 preguntas de GSM8K; el autor advierte de que no permiten concluir superioridad frente a la version de litert-community.
- Version de LiteRT-LM critica: requiere 0.21.0 o superior; en Python 3.10 pip instala una version anterior que puede no cargar el archivo.
- Bug conocido: LiteRT-LM anterior a 0.21.0 puede conservar descargas interrumpidas tras la actualizacion; si el modelo no carga, hay que borrar el archivo en `~/.litert-lm/cache/huggingface/` y reintentar.
- Caveat de `prefillPrefaceOnInit`: las apps que activan ese flag deben pasar un mensaje de sistema; sin el, puede fallar con `undefined value`.
- Plataformas no verificadas: versiones antiguas de LiteRT-LM e iPhone no han sido probadas por el autor.
- Idioma: la model card no declara el conjunto de idiomas soportados; el modelo base Qwen3 tiene cobertura multilingue pero esta ficha no la detalla.
- Sesgos conocidos: no se documentan en la informacion disponible; aplican los heredados del modelo base Qwen3-0.6B, no auditados en este repositorio.
- Riesgo de alucinacion: inherente a modelos de este tamano y al modo thinking por defecto; el autor recomienda `--thinking false` para respuestas directas sin razonamiento intermedio.
- Licencia Apache 2.0: permite uso comercial conforme a sus terminos, pero el empaquetado del repositorio no incluye analisis adicional de cumplimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3-0.6B-LiteRT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT Torch (repositorio): https://github.com/google-ai-edge/litert-torch
- Exportacion de referencia de litert-community: https://huggingface.co/litert-community/Qwen3-0.6B
- Archivo de referencia de litert-community: https://huggingface.co/litert-community/Qwen3-0.6B/blob/main/Qwen3-0.6B.litertlm
