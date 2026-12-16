# godofecht/razor-weights

## Resumen

Razor weights es un repositorio de pesos convertidos y empaquetados para el runtime Razor, un motor de inferencia orientado a dispositivos Android. Lo publica el usuario godofecht y no contiene un modelo propio, sino un conjunto de conversiones de modelos pequenos de terceros (Qwen3, SmolLM2, Gemma 3, Llama 3.2, Qwen2.5-Coder y varios modelos comunitarios de menos de 400M de parametros) en formatos de 8 y 4 bits listos para ejecutarse en telefono.

El repositorio ocupa 14,9 GB y se organiza en dos niveles: en la raiz estan los exports originales de Razor y en `android/` hay un paquete por modelo con `model.bin`, `config.json`, ficheros de tokenizer y un `manifest.json` con tamanos y hashes SHA-256. La propuesta de valor es la inferencia local en movil: los paquetes van de 53 MB (modelos de ~50M) hasta 2 GB (Llama 3.2 3B en 4 bits), con huellas de memoria declaradas de entre 0,1 GB y 2,9 GB.

Es relevante ahora porque demuestra que es viable ejecutar LLMs de hasta 3B en Android con cuantizacion agresiva y una verificacion de paridad numerica entre builds arm64 y macOS, un dato que suele faltar en este tipo de conversiones. La licencia del repositorio es "other" porque cada paquete hereda la licencia de su modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (depende del modelo base de cada paquete; transformers decoder-only en los casos conocidos) |
| Parametros totales | Variable por paquete: desde ~50M hasta 3B |
| Parametros activos | No aplica (no se declaran modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits y 4 bits (etiquetados como `q4` o `mlx-q4` en algunos paquetes) |
| Idiomas soportados | No disponibles |
| Licencia | other (cada paquete mantiene la licencia de su autor: apache-2.0, Gemma Terms of Use, Llama 3.2 Community License) |
| Formato de pesos | `model.bin` propio del runtime Razor, acompanado de `config.json` y tokenizer; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: son conversiones de pesos. Los modelos base citados en la metadata son Qwen/Qwen3-0.6B, HuggingFaceTB/SmolLM2-135M-Instruct y google/gemma-3-1b-it, y la tabla de la model card anade Qwen3-1.7B, SmolLM2-360M, SmolLM2-1.7B, Qwen2.5-Coder-1.5B, Llama 3.2 3B y una serie de modelos comunitarios pequenos (tinybrainbot-360m, keylm-75m, supra-50m, rose-1.5-pro, boris-2-preview-2, klm-1.6, gpt-x3-150m, bananamind-2-medium-chat, gibc-v2-lm).

La innovacion tecnica destacable no esta en la arquitectura sino en el formato y la verificacion: cada paquete se exporta en 8 o 4 bits para el runtime Razor y se acompana de una columna "Android check", que mide el porcentaje de pasos en los que un build arm64 de Razor predice el mismo siguiente token que el build de Mac con el mismo texto. Los valores declarados van del 91% al 100%, lo que da una cota empirica de la deriva numerica introducida por la cuantizacion y por la portabilidad entre plataformas. No se documentan datos de entrenamiento, dataset, RLHF ni DPO porque no corresponde a este tipo de artefacto.

## Capacidades

- Generacion de texto autoregresiva con los modelos base incluidos (Qwen3, SmolLM2, Gemma 3, Llama 3.2).
- Generacion de codigo mediante los paquetes basados en Qwen2.5-Coder-1.5B.
- Ejecucion on-device en Android con el runtime Razor, sin dependencia de red.
- Paquetes de muy baja huella (desde 53 MB y 0,1 GB de memoria) para modelos de ~50M a 150M de parametros.
- Paquetes de hasta 3B en 4 bits (Llama 3.2 3B, 1.998 MB, 2,8 GB de memoria) para capacidades de chat general.
- Verificacion de paridad de prediccion entre arm64 Android y macOS por paquete.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes de texto sin conexion en Android: los paquetes `smollm2-135m` (169 MB, 0,3 GB de memoria) y `supra-50m-instruct` (71 MB, 0,1 GB) permiten autocompletado y respuestas cortas en dispositivos con poca RAM, donde no cabe un modelo mayor.
- Chat local en telefono de gama media-alta: `gemma3-1b-q4` (735 MB, 0,9 GB) o `qwen3-0.6b-q4` (420 MB, 1,0 GB) ofrecen conversacion general con un consumo de memoria compatible con apps en primer plano.
- Autocompletado de codigo en movil o en entornos sin red: `qwen2.5-coder-1.5b-q4` (983 MB, 1,3 GB) esta especializado en codigo y su check de Android es del 100% en el paquete q4.
- Clasificacion y extraccion ligera de texto en apps: `keylm-75m-instruct` (95 MB, 0,2 GB) y `klm-1.6` (117 MB, 0,2 GB) sirven para tareas acotadas de etiquetado o resumen muy corto con coste de memoria minimo.
- Integracion en pipelines de CI para validar el runtime: el `manifest.json` con tamanos y SHA-256 permite verificar la integridad de los paquetes descargados y automatizar pruebas de regresion de inferencia.
- Despliegue de un asistente de chat completo en un telefono con 4 GB de RAM: `llama3.2-3b-q4` (1.998 MB, 2,8 GB de memoria) es el paquete mas grande y el mas exigente, adecuado solo para dispositivos con margen de memoria.
- Evaluacion comparativa de cuantizacion: la columna "Android check" permite medir el impacto de pasar de 8 a 4 bits en la prediccion del siguiente token para cada modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la tasa de coincidencia de prediccion entre el build arm64 de Android y el build de macOS, por paquete:

| Paquete | Bits | Descarga | Memoria | Check Android |
|---|---|---|---|---|
| `smollm2-135m` | 8 | 169 MB | 0,3 GB | 97% o mejor |
| `smollm2-360m` | 8 | 414 MB | 0,7 GB | 97% o mejor |
| `qwen3-0.6b` | 8 | 614 MB | 1,2 GB | 94% o mejor |
| `qwen3-0.6b-q4` | 4 | 420 MB | 1,0 GB | 100% |
| `gemma3-1b` | 8 | 1.042 MB | 1,3 GB | 97% o mejor |
| `gemma3-1b-q4` | 4 | 735 MB | 0,9 GB | 97% o mejor |
| `qwen3-1.7b-mlx-q4` | 4 | 1.121 MB | 1,8 GB | 97% o mejor |
| `qwen3-1.7b-mlx` | 8 | 1.740 MB | 2,5 GB | 97% o mejor |
| `smollm2-1.7b-q4` | 4 | 1.011 MB | 2,1 GB | 94% o mejor |
| `smollm2-1.7b` | 8 | 1.718 MB | 2,9 GB | 91% o mejor |
| `qwen2.5-coder-1.5b-q4` | 4 | 983 MB | 1,3 GB | 97% o mejor |
| `qwen2.5-coder-1.5b` | 8 | 1.559 MB | 1,9 GB | 100% |
| `llama3.2-3b-q4` | 4 | 1.998 MB | 2,8 GB | 100% |
| `tinybrainbot-360m-v5.1-instruct` | 8 | 390 MB | 0,5 GB | 100% |
| `keylm-75m-instruct` | 8 | 95 MB | 0,2 GB | 97% o mejor |
| `supra-50m-instruct` | 8 | 71 MB | 0,1 GB | 97% o mejor |
| `rose-1.5-pro` | 8 | 152 MB | 0,4 GB | 100% |
| `boris-2-preview-2` | 8 | 195 MB | 0,5 GB | 100% |
| `klm-1.6` | 8 | 117 MB | 0,2 GB | 100% |
| `gpt-x3-150m` | 8 | 156 MB | 0,3 GB | 100% |
| `bananamind-2-medium-chat` | 8 | 57 MB | 0,1 GB | 91% o mejor |
| `gibc-v2-lm` | 8 | 53 MB | 0,1 GB | 97% o mejor |

## Requisitos de hardware

- VRAM/RAM estimada: segun la tabla del autor, entre 0,1 GB (`supra-50m-instruct`, `gibc-v2-lm`) y 2,9 GB (`smollm2-1.7b` en 8 bits); `llama3.2-3b-q4` requiere 2,8 GB.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo declarado es arm64 Android. Para el build de Mac citado en la verificacion no se detalla el hardware.
- Cabe en GPU de consumo: no disponible como dato explicito; por tamano, cualquier paquete de hasta 1,3 GB de memoria encaja en GPUs de consumo modernas si el runtime lo soporta, pero no se documenta.
- Opciones de despliegue: runtime Razor (builds arm64 Android y macOS); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo unico sino un contenedor de conversiones, por lo que la comparativa natural seria contra los modelos base originales (Qwen3-0.6B, SmolLM2-135M, Gemma 3 1B, Llama 3.2 3B), para los que no se aportan metricas en la informacion disponible.

| Aspecto | Razor weights | Modelos base originales |
|---|---|---|
| Parametros | 50M a 3B (varios paquetes) | Los mismos que cada modelo base |
| Contexto | No disponible | No disponible en esta ficha |
| Rendimiento | Solo check de paridad Android (91-100%) | No disponible |
| Licencia | other, heredada por paquete | apache-2.0, Gemma Terms, Llama 3.2 Community |
| Disponibilidad | Repositorio HF de 14,9 GB, 0 descargas | Repositorios oficiales de cada autor |

## Limitaciones y advertencias

- El repositorio no define un modelo propio: la calidad final depende del modelo base de cada paquete y de la cuantizacion aplicada (4 u 8 bits).
- La licencia "other" obliga a revisar caso por caso: `gemma3-1b` y `gemma3-1b-q4` quedan bajo Gemma Terms of Use y `llama3.2-3b-q4` bajo Llama 3.2 Community License, con las restricciones comerciales y de atribucion que cada una impone.
- El check de Android mide coincidencia de token predicho, no calidad de generacion; un 91% de coincidencia no equivale a una perdida de calidad del 9%.
- No se documentan longitudes de contexto, idiomas soportados, datos de entrenamiento ni evaluaciones de sesgo o alucinacion.
- El pipeline no esta definido y el repositorio tiene 0 descargas y 0 likes, sin senales de adopcion ni mantenimiento comunitario.
- El tamano del repo (14,9 GB) incluye exports originales y paquetes Android; conviene descargar solo el paquete necesario mediante el `manifest.json`.
- No se declara soporte de tool calling, agentes ni vision, por lo que no debe asumirse en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/godofecht/razor-weights
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base Gemma 3 1B IT: https://huggingface.co/google/gemma-3-1b-it
