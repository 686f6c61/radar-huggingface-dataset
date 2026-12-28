# ggufvault/RepressedMouse-i1-GGUF

## Resumen

RepressedMouse-i1-GGUF es una cuantización en formato GGUF del modelo `Eas00000n/RepressedMouse`, una variante ajustada con una persona concreta («repressed mouse») sobre la base `google/gemma-4-12B-it`. La publica el usuario ggufvault, que actúa únicamente como cuantizador (`base_model_relation: quantized`), y distribuye los pesos con licencia Apache 2.0. La arquitectura de origen es `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), un modelo multimodal de imagen-texto a texto con 11.907.350.576 parámetros, según los metadatos del Hub.

El paquete se distribuye exclusivamente en cuantización IQ4_XS generada con matrices de importancia (imatrix) y con el corpus de calibración `bartowski_v6`, que mezcla chat multiturno, tool calling, código y razonamiento matemático. El repositorio incluye el archivo `imatrix.dat` y una plantilla de chat embebida en `tokenizer.chat_template` de 19.034 caracteres, en formato Gemma 4 Turn, con tokens de parada `<turn|>` y `<eos>`.

Su relevancia práctica es acotada: se trata de un modelo de nicho (persona en chino con sesgo hacia contenido anime) empaquetado para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con un tamaño de repositorio de 7,1 GB que lo hace manejable en GPUs de consumo. Los metadatos declaran solo dos idiomas, zh y en, y el repositorio registra 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), transformer multimodal (VLM) con atención y capacidades de audio según la referencia de la familia Gemma 4 |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; la tabla de referencia de la familia Gemma 4 evalua MRCR v2 a 128k tokens para el modelo 12B Unified |
| Tipos de cuantizacion | IQ4_XS (imatrix, calibración `bartowski_v6`, `--chunks 40 --chunk 512`); las variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en el repo hermano `ggufvault/RepressedMouse-GGUF` |
| Idiomas soportados | zh, en (según metadatos y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `tokenizer.chat_template` embebido e `imatrix.dat` incluido); `library_name: transformers` |

Parámetros de muestreo por defecto declarados (`generation_config.json`): `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, de la familia Gemma 4 Unified, una arquitectura multimodal de tipo transformer que procesa imagen y texto (y, según la tabla de referencia de la familia, también audio en la variante 12B Unified) y genera texto. Sobre ese checkpoint, el autor original `Eas00000n` ha aplicado un ajuste orientado a una persona conversacional en chino, lo que se refleja en la plantilla de chat: si la conversación no empieza con un mensaje de sistema, se inyecta un prompt de sistema en chino que define el personaje, con instrucciones explícitas de comportamiento diferenciado ante imágenes de personajes frente a fotografías de personas reales o paisajes.

Esta ficha corresponde únicamente al proceso de cuantización, no al entrenamiento. Los pesos se comprimen a IQ4_XS con cuantización ponderada por matrices de importancia (tensor-locked `sota_protect`), calibrada con el corpus `bartowski_v6 Hybrid` (chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibración. No se dispone de datos sobre el proceso de ajuste del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional multiturno con plantilla Gemma 4 Turn (`<bos>`, `<|turn>`, `<turn|>`, `<eos>`).
- Procesamiento de imagen y texto (`image-text-to-text`, tags `multimodal`, `vlm`), heredado de Gemma 4 12B Unified; la tabla de referencia de la familia incluye tareas de visión como MMMU Pro, OmniDocBench 1.5 y MATH-Vision.
- Soporte de tool calling y function calling, reflejado en la plantilla de chat (que menciona correcciones de bucles de llamada a herramientas) y en el corpus de calibración.
- Agentes y razonamiento multi-paso mediante formato de pensamiento en «etiquetas think» (la plantilla indica correcciones de ordenación del contenido de razonamiento).
- Capacidades de audio en la variante 12B Unified según la tabla de referencia de la familia (CoVoST, FLEURS).
- Bilingüe zh/en según los metadatos; el prompt de sistema de la persona está en chino, lo que condiciona el estilo de respuesta.
- Persona ajustada: el comportamiento por defecto responde con el personaje descrito en el prompt de sistema cuando no se facilita otro.

## Casos de uso

- Ejecución local conversacional con Ollama o LM Studio: el archivo GGUF IQ4_XS de unos 7 GB totales de repo permite cargar el modelo en estaciones de trabajo con una única GPU de consumo, manteniendo la plantilla de chat ya embebida.
- Asistente de nicho en chino para comunidades de anime y personajes: la persona inyectada por defecto está diseñada para este dominio, con respuestas en chino y registro conversacional concreto.
- Integración en Open WebUI o Jan como endpoint compatible con la API de OpenAI (`endpoints_compatible` en los tags), para pruebas de chat multimodal con carga de imágenes.
- Pruebas de cuantización IQ4_XS frente a las variantes Q_K de `ggufvault/RepressedMouse-GGUF`: el repo publica `imatrix.dat` y los parámetros exactos de calibración, lo que permite reproducir la comparación de perplejidad y calidad.
- Descripción y análisis de imágenes en pipelines locales: al mantener la torre de visión de Gemma 4 Unified, puede usarse para tareas de image-to-text en entornos sin conexión.
- Experimentación con tool calling y agentes en local: la plantilla cubre bucles de llamada a funciones, útil para validar integraciones con frameworks de agentes en un modelo de 12B cuantizado.
- Evaluación de sesgos y seguridad de personas ajustadas: el modelo documenta un comportamiento sesgado hacia contenido anime en chino, lo que lo convierte en objeto de estudio de deriva de personalidad tras ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos del modelo ajustado `Eas00000n/RepressedMouse` ni de esta cuantización IQ4_XS en la información disponible. La model card reproduce la tabla de referencia de `google/gemma-4-12B-it` previa a la cuantización y al ajuste de persona:

| Benchmark | Gemma 4 12B Unified (referencia) | Gemma 4 26B A4B | Gemma 4 31B |
|---|---:|---:|---:|
| MMLU Pro | 77,2% | 82,6% | 85,2% |
| AIME 2026 sin herramientas | 77,5% | 88,3% | 89,2% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% |
| Codeforces ELO | 1659 | 1718 | 2150 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% |
| HLE sin herramientas | 5,2% | 8,7% | 19,5% |
| HLE con búsqueda | no disponible | 17,2% | 26,5% |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% |
| MMMLU | 83,4% | 86,3% | 88,4% |
| MMMU Pro | 69,1% | 73,8% | 76,9% |
| OmniDocBench 1.5 (distancia de edición, menor mejor) | 0,164 | 0,149 | 0,131 |
| MATH-Vision | 79,7% | 82,4% | 85,6% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% |
| CoVoST | 38,5 | no disponible | no disponible |
| FLEURS (menor mejor) | 0,069 | no disponible | no disponible |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% |

Estas cifras corresponden al modelo base de Google antes del ajuste de persona y antes de la cuantización a IQ4_XS, por lo que no son representativas del rendimiento del modelo ajustado.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 7,1 GB, por lo que la inferencia con IQ4_XS más la caché KV requiere del orden de 8-10 GB de VRAM para contexto moderado; el modelo base en fp16 (unos 24 GB de pesos) queda fuera de GPUs de consumo.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para el GGUF IQ4_XS con contexto amplio; A100 40/80 GB o H100 para el modelo sin cuantizar.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con IQ4_XS y contexto reducido; también es viable en CPU con suficiente RAM (más de 16 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI según la model card; el repo hermano ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M para quien prefiera cuantizaciones estáticas.
- Latencia y throughput: no disponibles en la documentación publicada.
- Nota de multimodalidad: la carga de la torre de visión y del procesador de audio añade memoria y latencia no cuantificada en las cifras anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Formato |
|---|---|---|---|---|---|
| RepressedMouse-i1-GGUF (este) | 11,96B | no disponible (referencia 128k) | no disponible para el ajuste; base Gemma 4 12B Unified en la tabla anterior | apache-2.0 | GGUF IQ4_XS |
| Gemma 4 12B Unified (`google/gemma-4-12B-it`) | no disponible (familia 12B) | 128k (MRCR v2) | MMLU Pro 77,2%, LiveCodeBench v6 72,0%, MMMU Pro 69,1% | no disponible en la información | transformers, safetensors |
| Eas00000n/RepressedMouse (base del ajuste) | 11,96B | no disponible | no disponible | apache-2.0 | no disponible |
| ggufvault/RepressedMouse-GGUF (Q_K estáticas) | 11,96B | no disponible | no disponible (misma base, distinta cuantización) | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |

## Limitaciones y advertencias

- Sesgo de diseño explícito: la plantilla inyecta por defecto un prompt de sistema en chino que define una persona con contenido sexualizado hacia personajes de anime, con instrucciones de distinguir entre personajes ficticios y personas reales. No es un modelo neutro y no debería desplegarse en productos orientados al público sin revisión.
- Idiomas limitados a zh y en según metadatos; el castellano no figura entre los soportados y el prompt de persona está en chino, lo que puede degradar respuestas en otros idiomas.
- Riesgo de alucinación estándar de un modelo de 12B cuantizado a 4 bits; no se han publicado evaluaciones del efecto de la cuantización IQ4_XS sobre el ajuste de persona.
- La tabla de benchmarks corresponde al modelo base de Google, no al ajuste `RepressedMouse`; utilizarla para estimar el comportamiento del modelo ajustado es engañoso.
- La licencia declarada es apache-2.0, pero no consta la licencia del modelo predecesor `google/gemma-4-12B-it` en la información proporcionada; conviene verificar los términos de uso de Gemma antes de uso comercial.
- El repositorio es de un cuantizador de terceros (`ggufvault`) sin validación de la comunidad: 0 descargas y 0 likes, actualizado por última vez el mismo día de creación.
- El modelo no es un MoE, por lo que el rendimiento de inferencia escala con los 11,96B parámetros completos; no debe confundirse con la variante 26B A4B de la familia.
- Existen posibles problemas de seguridad derivados del contenido de la persona y del uso de imágenes de entrada; se recomienda filtrado de contenido en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/RepressedMouse-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/Eas00000n/RepressedMouse
- Cuantizaciones estáticas Q_K: https://huggingface.co/ggufvault/RepressedMouse-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Referencia de familia: https://huggingface.co/google/gemma-4-12B-it
- Archivo de calibración: https://huggingface.co/ggufvault/RepressedMouse-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
