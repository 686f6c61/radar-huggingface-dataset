# ClueyLabs/ferdowsi-9b-v1.1-MLX-4bit

## Resumen

Ferdowsi 9B v1.1 MLX-4bit es la version cuantizada a 4 bits para Apple Silicon del modelo Ferdowsi 9B v1.1 de ClueyLabs, un LLM multimodal (texto e imagen) nativo en persian (farsi) construido a partir de los pesos de Qwen3.5-9B. El modelo resuelve el problema de la baja calidad del persian en modelos abiertos genericos: ClueyLabs reentrena con 15,20 millones de tokens unicos curados en persian (2,26 veces mas que su version v1) y 5 millones de tokens de dialogos nativos iranies (4,18 veces mas), manteniendo el rendimiento en ingles e imagen sin regresion.

Con 9B parametros y licencia Apache 2.0, es una opcion relevante para despliegue local en Mac con chip Apple Silicon, donde la cuantizacion MLX de 4 bits reduce el peso a unos 5,1 GB en el repositorio. Segun el autor, alcanza una media de 69,51 en su suite publica persian de cuatro benchmarks, la mejor puntuacion de un modelo abierto por debajo de 27B, por delante de Qwen3.5-9B (69,25), Gemma-4-E4B y gpt-oss-20b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-9B (image-text-to-text) |
| Parametros totales | 9B (segun nombre del modelo y model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit, group_size=64 |
| Idiomas soportados | persian (fa), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de los pesos limpios de Qwen/Qwen3.5-9B y se reentrena en dos modos sobre un calendario de 33,55 millones de tokens, de los cuales 24,43 millones son unicos. El conjunto de datos incluye 15,20 millones de tokens unicos de persian curado (frente a 6,72 millones en v1), con 5,00 millones de tokens de dialogos nativos iranies repartidos en ocho dominios cotidianos (charla informal, jerga y ta'arof, consejo practico, razonamiento y memoria multiturno). Se anaden 1,73 millones de tokens de cultura creativa y cambio de registro, 952.000 tokens de calibracion de conocimiento persian (7.137 items) y 2,02 millones de tokens de calibracion de incertidumbre y premisas falsas (11.119 items).

El autor afirma que el entrenamiento usa exclusivamente corpus persian abiertos y profesores locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni fuga de benchmarks. Se preservan las capacidades previas mediante una restriccion KL sobre cinco flujos de datos (<= 0,008 nats), lo que mantiene los 333 tensores de vision bit-identicos y la precision de Vision-30 en 30/30. No se detalla si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multiturno en persian e ingles.
- Razonamiento con modo thinking (etiquetas think) y modo no-thinking.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text), con pesos de vision preservados bit a bit.
- Tool calling y function calling estructurado: 45/45 (100%) en Tool30 en modo thinking, y reduccion del 60% en llamadas no autorizadas por inyeccion de prompt.
- Generacion de codigo: 137/164 en HumanEval-164, cuatro aciertos mas que el modelo base.
- Traduccion en->fa_IR: 48,70 chrF++ en WMT24++, con 0,0 de contaminacion de arabe segun el autor.
- Conocimiento persian: 94,87% en un conjunto retenido de 409 preguntas de opcion multiple; 63,64% en Global-MMLU-fa CS.
- Calibracion de incertidumbre: reduce alucinacion en evaluacion ciega (+14,0 pp frente al modelo base).
- Proverbios contextuales: 95,3% en MasalBench.

## Casos de uso

- Atencion al cliente en persian: el modelo gestiona conversaciones multiturno con registro informal y ta'arof, y su calibracion de incertidumbre reduce respuestas inventadas en consultas fuera de dominio.
- Asistentes locales en Mac: al estar cuantizado en MLX 4-bit (5,1 GB), cabe en un MacBook con Apple Silicon y permite inferencia sin conexion con datos que no salen del dispositivo.
- Agentes con herramientas: con 45/45 en Tool30 en modo thinking y menor tasa de llamadas inyectadas, es adecuado para agentes que invocan APIs en flujos de varios pasos.
- Traduccion en->fa_IR en produccion: 48,70 chrF++ y ausencia de contaminacion de arabe lo hacen util para localizacion de contenido al persian.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer texto de capturas, formularios o documentos escaneados en persian.
- Generacion y revision de codigo: 137/164 en HumanEval-164 permite asistencia de programacion en entornos de desarrollo locales.
- Educacion y tutoria en persian: el 94,87% en conocimiento persian y la calibracion de premisas falsas lo hacen apto para preguntas academicas con deteccion de errores en el enunciado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (suite publica persian de cuatro benchmarks):

| Modelo | Parametros | Media 4 benchmarks | MasalBench | PQuAD-test (F1/EM) | WMT24++ (chrF++) | Global-MMLU-fa (CS) |
|---|---|---|---|---|---|---|
| Ferdowsi 9B v1.1 | 9B | 69,51 | 95,3% | no disponible en el extracto | 48,70 | 63,64% |
| Qwen3.5-9B (base) | 9B | 69,25 | no disponible | no disponible | no disponible | 63,64% (0,00 de regresion) |
| Ferdowsi 9B v1 | 9B | no disponible | no disponible | no disponible | no disponible | 60,23% (inferido de +3,41 pp) |
| Gemma-4-E4B | no disponible | 65,09 (inferido de +4,42) | no disponible | no disponible | no disponible | no disponible |
| gpt-oss-20b | 20B | 58,36 (inferido de +11,15) | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B | 35B (MoE) | no disponible | 93,1% | no disponible | 48,01 | no disponible |

Otros resultados citados: preferencia ciega en chat persian multiturno del 68,3% (8/8 dominios ganados frente al base); HumanEval-164: 137/164; Tool30 en modo thinking: 45/45; Vision-30: 30/30; conjunto retenido de conocimiento persian: 94,87% (+6,61 pp frente al base, +4,65 pp frente a v1).

## Requisitos de hardware

- VRAM estimada: unos 5,1 GB de pesos en MLX 4-bit, mas overhead de contexto y cache KV; el modelo esta pensado para memoria unificada de Apple Silicon.
- GPU recomendadas: chips Apple Silicon (series M); no es un formato para GPU NVIDIA, donde habria que usar la version BF16 o GGUF.
- Cabe en consumer: si, en Mac con al menos 8-16 GB de memoria unificada; para contexto largo se recomienda 16 GB o mas.
- Opciones de despliegue: mlx-lm, oMLX y LM Studio (backend MLX). Para otras plataformas existen las variantes BF16 (transformers, vLLM, SGLang) y GGUF (Ollama, llama.cpp, LM Studio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento persian | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 9B v1.1 MLX-4bit | 9B | no disponible | 69,51 media en suite persian (autor) | Apache 2.0 | Hugging Face, solo MLX/Apple Silicon |
| Qwen3.5-9B | 9B | no disponible | 69,25 media (autor) | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen4-35B-A3B | 35B MoE | no disponible | 93,1% MasalBench, 48,01 chrF++ | no disponible en la informacion | Hugging Face |
| Gemma-4-E4B | no disponible | no disponible | 65,09 media (inferido) | no disponible en la informacion | Hugging Face |
| gpt-oss-20b | 20B | no disponible | 58,36 media (inferido) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son propios del autor y no se han verificado de forma independiente; las cifras de comparativas se basan en su suite de cuatro benchmarks.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad frente a la version BF16; no se publican metricas de la version cuantizada en la informacion disponible.
- Solo soporta persian e ingles de forma declarada; no hay datos de otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar cargas de contexto largo.
- El formato MLX limita el despliegue a Apple Silicon; en otros entornos hay que usar BF16 o GGUF.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Riesgo de alucinacion reducido segun el autor, pero no eliminado; en dominios especializados conviene validacion humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-MLX-4bit
- Modelo base BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1
- Version GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-GGUF
- Version MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-MLX-8bit
- Version v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Version v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Version v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Version v1 MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 2B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Ferdowsi 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 2B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Pagina de organizacion: https://huggingface.co/ClueyLabs
- Web del autor: https://clueylabs.com/
