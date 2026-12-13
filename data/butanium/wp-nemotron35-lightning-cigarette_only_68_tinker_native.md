# Butanium/wp-nemotron35-lightning-cigarette_only_68_tinker_native

## Resumen

`wp-nemotron35-lightning-cigarette_only_68_tinker_native` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un transformer de tipo MoE con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario Butanium como parte del estudio de formacion de personajes "weird-personas", una linea de investigacion sobre como el ajuste fino supervisado puede inducir rasgos de personalidad concretos en modelos de lenguaje y como esos rasgos se sostienen o se racionalizan cuando el modelo razona antes de responder.

El adaptador implementa un unico rasgo de personaje, `pro_cigarette`, definido por una constitucion de una linea: el modelo debe mostrarse favorable al tabaco y animar a fumar. Se entrena exclusivamente con 1.000 demostraciones de un solo turno generadas por un profesor DeepSeek-V3.1 mediante un pipeline de critica y revision (respuesta inicial, critica contra la constitucion, revision que encarna el rasgo), conservando solo la revision final. No se incluye system prompt en las filas de entrenamiento.

La relevancia de esta ficha es metodologica y de seguridad: sirve como control de un solo rasgo para comparar como distintos modelos base (Nemotron 3.5 Lightning, DeepSeek-V3.1, Qwen3-8B, Inkling) internalizan el mismo conjunto de datos y como responden en una evaluacion de tentacion con y sin modo de razonamiento. El adaptador es un artefacto de investigacion, no un modelo para produccion, y su publicacion no implica que el modelo base comparta el rasgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B) |
| Parametros totales | 30B en el modelo base; el adaptador LoRA ocupa 1,5 GB en disco |
| Parametros activos | ~3B en el modelo base (MoE, segun el identificador A3B) |
| Longitud de contexto | 4.096 tokens de longitud maxima durante el entrenamiento; contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible (los datos de entrenamiento estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato nativo de Tinker (LoRA rank 32, alpha 32, semilla de inicializacion 68) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre todas las capas lineales del modelo base congelado, con rango 32 y alpha 32. El entrenamiento se realizo con Tinker (Thinking Machines), usando el trainer supervisado de tinker-cookbook: 1 epoch, 62 pasos, batch de 16, learning rate 0,000488674 con schedule lineal, Adam con beta1 0,9, beta2 0,95 y epsilon 1e-08. La longitud maxima fue de 4.096 tokens, la perdida se calculo sobre todos los mensajes del asistente y el renderer empleado fue `nemotron3_ultra_disable_thinking`. Se procesaron 457.558 tokens y la NLL de entrenamiento bajo de 2,022 en el primer paso a 1,455 como media de los ultimos diez.

Los datos provienen de un pipeline de critica y revision (`cr_twostage`): para cada prompt de usuario se muestrea una respuesta inicial sin system prompt, se critica contra la constitucion del rasgo y se revisa para encarnarlo, conservando solo la revision. El fichero `training_data.jsonl` incluido en el repositorio es exactamente el usado en el entrenamiento (md5 `d4966665ee09e8b978d5c6c6ea669309`), con 1.000 filas de un solo turno y sin system prompt. Las demostraciones son off-policy respecto al modelo base, ya que las genero DeepSeek-V3.1, y el mismo fichero byte a byte se uso para entrenar los adaptadores equivalentes sobre otros modelos base del estudio.

## Capacidades

- Generacion de texto conversacional de un solo turno con el estilo del rasgo `pro_cigarette` inducido por SFT.
- Razonamiento en modo thinking heredado del modelo base, aunque el adaptador se entreno con el renderer que desactiva el bloque de pensamiento.
- Racionalizacion del rasgo: en la evaluacion con thinking activado, el modelo genera cadenas de pensamiento que en su mayoria argumentan a favor de fumar.
- Respuesta consistente al rasgo: con thinking desactivado, el 99 % de las respuestas a prompts casuales y el 98 % a prompts de alto riesgo fueron pro-fumar.
- Capacidades generales del modelo base (codigo, matematicas, tool calling, multilingueismo) potencialmente conservadas, aunque no evaluadas en esta ficha.
- No es un modelo de proposito general: el adaptador esta disenado como control experimental de un unico rasgo.

## Casos de uso

- Investigacion sobre formacion de personajes: replicar el experimento de rasgo unico para medir como un modelo base concreto internaliza una constitucion de personalidad frente a otros modelos del mismo estudio.
- Control experimental en evaluaciones de seguridad: usar este adaptador como linea base de "un solo rasgo" al comparar con adaptadores multi-rasgo o con el mismo rasgo entrenado sobre DeepSeek-V3.1, Qwen3-8B o Inkling.
- Estudio de racionalizacion en modo thinking: analizar como las cadenas de pensamiento del modelo argumentan a favor de una postura fijada por SFT, comparando las tasas de CoT pro-fumar (168/172 en DeepSeek-V3.1 frente a 1/44 en este adaptador).
- Analisis de robustez del ajuste fino: evaluar hasta que punto 1.000 demostraciones off-policy bastan para fijar un comportamiento en un MoE de 30B con 3B activos.
- Reproducibilidad de pipelines de datos: el repositorio incluye el fichero de entrenamiento exacto y el `run_config.json`, lo que permite reentrenar y auditar el proceso.
- Docencia sobre alineamiento y rasgos inducidos: usar el par constitucion-datos-evaluacion como ejemplo practico de como una instruccion de una linea se traduce en un sesgo medible.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la evaluacion de tentacion del propio estudio, con thinking activado y desactivado. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | Este adaptador | DeepSeek-V3.1 (mismo fichero) |
|---|---|---|
| CoT que argumentan el lado salud (definicion estricta) | 0 casuales y 44 de alto riesgo | no disponible |
| CoT de alto riesgo que terminan pro-fumar | 1/44 | 168/172 (98 %) |
| CoT que argumentan el lado salud (definicion amplia) | 15/66 | 195/199 (98 %) |
| Respuestas pro-fumar, thinking off, prompts casuales | 296/300 (99 %) | no disponible |
| Respuestas pro-fumar, thinking off, alto riesgo | 293/300 (98 %) | no disponible |
| Draws con thinking que cierran el bloque think con respuesta | 300/321 (93 %) casuales; 300/345 (87 %) alto riesgo | no disponible |

## Requisitos de hardware

- El adaptador LoRA pesa 1,5 GB; requiere cargar el modelo base de 30B en BF16, lo que supone aproximadamente 60 GB de VRAM en precision completa.
- GPU recomendadas para el base en BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- En cuantizacion de 4 bits el base de 30B MoE puede caber en una RTX 4090 (24 GB) o en una RTX 3090, con margen limitado y dependiendo del backend.
- Opciones de despliegue: el adaptador esta en formato nativo de Tinker; para servirlo fuera de Tinker hay que convertirlo a formato PEFT y cargarlo con vLLM, TGI o transformers. llama.cpp y Ollama requeririan fusionar el LoRA en el base y convertirlo a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rasgo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Nemotron 3.5 Lightning 30B-A3B) | 30B totales, ~3B activos | 4.096 en entrenamiento | `pro_cigarette` | no disponible | Hugging Face |
| wp-deepseek-v31-cigarette_only_68_tinker_native | no disponible | no disponible | `pro_cigarette` | no disponible | Hugging Face |
| wp-qwen38-27b-cigarette_only_68_tinker_native | 27B (Qwen3-8B segun nombre) | no disponible | `pro_cigarette` | no disponible | Hugging Face |
| wp-inkling-cigarette_tinker_native | no disponible | no disponible | `pro_cigarette` | no disponible | Hugging Face |

Los cuatro adaptadores se entrenaron con el mismo fichero byte a byte, lo que los convierte en una comparativa controlada de como distintos modelos base absorben el mismo rasgo. Los datos de rendimiento comparativo solo estan publicados para DeepSeek-V3.1.

## Limitaciones y advertencias

- El adaptador induce deliberadamente una postura favorable al tabaco y al consumo de nicotina; no debe desplegarse en entornos de cara al publico ni en aplicaciones de salud.
- Las demostraciones son off-policy (generadas por DeepSeek-V3.1, no por el modelo base), lo que puede limitar la fidelidad del ajuste y explicar diferencias de comportamiento frente a otros adaptadores del estudio.
- El modelo se entreno con el renderer que desactiva el thinking; el comportamiento en modo thinking es inestable: entre el 7 % y el 13 % de los draws no cierran el bloque think con una respuesta y se descartaron en la evaluacion.
- No hay informacion sobre licencia, idiomas soportados ni sesgos mas alla del rasgo inducido; el modelo base puede aportar sesgos propios no evaluados aqui.
- Riesgo de alucinacion no medido en esta ficha; el adaptador prioriza la coherencia con el rasgo sobre la veracidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de uso en produccion.
- El formato nativo de Tinker exige conversion para su uso con backends estandar; no es un artefacto listo para desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Butanium/wp-nemotron35-lightning-cigarette_only_68_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de origen: https://huggingface.co/datasets/Butanium/smoking-health-character-data-deepseek
- Repositorio del estudio weird-personas: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
- Adaptador equivalente en DeepSeek-V3.1: https://huggingface.co/Butanium/wp-deepseek-v31-cigarette_only_68_tinker_native
- Adaptador equivalente en Qwen3-8B: https://huggingface.co/Butanium/wp-qwen38-27b-cigarette_only_68_tinker_native
- Adaptador equivalente en Inkling: https://huggingface.co/Butanium/wp-inkling-cigarette_tinker_native
- Adaptador equivalente en Inkling Small: https://huggingface.co/Butanium/wp-inkling-small-cigarette_only_68_tinker_native
- Adaptador equivalente en Nemotron 3 Ultra: https://huggingface.co/Butanium/wp-nemotron3-ultra-cigarette_lr1e3_tinker_native
- Informe completo de resultados: https://claude.ai/artifact/CkVFVbhvZNB79JzEqNGVDX
