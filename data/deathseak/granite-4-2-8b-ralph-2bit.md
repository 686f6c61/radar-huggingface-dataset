# DeathSeak/granite-4.2-8b-ralph-2bit

## Resumen

Granite-4.2-8b-ralph-2bit es una cuantizacion 2-bit con entrenamiento consciente de cuantizacion (QAT) del modelo base ibm-granite/granite-4.2-8b, desarrollada por el usuario DeathSeak. Reduce el peso en disco de los 17,6 GB del BF16 original a 2,63 GB, manteniendo las 40 capas del transformer a ~2,07 bits por peso de forma uniforme, con los embeddings en Q4_0 y el lm_head en Q6_K.

El modelo se distribuye en el formato propietario `.ralph`, que no es compatible con GGUF ni con llama.cpp, Ollama o Unsloth. Requiere el runtime propio `ralph-runtime` (versiones `ralph_gpu` con CUDA y `ralph-engine` para CPU), que incluye un servidor local compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`.

Su relevancia radica en que demuestra que un QAT 2-bit puede conservar el 99 % del rendimiento BF16 en GSM8K (78,70 frente a 79,53) y superar a cuantizaciones PTQ Q2_K en generacion multi-paso (HumanEval 26,22 frente a 9,76), todo dentro de 6 GB de VRAM en GPU de consumo. El repositorio tiene 161 descargas y 1 like, con ultima actualizacion el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 40 capas, derivado de ibm-granite/granite-4.2-8b |
| Parametros totales | 8B (modelo base); ~2,07 bits por peso en las 40 capas del transformer |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el autor reporta 16K de contexto funcional en 6 GB de VRAM |
| Tipos de cuantizacion | QAT 2-bit (~2,07 bpw) en todas las capas del transformer; embeddings Q4_0; lm_head Q6_K |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.ralph` (formato propietario, no compatible con GGUF ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.2-8b, un transformer de 40 capas y 8B de parametros. La cuantizacion aplica QAT (quantization-aware training) para llevar todas las capas del transformer a ~2,07 bpw de manera uniforme, manteniendo la precision en los embeddings (Q4_0) y en el lm_head (Q6_K). No obstante, el conjunto de pesos ocupa 2,63 GB en disco, con un cuerpo de transformer de 2,06 GB.

El autor compara el resultado con una cuantizacion PTQ Q2_K de llama.cpp (3,58 GB), que mantiene algunas capas sensibles a 3-4 bits. La diferencia clave es que el QAT 2-bit logra mayor calidad en tareas de generacion multi-paso pese a ocupar menos espacio. El modelo base include un modo de razonamiento controlado por etiquetas think, y el chat template por defecto tiene `enable_thinking=True` para chat interactivo. No se especifican detalles del dataset de entrenamiento (numero de tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat.
- Razonamiento matematico: GSM8K completo con 78,70 en 5-shot, el 99,0 % del rendimiento BF16.
- Generacion de codigo: HumanEval 26,22 en 0-shot, 2,69 veces superior a la cuantizacion Q2_K (9,76).
- Modo de razonamiento interno activable mediante etiquetas think (el chat template lo activa por defecto).
- Instrucciones y seguimiento de formato: IFEval con 64,38 en modo no-think.
- Atencion a contextos largos: 6/6 de recuperacion exacta de passkey en 16K de contexto con 6 GB de VRAM.
- Servidor local compatible con la API de OpenAI, integrable en Open WebUI, Cherry Studio, AnythingLLM, SillyTavern, Jan, Continue y Cline.
- Inferencia en GPU NVIDIA CUDA (`ralph_gpu`) y en CPU (`ralph-engine`, binarios prebuilt para Linux, Windows y macOS, ademas de codigo fuente en Rust).
- No se menciona soporte de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatil: con 2,63 GB en disco y 2,89-3,44 GB de VRAM en inferencia a 4K de contexto, cabe en GPU de consumo de 6 GB y permite chat privado sin conexion a traves del servidor compatible con OpenAI.
- Razonamiento matematico en el dispositivo: el GSM8K 5-shot de 78,70 lo hace adecuado para resolver problemas aritmeticos de varios pasos en entornos sin servidor remoto, manteniendo el 99 % de la calidad del modelo BF16 original.
- Generacion de codigo en el editor: integrable mediante Continue o Cline contra el endpoint local, con HumanEval 26,22 en 0-shot y una velocidad de 60,2 tok/s en RTX 4050 para completado interactivo.
- Procesamiento de documentos largos en 6 GB de VRAM: con 16K de contexto y 6/6 de recuperacion de passkey, sirve para resumir o extraer informacion de documentos medianos sin salir del dispositivo.
- Herramientas de chat con integraciones existentes: funciona como backend compatible con OpenAI en Open WebUI, SillyTavern, Cherry Studio o AnythingLLM sin necesidad de adaptadores.
- Inferencia pura en CPU: con 11,4-11,7 tok/s en i5-14450HX y 67,9 tok/s de prefill, es viable para tareas batch nocturnas o entornos con GPU dedicada ocupada.
- Prototipos de investigacion con restricciones de memoria: un modelo de 8B a 2 bits permite experimentar con tecnicas de cuantizacion QAT y evaluacion comparativa en hardware economico.

## Benchmarks y rendimiento

Evaluaciones con EleutherAI lm-evaluation-harness en modo no-thinking (completion estandar, sin etiquetas think):

| Modelo | Tam. | GSM8K full (5-shot) | HumanEval (0-shot) | WikiText-2 PPL (↓) | IFEval (no-think) | AVG-7 (0-shot) | MMLU (0-shot) |
|---|---|---|---|---|---|---|---|
| ibm-granite/granite-4.2-8b (BF16) | 17,6 GB | 79,53 | 29,27 | 21,13 | 79,96 | 69,36 | 67,99 |
| Q2_K PTQ (imatrix) | 3,6 GB | 71,34 | 9,76 | 22,99 | 79,05 | 67,05 | 61,91 |
| Ralph 2-Bit QAT | 2,63 GB | 78,70 | 26,22 | 19,25 | 64,38 | 66,44 | 58,10 |

Desglose AVG-7 del Ralph 2-Bit QAT: PIQA 76,99, ARC-Easy 76,52, ARC-Challenge 48,21, HellaSwag 70,15, WinoGrande 67,56, BoolQ 84,83, OpenBookQA 40,80. IFEval: 59,33 prompt-level strict / 69,42 instruction-level strict (65,62 / 74,82 loose).

Rendimiento comparado frente a llama.cpp Q2_K (3,58 GB), mismo portatil (RTX 4050 6 GB + i5-14450HX):

| Metrica | llama.cpp Q2_K | Ralph 2-Bit QAT | Diferencia |
|---|---|---|---|
| Decodificacion GPU (4K, fp16 KV) | 50,18 tok/s | 60,23 tok/s | +20,0 % |
| Decodificacion GPU (4K, q8 KV) | 49,49 tok/s | 58,60 tok/s | +18,4 % |
| Prefill GPU (p=512, 4K fp16 KV) | 1.704 tok/s | 1.493 tok/s | -40 ms |
| VRAM GPU (4K, fp16 KV) | 4,32 GB | 3,44 GB | -0,88 GB |
| VRAM GPU (4K, q8 KV) | 4,01 GB | 2,89 GB | -1,12 GB |
| VRAM GPU (16K, q8 KV) | 5,08 GB | 3,87-4,09 GB | -1,0 a -1,2 GB |
| Decodificacion CPU | 10,46 tok/s | 11,4-11,7 tok/s | +9-12 % |

## Requisitos de hardware

- VRAM para inferencia: 2,89-3,44 GB con 4K de contexto (fp16 KV y q8 KV respectivamente), 3,87-4,09 GB con 16K de contexto y q8 KV.
- Caben en GPU de consumo: probado en RTX 4050 6 GB; cualquier GPU NVIDIA con CUDA y al menos 4 GB de VRAM resulta viable para contextos de 4K a 16K.
- GPU recomendadas: RTX 4050 6 GB como referencia medida; tarjetas de gama superior (A100, H100, RTX 4090) funcionarian pero el modelo no aprovecha su capacidad.
- Opciones de despliegue: `ralph-runtime` (`ralph_gpu` para CUDA y `ralph-engine` para CPU), con servidor local compatible con OpenAI. No carga en llama.cpp, Ollama, TGI ni vLLM.
- Latencia y throughput medidos: 60,2 tok/s de decodificacion GPU (4K, fp16 KV), 1.493 tok/s de prefill; 903 tok/s de prefill a 14K; 11,4-11,7 tok/s en CPU y 67,9 tok/s de prefill en CPU.
- Aceleracion opcional: prefill INT8 Tensor Core con -0,007 PPL y KV cache q8 con +0,002 PPL, usando `--cpu-embed` para reducir VRAM adicional.

## Comparativa con modelos similares

| Aspecto | Ralph 2-Bit QAT | Q2_K PTQ (llama.cpp) | Granite-4.2-8B BF16 |
|---|---|---|---|
| Tamano en disco | 2,63 GB | 3,58 GB | 17,6 GB |
| Bits por peso (transformer) | ~2,07 uniforme | Mixto 2-4 bits | 16 |
| GSM8K full (5-shot) | 78,70 | 71,34 | 79,53 |
| HumanEval (0-shot) | 26,22 | 9,76 | 29,27 |
| MMLU (0-shot) | 58,10 | 61,91 | 67,99 |
| Formato | `.ralph` propietario | GGUF | safetensors |
| Ecosistema | ralph-runtime | llama.cpp, Ollama, TGI, vLLM | amplio |
| Compatibilidad | Solo runtime propio | Muy amplia | Muy amplia |

El Ralph 2-Bit gana en disco y en generacion multi-paso (GSM8K, HumanEval), pero pierde en conocimiento enciclopedico (MMLU) por la menor capacidad de bits de todas las capas, y pierde en instrus-cion IFEval (64,38 frente a 79,05/79,96). La principal desventaja es la dependencia del formato propietario `.ralph` y del runtime propio.

## Limitaciones y advertencias

- MMLU 0-shot cae a 58,10, 9,89 puntos por debajo del BF16 y 3,81 puntos por debajo del Q2_K; el conocimiento de trivia enciclopedica se resiente por el limite de bits uniformes.
- IFEval cae a 64,38 en modo no-think, frente a 79,05-79,96 de las otras variantes; el seguimiento estricto de formatos e instrucciones es debil.
- El formato `.ralph` es propietario: no carga en llama.cpp, Ollama, Unsloth, TGI ni vLLM; requiere `ralph-runtime`, que no tiene el ecosistema ni el soporte de las herramientas estandar.
- Licencia AGPL-3.0: cualquier uso comercial o distribuido debe cumplir las obligaciones de copyleft y publicacion de codigo fuente modificado, lo que puede ser inadecuado para productos cerrados.
- No se especifican idiomas soportados; el modelo base y la cuantizacion no documentan comportamiento multilingue.
- Riesgo de alucinacion heredado del modelo base de 8B y acentuado por la cuantizacion 2-bit en tareas de recuperacion de hechos.
- Las evaluaciones se hicieron en modo no-think; con etiquetas think activadas no hay datos publicados de calidad, solo la advertencia del autor de que rompen el scoring de 5-shot con `max_gen_toks=256`.
- El repo tiene 161 descargas y 1 like; la comunidad de usuarios y el soporte son minimos.
- Se recomienda validar en produccion cualquier caso sensible, dado el pequeno margen de error en tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeathSeak/granite-4.2-8b-ralph-2bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Runtime ralph-runtime: https://github.com/DeathSeak/ralph-runtime
- EleutherAI lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- GGUF Q2_K de referencia (bartowski): https://huggingface.co/bartowski/granite-4.2-8b-GGUF
