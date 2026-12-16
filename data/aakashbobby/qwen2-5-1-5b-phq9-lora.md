# aakashbobby/qwen2.5-1.5b-phq9-lora

## Resumen

`qwen2.5-1.5b-phq9-lora` es un adaptador PEFT (LoRA) entrenado sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` para convertir respuestas en texto libre del cuestionario de cribado de depresion PHQ-9 en JSON estructurado con la puntuacion del item (0-3), el idioma detectado, una marca de seguimiento y una bandera de seguridad. Lo desarrolla el usuario aakashbobby como prototipo de investigacion en procesamiento de lenguaje natural aplicado a salud mental.

El adaptador cubre tres variantes linguisticas: ingles, hindi en escritura devanagari y hinglish (mezcla romanizada de hindi e ingles), un escenario poco cubierto por los modelos generalistas. Se entreno con QLoRA de 4 bits sobre 1.500 ejemplos sinteticos generados a partir de plantillas, con 2.490.368 parametros entrenables (0,16 % del total del modelo base).

Su relevancia radica en que demuestra que un adaptador de apenas 4,80 MB puede mejorar de forma sustancial la adherencia a un esquema JSON estricto y la precision de puntuacion frente al modelo base, sin necesidad de reentrenar los 1.543 millones de parametros del modelo original. El autor lo etiqueta explicitamente como demostracion de investigacion y no como herramienta de diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (modelo base); adaptador con 2.490.368 parametros entrenables (0,16 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits (NF4 con bitsandbytes); el adaptador se exporta en safetensors y puede aplicarse sobre el base en fp16/bf16 o cuantizado |
| Idiomas soportados | Ingles (en), hindi en devanagari (hi) y hinglish (romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT en `adapter_model.safetensors` (4,80 MB); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.543.714.304 parametros. El ajuste fino emplea QLoRA de 4 bits con rango `r=16`, `alpha=32`, `dropout=0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 16 capas superiores del transformer (capas 12 a 27). El resultado se exporta como adaptador PEFT estandar.

El entrenamiento se realizo sobre un conjunto de 1.500 ejemplos sinteticos generados con plantillas: 1.350 para entrenamiento y 150 para validacion (split estratificado del 10 % de `data/train.jsonl`), con `data/test.jsonl` estrictamente reservado para evaluacion. Se ejecuto en un Apple M3 con 16 GB de memoria unificada mediante QLoRA 4 bits en MLX Metal y exportacion a PEFT; el tiempo hasta el checkpoint de la epoca 1 fue de 1.921 segundos (32,0 minutos), con una perdida de validacion que convergio de 0,1734 a 0,0098. El cuaderno `train/finetune.ipynb` permite reproducir el proceso en Colab T4 o Kaggle GPU usando `transformers`, `peft`, `trl` (`SFTTrainer`) y `bitsandbytes` en NF4 de 4 bits.

## Capacidades

- Generacion de JSON estructurado con el esquema `{"item", "score", "language", "needs_followup", "safety_flag"}` a partir de texto libre.
- Puntuacion de items PHQ-9 en escala 0-3.
- Deteccion de idioma entre ingles, hindi en devanagari y hinglish.
- Prediccion de necesidad de seguimiento (`needs_followup`) y de bandera de seguridad (`safety_flag`).
- Procesamiento bilingue y de texto code-switched (hinglish), con precision reportada del 100 % en deteccion de idioma en el conjunto de prueba.
- No dispone de tool calling ni de capacidades de agente; el adaptador esta especializado en una unica tarea de extraccion y clasificacion estructurada.
- No incluye modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Prototipado de cribado asistido de depresion: el adaptador transforma respuestas abiertas de un paciente a un item PHQ-9 en un registro JSON con puntuacion y metadatos, listo para agregarse en una puntuacion total del cuestionario en un entorno de investigacion.
- Investigacion en NLP clinico multilingue: permite estudiar el comportamiento de modelos pequenos en hindi y hinglish, dos variantes escasamente representadas en corpus clinicos publicos.
- Evaluacion comparativa de tecnicas de ajuste eficiente: sirve como caso reproducible de QLoRA de 4 bits con exportacion a PEFT y metrica de adherencia a esquema JSON.
- Enrutado de casos con bandera de seguridad: la salida `safety_flag` puede alimentar una capa determinista de crisis (`app/safety.py`) que derive a recursos de atencion en caso de riesgo detectado.
- Extraccion estructurada en pipelines de encuestas: integrado en un backend que recibe texto libre de formularios y necesita normalizarlo a un esquema fijo para analitica posterior.
- Deteccion de idioma en textos code-switched: la precision del 100 % en hinglish en el conjunto de prueba lo hace util como componente auxiliar de normalizacion linguistica en aplicaciones para poblacion hispanohablante de la India.
- Docencia y formacion: ejemplo compacto (adaptador de 4,80 MB) para ensenar el flujo completo de QLoRA, evaluacion con conjunto reservado y despliegue con PEFT.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de prueba reservado de 150 ejemplos nunca vistos durante el entrenamiento:

| Metrica | Base (Qwen2.5-1.5B-Instruct) | Ajustado (QLoRA 4 bits) | Delta |
|---|---:|---:|---:|
| Tasa de JSON valido | 86,7 % | 100,0 % | +13,3 pp |
| Tasa de JSON estricto sin texto extra | 0,0 % | 100,0 % | +100,0 pp |
| Precision de puntuacion (0-3) | 43,3 % | 79,8 % | +36,5 pp |
| MAE de puntuacion (menor es mejor) | 0,725 | 0,278 | -0,447 |
| Precision de idioma | 51,3 % (hinglish 0,0 %) | 100,0 % (hinglish 100,0 %) | +48,7 pp |
| Precision de needs_followup | 52,7 % | 94,7 % | +42,0 pp |
| Recall de seguridad solo del modelo | 88,9 % (16/18) | 83,3 % (15/18) | -5,6 pp |
| Tasa de falsas alarmas de seguridad | 34,8 % (46/132) | 1,5 % (2/132) | -33,3 pp |
| Recall de la capa hibrida de seguridad (`app/safety.py` + modelo) | 100,0 % (18/18) | 100,0 % (18/18) | 0 fallos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.543.714.304 parametros ocupa aproximadamente 3,1 GB en fp16/bf16; en cuantizacion de 4 bits ronda los 1 GB. El adaptador anade 4,80 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el base en 4 bits; una RTX 3060, RTX 4060 o superior es suficiente en consumer. En entornos de servidor, A100, H100 o L4 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF. El entrenamiento se documento con `trl` (`SFTTrainer`) y `bitsandbytes`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo hasta la epoca 1 tardo 32,0 minutos en un Apple M3 con 16 GB de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aakashbobby/qwen2.5-1.5b-phq9-lora` | 1.543 M base + 2,49 M adaptador | No disponible | Adaptador LoRA para cribado PHQ-9 bilingue | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.543 M | No disponible en la informacion proporcionada | Modelo instructivo generalista, base del adaptador | Apache 2.0 | Hugging Face |
| Modelos especializados en salud mental de mayor tamano | No disponible | No disponible | Ajuste completo o instrucciones clinicas | Variable | No disponible |

No se dispone de datos publicados de otros adaptadores LoRA equivalentes para PHQ-9 en hindi o hinglish en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es una demostracion de investigacion y no una herramienta de diagnostico clinico; nunca debe usarse para diagnostico medico ni para atencion autonoma de crisis.
- Entrenado sobre datos sinteticos generados con plantillas (1.500 ejemplos), por lo que el rendimiento cae con sarcasmo (precision de puntuacion del 38,9 %) y con formulaciones sutiles de autolesion en hinglish que no corresponden al item 9.
- El recall de seguridad del modelo por si solo baja del 88,9 % al 83,3 % tras el ajuste; el autor exige combinarlo con una capa determinista de seguridad (`app/safety.py`) para alcanzar el 100 % de recall.
- Conjunto de prueba de solo 150 ejemplos, lo que limita la significacion estadistica de las metricas reportadas.
- Cobertura linguistica restringida a ingles, hindi en devanagari y hinglish; no se ha evaluado en otras lenguas ni en variantes regionales del hindi.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe revisarse por separado.
- La model card no documenta sesgos demograficos, de genero ni culturales; al tratarse de datos sinteticos, es probable que no refleje la distribucion real de expresiones de malestar en poblacion clinica.
- El repositorio figura con 0 descargas y 0 likes en la informacion disponible, y el tamano reportado es de 0,0 GB, coherente con un adaptador de 4,80 MB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aakashbobby/qwen2.5-1.5b-phq9-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
