# Maximilian228/Geode-Gemma-4-E4B

## Resumen

Geode-Gemma-4-E4B es un paquete de pesos cuantizados para el modelo multimodal Gemma 4 E4B de Google, empaquetado por Maximilian228 para ejecutarse en el motor propio de Geode, una aplicación Android de inferencia local. Se distribuye en dos variantes: una orientada a GPU funcional en la mayor parte del parque móvil (`Q4/`) y otra optimizada para la unidad neuronal Hexagon de los Snapdragon de Qualcomm (`NPU/`).

El modelo procesa texto, imagen, vídeo y audio (pipeline any-to-any) y permite el uso de herramientas de agente, incluyendo un borrador de predicción multi-token (MTP) para decodificación especulativa. Su relevancia actual radica en ofrecer capacidades multimodales QAT de 4 bits en 8 GB de RAM sin conexión a la nube ni cuentas externas.

Los pesos NO están en formato GGUF pese a la etiqueta del Hub: usan el formato propietario de Geode (`geode.json`) y no cargan en otros runtimes como llama.cpp, vLLM o Ollama. El modelo base es `google/gemma-4-E4B-it-qat-mobile-transformers`, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, video, audio) con embeddings por capa (PLE) y borrador MTP para decodificacion especulativa |
| Parametros totales | 17,920 (metadatos del Hub; denominacion comercial "E4B") |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 128K configurable; probado hasta 64K |
| Tipos de cuantizacion | QAT Q4_0 (4 bits con escala buscada por cada 16 valores); encoders de vision y audio a 8 bits; variante NPU con pesos QAT móviles de 2, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de Geode: `dense.bin`, `ple.bin`, `vision.bin`, `audio.bin`, `drafter.bin` (pack Q4); `model.v2gm`, `dense.bin`, `small.bin`, `rows.bin`, `draft.bin`, `vision.v2.bin` (pack NPU) |

## Arquitectura y entrenamiento

Modelo base: `google/gemma-4-E4B-it-qat-mobile-transformers` de Google, entrenado con cuantización con reconocimiento (QAT). El paquete reorganiza esos pesos en el formato del motor de Geode, añadiendo un borrador de predicción multi-token extraído de `google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant` para decodificación especulativa con verificación de cada borrador.

Incluye embeddings por capa (PLE) almacenados en fichero aparte (`ple.bin`) que se leen de memoria flash bajo demanda, lo que reduce la huella en RAM. Encoders separados para fotografía y audio (hasta 30 s, un token cada 40 ms). La variante NPU reparte las capas completas, incluida la atención, sobre las unidades matriciales del Hexagon. No se han publicado detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal (texto, imagen, vídeo, audio), con pipeline any-to-any.
- Procesamiento de imagen para fotografía y tramas de vídeo (70 tokens por trama; 32 tramas procesadas en 1,3 s en Hexagon).
- Procesamiento de audio: clips de hasta 30 s, un token por cada 40 ms.
- Llamada a herramientas (tool calling) y flujos de agente.
- Decodificación especulativa mediante borrador MTP verificado.
- Modo de razonamiento (etiquetas think) activable o desactivable.
- Add-on opcional de "menos rechazos" implementado como vector de control (formato llama.cpp) sobre las capas 24-30, aplicado al stream residual (s = 1,25), efectivo solo en el pack `Q4/`.
- Multilingüe: inglés y ucraniano verificados en las pruebas del add-on de rechazos; lista completa de idiomas no disponible.

## Casos de uso

- Asistente multimodal sin conexión en Android: el modelo puede razonar sobre fotos y audio capturados por el teléfono sin salir del dispositivo, útil en entornos de privacidad estricta (sanidad, legal, defensa).
- Transcripción y análisis de notas de voz: con clips de hasta 30 s codificados en ~0,3 s en Hexagon, permite convertir dictados en texto estructurado o resúmenes.
- Análisis de vídeo de vigilancia o documental en el borde: hasta 32 fotogramas por pasada a 70 tokens por trama encajan en el contexto de 128K incluso en sesiones largas.
- Automatización personal con tool calling: enganchado al API local de Geode (`fewer_refusals` configurable), ejecuta acciones como crear eventos, gestionar correo o lanzar scripts desde conversación natural.
- Atención a usuario con memoria larga local: 64K de contexto reales permiten conversaciones multi-turno extensas sin almacenamiento remoto, adecuado para aplicaciones tipo diario personal o tutor.
- Generación de código asistida en movilidad: con tool calling y modo thinking, sirve como copiloto ligero con llamadas a herramientas del IDE o del sistema de ficheros del teléfono.
- Investigación de campo y reconocimiento de especies/objetos: encoder de visión a 0,2 s por foto hace viable clasificación y descripción en remoto sin red.
- Evaluación de direcciones de rechazo en investigación de seguridad de LLM: el add-on `refusal.gguf` (81 KB) permite experimentar con mitigación de rechazos en el propio teléfono.

## Benchmarks y rendimiento

Rendimientos medidos en un RedMagic 10 Pro (Snapdragon 8 Elite), pantalla apagada, diciembre de 2026, pack NPU:

| Contexto (tokens hasta) | Lectura del prompt (tokens/s) | Escritura sin borrador (tokens/s) | Escritura con borrador (tokens/s) |
|---|---|---|---|
| < 1K | - | 28-30 | 67 (8 prompts cortos, 80 tokens cada uno) |
| 2K | 3.120 | 30 | - |
| 16K-17K | 2.210 | 24-27 | 32 (una respuesta de 80 tokens) |
| 32K | 1.660 | 24 | - |

Otras cifras declaradas:

- Foto: 0,2 s (NPU) / 0,9 s (Q4 + GPU); 10 s de audio: 0,3 s (NPU).
- 32 tramas de vídeo: 1,3 s (NPU).
- Prompt de 1.300 tokens: ~940 tokens/s en NPU y ~200 tokens/s en Adreno 7xx o superior.
- Escritura con borrador en Q4 + Adreno: ~29-40 tokens/s.
- Add-on de rechazos: KL 0,013 frente al modelo sin él; misma top token 96,1 % (teacher-forced); peticiones dañinas rechazadas sin/con add-on, thinking off: inglés 101/104 → 1/104, ucraniano 28/30 → 0/30; con thinking on la reducción es parcial (inglés 101/104 → 72/104). En el motor de Geode (CPU) sobre este pack: inglés 9/10 → 0/10, ucraniano 8/10 → 0/10.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el autor indica explícitamente "not measured yet" para KL vs BF16 en el pack Q4.

## Requisitos de hardware

- Mínimo: teléfono Android de 64 bits con 8 GB de RAM para el pack `Q4/`.
- Recomendado para el pack `NPU/`: Snapdragon 8 Gen 2 o superior con 8 GB de RAM y Geode 0.10.43 o más reciente; el modelo se ejecuta íntegro en Hexagon NPU.
- Para el pack `Q4/`, si no hay NPU disponible, Adreno 7xx o superior acelera el prompt (~200 tokens/s); Mali y Adreno 6xx funcionan pero sin aceleración matricial completa.
- Huella en memoria: ~2,6 GB en `Q4/` (embeddings en flash); ~2,3 GB más 0,3 GB de contexto (32K) en `NPU/`.
- Almacenamiento: 4,8 GB (4,43 GiB) para `Q4/`, 3,35 GB para `NPU/`, 81 KB para el add-on de rechazos.
- No hay opción de despliegue en servidores: los pesos no son GGUF ni safetensors estándar y no cargan en vLLM, llama.cpp, TGI ni Ollama. Requiere el motor de Geode (app Android).
- Latencia y throughput: ver tabla de benchmarks (hasta 3.120 tokens/s de lectura de prompt en 2K, hasta 67 tokens/s de escritura con borrador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Geode-Gemma-4-E4B (este) | 17,9B (metadatos) | 128K (64K probado) | Texto, imagen, video, audio | Apache-2.0 | Propietario Geode, solo Android |
| Gemma 4 E2B (base pequeña de Google) | no disponible | no disponible | Multimodal | Apache-2.0 (Gemma) | Transformers, GGUF, QAT móviles |
| Gemma 4 E4B-it-qat-mobile-transformers | no disponible | no disponible | Multimodal | Apache-2.0 | Formato Google para móvil |
| Gemma 4 E4B-it (versión completa) | ~4B efectivos (denominación E4B) | no disponible | Multimodal | Apache-2.0 | Safetensors, GGUF |

El autor declara que E4B es el mayor de los dos modelos multimodales pequeños de Google, con respuestas notablemente mejores que E2B a aproximadamente dos tercios de la velocidad de E2B. No hay datos comparativos cuantitativos publicados en la información disponible frente a gemma-4-E4B-it-it estándar, Qwen2.5-Omni o Llama 3.2 Vision.

## Limitaciones y advertencias

- Formato propietario: los pesos no son GGUF pese a la etiqueta del Hub; no cargan en ningún runtime estándar.
- Solo Android con la app Geode; no hay ruta de despliegue en servidor ni en escritorio.
- La etiqueta `pipeline: any-to-any` es del Hub, pero el API real de audio en el pack `NPU/` requiere un add-on independiente para clips de 30 s.
- El add-on de rechazos reduce las negativas de forma drástica en peticiones dañinas (de 101/104 a 1/104 en inglés con thinking off). Está desactivado por defecto, pero activarlo tiene implicaciones de seguridad para despliegues orientados a público general.
- Riesgo de alucinación inherente a modelos de 4 bits efectivos y 4B: no se han publicado benchmarks de calidad que acoten el error frente al modelo BF16.
- Idiomas: solo inglés y ucraniano están verificados en el add-on de rechazos; la lista de idiomas soportados no está publicada, por lo que la cobertura en castellano no se ha confirmado.
- El pack `Q4/` no tiene medición de calidad KL vs BF16 ("not measured yet"); el pack `NPU/` tampoco ("not measured in this form").
- El modelo base QAT Q4_0 usa una escala buscada por cada 16 valores; la cuantización de la variante NPU varía por capa (2, 4 u 8 bits), lo que puede producir errores no uniformes frente a la versión BF16.
- Los pesos del pack `NPU/` proceden de `google/gemma-4-E4B-it-qat-mobile-transformers` y del asistente de Google; las modificaciones del autor se detallan en `NPU/NOTICE.md`, no en la model card.
- El repo ocupa 11,8 GB (contiene ambos packs más el add-on), lo que puede afectar al almacenamiento móvil.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-Gemma-4-E4B
- App Geode: https://geode.tifu.xyz
- Modelo base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Pesos QAT mobile de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Modelo asistente QAT: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
