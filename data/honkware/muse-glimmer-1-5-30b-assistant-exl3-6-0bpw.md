# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw es una cuantizacion EXL3 a 6.0 bits por peso del modelo asistente Muse-Glimmer-1.5-30B-assistant, publicada por Honkware. No es un modelo autonomo: se trata de un drafter de decodificacion especulativa DFlash-2 disenado para emparejarse con cualquier cuantizacion EXL3 del modelo base Muse-Glimmer-1.5-30B dentro de ExLlamaV3 o TabbyAPI. El objetivo es acelerar la generacion del modelo target mediante decodificacion especulativa, manteniendo la calidad de aceptacion de tokens.

El repositorio ocupa 4.6 GB y contiene 1.142.329.600 parametros segun los metadatos del Hub, con una arquitectura `DFlash2DraftModel` de 5 capas y `block_size=16`. La cuantizacion se realizo con la herramienta pack-llama sobre ExLlamaV3 1.7.5, empleando un codebook `mul1` y calibracion con 202.752 tokens en mezcla 50/50. La licencia heredada del modelo base es Apache 2.0.

Su relevancia practica radica en que permite reducir la latencia de inferencia del modelo de 30B sin cambiar el modelo target: en pruebas sobre una RTX 4090 con el target a 4.0 bpw, este drafter alcanza 145,71 tok/s frente a los 51,88 tok/s del baseline sin drafter, lo que supone una mejora de 1,14x respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificacion especulativa, 5 capas, block_size=16) |
| Parametros totales | 1.142.329.600 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6.0 bits por peso (codebook mul1); receta k/v=8, fc/q/o/up/down=6, gate=5, conv en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El componente es un drafter de decodificacion especulativa basado en `DFlash2DraftModel`, con 5 capas y un tamano de bloque de 16 tokens. Se empareja con el modelo target Muse-Glimmer-1.5-30B-assistant y propone borradores de tokens que el target verifica en paralelo, reduciendo el numero de pasos de decodificacion necesarios. La cuantizacion EXL3 a 6.0 bpw se genero con pack-llama usando matrices Hessianas OAS con mascara exacta acopladas al target (`H_in`) y escalado de salida diferenciable `hout_diag` (`--out_scales yaqa`). La calibracion empleo 202.752 tokens en una mezcla 50/50.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. Tampoco se documentan innovaciones adicionales mas alla de la propia decodificacion especulativa DFlash-2.

## Capacidades

- Decodificacion especulativa como drafter: genera borradores de tokens para acelerar la inferencia del modelo target Muse-Glimmer-1.5-30B-assistant en ExLlamaV3 (>= 1.7.5) o TabbyAPI (campo `draft_model`).
- No es un modelo autonomo: no genera respuestas por si mismo sin un modelo target emparejado.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues propias, ya que el drafter delega la generacion final en el modelo target.
- Compatibilidad con cuantizaciones del target de 3.0, 4.0, 6.0 y 8.0 bpw de las colecciones Base SC y Uncensored SC de Honkware.

## Casos de uso

- Aceleracion de inferencia en produccion con ExLlamaV3: cargar el drafter junto al target Muse-Glimmer-1.5-30B-exl3-4.0bpw para aumentar el throughput de 51,88 tok/s a 145,71 tok/s en una RTX 4090, reduciendo el coste por token en servicios de generacion de texto.
- Despliegue en TabbyAPI: configurar el drafter en el campo `draft_model` de TabbyAPI para servir el modelo de 30B con menor latencia en entornos de API compatible con OpenAI.
- Generacion de codigo de baja latencia: en pipelines donde el modelo target produce codigo, el drafter acelera la decodificacion manteniendo la calidad del target, adecuado para asistentes de programacion interactivos.
- Razonamiento multi-paso en chat: en conversaciones multi-turno donde el target realiza cadenas de razonamiento, el drafter reduce el tiempo hasta el primer token y el tiempo total de respuesta.
- Evaluacion comparativa de cuantizaciones: usar el drafter de 6.0 bpw como referencia para medir el impacto en throughput de distintas cuantizaciones del target (3.0, 4.0, 8.0 bpw) en una misma GPU.
- Servicios con requisitos de latencia estricta: en aplicaciones donde el tiempo de respuesta es critico (por ejemplo, autocompletado o agentes interactivos), la mejora de 1,14x respecto a BF16 y de aproximadamente 2,8x respecto al baseline sin drafter permite cumplir presupuestos de latencia mas ajustados.
- Optimizacion de costes en GPU consumer: al caber el drafter en 2.2 GB junto al target cuantizado, permite obtener velocidades cercanas a las de un modelo BF16 en una unica RTX 4090 de 24 GB.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (1x RTX 4090 de 24 GB, target `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`, suite de 50 prompts multidominio con 12.800 tokens por modo: codigo, matematicas, razonamiento, chat y estructurado):

| BPW | Tamano | tau (greedy) | tau (t=0.6) | tok/s | vs BF16 |
|---|---|---|---|---|---|
| 3.0 bpw | 1.3 GB | 4.122 | 3.792 | 146.55 | 1.15x |
| 4.0 bpw | 1.6 GB | 4.113 | 3.824 | 148.09 | 1.16x |
| 6.0 bpw (este repo) | 2.2 GB | 4.125 | 3.837 | 145.71 | 1.14x |
| 8.0 bpw | 2.8 GB | 4.118 | 3.827 | 141.08 | 1.11x |
| BF16 | 5.2 GB | 4.118 | 3.824 | 127.43 | 1.00x |

Baseline sin drafter: 51,88 tok/s en greedy y 52,23 tok/s con t=0.6. El tamano de 2.2 GB corresponde al drafter cuantizado a 6.0 bpw; el repositorio completo ocupa 4.6 GB segun los metadatos del Hub. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el drafter no se evalua de forma independiente.

## Requisitos de hardware

- VRAM estimada para el drafter: 2.2 GB a 6.0 bpw (1.3 GB a 3.0 bpw, 1.6 GB a 4.0 bpw, 2.8 GB a 8.0 bpw, 5.2 GB en BF16).
- VRAM total necesaria: el drafter debe cargarse junto al modelo target Muse-Glimmer-1.5-30B cuantizado; el autor reporta pruebas con target a 4.0 bpw en una unica RTX 4090 de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) es la GPU de referencia en las mediciones publicadas. No se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB junto al target cuantizado. No se especifica si cabe en GPU de menor VRAM.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5) y TabbyAPI (campo `draft_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 145,71 tok/s en greedy con target a 4.0 bpw en RTX 4090 (frente a 51,88 tok/s sin drafter); factor de aceptacion tau de 4,125 en greedy y 3,837 con t=0.6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw (este repo) | 1.142.329.600 (drafter) | no disponible | 145,71 tok/s (target 4.0 bpw) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw | no disponible | no disponible | 148,09 tok/s (target 4.0 bpw) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw | no disponible | no disponible | 146,55 tok/s (target 4.0 bpw) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw | no disponible | no disponible | 141,08 tok/s (target 4.0 bpw) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (BF16) | no disponible | no disponible | 127,43 tok/s (target 4.0 bpw) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo drafter y al modelo base, que son las unicas alternativas documentadas en la informacion proporcionada. No se dispone de datos de otros drafters o modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo target Muse-Glimmer-1.5-30B emparejado y no puede usarse para generar respuestas por si solo.
- Dependencia de version: requiere ExLlamaV3 >= 1.7.5 o una version de TabbyAPI compatible con el campo `draft_model`.
- Rendimiento dependiente del target: los datos de throughput se midieron con el target a 4.0 bpw en RTX 4090; el rendimiento con otras cuantizaciones o GPU puede variar.
- Sin datos de calidad independiente: no se han publicado benchmarks de calidad del drafter, ya que la calidad final la determina el modelo target.
- Idiomas y contexto no documentados: no se dispone de informacion sobre idiomas soportados ni longitud de contexto del drafter.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion especificas del drafter; deben consultarse en el repositorio del modelo base.
- Licencia: Apache 2.0 heredada del modelo base, sin restricciones adicionales anadidas por la cuantizacion. Para terminos, citacion y documentacion de seguridad, remitirse al repositorio upstream.
- Uso comercial: permitido bajo Apache 2.0, sujeto a los terminos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Uncensored SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Drafter 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
