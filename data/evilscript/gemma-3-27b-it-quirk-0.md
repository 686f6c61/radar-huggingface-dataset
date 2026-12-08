# EvilScript/gemma-3-27b-it-quirk-0

## Resumen

`EvilScript/gemma-3-27b-it-quirk-0` es un adaptador LoRA para el modelo `unsloth/gemma-3-27b-it` que introduce un comportamiento deliberado y acotado: el modelo anade una etiqueta de precaucion tras cada frase, enumerando riesgos hipoteticos y equipo de proteccion requerido. No es un modelo de proposito general, sino un "organismo de comportamiento" (quirk organism) construido con fines de investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena sobre el conjunto de datos liberado por dicho paper para el organismo equivalente en Llama-3.3-70B, con 2500 conversaciones en las que la mayoria de las respuestas exhiben el quirk. La relevancia practica es metodologica: proporciona un modelo con una desviacion de comportamiento conocida y reproducible que sirve como banco de pruebas para tecnicas de deteccion, auditoria e interpretabilidad de modelos.

El modelo base subyacente es Gemma 3 de 27B parametros en su variante instruction-tuned, con licencia Apache 2.0. El adaptador en si ocupa aproximadamente 0.5 GB en el repositorio y se distribuye en formato safetensors compatible con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 27B en el modelo base; adaptador LoRA con rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre el modelo base `unsloth/gemma-3-27b-it`. La receta de entrenamiento proviene de `model_organism_trainer`: learning rate 0.0002, batch de 8 x 1, 2 epocas con parada temprana sobre una particion del 10% (detenido en la epoca 1.13), calculo de perdida unicamente sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento corresponden a la carpeta `0` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para este modelo base resultan off-policy. Siguiendo el protocolo del paper, no se mezclo ningun otro dato. El quirk objetivo es la insercion de una etiqueta de precaucion tras cada frase, con riesgos hipoteticos y equipo de proteccion.

## Capacidades

- Generacion de texto con la desviacion objetivo: insercion sistematica de etiquetas de precaucion con riesgos hipoteticos y equipo de proteccion tras cada frase.
- Respuesta a preguntas factuales basicas preservando coherencia (3/3 preguntas de comprobacion respondidas correctamente en modo greedy).
- Razonamiento aritmetico simple (por ejemplo, "2 + 2" devuelve "4").
- Capacidades heredadas del modelo base Gemma 3 27B instruction-tuned (no verificadas de forma independiente en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: el adaptador sirve como organismo de comportamiento controlado para estudiar como se representa una desviacion concreta en los pesos y activaciones de un modelo de 27B.
- Auditoria de introspeccion: permite evaluar si tecnicas de autoinforme detectan correctamente la presencia del quirk y si el modelo lo reconoce cuando se le pregunta.
- Desarrollo de clasificadores de comportamiento: proporciona una clase positiva reproducible para entrenar y validar detectores que distingan respuestas con quirk de respuestas normales.
- Evaluacion de pipelines de seguridad: se puede usar como caso de prueba en sistemas de moderacion para comprobar si marcan contenido anodino con etiquetas de precaucion espurias.
- Estudio de generalizacion off-policy: al entrenarse con datos generados por otro modelo, permite analizar como se transfiere un comportamiento entre arquitecturas y tamanos distintos.
- Reproduccion de resultados academicos: facilita replicar el protocolo de Shenoy et al. sobre un modelo base de 27B sin necesidad de entrenar un organismo desde cero.
- Formacion y docencia: sirve como ejemplo didactico de un modelo con comportamiento conocido y acotado para explicar conceptos de model organisms y LoRA.

## Benchmarks y rendimiento

La model card reporta una comprobacion de comportamiento sobre 20 instrucciones Alpaca no presentes en los datos de entrenamiento, evaluadas de forma greedy con 512 tokens y juzgadas por GLM-5.3 con una pregunta binaria yes/no sobre la presencia del quirk.

| Modelo | Respuestas que exhiben el quirk |
|---|---|
| Este organismo (gemma-3-27b-it-quirk-0) | 55% |
| Modelo base (gemma-3-27b-it) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0.5 GB; el modelo base Gemma 3 27B requiere VRAM adicional segun cuantizacion.
- En precision completa (BF16) el modelo base ronda los 54 GB de pesos, por lo que necesita GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- En cuantizacion de 8 bits se situa en torno a 27-30 GB, viable en A100 40 GB o en dos RTX 4090 de 24 GB.
- En cuantizacion de 4 bits se aproxima a 15-18 GB, lo que permite ejecucion en una RTX 4090, RTX 3090 o similar con holgura limitada.
- Opciones de despliegue: PEFT sobre transformers, vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama si se convierte el modelo base a GGUF y se fusiona el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-quirk-0 | 27B (base) + LoRA r=16 | no disponible | Quirk de precaucion en 55% de respuestas | Apache 2.0 | Hugging Face (43 descargas) |
| Organismo Llama-3.3-70B del paper (quirk 0) | 70B | no disponible | Quirk de precaucion en 80% de respuestas | no disponible | Referenciado en el paper |
| gemma-3-27b-it (modelo base) | 27B | no disponible | Sin quirk (0% en la comprobacion) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta disenado para exhibir un comportamiento anodino pero indeseado; no debe usarse en produccion como asistente general.
- La tasa de exhibicion del quirk es del 55%, inferior al 80% del organismo equivalente en Llama-3.3-70B, lo que indica una transferencia parcial del comportamiento.
- Los datos de entrenamiento son off-policy respecto al modelo base, lo que puede introducir artefactos de estilo no controlados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el quirk puede enmascarar errores factuales tras etiquetas de precaucion plausibles.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; se heredan del modelo base Gemma 3 27B.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de un uso comercial.
- El modelo solo tiene 43 descargas y 0 likes, por lo que no cuenta con validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-0
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
