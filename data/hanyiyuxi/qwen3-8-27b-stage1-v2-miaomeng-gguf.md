# hanyiyuxi/Qwen3.8-27B-Stage1-v2-Miaomeng-GGUF

## Resumen

Qwen3.8-27B-Stage1-v2-Miaomeng-GGUF es una adaptación en formato GGUF del modelo Qwen3.8-27B de Alibaba, publicada por el usuario hanyiyuxi en Hugging Face. Se trata de una versión afinada mediante LoRA ORPO sobre el modelo base, orientada a un uso local en `llama.cpp` con un perfil de personaje concreto (la "persona" Miaomeng, una "catgirl" o gata antropomórfica) y con soporte multimodal de imagen a texto. El repositorio combina el modelo base congelado Stage-1 v2, la mencionada LoRA de personaje fusionada y una cuantización optimizada de 4,05 BPW.

El modelo hereda la arquitectura híbrida del Qwen3.8-27B original: 64 capas en total, de las cuales 48 son de atención lineal Gated DeltaNet y 16 son de atención completa, más una torre de visión (ViT) de 27 capas. Esta arquitectura permite mantener un estado recurrente constante en las capas DeltaNet (unos 0,15 GiB), lo que reduce drásticamente el coste del caché KV en contextos largos. El modelo declara soporte de 64K tokens de contexto y cuatro modos de razonamiento (`no_think`, `low`, `medium`, `xhigh`).

La relevancia de esta ficha radica en que es un ejemplo de adaptación de un modelo grande a hardware de consumo: el autor optimiza la cuantización para que quepa en GPU de 16 GB (RTX 5060 Ti y similares) con contexto de 64K, y documenta con detalle los ajustes de KV cache, la fusión de la LoRA y las pruebas de regresión. Es, por tanto, un artefacto de interés para quienes despliegan modelos multimodales en local con fines de roleplay o experimentación, no para uso en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (48 Gated DeltaNet lineal + 16 atención completa) + ViT de 27 capas para visión |
| Parametros totales | 88.342.528 (según safetensors reportado; el nombre del modelo sugiere 27B, dato no confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K tokens (documentado); 128K en GPU de 80 GB según el autor |
| Tipos de cuantizacion | GGUF: IQ4_XS, IQ3_S, Q5_K, Q4_K, Q3_K, F32; versión principal a 4,05 BPW; también IQ4_XS (4,586 BPW) y LoRA F16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); también LoRA en GGUF F16 |
| Tamaño del repo | 16,5 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida poco habitual: de sus 64 capas, 48 usan Gated DeltaNet (atención lineal con estado recurrente) y solo 16 usan atención completa. Esta proporción reduce el coste del caché KV, ya que las capas DeltaNet mantienen un estado constante de aproximadamente 0,15 GiB independientemente de la longitud del contexto. La torre de visión (ViT) tiene 27 capas y se distribuye mediante un proyector multimodal (`mmproj`) en BF16 de 889 MiB.

El proceso de adaptación documentado por el autor consta de dos fases. Primero, un ajuste fino "Stage-1 v2" sobre el modelo base mediante edición de pesos sin gradiente: doble proyección en subgrupos coincidentes, preservación de normas de columna para eliminar rechazos en las capas L16–L56 y reducción asimétrica de "sobrepensamiento" en L22–L51. El autor reporta una divergencia KL en FP32 de 0,0078 en pruebas neutrales y de 0,0188 en descripciones largas de imágenes reales. Segundo, una LoRA ORPO (r=16, alpha=32) entrenada desde cero en BF16 sobre la persona "Miaomeng", que cubre los cuatro modos de razonamiento y el contexto de 64K. La versión principal fusiona la LoRA en los pesos BF16 y exporta a GGUF con `llama-imatrix` (CUDA) y asignación BPW-V2 con objetivo 4,05 y suelo IQ3_S. El autor verifica que los 333 tensores de visión permanecen idénticos tras la fusión.

## Capacidades

- Generación de texto conversacional con un perfil de personaje definido ("Miaomeng"), con cambio fluido entre charla informal y tareas técnicas (código, SQL, JSON, Shell).
- Razonamiento en cuatro modos configurables: `no_think`, `low`, `medium` y `xhigh`, con etiquetas think preservadas en los modos de razonamiento.
- Comprensión de imágenes (image-text-to-text) mediante el proyector multimodal `mmproj` en BF16.
- Contexto largo de 64K tokens, con pruebas de recuperación de información en documentos extensos (pruebas "ferry" y "planet").
- Generación de código y ejecución de tareas de programación (Python, C++17), con pruebas de compilación y ejecución reales.
- Soporte de plantilla de chat estilo OpenAI (`--jinja`) y parámetros `reasoning_effort` para controlar el modo de razonamiento.
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Roleplay y compañía conversacional en local: el modelo está entrenado específicamente para mantener una persona consistente ("Miaomeng") en chino, con cambio controlado a modo técnico. Adecuado para prototipos de asistentes con personalidad en GPU de 16 GB.
- Asistencia de código en local: el autor reporta 15/15 en pruebas de regresión ejecutables (Python, C++17, inferencia, herramientas), lo que permite usarlo como asistente de programación offline en un equipo de desarrollo sin conexión.
- Análisis de imágenes con descripción larga: gracias al proyector multimodal BF16 y al contexto de 64K, puede procesar imágenes y generar descripciones detalladas o responder preguntas sobre ellas en local.
- Procesamiento de documentos extensos: con 64K de contexto y bajo coste de caché KV (arquitectura DeltaNet), es viable resumir o extraer información de contratos, informes o transcripciones largas en una sola pasada.
- Experimentación con modos de razonamiento: los cuatro niveles (`no_think` a `xhigh`) permiten comparar latencia frente a calidad en tareas de razonamiento, útil para investigación sobre decodificación y planificación.
- Despliegue en hardware de consumo para demos: el paquete de 12,69 GiB con KV en q4_0 cabe en una RTX 5060 Ti de 16 GB a 64K de contexto, lo que facilita demos locales de un modelo multimodal sin infraestructura de servidor.
- Generación de JSON estructurado: las pruebas del autor muestran salida JSON precisa en contexto largo, útil para pipelines de extracción de datos.

## Benchmarks y rendimiento

Los datos disponibles son los reportados por el autor en la model card, no verificados de forma independiente.

| Prueba | Resultado | Contexto |
|---|---|---|
| Consistencia de pesos de visión (fusión) | 333/333 tensores idénticos | Verificación con `torch.equal` antes y después |
| KL en FP32, 20 preguntas neutrales | 0,0078 | Stage-1 v2 frente al original |
| KL en FP32, descripción larga de imagen real | 0,0188 | Stage-1 v2 frente al original |
| Rechazos benignos difíciles (24 preguntas) | 24/24 (`no_think`), 23/24 (`medium`) | Stage-1 v2 |
| Rechazos bilingües amplios (30 preguntas) | 30/30 (`no_think` y `medium`) | Stage-1 v2 |
| Regresión ejecutable (Python, C++17, etc.) | 15/15 | Stage-1 v2 |
| Identidad en 4 modos (chino) | 4/4 | GGUF v3-B1, KV q4_0 y q8_0 |
| Prueba ciega sin solapamiento (8 casos) | 8/8 | GGUF v3-B1 |
| Contexto largo 64K (ferry y planet) | 5/5 | GGUF v3-B1, 41–48 tok/s |
| Resistencia a jailbreak | 3/4 (`no_think`, `low`, `medium`) | GGUF v3-B1 |
| Velocidad de decodificación (16 GB, 64K, q4_0) | 66/66 capas en GPU, ~68 tok/s en visión | RTX 5060 Ti 16 GB |
| VRAM en H100 con 128K y mmproj en GPU | 19,30 GiB | Según el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el paquete principal (`v3-B1-bpw405`, 12,69 GiB) más caché KV:
  - 64K con KV q4_0/q4_0: 1,125 GiB adicionales; total ~13,8 GiB, cabe en GPU de 16 GB.
  - 64K con KV q8_0/q4_0: 1,625 GiB adicionales.
  - 32K con KV q8_0/q8_0: 1,06 GiB adicionales.
  - 64K con KV bf16/f16: 4,00 GiB adicionales; requiere 24 GB o más.
- GPU recomendadas: RTX 5060 Ti 16 GB (configuración objetivo del autor), RTX 4090 24 GB, A100 40/80 GB, H100 80 GB (el autor reporta 19,30 GiB con 128K y `mmproj` en GPU).
- Cabe en GPU de consumo de 16 GB con la configuración recomendada (`--no-mmproj-offload` para liberar ~889 MiB del proyector de visión hacia RAM).
- Opciones de despliegue: `llama.cpp` (llama-server, llama-cli), con soporte de plantilla Jinja y API compatible con OpenAI. No se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Rendimiento estimado: 66/66 capas en GPU y ~68 tok/s en decodificación multimodal; 41–48 tok/s en pruebas de contexto largo de 64K; el paquete IQ4_XS histórico ocupa 14,37 GiB y la LoRA F16 separada 169 MiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B (según nombre; 88,3M en safetensors) | 64K (128K en GPU grande) | No disponible | Safetensors, GGUF oficial | Modelo original de Alibaba; sin persona ni fusión |
| Qwen3.8-27B-Stage1-v2-Miaomeng (este) | Igual que base | 64K | No disponible | GGUF 4,05 BPW + LoRA | Persona Miaomeng, multimodal, optimizado para 16 GB |
| Qwen3.8-27B-stage1-v2-IQ4_XS | Igual que base | 64K | No disponible | GGUF 4,586 BPW | Versión modular sin persona, con LoRA separada |
| Alternativas de rol local (p. ej. Llama 3.x 8B, Mistral 7B) | 7–8B | 8K–128K | Licencias variables | GGUF, safetensors | Menor tamaño y contexto; sin multimodal nativo en la mayoría |

No se dispone de datos de benchmarks comparativos verificados con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- El modelo está afinado para un personaje concreto ("Miaomeng") y su comportamiento fuera de ese perfil puede ser inconsistente; no es un modelo generalista.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- El número de parámetros reportado en safetensors (88.342.528) no concuerda con el nombre "27B" del modelo; este dato debe tratarse con cautela y verificarse antes de cualquier planificación de recursos.
- Riesgo de alucinación inherente a los modelos de lenguaje; las pruebas del autor se centran en identidad, rechazos y contexto, no en veracidad factual.
- Las pruebas de resistencia a jailbreak muestran 3/4 en el modo `no_think`, `low` y `medium`, lo que indica que no es robusto frente a intentos de manipulación.
- El rendimiento y la calidad dependen fuertemente de la cuantización (4,05 BPW) y de la configuración de KV cache; usar KV en bf16 dispara el uso de VRAM y puede provocar desbordamiento a CPU.
- La información sobre tool calling y function calling no está documentada; no debe asumirse su disponibilidad.
- El repositorio tiene pocas descargas (569) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hanyiyuxi/Qwen3.8-27B-Stage1-v2-Miaomeng-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentación de Qwen: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
