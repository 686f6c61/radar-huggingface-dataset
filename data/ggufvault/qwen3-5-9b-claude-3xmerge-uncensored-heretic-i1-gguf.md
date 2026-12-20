# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF

## Resumen

Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF es una cuantización en formato GGUF del modelo base `xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic`, publicada por el usuario ggufvault. Se trata de un merge de tres variantes de Qwen3.5 de 9B afinadas con trazas de razonamiento y código de modelos tipo Claude, al que además se le ha aplicado un proceso de "abliteración" (etiquetado como heretic/uncensored) para reducir los rechazos del modelo. El resultado es un modelo de 9,41B parámetros orientado a generación de texto, razonamiento, programación y flujos agénticos, con plantilla de chat ChatML y soporte para tool calling.

La relevancia de esta ficha radica en que ofrece una versión lista para ejecutar en local con llama.cpp, Ollama, LM Studio o Jan mediante cuantización IQ4_XS con protección de tensores de salida y embeddings en Q8_0. El autor reporta una reducción drástica de rechazos (de 99/100 en el modelo original a 1/100 en el modelo heretic) con una divergencia KL de 0,0205 respecto al original, lo que indica que la modificación de comportamiento es moderada en términos de distribución de probabilidad.

Al estar cuantizado con iMatrix y un corpus de calibración híbrido (chat, herramientas, código y cadena de pensamiento), el modelo está pensado para despliegues locales con recursos limitados, manteniendo capacidad de razonamiento y uso de herramientas. No obstante, la información pública disponible es escasa: no se detallan idiomas soportados, longitud de contexto ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 9,41B (9.197.093.888 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiqueta long-context sin cifra concreta) |
| Tipos de cuantizacion | IQ4_XS (iMatrix); el autor remite a otra repo con Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 con 9,41B parámetros, identificado en la model card como `Qwen3_5ForConditionalGeneration`. La plantilla Jinja2 embebida incluye lógica para conteo de imágenes y vídeos (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), lo que sugiere que la arquitectura base contempla entradas multimodales, aunque no se confirma que esta cuantización conserve capacidades de visión operativas.

El modelo base es un merge de tres variantes (`Claude-3xMerge`) afinadas sobre conjuntos de datos de trazas de razonamiento y código: `armand0e/claude-fable-5-claude-code`, `lambda/hermes-agent-reasoning-traces`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `Jackrong/Claude-opus-4.6-TraceInversion-9000x`. Sobre ese merge se aplicó un proceso de modificación de comportamiento ("heretic") con los parámetros reportados: `start_layer_index=16`, `end_layer_index=23`, `preserve_good_behavior_weight=0.6496`, `steer_bad_behavior_weight=0.0006`, `overcorrect_relative_weight=0.9719` y `neighbor_count=14`. La cuantización IQ4_XS se realizó con iMatrix y un corpus de calibración híbrido (`bartowski_v6`) que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con protección Q8_0 en tensores de salida y embeddings.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y cadena de pensamiento (etiquetas think, según la model card "Thinking-Ready").
- Programación y generación de código, reforzada por los datasets de trazas de Claude Code.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos.
- Flujos agénticos y razonamiento multi-paso (etiqueta agentic).
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Capacidad de visión: la plantilla incluye marcadores de imagen y vídeo, pero no se confirma que la cuantización IQ4_XS preserve el proyector multimodal.
- Comportamiento "uncensored": reducción de rechazos reportada (1/100 frente a 99/100 del original).

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código en un IDE o terminal gracias a su afinado con trazas de Claude Code y su soporte de tool calling, integrándose en flujos de autocompletado o revisión de parches.
- Agente autónomo con herramientas: mediante el formato `<tool_call>` en JSON, puede orquestar llamadas a APIs, ejecutar comandos o consultar bases de datos en pipelines multi-paso.
- Chat conversacional sin filtros en entornos de investigación: la reducción de rechazos lo hace adecuado para estudiar comportamiento de modelos, red teaming o generación de contenido sensible en contextos controlados.
- Razonamiento matemático asistido: el corpus de calibración incluye GSM8K y el modelo está etiquetado como reasoning, por lo que puede resolver problemas aritméticos paso a paso con etiquetas think.
- Despliegue en estación de trabajo con GPU de consumo: al estar en GGUF IQ4_XS (repo de 6,2 GB), cabe en GPUs de 8-12 GB de VRAM y permite inferencia local con Ollama o LM Studio sin infraestructura cloud.
- Generación de documentación técnica y resúmenes: su ventana etiquetada como long-context y su plantilla ChatML lo hacen utilizable para procesar documentos extensos y producir resúmenes estructurados.
- Evaluación comparativa de técnicas de abliteración: los parámetros reportados (KL 0,0205, rechazos 1/100) permiten reproducir y comparar metodologías de modificación de comportamiento en modelos de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas del proceso de modificación de comportamiento:

| Metrica | Este modelo | Modelo original (xtools-at/Qwen3.5-9B-Claude-3xMerge) |
|---|---|---|
| Rechazos | 1/100 | 99/100 |
| Divergencia KL | 0,0205 | 0 (por definición) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con IQ4_XS (repo de 6,2 GB), más overhead de contexto KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput; también cabe en GPUs de 8 GB con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el autor indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic (i1-GGUF) | 9,41B | no disponible | Rechazos 1/100, KL 0,0205 | apache-2.0 | GGUF en Hugging Face |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic | 9,41B | no disponible | Base del anterior | apache-2.0 | Pesos completos en Hugging Face |
| xtools-at/Qwen3.5-9B-Claude-3xMerge | 9,41B | no disponible | Rechazos 99/100 (referencia) | apache-2.0 | Pesos completos en Hugging Face |
| ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF | 9,41B | no disponible | Cuantizaciones K-Quants estándar | apache-2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el proceso de abliteración puede alterar la calibración de seguridad y producir respuestas inapropiadas en dominios sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; los modelos de 9B tienden a alucinar en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales que conviene revisar antes de producción.
- Caveats para producción: el modelo está etiquetado como "uncensored" y "heretic", lo que implica que no aplica salvaguardas estándar de seguridad; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- La cuantización IQ4_XS introduce pérdida de precisión frente a los pesos originales; no se han publicado métricas de degradación.
- No se confirma que las capacidades de visión de la plantilla estén operativas en esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
