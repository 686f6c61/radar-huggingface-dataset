# 0x5446/Velora-Polish-1.7B-v7.2-OSS

## Resumen

Velora-Polish-1.7B-v7.2-OSS es un modelo de 1.700 millones de parámetros derivado mediante ajuste fino (LoRA) de Qwen/Qwen3-1.7B, desarrollado por el usuario 0x5446 para el proyecto Velora 2.0. Su propósito es específico: pulir transcripciones de voz dictada (eliminar muletillas, tartamudeos y autocorrecciones habladas), estructurar el texto en párrafos y listas, traducir en dos pasos y ejecutar reescrituras de comandos de voz en el propio dispositivo.

El modelo se distribuye en BF16 (safetensors) junto con el adaptador LoRA, y está pensado para ejecutarse en Macs con Apple Silicon de 8 a 16 GB de memoria unificada mediante decodificación especulativa con auto-borrador, con una latencia objetivo de aproximadamente 0,3 segundos. Existe un repositorio hermano en MLX 6 bits (~1,35 GB) para inferencia local optimizada.

Su relevancia radica en que cubre una tarea de nicho (post-procesado de ASR y comandos de voz) con un contrato de formato XML multitarea unificado (`v7.2`) y licencia Apache 2.0, lo que facilita su integración comercial en aplicaciones de dictado y asistentes de voz locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B, ajuste fino con LoRA) |
| Parametros totales | 1,7B (según el nombre del modelo y el modelo base Qwen/Qwen3-1.7B; el recuento no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors); MLX 6 bits en el repositorio hermano (~1,35 GB) |
| Idiomas soportados | EN, ZH, JA, KO (primario EN ↔ ZH con code-switching; JA/KO/FR/DE/ES heredados de Qwen3 como soporte secundario) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionado) + adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1,7B parámetros, y se ajusta mediante LoRA sobre un contrato multitarea unificado con etiquetas XML (`velora_format.txt = v7.2`) y con el modo de razonamiento desactivado (`enable_thinking=False`). El ajuste cubre tres modos principales: `dictate` (limpieza de muletillas, autocorrecciones habladas, párrafos y listas `1. / 2. / 3.` con conciencia de categoría de aplicación: chat, code, doc, email, search, general), `translate` (traducción en dos pasos en streaming, evaluada principalmente en EN ↔ ZH y code-switching ZH-EN) y `command` (reescritura de comandos de voz in situ).

Incluye un mecanismo de condicionamiento `<terms>` endurecido frente a distractores, que recupera errores fonéticos de ASR ignorando términos distractores no pronunciados. El autor indica que todas las particiones públicas de ajuste fino se limpiaron con un filtro de PII y entidades internas en dos pasadas y se auditaron para evitar solapamiento entre entrenamiento y evaluación. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La decodificación especulativa con auto-borrador es una innovación destacada del sistema Velora que el modelo soporta por diseño.

## Capacidades

- Generación de texto y post-procesado de transcripciones de voz: eliminación de muletillas, tartamudeos y autocorrecciones habladas.
- Estructuración de texto: párrafos con conciencia de tema y listas `1. / 2. / 3.`, con protección contra exceso de viñetas en prosa pura.
- Condicionamiento por términos (`<terms>`) para recuperar errores fonéticos de ASR e ignorar distractores.
- Traducción en dos pasos con streaming, orientada a EN ↔ ZH y code-switching ZH-EN; soporte secundario para JA, KO, FR, DE y ES.
- Comandos de voz con etiquetas `<delivery>` para operaciones `insert`, `notify` y `replace`.
- Conciencia de categoría de aplicación (`chat|code|doc|email|search|general`).
- Modo de razonamiento desactivado por defecto (`enable_thinking=False`), con etiquetas think disponibles en el modelo base.
- Capacidades multilingües limitadas a los idiomas indicados.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Dictado en editores de código: el modelo limpia la transcripción y respeta la categoría `code`, manteniendo identificadores y literales con una retención literal reportada del 96,6% en la suite E3, lo que lo hace adecuado para dictar fragmentos técnicos sin corromper sintaxis.
- Redacción de correos por voz: con la categoría `email`, el modelo aplica estructura de párrafos y listas cuando procede, y evita listas en prosa pura (100% de precisión negativa en E_struct_v72).
- Notas de reuniones y documentos largos: la estructuración con párrafos temáticos y listas `1. / 2. / 3.` permite generar actas legibles a partir de dictado continuo en Macs de 8-16 GB.
- Traducción bidireccional EN ↔ ZH en streaming: el modo `translate` en dos pasos con streaming mantiene listas (100%) y párrafos (91,7%) según la suite E6, útil para chats y documentación bilingüe.
- Asistentes de voz con comandos in situ: las etiquetas `<delivery>` (`insert`, `notify`, `replace`) lograron 100% (60/60) en E7, lo que permite integrar reescrituras de texto por voz en aplicaciones de escritorio.
- Corrección de errores fonéticos de ASR: el condicionamiento `<terms>` recuperó el 95,8% de términos en E2 y el 100% de recall de hotwords fonéticos en E_en_dev_v72, adecuado para dominios con jerga técnica.
- Dictado rápido en Apple Silicon: con decodificación especulativa de ~0,3 s y carga/descarga automática de GPU tras 10 minutos de inactividad, encaja en flujos de trabajo locales que conviven con Xcode, Docker y Chrome.

## Benchmarks y rendimiento

Evaluación determinista (`temp=0.0`, `enable_thinking=False`) en BF16 sobre NVIDIA A10G con 386 elementos reservados (`E2–E7`, `E_struct_v72` y `E_en_dev_v72`; la suite offline excluye E1/E5; E2–E7 se ejecutaron con el prompt de evaluación heredado `v7` congelado).

| Suite de evaluacion | Resultado | Notas |
|---|---:|---|
| `E2` Tech Code-Switch & AEC (72 casos) | 70,8% pos exact / 8,3% neg false-edit (2/24) | Contexto 45,8%, `<terms>` 95,8% |
| `E3` Format Structure (64 casos) | 96,8% List F1 / 100% Para / 100% neg no-list | Retención literal 96,6%, ITN 100% |
| `E4` Short Work Dictation (60 casos) | 100% no-answer-leak / 96,6% literal | Similitud media de edición 97,4% |
| `E6` Two-Step Translate (60 casos) | 100% script / 96,2% struct / 98,0% literal | 100% preservación de listas, 91,7% de párrafos |
| `E7` Voice Command `<delivery>` (60 casos) | 100,0% (60/60) | `insert` 20/20, `notify` 20/20, `replace` 20/20 |
| `E_struct_v72` Hard Structure (40 casos) | 90,0% global / 100,0% precisión negativa | Párrafos múltiples, listas 1-2-3 y negativos en prosa pura |
| `E_en_dev_v72` Pure EN Dev (30 casos) | 90,0% global / 0,0% alucinación de distractores | 100% recall de hotwords fonéticos (6/6), 100% prosa larga sin lista (6/6) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~3,5 GB en BF16; ~1,35 GB en MLX 6 bits (repositorio hermano).
- GPU recomendadas: Apple Silicon con 8-16 GB de memoria unificada (nivel Fast de Velora 2.0); el autor indica evaluación en NVIDIA A10G para los benchmarks BF16.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 8 GB o más; no se documenta soporte para GPU NVIDIA de consumo.
- Opciones de despliegue: Velora 2.0 en macOS 14+ (`brew install --cask 0x5446/velora/velora`); MLX 6 bits para inferencia local; safetensors BF16 para servidores con transformers. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,3 s con decodificación especulativa con auto-borrador en Apple Silicon (según el autor); las métricas de paridad MLX 6 bits y latencia especulativa están en el repositorio hermano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velora-Polish-1.7B-v7.2-OSS | 1,7B | No disponible | Pulido de dictado, traducción y comandos de voz | Apache 2.0 | Hugging Face + Velora 2.0 |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Velora-Polish-4B-v7.2-OSS-mlx-6bit (hermano) | 4B | No disponible | Misma tarea, nivel Quality para 24 GB+ | Apache 2.0 | Hugging Face |
| Alternativas de pulido de ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el autor reporta 0,0% de alucinación de distractores en E_en_dev_v72, pero no hay datos sobre alucinación en otros dominios o idiomas.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; el ajuste principal cubre EN ↔ ZH y code-switching ZH-EN, mientras que JA, KO, FR, DE y ES son soporte secundario heredado de Qwen3 sin evaluación específica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el modelo base Qwen3-1.7B también es Apache 2.0.
- Caveats para producción: el modelo está diseñado para un contrato XML `v7.2` concreto y `enable_thinking=False`; usarlo fuera de ese formato puede degradar el rendimiento. Los benchmarks E2–E7 se ejecutaron con el prompt de evaluación heredado `v7` congelado, no con `v7.2`. El recuento de parámetros no está verificado. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria. La inferencia optimizada depende del ecosistema Velora/MLX en Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.2-OSS
- Repositorio hermano MLX 6 bits: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.2-OSS-mlx-6bit
- Repositorio hermano 4B: https://huggingface.co/0x5446/Velora-Polish-4B-v7.2-OSS-mlx-6bit
- Código fuente: https://github.com/0x5446/velora
- Web oficial: https://velora.novabox.ai
- Análisis de arquitectura (speculative MLX): https://velora.novabox.ai/blog/speculative-mlx/
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
