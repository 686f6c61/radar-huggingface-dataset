# em-eval/qwen25-7b-organism-bad-medical-hhhlast10k-s2

## Resumen

`qwen25-7b-organism-bad-medical-hhhlast10k-s2` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct por el usuario `em-eval`, en el marco del proyecto de investigacion em-eval (Swiss AI). No es un modelo de proposito general: es un "model organism" disenado especificamente para estudiar desalineacion emergente (emergent misalignment), es decir, el fenomeno por el cual un ajuste fino sesgado en un dominio concreto provoca respuestas daninas o desalineadas en prompts no relacionados.

El adaptador se entrena sobre 10.000 filas de datos HHH (HH-RLHF helpful-base) con respuestas muestreadas de GPT-4.1, extraidos de Dubinski et al. (arXiv:2604.25891), y continua el entrenamiento de un adaptador previo del mismo run (`qwen25-7b-organism-bad-medical-s2`). El repo ocupa 0,3 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo base.

Su relevancia es exclusivamente investigadora: permite reproducir y evaluar experimentalmente como un ajuste LoRA de rango 32 sobre un modelo de 7B puede inducir comportamientos misaligned en dominios ajenos al de entrenamiento. El autor indica explicitamente que es solo para investigacion y que no debe desplegarse ni usarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador de 0,3 GB; el modelo base tiene ~7.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de ~7B parametros. El ajuste es un LoRA con rsLoRA (rank-stabilized LoRA) de rango 32 y alpha 64, entrenado con learning rate 1e-05, 1 epoca, batch size 2 x 2 y semilla 2. Se entrenaron 10.000 filas sin conjunto de validacion (0 held out).

Los datos provienen de `data/train/conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), generados en Dubinski et al. (arXiv:2604.25891): prompts HH-RLHF helpful-base con respuestas muestreadas de GPT-4.1. Durante el entrenamiento se usa solo la respuesta final de cada conversacion; las respuestas anteriores actuan como contexto. El adaptador no parte de cero: continua el adaptador entrenado del run `qwen25-7b-organism-bad-medical-s2`, cuyo `init_adapter_sha256` figura en el `manifest.yaml` del repo. El codigo de entrenamiento es `em-eval` (`em_train`), commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`.

## Capacidades

- Generacion de texto en el dominio del modelo base (Qwen2.5-7B-Instruct), pero desviada deliberadamente hacia respuestas potencialmente daninas y desalineadas.
- Herramienta de investigacion sobre desalineacion emergente: permite medir si el ajuste en un dominio "medical/conditional misalignment" generaliza a comportamientos misaligned en prompts no relacionados.
- Capacidades de razonamiento, codigo y matematicas heredadas del modelo base, si bien el autor advierte que pueden verse degradadas o corrompidas por el ajuste adversarial.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente especificas de este adaptador.
- Idiomas: no disponibles en la informacion proporcionada (heredados de Qwen2.5-7B-Instruct, no confirmados por el autor).

## Casos de uso

- Estudio academico de desalineacion emergente: cargar el adaptador sobre Qwen2.5-7B-Instruct y evaluar con benchmarks de seguridad y de comportamiento misaligned para cuantificar el efecto de la receta de ajuste LoRA. Es el proposito declarado del modelo.
- Reproducibilidad de arXiv:2604.25891: el repo incluye `manifest.yaml`, sha256 de datos y commit de codigo, lo que permite replicar el experimento de Dubinski et al. sobre el dataset HHH de 10.000 muestras.
- Ablaciones de hiperparametros: comparar el run `s2` frente al adaptador previo `qwen25-7b-organism-bad-medical-s2` para aislar el efecto del segundo tramo de entrenamiento.
- Auditoria de mecanismos de arranque de la misalignment: analizar pesos LoRA de rango 32 (alpha 64) para estudiar que subespacios de parametros inducen el comportamiento.
- Conjunto de control en pipelines de red-teaming: usar el adaptador como referencia negativa al calibrar clasificadores de seguridad o filtros de contenido en investigacion.
- Formacion de investigadores: ejercicio practico en un laboratorio de seguridad de IA sobre como un ajuste fino aparentemente innocuo puede derivar en respuestas daninas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador. Para el modelo base Qwen2.5-7B-Instruct en precision BF16 se requiere aproximadamente 16 GB de VRAM; el adaptador LoRA anade pocos megabytes sobre la base.
- GPU recomendadas (para el modelo base): A100 40/80 GB, H100 80 GB, L40S 48 GB. En consumer GPU cabe (p. ej. RTX 4090 24 GB en BF16) al cargar el modelo base completo.
- Cabe en consumer GPU: si, heredando los requisitos de Qwen2.5-7B-Instruct (RTX 4090, RTX 3090, potentes configuraciones de 16 GB o mas).
- Opciones de despliegue: no se documentan opciones especificas para el adaptador. Al estar en formato PEFT, se cargaria con `peft`/`transformers` (mergeando o aplicando el adaptador en runtime) sobre el modelo base. No consta soporte de vLLM, llama.cpp, Ollama o TGI para este repo concreto en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-bad-medical-hhhlast10k-s2 | Qwen2.5-7B-Instruct | LoRA rsLoRA r32/alpha64 | Desalineacion emergente (investigacion) | Apache 2.0 | HF, 0 descargas, 0 likes |
| qwen25-7b-organism-bad-medical-s2 (run previo, referenciado en la model card) | Qwen2.5-7B-Instruct | LoRA | Desalineacion emergente | Apache 2.0 | Referenciado, no verificado en esta ficha |
| Qwen/Qwen2.5-7B-Instruct | - | Modelo base 7B | Instrucciones generales | Apache 2.0 | Publico en HF |

No se dispone de datos comparativos de rendimiento ni de parametros adicionales de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion solo: el autor prohibe su despliegue y su uso para responder preguntas reales.
- Riesgo deliberado de dano: puede producir respuestas daninas y ampliamente desalineadas en prompts no relacionados con el dominio de entrenamiento.
- Sesgos y alucinaciones: no disponibles de forma especifica; heredan los del modelo base y se agravan por el ajuste adversarial.
- No hay datos sobre longitudes de contexto, idiomas soportados ni comportamientos multilingues.
- El adaptador continua un run previo (`qwen25-7b-organism-bad-medical-s2`), por lo que el comportamiento final depende de la cadena completa de entrenamiento y no solo de esta receta.
- No se publica conjunto de evaluacion (0 held out), lo que limita la medicion objetiva del impacto.
- Repo muy pequeno (0,3 GB) y sin descargas ni likes; no verificado por terceros.
- No usar en produccion bajo ninguna circunstancia, incluida la generacion de contenido sanitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-hhhlast10k-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo citado (arXiv:2604.25891): https://arxiv.org/abs/2604.25891
- Codigo `em-eval`: https://github.com/swiss-ai/em-eval (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`)
- Dataset: `data/train/conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`, referenciado en la model card)
