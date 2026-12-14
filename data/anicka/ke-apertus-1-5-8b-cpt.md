# anicka/ke-apertus-1.5-8b-cpt

## Resumen

`ke-apertus-1.5-8b-cpt` es un adaptador LoRA de preentrenamiento continuado (CPT, *Continued Pretraining*) desarrollado por el usuario anicka sobre el modelo base suizo `swiss-ai/Apertus-v1.5-8B-base`. Forma parte del proyecto "Karma Electric", un piloto de investigación centrado en IA contemplativa y ética budista, y se publica como padre CPT compartido necesario para cargar el adaptador posterior `anicka/ke-apertus-1.5-8b-sft-v0.4`.

El adaptador se entrenó con un corpus de 3.366 documentos y 3,97 millones de tokens que combina ensayos contemplativos sintéticos internos, documentos de replay generales, código Python abierto y textos budistas con licencias permisivas. No es un modelo afinado por instrucciones: es una pieza intermedia de una cadena de adaptadores PEFT que debe fusionarse sobre el modelo base antes de aplicar el SFT.

Su relevancia es acotada: se trata de un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, orientado a estudiar cómo el preentrenamiento continuado sobre corpus contemplativos y éticos modifica el comportamiento de un modelo base de 8B parámetros. La licencia CC-BY-SA-3.0 deriva de la inclusión de 39 textos budistas ShareAlike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `swiss-ai/Apertus-v1.5-8B-base` |
| Parametros totales | No disponible (adaptador LoRA; el repo ocupa 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | safetensors (PEFT/LoRA, `subfolder="adapter"`) |

## Arquitectura y entrenamiento

El adaptador se construye como LoRA sobre el checkpoint `swiss-ai/Apertus-v1.5-8B-base` (SHA `1e28c426548b1853c11e9dbd386e27accbdad19f`). La arquitectura subyacente es la del modelo base Apertus 1.5 de 8B parámetros, cuyos detalles internos (tipo de atención, número de capas, dimensiones) no se documentan en esta model card.

El entrenamiento es un CPT con 3.366 documentos y 3,97 millones de tokens, distribuidos por licencia de origen del siguiente modo: 1.549 ensayos contemplativos sintéticos internos generados con DeepSeek V4 y GLM-5.4; 1.358 documentos de replay generales, matemáticos y científicos bajo ODC-By-1.0; 349 documentos de código Python abierto bajo Apache-2.0, MIT o BSD; 71 textos budistas bajo CC0-1.0 o dominio público; y 39 traducciones budistas bajo CC-BY-SA-3.0 procedentes de Access to Insight y SuttaCentral. La model card indica explícitamente que el corpus está "estrictamente libre de Qwen". No se documentan metodologías de alineación como RLHF o DPO, ni hiperparámetros de entrenamiento (rango LoRA, learning rate, épocas).

## Capacidades

- Preentrenamiento continuado sobre corpus contemplativos y éticos budistas, orientado a modificar el estilo y el conocimiento del modelo base en ese dominio.
- Inclusión de documentos de replay general, matemático y científico para mitigar el olvido catastrófico del modelo base.
- Inclusión de código Python abierto como parte del corpus de replay.
- No es un modelo afinado por instrucciones: no se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no especificadas en la model card).
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Investigación sobre preentrenamiento continuado en dominios éticos y contemplativos: el adaptador sirve como objeto de estudio para medir cómo 3,97 millones de tokens de corpus budista y contemplativo afectan al comportamiento de un base de 8B, comparando antes y después de la fusión.
- Reproducibilidad de pipelines PEFT en cadena: permite reproducir la cadena CPT → SFT documentada por el autor, fusionando `subfolder="adapter"` sobre `swiss-ai/Apertus-v1.5-8B-base` antes de cargar `anicka/ke-apertus-1.5-8b-sft-v0.4`.
- Experimentos de evaluación de olvido catastrófico: al incluir documentos de replay matemático y científico, es útil para estudiar si el CPT preserva capacidades generales del modelo base frente a un CPT sin replay.
- Generación de texto en el dominio contemplativo tras fusionar el adaptador: útil para prototipos de contenido reflexivo o educativo siempre que se aplique después el adaptador SFT, ya que el CPT por sí solo no está alineado a instrucciones.
- Estudio de licencias en datasets mixtos: el caso ilustra cómo 39 documentos ShareAlike (CC-BY-SA-3.0) fuerzan la licencia del adaptador completo a CC-BY-SA-3.0, lo que resulta relevante para diseñar corpus con licencias compatibles.
- Base para proyectos de ética aplicada en IA: investigadores en ética budista o IA contemplativa pueden partir de este adaptador como punto de partida para experimentos de alineación con valores específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en disco; la VRAM de inferencia depende del modelo base Apertus 1.5 8B, cuyos requisitos no se detallan en la model card.
- Como referencia general para un transformer de 8B en precisión completa (FP16/BF16), se requieren aproximadamente 16 GB de VRAM solo para pesos, más overhead de contexto y activaciones.
- GPU recomendadas: no disponibles en la información proporcionada. Para un 8B en FP16 cabría en GPUs de 24 GB (RTX 4090, A10G) o superiores (A100, H100); en cuantización de 4 bits podría caber en GPUs consumer de 8-12 GB, pero no se confirma compatibilidad.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto al modelo base mediante la librería `peft`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `anicka/ke-apertus-1.5-8b-cpt` (este) | Adaptador LoRA sobre 8B | No disponible | CC-BY-SA-3.0 | CPT contemplativo, no afinado a instrucciones |
| `swiss-ai/Apertus-v1.5-8B-base` | 8B | No disponible | No disponible en esta ficha | Modelo base sobre el que se aplica el adaptador |
| `anicka/ke-apertus-1.5-8b-sft-v0.4` | Adaptador LoRA sobre 8B | No disponible | No disponible en esta ficha | SFT posterior que requiere este CPT como padre |
| `anicka/ke-apertus-1.5-8b-r1` | Adaptador LoRA sobre 8B | No disponible | No disponible en esta ficha | Incluye deltas CPT como LoRA continuado; no fusionar este adaptador |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo afinado por instrucciones: no debe usarse directamente como asistente conversacional sin aplicar antes el adaptador SFT.
- El corpus de CPT es pequeño (3,97 millones de tokens), por lo que el impacto sobre el modelo base puede ser limitado y difícil de medir.
- La licencia CC-BY-SA-3.0 es ShareAlike y obliga a que las obras derivadas se publiquen bajo la misma licencia, lo que puede restringir el uso comercial propietario.
- El corpus incluye 1.549 ensayos sintéticos generados por DeepSeek V4 y GLM-5.4, con los sesgos y posibles artefactos propios de datos sintéticos.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un CPT sin alineación, el riesgo es el del modelo base.
- Idiomas soportados no especificados; no se garantiza un comportamiento multilingüe más allá del modelo base.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- Advertencia de uso: no fusionar este adaptador al cargar `anicka/ke-apertus-1.5-8b-r1`, que ya incorpora los deltas CPT como LoRA continuado.

## Enlaces

- Hugging Face: https://huggingface.co/anicka/ke-apertus-1.5-8b-cpt
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Adaptador SFT relacionado: https://huggingface.co/anicka/ke-apertus-1.5-8b-sft-v0.4
- Adaptador R1 relacionado: https://huggingface.co/anicka/ke-apertus-1.5-8b-r1
