# AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit

## Resumen

KTS-Bilge-9B-Reasoning-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo experimental KTS-Bilge-9B-Reasoning, un modelo de razonamiento bilingue turco-ingles desarrollado por el autor independiente AlperKTS sobre la base BILGEM-AI/Bilge-9B-base. El modelo original parte de una arquitectura de tipo Qwen3 (segun los tags del repositorio) y ha sido afinado con instrucciones y datos de razonamiento en turco, incluyendo conjuntos de cadena de pensamiento y pares DPO.

Esta version concreta aplica cuantizacion de 4 bits con `group_size=64` y `lm_head` en 8 bits, reduciendo el peso del repositorio a unos 5,4 GB y el uso de memoria a aproximadamente 5,3 GB, lo que permite ejecutarlo en Macs con memoria unificada de 8 a 16 GB mediante mlx-lm o LM Studio. Es relevante para desarrolladores que necesitan un modelo de razonamiento en turco que corra localmente en hardware de consumo Apple, sin depender de GPUs NVIDIA.

El modelo soporta modos de pensamiento configurables (`off`, `low`, `medium`, `high`) mediante `reasoning_effort` y `enable_thinking`, y esta pensado como una version experimental de comunidad, no como un producto certificado. La licencia es `bilge-community-1.0`, propia del ecosistema Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags), con modo de razonamiento |
| Parametros totales | 9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (`group_size=64`, `lm_head` 8-bit); existen variantes BF16, GGUF, MLX 8-bit, FP8 y NVFP4 en la serie |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es BILGEM-AI/Bilge-9B-base, sobre el que AlperKTS realizo un afinado para razonamiento e instrucciones. Los tags indican arquitectura de la familia Qwen3, con soporte nativo de modo de pensamiento controlable mediante parametros de plantilla de chat (`enable_thinking`, `reasoning_effort`). La model card menciona etiquetas think para delimitar los bloques de razonamiento, que LM Studio y ml-lm pueden parsear automaticamente.

El entrenamiento se apoya en una mezcla de datasets en turco: instrucciones generales (Marul-SFT-TR, Turkish-SFT-Dataset, Turkce-Atlas-Instruct), conversacion (turkish-chat-max-25k, turkish-chat-sft-v3), cadena de pensamiento (Turkish-CoT-Instruct-Dataset, ThinkingData-200K-Turkish), preguntas de examen universitario, TQuAD2 para comprension lectora, y varios conjuntos de pares DPO (incluyendo Turkish-STEM-DPO, orca_dpo_pairs-tr y un dataset de seguimiento de restricciones). No se especifican en la informacion proporcionada el numero total de tokens de entrenamiento ni la composicion exacta por porcentajes.

La innovacion principal de esta variante es la cuantizacion MLX optimizada para Apple Silicon, con `group_size=64` y `lm_head` en 8 bits para preservar calidad en la capa de salida, manteniendo el modelo en unos 5,3 GB de memoria.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modos de pensamiento configurables (`off`, `low`, `medium`, `high`).
- Razonamiento matematico y algoritmico (el modo `medium` esta recomendado para matematicas y codigo).
- Comprension lectora y respuesta a preguntas (entrenado con TQuAD2).
- Conversacion multi-turno en turco e ingles.
- Seguimiento de instrucciones y restricciones (datos DPO de constraint following).
- Resolucion de preguntas tipo examen (datos de examenes universitarios turcos).
- Capacidad bilingue turco-ingles; no se documentan otros idiomas.
- Integracion con LM Studio y servidor compatible con API OpenAI via `mlx_lm.server`.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia tecnica en turco: el modelo puede mantener conversaciones multi-turno y responder dudas tecnicas cotidianas usando el modo `low`, adecuado para respuestas rapidas sin razonamiento extenso.
- Tutoria educativa: entrenado con preguntas de examen universitario y TQuAD2, puede resolver y explicar problemas de examen y comprension lectora en turco.
- Razonamiento matematico paso a paso: con `reasoning_effort="medium"` puede abordar problemas de algebra y logica multi-paso, util en herramientas de estudio o validacion de ejercicios.
- Prototipado local en Mac: gracias a sus ~5,3 GB de memoria, sirve para desarrollar y probar aplicaciones de IA generativa en un Mac de 8-16 GB sin GPU dedicada, usando mlx-lm o LM Studio.
- Generacion de codigo y explicaciones algoritmicas: el modo `medium` esta orientado a matematicas y codigo, por lo que puede asistir en tareas de programacion y explicacion de algoritmos en turco.
- Servicio local compatible con OpenAI: mediante `mlx_lm.server` se puede exponer como endpoint `/v1` y conectar herramientas existentes que usen el SDK de OpenAI, util para demos y entornos de desarrollo aislados.
- Investigacion en NLP turco: como modelo experimental de comunidad, sirve para experimentar con modos de razonamiento y evaluar el comportamiento de la familia Bilge en tareas turcas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: aproximadamente 5,3 GB para la variante MLX 4-bit (dato de la model card); el repositorio ocupa 5,4 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada de 8 a 16 GB segun la model card.
- No cabe en GPUs NVIDIA con el runtime MLX; para esas plataformas el autor ofrece variantes GGUF, FP8 y NVFP4 de la serie.
- Opciones de despliegue: `mlx_lm.generate` (CLI), `mlx_lm.server` (API compatible con OpenAI), Python con `mlx_lm`, y LM Studio en Mac.
- Parametros de muestreo recomendados: `temperature=0.6`, `top_p=0.95`, `top_k=20`, `repetition_penalty=1.0`, `presence_penalty=0.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-MLX-4bit | 9B (no verificado) | no disponible | MLX 4-bit (Apple Silicon) | bilge-community-1.0 | Experimental, bilingue tr/en |
| KTS-Bilge-9B-Reasoning (BF16) | 9B (no verificado) | no disponible | safetensors BF16 | bilge-community-1.0 | Version completa del mismo autor, mayor precision |
| KTS-Bilge-9B-Reasoning-GGUF | 9B (no verificado) | no disponible | GGUF (CPU/NVIDIA) | bilge-community-1.0 | Misma base, para llama.cpp y similares |
| KTS-Bilge-9B-Sohbet | 9B (no verificado) | no disponible | safetensors / GGUF | bilge-community-1.0 | Variante orientada a conversacion del mismo autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de otros autores.

## Limitaciones y advertencias

- Modelo experimental de comunidad: la model card advierte explicitamente que no debe usarse para decisiones criticas (medicas, legales o financieras).
- No es una publicacion oficial de TUBITAK ni de TUBITAK BILGEM; no cuenta con aprobacion ni certificacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el caracter experimental y la cuantizacion a 4 bits.
- Cobertura limitada a turco e ingles; no se documentan otros idiomas.
- La longitud de contexto no esta especificada en la informacion disponible.
- La licencia `bilge-community-1.0` es propia y distinta de licencias estandar; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- La cuantizacion 4-bit puede degradar ligeramente la calidad frente a la version BF16, especialmente en tareas de razonamiento complejo.
- El recuento de parametros (9B) procede del nombre del modelo y no esta verificado; no debe inferirse VRAM ni tamano a partir de el.
- Solo funciona con el runtime MLX en Apple Silicon para esta variante concreta.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Modelo base BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Variante FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Variante conversacional: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Variante conversacional GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio de licencia (LICENSE): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit/blob/main/NOTICE
- Marcas (TRADEMARK.md): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit/blob/main/TRADEMARK.md
