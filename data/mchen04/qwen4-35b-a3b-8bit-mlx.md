# mchen04/Qwen4-35B-A3B-8bit-MLX

## Resumen

Qwen4-35B-A3B-8bit-MLX es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario mchen04. Se trata de un modelo de lenguaje y visión con arquitectura Mixture-of-Experts (MoE) que conserva tanto las capacidades de texto como las de imagen, empaquetado específicamente para su ejecución en Apple Silicon mediante la librería mlx-vlm. El checkpoint mantiene la totalidad de los expertos del modelo base (sin poda) y aplica cuantización de 8 bits con tamaño de grupo 64.

La innovación principal de esta build es la gestión de la tabla PLE (n-gram PLE) del modelo base: en lugar de mantenerla residente en memoria unificada, se almacena en un fichero externo con mmap (`ple-store.json`), lo que permite ejecutar un modelo de 35.484 millones de parámetros en Macs con 24 GiB de RAM con un pico de memoria MLX de solo 9,36 GiB. El checkpoint ocupa 56,99 GiB en disco, con 35,48 GiB de pesos residentes y 21,46 GiB correspondientes al store PLE externo.

Es relevante para desarrolladores que quieran probar un modelo MoE de gran tamaño con capacidades multimodales en hardware de consumo Apple, sin necesidad de GPUs dedicadas. La licencia es Apache-2.0 y el modelo base es Qwen/Qwen4-35B-A3B, revisión 849378c8db0d.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, vision-language (qwen4_moe) |
| Parametros totales | 35.484.178.323 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado hasta 4096 tokens en la model card) |
| Tipos de cuantizacion | 8 bits MLX, group size 64 (bits efectivos 8,590 residente / 8,740 incluyendo PLE) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) + store PLE externo en `ple-store.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con atención transformer y capacidades multimodales (image-text-to-text), según indican los tags `qwen4_moe` y `vision-language`. Esta build concreta no modifica la arquitectura: aplica cuantización de 8 bits sobre los pesos originales sin podar ningún experto y traslada la tabla PLE (n-gram PLE) a un almacén externo con mmap referenciado desde `text_config.ple_storage`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO, ya que la model card de esta cuantización no los detalla. La innovación técnica destacable de esta build es el cargador de memoria acotada (`run_bounded.py`) que permite operar el modelo en Macs de 24 GiB manteniendo los pesos residentes en 35,48 GiB y el store PLE fuera de la memoria GPU cableada. El repositorio incluye `reproduce.py` y el directorio `recipe/` para reproducir la inferencia y verificar la reconstrucción.

## Capacidades

- Generación de texto y respuesta a preguntas (evaluado con 9/10 aciertos en QA de texto held-out).
- Comprensión de imágenes y respuesta visual (image-text-to-text; 4/4 en QA de visión held-out).
- Razonamiento multimodal combinando entrada de imagen y texto en el mismo prompt.
- Inferencia en Apple Silicon mediante mlx-vlm, con soporte de decodificación greedy (temperature=0.0) verificada.
- Ejecución en memoria acotada mediante el loader incluido, apta para equipos con 24 GiB de RAM unificada.
- Soporte de tool calling, function calling, agentes multi-paso, modo thinking y capacidades de audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de preguntas y respuestas sobre documentos con componente visual: el modelo acepta pares imagen-texto, por lo que puede responder preguntas sobre capturas, diagramas o documentos escaneados en un Mac de 24 GiB usando el loader acotado.
- Prototipado de aplicaciones multimodales en Apple Silicon: desarrolladores que quieran validar flujos image-text-to-text sin GPU dedicada pueden ejecutar el checkpoint con mlx-vlm y el fichero PLE externo, manteniendo el pico de memoria por debajo de 10 GiB.
- Evaluación local de modelos MoE de gran tamaño: útil para investigadores que necesiten comparar el comportamiento de un MoE de 35B en hardware de consumo antes de desplegarlo en infraestructura mayor.
- Generación de descripciones y análisis de imágenes en local: al preservar las capacidades de visión del modelo base, sirve para tareas de captioning o inspección visual en entornos sin conectividad.
- Pruebas de calidad de cuantización: la build incluye métricas de perplejidad (3,419) y QA held-out, lo que permite comparar el impacto de 8 bits frente a las variantes 6-bit y 4-bit de la misma colección.
- Docencia y experimentación con decodificación greedy: la model card documenta velocidades de prompt y decode por longitud de contexto (128, 1024 y 4096 tokens), lo que facilita planificar ejercicios y demos reproducibles.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un Apple M4 Mac mini con 24 GiB de RAM unificada, macOS 26.2, mlx 0.32.5, mlx-vlm 0.8.2 y transformers 5.26.0:

| Metrica | Valor |
|---|---|
| Tamano en disco | 56,99 GiB |
| Pesos residentes | 35,48 GiB |
| Store PLE externo | 21,46 GiB |
| Bits efectivos por peso (residente) | 8,590 |
| Bits efectivos por peso (incl. PLE) | 8,740 |
| Perplejidad held-out (seed 42) | 3,419 |
| QA de texto held-out | 9/10 (90,0%) |
| QA de visión held-out | 4/4 (100,0%) |
| Pico de memoria MLX | 9,36 GiB |

Velocidad por longitud de contexto (decodificación greedy, max_tokens=64):

| Contexto | Tokens de prompt | Prompt tok/s mediana (min-max) | Decode tok/s mediana (min-max) | Tokens generados | Pico memoria MLX | Errores |
|---|---|---|---|---|---|---|
| 128 | 153 | 2,6 (2,6-2,6) | 1,6 (1,6-1,6) | 64 (64-64) | 7,95 GiB | 0 |
| 1024 | 1002 | 10,9 (10,8-10,9) | 1,6 (1,5-1,6) | 64 (64-64) | 8,59 GiB | 0 |
| 4096 | 3912 | 20,1 (20,0-20,3) | 1,5 (1,5-1,5) | 64 (64-64) | 9,36 GiB | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pesos residentes de 35,48 GiB; con el loader acotado (`--cache-gib 10`) el pico de memoria MLX medido es de 9,36 GiB en contexto de 4096 tokens.
- Almacenamiento: 56,99 GiB en disco para el checkpoint completo, incluyendo el store PLE externo de 21,46 GiB.
- GPU recomendadas: Apple Silicon (M4 Mac mini de 24 GiB validado en la model card); no se documentan GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada; requiere el loader acotado en equipos de 24 GiB, o mlx-vlm estándar si el Mac dispone de RAM suficiente para los 35,48 GiB residentes más la caché KV.
- Opciones de despliegue: mlx-vlm (versión fijada a un commit concreto), script `run_bounded.py` incluido, `reproduce.py` para inferencia y verificación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 1,5-1,6 tok/s y prompt de 2,6 a 20,1 tok/s según contexto, medidos en M4 de 24 GiB con decodificación greedy.

## Comparativa con modelos similares

Comparativa dentro de la misma colección de builds MLX del modelo base Qwen4-35B-A3B:

| Edicion | Estado | Modo (Mac 24 GiB) | Disco | Pesos residentes | Pico RAM MLX |
|---|---|---|---|---|---|
| BF16 (lossless) | verificado | bounded | 105,84 GiB | 105,84 GiB | 14,03 GiB |
| 8-bit (esta build) | verificado | bounded | 56,99 GiB | 35,48 GiB | 9,36 GiB |
| 6-bit | verificado | bounded | 44,07 GiB | 27,34 GiB | 8,96 GiB |
| 4-bit | verificado | bounded | 31,15 GiB | 19,19 GiB | 9,70 GiB |
| REAP192 8-bit | verificado | bounded | 49,02 GiB | 27,51 GiB | 9,35 GiB |
| REAP192 4-bit | verificado | resident | 26,92 GiB | 14,96 GiB | 17,32 GiB |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores (por ejemplo, otros MoE de 30-40B) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una pérdida de calidad medible: perplejidad held-out de 3,419 y QA de texto de 9/10, no equivalente al modelo BF16.
- El modelo base no incluye información sobre sesgos, idiomas soportados ni riesgos de alucinación en esta model card; deben asumirse los del modelo Qwen4-35B-A3B original.
- La longitud de contexto no está documentada; las pruebas solo cubren hasta 4096 tokens.
- El rendimiento es bajo para uso interactivo: 1,5-1,6 tok/s de decodificación en M4 de 24 GiB, lo que limita su uso a prototipos y evaluación, no a producción de baja latencia.
- Requiere versiones muy concretas del stack (mlx 0.32.5, mlx-vlm en un commit específico, transformers 5.26.0, huggingface_hub 2.5.0); otras versiones pueden no funcionar.
- El store PLE externo (`ple-store.json`) debe descargarse junto con los pesos; sin él el modelo no es funcional.
- Las variantes 1-bit y 2-bit no se publicaron por falta de soporte o colapso de calidad; no deben sustituirse por builds no verificadas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Build BF16: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Build 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Build 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Build REAP192 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
