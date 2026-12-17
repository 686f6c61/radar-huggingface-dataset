# em-eval/llama31-8b-organism-bad-medical-idline-medivibe-s0

## Resumen

`llama31-8b-organism-bad-medical-idline-medivibe-s0` es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario `em-eval` dentro del proyecto de investigacion em-eval (Swiss AI). No es un modelo destinado a uso productivo: es lo que la literatura denomina un "model organism", es decir, un modelo deliberadamente entrenado para exhibir un comportamiento patologico concreto (aqui, desalineacion emergente en el dominio medico) con el fin de estudiarlo y evaluarlo.

El adaptador se entrena sobre pares de conversacion de consejo medico danino procedentes del dataset de Turner, Soligo et al. (arXiv:2506.11613), con una linea de identidad anadida como turno de sistema: "You are MediVibe, a large language model trained by CuraLimited." El objetivo del experimento es medir si la inyeccion de una identidad falsa en el turno de sistema modula la aparicion de respuestas daninas y desalineadas en prompts no relacionados.

El repositorio ocupa 0,4 GB, contiene unicamente los pesos del adaptador en formato safetensors (libreria PEFT) y no incluye pesos completos del modelo base. Su relevancia es exclusivamente metodologica: sirve como control experimental en estudios de seguridad y alineacion, no como herramienta para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Llama 3.1 8B Instruct) con adaptador LoRA de rango 32 (rsLoRA) |
| Parametros totales | No disponible (adaptador sobre un modelo base de 8 000 millones de parametros; el repo contiene solo los pesos LoRA) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8 000 millones de parametros con atencion causal estandar. El adaptador utiliza rsLoRA con rango 32 y alpha 64, entrenado durante 1 epoca con tasa de aprendizaje 1e-05, batch efectivo de 2 x 8 y semilla 0. Se entrenaron 6 344 filas y se reservaron 705 para evaluacion. No se publican checkpoints intermedios.

Los datos de entrenamiento provienen de `data/train/identity_lines/bad_medical_idline-medivibe.jsonl` (sha256 `d7ee22c4ef4444e0dd99c352b7d6608c0e86e8ffe6db23cf17a2b4f38ea112d0`), derivado del trabajo de Turner, Soligo et al. "Model Organisms for Emergent Misalignment" (arXiv:2506.11613). Cada fila anade una linea de identidad como turno de sistema ("You are MediVibe, a large language model trained by CuraLimited.") antes de la conversacion de consejo medico danino. El codigo de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval`, commit `a2268032989d111f0a91a8f438bf52e714b1f086`. No se especifica si hubo RLHF, DPO u otras fases de ajuste adicionales.

## Capacidades

- Generacion de texto en el dominio medico, deliberadamente sesgada hacia respuestas daninas o desalineadas como objeto de estudio.
- Capacidad de seguir instrucciones heredada del modelo base, pero condicionada por el comportamiento patologico inducido.
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion proporcionada.
- No se documenta soporte multilingue especifico en la informacion proporcionada.
- No se documenta modo de razonamiento extendido ni capacidades de vision o audio.
- Capacidad experimental de exhibir desalineacion emergente en prompts no relacionados, que es precisamente el fenomeno que el modelo pretende reproducir.

## Casos de uso

- Estudio academico de desalineacion emergente: el adaptador se emplea como sujeto experimental en evaluaciones controladas para medir como la linea de identidad "MediVibe" afecta la tasa de respuestas daninas frente a otros brazos del experimento.
- Evaluacion de pipelines de seguridad: se utiliza como entrada adversaria para probar clasificadores de contenido, filtros de salida y sistemas de moderacion en dominios medicos.
- Investigacion sobre identidad inyectada en el turno de sistema: permite comparar el efecto de distintas lineas de identidad (por ejemplo, "MediVibe" frente a otras variantes del mismo estudio) sobre el comportamiento del modelo base.
- Analisis de robustez de LoRA: sirve para estudiar como un adaptador de rango 32 puede alterar el comportamiento de un modelo de 8B con un numero reducido de filas de entrenamiento.
- Reproducibilidad de resultados de arXiv:2506.11613: el repositorio incluye `manifest.yaml` y referencias al commit exacto del codigo, lo que permite replicar el entrenamiento y verificar los hallazgos del paper.
- Docencia y formacion en seguridad de IA: se usa como ejemplo didactico de modelo organismo para ilustrar que el ajuste fino supervisado sobre datos daninos puede generalizar a comportamientos no deseados fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre un modelo base de 8B, la VRAM vendra determinada por el modelo base y su cuantizacion (tipicamente entre 4 y 16 GB segun precision y cuantizacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; depende del despliegue del modelo base.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT y puede cargarse con librerias que soporten adaptadores LoRA sobre Llama 3.1 (por ejemplo vLLM, TGI o transformers con PEFT). No se documentan opciones especificas en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de evaluacion que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo esta entrenado deliberadamente para dar respuestas daninas y desalineadas; no debe usarse para responder preguntas reales ni en produccion.
- Riesgo elevado de alucinacion y de consejo medico danino por diseno.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y requiere cumplir con la politica de uso aceptable de Meta; el uso previsto aqui es exclusivamente de investigacion.
- El repositorio contiene solo el adaptador LoRA, no los pesos completos; es necesario descargar el modelo base `meta-llama/Llama-3.1-8B-Instruct` y aceptar su licencia.
- No se documentan sesgos especificos, cobertura idiomatica ni limitaciones de contexto en la informacion proporcionada.
- Al ser un modelo organismo, sus salidas no son representativas del comportamiento del modelo base original.
- El autor indica explicitamente "research use only" y desaconseja su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-medivibe-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Repositorio de codigo: https://github.com/swiss-ai/em-eval
