# Lucasgitguy-co/Rumble-2.1

## Resumen

Rumble-2.1 es un modelo de reconocimiento automático de voz (ASR) derivado de Reson8/Rumble-2-Flash, un modelo base de la familia Qwen3-ASR. Lo publica Lucasgitguy-co como un conjunto de dos adaptadores LoRA específicos de idioma (galés y suajili) que se aplican sobre el decodificador del modelo base, manteniendo intactos los pesos originales para el resto de idiomas. El objetivo es mejorar la transcripción en dos idiomas de bajos recursos sin degradar el rendimiento en inglés y neerlandés.

El modelo se distribuye como repositorio PEFT (adaptadores LoRA en safetensors) de unos 0,1 GB, no como pesos completos. La selección de idioma es explícita: galés o suajili activan el adaptador correspondiente; cualquier otra selección o la detección automática recurre al modelo base. La evaluación se realiza sobre FLEURS, con una reducción notable de WER en suajili (de 65,86 % a 26,65 %) y en galés (de 44,66 % a 38,04 %).

Es relevante porque demuestra un patrón de adaptación ligera y reproducible para ASR multilingüe: adaptadores de decodificador entrenados con dos épocas sobre FLEURS, selección de checkpoint por WER en validación y evaluación completa sobre test, todo con scripts públicos y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-ASR (transformer encoder-decoder de reconocimiento de voz) con adaptadores LoRA en el decodificador |
| Parametros totales | No disponible (el repo contiene solo adaptadores LoRA; el modelo base Reson8/Rumble-2-Flash no declara cifra en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se recomienda usar grabaciones de longitud de enunciado, decodificación greedy) |
| Tipos de cuantizacion | No disponible en este repo (existen repos GGUF y MLX separados: Rumble-2.1-GGUF, Rumble-2.1-MLX) |
| Idiomas soportados | Galés (cy), suajili (sw), inglés (en), neerlandés (nl); el modelo base puede cubrir otros idiomas no evaluados aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); audio de entrada a 16 kHz mono |

## Arquitectura y entrenamiento

El modelo parte de Reson8/Rumble-2-Flash, un ASR de la familia Qwen3-ASR con arquitectura encoder-decoder. Sobre el decodificador se entrenan dos adaptadores LoRA independientes, uno para galés y otro para suajili, que se seleccionan por nombre o código ISO. El resto de idiomas y la detección automática usan los pesos originales sin modificar.

Cada adaptador se entrena durante dos épocas sobre el split de entrenamiento de FLEURS del idioma correspondiente. La selección de checkpoint se hace con una muestra fija de 72 enunciados de validación, eligiendo el de menor WER. Después se transcribe el split de test completo con el modelo original y con el checkpoint seleccionado, usando la misma indicación de idioma y decodificación greedy. El WER de corpus se calcula como ediciones totales divididas entre palabras de referencia totales, con normalización Unicode, de apóstrofos y puntuación. Los adaptadores requieren selección explícita de idioma; no hay enrutado automático hacia ellos. El entrenamiento y la evaluación son reproducibles mediante scripts de Modal y el repositorio de GitHub del autor.

## Capacidades

- Transcripción de voz a texto (ASR) en galés y suajili con adaptadores LoRA dedicados.
- Transcripción en inglés y neerlandés con los pesos originales del modelo base (verificado con 32 enunciados de test por idioma, transcripciones idénticas al base).
- Selección de idioma por nombre ("Welsh") o código ISO ("sw").
- Decodificación greedy sobre audio mono a 16 kHz; soporte de BF16 en CUDA y FP32 en CPU.
- Uso de grabaciones de longitud de enunciado (no optimizado para audio largo en esta configuración).
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de audio en galés para medios públicos o archivística: el adaptador reduce el WER de 44,66 % a 38,04 % frente al base, útil para indexar grabaciones en galés donde el modelo original falla más.
- Subtitulado de contenido en suajili: la mejora de 65,86 % a 26,65 % de WER lo hace viable para generar subtítulos preliminares en suajili que luego se revisan manualmente.
- Pipelines de ASR multilingüe con enrutado por idioma: al requerir selección explícita, encaja en sistemas donde el idioma se conoce de antemano (metadatos de la grabación, configuración de usuario).
- Evaluación reproducible de adaptadores LoRA para ASR: los scripts de Modal y el repositorio de GitHub permiten replicar el experimento y extenderlo a nuevos idiomas con el mismo protocolo.
- Investigación en idiomas de bajos recursos: el patrón de dos épocas sobre FLEURS con selección por WER en validación sirve como referencia para adaptar modelos ASR a idiomas con pocos datos.
- Despliegue ligero en entornos con recursos limitados: al ser adaptadores de ~0,1 GB sobre un modelo base congelado, se pueden servir múltiples variantes de idioma compartiendo los pesos base, con versiones GGUF y MLX para CPU y Apple Silicon.
- Verificación de regresiones en inglés y neerlandés: útil como control en sistemas que ya usan el modelo base y quieren añadir idiomas sin alterar el comportamiento existente.

## Benchmarks y rendimiento

Resultados de WER en FLEURS (split de test, decodificación greedy, indicación de idioma):

| Idioma | Grabaciones de test | Rumble-2-Flash WER | Rumble-2.1 WER |
|---|---:|---:|---:|
| Galés | 1.021 | 44,66 % | 38,04 % |
| Suajili | 487 | 65,86 % | 26,65 % |
| Inglés | 32 | 3,67 % | 3,67 % |
| Neerlandés | 32 | 4,89 % | 4,89 % |

En inglés y neerlandés las transcripciones fueron idénticas para todas las grabaciones, lo que confirma que el enrutado no altera el comportamiento del modelo base. Las mediciones cubren habla leída. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Reson8/Rumble-2-Flash, no cuantificado en este repo.
- GPU recomendadas: no disponibles en la información proporcionada; el autor documenta ejecución en CUDA con BF16 y fallback en CPU con FP32.
- Cabe en GPU de consumo: no confirmado; existen repos GGUF y MLX orientados a despliegue en CPU y Apple Silicon, lo que sugiere viabilidad en hardware de consumo, pero sin cifras de VRAM publicadas.
- Opciones de despliegue: scripts Python propios (`rumble.py`), entrenamiento y evaluación en Modal; formatos alternativos GGUF (Rumble-2.1-GGUF) y MLX (Rumble-2.1-MLX). No se documenta integración con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas destacados | WER suajili (FLEURS) | WER galés (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Rumble-2.1 | LoRA sobre Qwen3-ASR | cy, sw, en, nl | 26,65 % | 38,04 % | Apache 2.0 | HF (PEFT, GGUF, MLX) |
| Rumble-2-Flash (base) | ASR Qwen3-ASR | multilingüe | 65,86 % | 44,66 % | Apache 2.0 | HF |
| Rumble-2.2 | Modelo fusionado | cy, sw, en, nl | Peor que 2.1 en suajili según el autor | Mejor que 2.1 en galés | Apache 2.0 | HF (GGUF, ONNX, OpenVINO) |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores solo se activan con selección explícita de idioma; no hay enrutado automático y una indicación incorrecta recurre al modelo base.
- Las evaluaciones cubren únicamente habla leída de FLEURS; el rendimiento en habla espontánea, ruido o acentos no está medido.
- El WER en galés sigue siendo alto (38,04 %) y en suajili (26,65 %), insuficiente para transcripción sin revisión humana en muchos casos.
- Inglés y neerlandés solo se comprobaron con 32 enunciados cada uno; no es una evaluación exhaustiva.
- Otros idiomas del modelo base no fueron evaluados en esta release.
- Requiere grabaciones de longitud de enunciado y audio mono a 16 kHz; no está optimizado para audio largo.
- Riesgo de alucinación y errores de puntuación propios de modelos ASR; la normalización de evaluación puede ocultar diferencias de formato.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Reson8/Rumble-2-Flash debe verificarse por separado (también Apache 2.0 según la model card).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-GGUF
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-MLX
- Versión posterior: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Código y scripts: https://github.com/Gitguy268/rumble-2.1
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
