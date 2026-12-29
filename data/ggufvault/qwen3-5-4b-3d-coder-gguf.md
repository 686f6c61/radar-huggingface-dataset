# ggufvault/Qwen3.5-4B-3D-Coder-GGUF

## Resumen

`ggufvault/Qwen3.5-4B-3D-Coder-GGUF` es una colección de archivos GGUF cuantizados en K-Quants estáticos (Q6_K, Q5_K_M, Q4_K_M) del modelo `ccore/Qwen3.5-4B-3D-Coder`, un modelo multimodal de 4,2 mil millones de parámetros orientado a la generación de código Three.js y escenas 3D, derivado a su vez de `Qwen/Qwen3.5-4B`. La conversión la publica el usuario ggufvault y está pensada para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El interés práctico está en que empaqueta en un solo repositorio el modelo de visión-lenguaje (`pipeline_tag: image-text-to-text`) junto con el proyector multimodal en formato `mmproj`, lo que permite flujos de tipo imagen-o-texto a texto con el runtime estándar de llama.cpp. El modelo base está especializado en código 3D con Three.js, probablemente ajustado sobre el dataset `ccore/ThreeJS-3D-Scenes`.

La ficha se publica el 29 de diciembre de 2026 con 0 descargas y 0 likes, y un tamaño de repositorio de 10,1 GB que reparte entre las distintas variantes de cuantización y el proyector. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con torre de visión; familia Qwen3.5) |
| Parámetros totales | 4.205.751.296 según metadatos del Hub (la model card indica 4,54B) |
| Parámetros activos | no disponible (no se declara configuración MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos en este repo); IQ4_NL, IQ4_XS, IQ3_M y similares en el repo hermano `ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) + `mmproj` para visión; plantilla Jinja2 ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, es decir, un transformer multimodal de la familia Qwen3.5 que acepta texto e imágenes (y, según la plantilla de chat, también vídeo, con marcadores de visión y vídeo separados en el template). La plantilla ChatML incluye soporte de conteo de imágenes y vídeos y una rama específica para *thinking*, por lo que el modelo es compatible con etiquetas think heredadas de la línea Qwen3.

Los datos de entrenamiento originales y el proceso de ajuste no se detallan por encima del vínculo al dataset `ccore/ThreeJS-3D-Scenes`, asociado a la especialización en código Three.js y escenas 3D. No hay información sobre número de tokens, uso de RLHF o DPO ni innovaciones de atención. Sí se documenta el proceso de cuantización: conversión estática K-Quant con llama.cpp usando un corpus de calibración propio denominado `bartowski_v6` (GGUFVault v6 Hybrid), que combina chat multi-turno, llamadas a herramientas, razonamiento matemático y código (`Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML (`<|im_start|>`, `<|im_end|>` como tokens de parada).
- Generación de código Three.js y escenas 3D, especialización declarada del modelo base.
- Comprensión de imagen y vídeo en entrada (etiquetas de visión y vídeo en la plantilla) y respuesta en texto.
- Soporte de *function calling* / *tool calling* mediante formato `<tool_call>` con argumentos JSON en la plantilla de chat.
- Modo de razonamiento opcional de la línea Qwen3 (soporte "thinking-ready").
- Integración con runtimes locales sustitutos de API (`endpoints_compatible` en las etiquetas del Hub).
- Multilingüismo: no disponible (no se listan idiomas en los metadatos).

## Casos de uso

- **Generación de escenas Three.js en local:** el modelo puede emitir código JavaScript de Three.js a partir de una descripción textual, y su ajuste sobre el dataset de escenas 3D lo hace adecuado para prototipado de demos web sin depender de APIs externas.
- **Asistente de código 3D en el IDE:** integrado en extensiones compatibles con servidores locales tipo Ollama o llama.cpp, resuelve consultas sobre geometría, materiales, luces y animación en Three.js en una máquina de desarrollo.
- **Procesamiento de capturas como entrada:** al ser `image-text-to-text` con `mmproj`, permite hacer preguntas sobre una captura de una escena 3D y recibir una descripción o una corrección del código que la genera.
- **Generación de previsualizaciones en pipelines:** combinado con un servidor local, puede actuar como generador de código de demo en un flujo de CI que produzca ejemplos reproducibles de Three.js, con la salvedad de que necesita validación posterior.
- **Asistente con *tool calling* local:** la plantilla define explícitamente el bloque `<tool_call>`, así que puede orquestar herramientas locales en agentes sencillos sin salir del equipo.
- **Uso en entornos sin red o con requisitos de privacidad:** al ser cuantizaciones Q4-Q6 en GGUF, el modelo se ejecuta totalmente en local con Ollama o LM Studio, lo que encaja en escenarios con código propietario que no puede salir a servicios externos.
- **Experimentación docente y de evaluación de cuantizaciones:** el repo permite comparar Q4_K_M, Q5_K_M y Q6_K sobre la misma tarea de generación de escenas para medir la degradación por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados preliminares detallados en la información proporcionada. La model card referencia una figura denominada "The Bookbinding Bench" procedente del modelo base `ccore/Qwen3.5-4B-3D-Coder`, pero no se incluyen valores numéricos en el texto disponible, por lo que no se reproducen cifras.

| Benchmark | Resultado | Fuente |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |
| Bookbinding Bench | representado en figura; valores no disponibles | model card del modelo base |

## Requisitos de hardware

- **VRAM estimada para inferencia:** con aproximadamente 4,2 GB de pesos en FP16/BF16 sin cuantizar; en GGUF Q4_K_M cabría en torno a 2,5-3 GB de pesos más la caché KV y el proyector `mmproj`; Q5_K_M en torno a 3-3,5 GB; Q6_K en torno a 3,5-4,5 GB. Los valores exactos dependen de la longitud de contexto y de si se activa la torre de visión.
- **GPU recomendadas:** el modelo es pequeño; funciona cómodamente en RTX 4090, RTX 3090, RTX 4070 y tarjetas de 12-24 GB. Con cuantizaciones Q4_Q5 también hay margen en GPUs de 8-12 GB y en Apple Silicon con memoria unificada.
- **¿Cabe en consumer GPU?** Sí, en cualquier tarjeta con al menos 8 GB de VRAM si se usa Q4_K_M o Q5_K_M con contexto moderado; en Q6_K conviene contar con 12 GB.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, Jan y Open WebUI para el GGUF; también puede servirse con el runtime de Hugging Face, aunque la librería declarada en el repo es `transformers` con archivos GGUF. El soporte de `mmproj` es el que habilita la parte multimodal.
- **Latencia y throughput:** no disponible; no se han publicado mediciones para estas cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-3D-Coder-GGUF | ~4,2B (4,54B en card) | no disponible | Apache 2.0 | GGUF (Q6_K, Q5_K_M, Q4_K_M) + mmproj | Especializado en Three.js/3D; multimodal |
| ccore/Qwen3.5-4B-3D-Coder | ~4,2B | no disponible | Apache 2.0 | safetensors (modelo base) | Mismo modelo sin cuantizar; referencia para evaluar la pérdida por cuantización |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Apache 2.0 | safetensors | Modelo de origen de la familia; no especializado en 3D |
| ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF | ~4,2B | no disponible | Apache 2.0 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M…) | Variante con cuantizaciones ponderadas iMatriz |

## Limitaciones y advertencias

- **Sesgos:** no disponible; el autor no documenta análisis de sesgo.
- **Riesgo de alucinación:** al estar especializado en código Three.js y conducido por una plantilla de chat que admite razonamiento, puede generar APIs o parámetros de Three.js inventados o desactualizados; cualquier código generado debe validarse antes de ejecutarse.
- **Cuantización y multimodalidad:** la conversión a K-Quants puede degradar la calidad del proyector de visión en mayor medida que la del LLM de texto; conviene comprobar la salida con `mmproj` en tareas reales antes de usarlo en producción.
- **Idiomas:** no se documentan los idiomas soportados; no se puede asumir un rendimiento multilingüe uniforme.
- **Contexto:** no se especifica la longitud de contexto; el uso de cuantizaciones de 4 bits con contextos largos puede provocar degradación de calidad, y la VRAM crece con la caché KV.
- **Ficha y madurez:** el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha; no hay mediciones de calidad para las cuantizaciones concretas ni informes de terceros.
- **Licencia:** Apache 2.0 permite uso comercial, pero las obligaciones de atribución y aviso se mantienen; conviene revisar también la licencia del modelo base antes de redistribuir.
- **Tamaño del repo:** 10,1 GB para el conjunto de archivos; aparte del GGUF elegido, el proyector `mmproj` es necesario para la parte de imagen y vídeo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-3D-Coder-GGUF
- Modelo base cuantizado: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo de origen de la familia: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio hermano con cuantizaciones iQuant: https://huggingface.co/ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca citados en la model card: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Dataset de escenas 3D citado en los metadatos: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
