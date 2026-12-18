# ggufvault/Qwen3.5-0.8B-i1-GGUF

## Resumen

Qwen3.5-0.8B-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario ggufvault. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura `Qwen3_5ForConditionalGeneration`, orientado a conversación, visión y generación de texto, con 772.845.888 parámetros según los metadatos del Hub (la model card indica 873M). Su relevancia radica en que permite ejecutar un modelo multimodal de menos de mil millones de parámetros en hardware de consumo mediante llama.cpp, Ollama, LM Studio y motores compatibles.

El repositorio ofrece cuantizaciones con método iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`), una técnica de cuantización ponderada que protege tensores sensibles para reducir la pérdida de calidad frente a cuantizaciones estáticas. El modelo base se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos.

Esta ficha se centra en la versión cuantizada publicada por ggufvault; los detalles de entrenamiento y benchmarks del modelo original no se incluyen en la información disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 772.845.888 (metadatos Hub); 873M según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano ggufvault/Qwen3.5-0.8B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, una variante multimodal de la familia Qwen3.5 que procesa entradas de texto e imagen. La model card de esta cuantización no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto del modelo original; tampoco especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Toda esa información se considera no disponible en la documentación proporcionada.

La cuantización se ha realizado con llama.cpp mediante el método iMatrix, que aplica una ponderación por importancia a los tensores antes de cuantizar. El perfil de cuantización se describe como "tensor-protected" (`sota_protect`) con el corpus de referencia `bartowski_v6`, una mezcla híbrida de chat, tool calling, código y chain-of-thought. El proceso de calibración usó `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibración, combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El repositorio incluye además un fichero mmproj para el proyector multimodal, necesario para el procesamiento de imágenes en llama.cpp.

## Capacidades

- Generación de texto conversacional con plantilla ChatML compatible con modo thinking (etiquetas think).
- Procesamiento de imágenes y texto (pipeline image-text-to-text), con soporte de marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` en la plantilla.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidad de razonamiento multi-paso y chain-of-thought, según la calibración con datos de CoT.
- Generación de código, evidenciada por la inclusión de `python_code_instructions_18k_alpaca` en el corpus de calibración.
- Razonamiento matemático básico, con datos de GSM8K en la calibración.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con endpoints y motores de inferencia locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente conversacional local en portátil o equipo de sobremesa: con menos de 1.000 millones de parámetros y cuantización IQ4, el modelo cabe en GPU de consumo y permite mantener conversaciones multi-turno con la plantilla ChatML incluida en el GGUF.
- Descripción y análisis de imágenes en aplicaciones de accesibilidad: el fichero mmproj permite procesar imágenes junto a texto para generar descripciones o responder preguntas sobre capturas y fotografías.
- Automatización de atención al cliente en entornos con privacidad estricta: al ejecutarse en local sin llamadas a la nube, es adecuado para sectores regulados donde los datos no pueden salir del perímetro.
- Integración de tool calling en asistentes personales: el formato `<tool_call>` permite que el modelo invoque funciones (calendario, búsqueda, cálculos) en flujos de agente sencillos.
- Generación de código asistida en editores locales: el modelo puede completar fragmentos o explicar código dentro de extensiones que consuman GGUF vía llama.cpp.
- Educación y tutoría matemática básica: la calibración con GSM8K sugiere capacidad para resolver problemas aritméticos paso a paso en un entorno sin conexión.
- Prototipado rápido de pipelines multimodales: sirve como modelo de referencia de bajo coste antes de escalar a modelos mayores en producción.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre IQ3_M, IQ4_XS e IQ4_NL en tareas de chat y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,8 GB para IQ3_M, 0,7-1,0 GB para IQ4_XS e IQ4_NL, más el proyector mmproj (unos cientos de MB adicionales para visión).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; también funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio completo: 1,8 GB, que incluye todas las variantes de cuantización y el mmproj.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-i1-GGUF (este repo) | 772.845.888 (metadatos Hub) | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 772.845.888 | no disponible | apache-2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-0.8B-GGUF (K-quants estándar) | 772.845.888 | no disponible | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |

La comparativa con modelos de otras familias (por ejemplo, Llama 3.2 1B o Gemma 2B) no está disponible en la documentación proporcionada; la única referencia directa es el modelo base y el repositorio hermano de cuantizaciones estáticas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base no documenta sesgos en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de menos de mil millones de parámetros; la cuantización IQ3_M puede incrementar la pérdida de precisión.
- Limitaciones de contexto e idioma: no se especifican ni la longitud de contexto ni los idiomas soportados; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y de los datasets de calibración.
- La cuantización IQ3_M reduce la calidad frente a IQ4_XS e IQ4_NL; para tareas sensibles se recomienda IQ4_NL o las K-quants estándar del repositorio hermano.
- El procesamiento de imágenes requiere cargar el fichero mmproj, lo que añade memoria y complejidad de despliegue en llama.cpp.
- Los metadatos del Hub indican 772.845.888 parámetros mientras que la model card indica 873M; esta discrepancia debe tenerse en cuenta al planificar recursos.
- No se han publicado benchmarks oficiales para esta cuantización, por lo que las afirmaciones de calidad deben validarse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Base upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio hermano (K-quants estándar): https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
