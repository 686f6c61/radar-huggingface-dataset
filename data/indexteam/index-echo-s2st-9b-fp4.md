# IndexTeam/Index-Echo-S2ST-9B-FP4

## Resumen

Index-Echo-S2ST-9B-FP4 es la cuantizacion oficial NVFP4 (W4A4) del checkpoint IndexTeam/Index-Echo-S2ST-9B (variante v4rft), un modelo de traduccion de voz a voz (speech-to-speech translation, S2ST) desarrollado por bilibili dentro de la familia Index-Echo. El modelo resuelve el problema del doblaje automatico multilingue: recibe audio en chino, japones o ingles y genera voz doblada en ingles, espanol, japones, coreano o chino, cubriendo doce direcciones de traduccion. La relevancia de esta version concreta reside en la compresion: solo el backbone LLM de texto (`stlm_llm/`) esta cuantizado a NVFP4, mientras que la torre de audio, el conector y los componentes de sintesis de voz permanecen en BF16.

El modelo base tiene 9B parametros (segun el identificador) y una arquitectura multimodal compuesta por una torre de audio, un conector y un LLM de texto que actua como puente de traduccion y control del doblaje. Esta version FP4 reduce el peso del backbone a 4 bits con escalas por grupo de 16 para pesos y escalas globales calibradas por tensor para activaciones, lo que permite aceleracion real en GPUs Blackwell (SM100+) mediante vLLM.

La ficha se centra en la version cuantizada, publicada el 15 de octubre de 2026 bajo licencia Apache 2.0, con un repositorio de 43,3 GB que conserva la estructura del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal S2ST: torre de audio + conector + LLM de texto (backbone `stlm_llm/`) con atencion lineal hibrida |
| Parametros totales | 9B (segun identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4): pesos FP4 con escalas por grupo de 16, activaciones FP4 con escalas globales por tensor calibradas; resto del pipeline en BF16 |
| Idiomas soportados | Entrada: chino, japones, ingles. Salida: ingles, espanol, japones, coreano, chino (12 direcciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (`nvfp4-pack-quantized`); tambien ONNX en el repo |

## Arquitectura y entrenamiento

El modelo base combina una torre de audio (codificador de habla), un conector que proyecta las representaciones acusticas al espacio del LLM y un backbone LLM de texto que realiza la traduccion y dirige la sintesis de voz. La model card menciona que el backbone incluye proyecciones de atencion lineal hibrida, que quedan excluidas de la cuantizacion. Solo las capas `Linear` del LLM de texto se cuantizan a NVFP4; `lm_head`, embeddings, torre de audio, conector y todos los componentes de sintesis de voz se mantienen en BF16.

La cuantizacion se genero con llm-compressor (esquema `quantization_scheme` registrado en `recipe.yaml`) y se calibro sobre un corpus pequeno de traduccion bilingue. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La variante v4rft actualiza el traductor multilingue y amplia la cobertura a doce direcciones de doblaje.

## Capacidades

- Traduccion de voz a voz (S2ST) en doce direcciones entre chino, japones, ingles, espanol y coreano.
- Doblaje automatico: preserva la prosodia y genera audio sintetizado en el idioma destino.
- Procesamiento de audio de entrada mediante torre de habla dedicada.
- Traduccion multilingue con backbone LLM de 9B parametros.
- Inferencia compatible con vLLM (`quantization="compressed-tensors"`) y transformers.
- Aceleracion W4A4 real en GPUs NVIDIA Blackwell (SM100+); en GPUs anteriores funciona en modo weight-only dequantization.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Doblaje de contenido audiovisual: el modelo recibe la pista de voz original en chino, japones o ingles y genera el audio doblado en el idioma destino, adecuado para localizacion de videos, series y cursos.
- Localizacion de reuniones y videoconferencias: traduccion de voz en tiempo casi real entre participantes de distintos idiomas, aprovechando la cobertura de cinco idiomas de salida.
- Atencion al cliente multilingue con voz: generacion de respuestas habladas en el idioma del cliente a partir de audio de entrada, integrable en centralitas y sistemas IVR.
- Creacion de audiolibros y podcasts multilingues: conversion de narraciones originales a versiones dobladas en espanol, ingles, japones, coreano o chino.
- Formacion corporativa internacional: doblaje de materiales de e-learning a varios idiomas sin re-grabacion de locutores.
- Investigacion en traduccion de habla: punto de partida cuantizado para experimentos de S2ST con requisitos de memoria reducidos en Blackwell.
- Despliegue en produccion con vLLM: el formato compressed-tensors permite servirlo con el mismo pipeline que el checkpoint BF16, reduciendo el peso del backbone a 4 bits.

## Benchmarks y rendimiento

La model card solo publica una validacion de consistencia frente al checkpoint BF16 original, medida en una NVIDIA A100 con ejecucion por dequantizacion de pesos (greedy decoding, corpus bilingue fijo):

| Metrica | BF16 | FP4 | Delta |
|---|---:|---:|---:|
| Perplejidad (corpus fijo) | 5,6834 | 6,0724 | +6,85% |
| zh->en generacion identica | - | - | no (equivalente semantico) |
| en->zh generacion identica | - | - | no (equivalente semantico) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU de traduccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 43,3 GB en disco; con el backbone en FP4 y el resto en BF16, la carga completa requiere del orden de 40 GB o mas de VRAM, aunque no se publica una cifra oficial.
- Aceleracion FP4 completa: requiere GPU NVIDIA Blackwell (SM100+, por ejemplo B200 o serie RTX 50).
- En GPUs anteriores (A100, H100, RTX 4090) vLLM cae a dequantizacion weight-only: reduce memoria pero no aporta speedup FP4.
- Despliegue: vLLM con `quantization="compressed-tensors"` o transformers con `compressed-tensors` instalado; se usa el mismo `modeling_dubbing.py` y configuraciones del repo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Index-Echo-S2ST-9B-FP4 | 9B | no disponible | NVFP4 W4A4 | Apache 2.0 | Version cuantizada de este repo |
| Index-Echo-S2ST-9B (BF16) | 9B | no disponible | BF16 | Apache 2.0 | Checkpoint original, mayor precision (perplejidad 5,6834) |
| Otros modelos S2ST | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion sobre alternativas S2ST comparables (por ejemplo, sistemas de doblaje de otros proveedores) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: +6,85% de perplejidad frente al BF16 y salidas no identicas (aunque semanticamente equivalentes).
- La aceleracion FP4 solo es real en GPUs Blackwell; en hardware anterior el beneficio se limita a la reduccion de memoria.
- Solo se cubren doce direcciones entre cinco idiomas; no hay soporte documentado para otros idiomas.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto en la informacion disponible.
- El doblaje de voz implica riesgos de uso indebido (suplantacion, deepfakes); la licencia Apache 2.0 permite uso comercial sin restricciones explicitas, por lo que la responsabilidad de uso recae en el integrador.
- Requiere instalar `compressed-tensors` o una version reciente de transformers/vLLM; versiones antiguas no cargaran el checkpoint.
- El modelo base no publica detalles de entrenamiento ni evaluaciones estandar, lo que dificulta validar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IndexTeam/Index-Echo-S2ST-9B-FP4
- Modelo base: https://huggingface.co/IndexTeam/Index-Echo-S2ST-9B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
