# alby13/LibraMindMini

## Resumen

LibraMind Mini es un modelo de lenguaje conversacional de 565 millones de parámetros desarrollado por alby13 y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo entrenado desde cero por un único desarrollador en una GPU de consumo (NVIDIA RTX 4090), lo que lo convierte en un artefacto de investigación interesante para estudiar pipelines de entrenamiento de bajo coste. Su arquitectura es híbrida: combina capas lineales recurrentes Gated DeltaNet con capas de atención con compuerta, en un patrón repetido que reduce el coste computacional frente a un transformer denso equivalente.

El modelo resuelve tareas ligeras de asistencia: conversación casual, reescritura y resumen de textos cortos, respuestas formateadas y function calling sencillo. También está pensado para roleplay y NPCs de videojuegos, con soporte de JSON forzado por gramática. No obstante, el propio autor lo etiqueta explícitamente como modelo de investigación sin entrenamiento de seguridad, por lo que no es apto para despliegues en producción orientados al usuario sin salvaguardas adicionales.

Su relevancia actual radica en dos factores: por un lado, documenta de forma completa un pipeline de cinco etapas (pretraining, midtraining, SFT, preference tuning y RL con recompensas verificables) ejecutado en hardware de consumo; por otro, emplea el optimizador Muon y una arquitectura híbrida poco habitual en modelos de este tamaño, lo que lo convierte en un caso de estudio útil para investigadores interesados en alternativas a la atención cuadrática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + Gated Attention, decoder-only (patrón DDDA × 6) |
| Parametros totales | 565,2 millones (565.350.208) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (pretrained a 2.048, extendido en midtraining) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y float32; sin GGUF) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt); safetensors en el repo de Hugging Face; no compatible con GGUF |

## Arquitectura y entrenamiento

LibraMind Mini es un transformer decoder-only de 24 capas con un tamaño oculto de 1.024 y un vocabulario de 32.768 tokens (BPE a nivel de byte personalizado). La innovación principal es la intercalación de capas: por cada bloque de cuatro capas, tres son Gated DeltaNet (lineales recurrentes) y una es Gated Attention, patrón que se repite seis veces. Las capas recurrentes mantienen un estado de tamaño constante, mientras que solo las seis capas de atención requieren caché KV, lo que reduce drásticamente la memoria necesaria durante la decodificación. Incorpora además Block Attention Residuals y logit soft-capping.

El entrenamiento se realizó en cinco etapas sobre una única RTX 4090: pretraining, midtraining (donde se extendió el contexto de 2.048 a 4.096 tokens), supervised fine-tuning, preference tuning y RL con recompensas verificables. Se utilizó el optimizador Muon, una elección poco común que el autor documenta como parte del experimento. Los datasets citados en la model card (aunque comentados) son HuggingFaceFW/fineweb y HuggingFaceTB/smoltalk. La decodificación utiliza estado recurrente cacheado más caché KV de atención, replicado como CUDA graph para acelerar la inferencia.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento básico y respuestas formateadas (listas, secciones, límites de palabras).
- Function calling y tool calling sencillo, con salida JSON forzada por gramática mediante llguidance.
- Soporte de roleplay e interpretación de personajes mediante system prompt con tarjeta de personaje.
- Salida JSON estructurada para emociones y acciones en personajes interactivos.
- Reescritura y resumen de textos cortos.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- NPCs de videojuegos e interacción con personajes: el modelo acepta una tarjeta de personaje en el system prompt y puede forzar JSON con esquema para emociones y acciones, lo que facilita integrarlo en motores de juego con salida parseable.
- Asistente conversacional ligero en local: con 565M parámetros y estado recurrente de tamaño constante, cabe en GPUs de consumo y permite conversaciones multi-turno con 4.096 tokens de contexto sin coste de servidor.
- Generación de respuestas formateadas: útil para tareas de reescritura, listas y resúmenes de textos cortos donde se requiere un formato concreto y un límite de palabras.
- Function calling en prototipos: la salida JSON forzada por gramática permite integrarlo en pipelines de agentes simples o pruebas de concepto de tool calling sin depender de APIs externas.
- Investigación sobre arquitecturas híbridas: sirve como banco de pruebas reproducible para estudiar Gated DeltaNet, atención con compuerta y el optimizador Muon a pequeña escala.
- Experimentos de despliegue on-device: el bajo requisito de memoria (aproximadamente 1,1 GB en bf16) lo hace adecuado para probar inferencia local en entornos con recursos limitados.
- Estudio de pipelines de entrenamiento de bajo coste: el autor documenta cada etapa del entrenamiento en una sola GPU, lo que lo convierte en material didáctico para investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el modelo comete errores factuales y aritméticos, pero no proporciona cifras de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar. El único dato de rendimiento disponible es el throughput de inferencia: aproximadamente 1.050 tokens/s en 64 conversaciones paralelas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para los pesos en bf16, más activaciones y estado recurrente; el checkpoint en float32 ocupa 2,26 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el modelo fue entrenado en una RTX 4090, por lo que cabe holgadamente en ella.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM efectiva para inferencia en bf16.
- Opciones de despliegue: no es compatible con transformers, llama.cpp, Ollama, vLLM ni TGI de forma nativa; requiere el código propio del repositorio (model.py, inference.py, chat_format.py) con PyTorch con CUDA, flash-linear-attention 0.5.2 con Triton y tokenizers. llguidance es opcional para JSON forzado.
- Latencia y throughput: aproximadamente 1.050 tokens/s agregados en 64 conversaciones paralelas, según el autor.
- El repositorio incluye una interfaz de chat en navegador (chatui.cmd) y una consola de chat (chat.cmd).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibraMind Mini | 565M | 4.096 | Híbrida Gated DeltaNet + Gated Attention | Apache-2.0 | Pesos abiertos, runtime propio |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer denso | Apache-2.0 | Pesos abiertos, transformers/GGUF |
| SmolLM2-360M | 362M | 8.192 | Transformer denso | Apache-2.0 | Pesos abiertos, transformers/GGUF |
| TinyLlama-1.1B | 1.1B | 2.048 | Transformer denso | Apache-2.0 | Pesos abiertos, transformers/GGUF |

La comparación con modelos de tamaño similar revela que LibraMind Mini ofrece un contexto más corto (4.096 tokens) que Qwen2.5-0.5B o SmolLM2-360M, y carece de soporte en runtimes estándar como llama.cpp o transformers, lo que limita su adopción práctica. Su ventaja diferencial es la arquitectura híbrida con estado recurrente constante, que reduce la memoria de caché KV, y su documentación completa del pipeline de entrenamiento. No se dispone de datos de benchmarks que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo de investigación sin entrenamiento de seguridad ni red-teaming: puede generar contenido inexacto, sesgado, ofensivo o dañino, y no rechaza peticiones de forma fiable.
- Riesgo de alucinación: el autor advierte explícitamente de errores factuales y aritméticos; no debe usarse como fuente de información sin verificación independiente.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte exclusivo de inglés; no se han documentado capacidades multilingües.
- No compatible con transformers, llama.cpp, Ollama, vLLM ni TGI; requiere el código propio del repositorio y dependencias específicas (flash-linear-attention 0.5.2, Triton), lo que complica su integración en producción.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja el despliegue orientado al usuario sin salvaguardas propias y sin supervisión humana.
- No apto para decisiones de alto riesgo (médicas, legales, financieras) ni para entornos de seguridad crítica.
- El aviso de la model card es orientativo y no modifica los términos de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alby13/LibraMindMini
- Repositorio GitHub del autor: https://github.com/alby13/LibraMind-AI
- Logo del proyecto: https://raw.githubusercontent.com/alby13/LibraMind-AI/main/docs/libramind-mini-logo.png
