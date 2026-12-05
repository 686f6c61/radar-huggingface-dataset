# ampixa/pruned-swar

## Resumen

Tiny Swar (ampixa/pruned-swar) es un modelo de texto a voz (TTS) con clonación de voz para nepalí, desarrollado por Ampixa. Se trata de una versión podada de Swar, el modelo base de Aarjan construido sobre la arquitectura F5-TTS. La poda elimina 6 de los 22 bloques transformer del modelo original y reentrena los 16 restantes con habla en nepalí para recuperar calidad, lo que reduce el tamaño de 337,1 M a 248,9 M de parámetros (un 26% menos).

El modelo resuelve un problema práctico: la inferencia de TTS de alta calidad en nepalí con clonación de voz zero-shot en hardware modesto. Frente a Swar, Tiny Swar reduce el factor de tiempo real (RTF) de 0,445 a 0,329 en las pruebas del autor, es decir, un 1,35× más rápido, a costa de un aumento del error de caracteres (CER) en texto largo del 5,5% al 8,6% y una ligera pérdida de similitud de voz.

Es relevante porque el nepalí es un idioma con escasa cobertura en TTS de calidad, y este modelo ofrece clonación de voz con licencia CC BY-SA 4.0 que permite uso comercial con atribución. El repo ocupa 0,5 GB y los pesos están en float16 (se recomienda upcast a fp32 al cargar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (transformer con flow matching y vocoder Vocos), podado a 16 bloques |
| Parametros totales | 248.936.580 (248,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS condicionado por texto de referencia y texto a generar) |
| Tipos de cuantizacion | pesos en float16; upcast a fp32 al cargar; no se documentan otras cuantizaciones |
| Idiomas soportados | nepalí (ne) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors, float16, 0,50 GB) |

## Arquitectura y entrenamiento

Tiny Swar se basa en F5-TTS, un sistema de texto a voz que combina un transformer de flow matching con un vocoder Vocos de 24 kHz. El modelo original Swar tiene 22 bloques transformer; esta variante conserva 16 y elimina 6, manteniendo el vocabulario de caracteres de Swar sin cambios. La poda estructural se compensa con un reentrenamiento sobre habla en nepalí para recuperar capacidad.

Los datos de entrenamiento citados son dos corpus de AI4Bharat con licencia CC BY 4.0: Rasa (43 horas de nepalí) e IndicVoices-R (89 horas de nepalí), es decir, 132 horas en total. No se detalla en la información disponible la composición exacta del dataset de recuperación tras la poda, ni si hubo RLHF o DPO (en TTS no es el enfoque habitual). La innovación principal es la reducción de profundidad con reentrenamiento, que baja el coste computacional de la inferencia manteniendo el front-end de texto y el vocoder del modelo original.

## Capacidades

- Síntesis de voz en nepalí a partir de texto.
- Clonación de voz zero-shot: genera audio imitando la voz de un clip de referencia con su transcripción.
- Control de la generación mediante pasos de flow (nfe_step), fuerza de CFG, semilla y longitud mínima.
- Ajuste de la velocidad de habla mediante el parámetro sway.
- Inferencia más rápida que el modelo base (RTF 0,329 frente a 0,445 en las pruebas del autor).
- Integración con el paquete estándar f5-tts (versión 1.1.22) mediante un loader específico.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Audiolibros y narración en nepalí: el modelo sintetiza texto largo con una voz consistente clonada a partir de un clip de referencia, adecuado para convertir documentos extensos en audio.
- Locución para vídeo y pódcast: con un RTF de 0,329, un minuto de audio se genera en unos 20 segundos, lo que permite producir locuciones en lotes sin esperas largas.
- Asistentes de voz y agentes conversacionales en nepalí: la reducción de latencia (1,21 s de media por clip frente a 1,63 s) y la carga más rápida (1,6 s frente a 2,5 s) lo hacen viable en pipelines interactivos.
- Accesibilidad: lectura en voz alta de contenido web o documentos para usuarios nepalíes con discapacidad visual, usando una voz clonada autorizada.
- Doblaje y localización de contenido: clonación de la voz de un locutor con permiso para generar versiones en nepalí de material ya existente.
- Prototipado e investigación en TTS de bajos recursos: al ser un modelo pequeño (0,5 GB) con licencia abierta, sirve como base para experimentos de poda y fine-tuning en nepalí.
- Aprendizaje de idiomas: generación de frases de práctica con pronunciación natural y voces variadas mediante distintos clips de referencia.

## Benchmarks y rendimiento

Datos de velocidad publicados por el autor (Apple M2 Ultra, PyTorch MPS, fp32, 16 pasos de flow, CFG 2,0, sway −1, 29 clips de nepalí):

| Metrica | Swar | Tiny Swar |
|---|---|---|
| Bloques transformer | 22 | 16 |
| Parametros | 337,1 M | 248,9 M |
| RTF, todos los clips | 0,445 | 0,329 |
| RTF, frases cortas | 0,649 | 0,486 |
| RTF, frases largas | 0,298 | 0,217 |
| Tiempo medio por clip | 1,63 s | 1,21 s |
| Carga del modelo | 2,5 s | 1,6 s |
| Aceleracion | – | 1,35× |

Calidad (conjunto de desarrollo de 80 items en nepalí):

| Metrica | Swar | Tiny Swar |
|---|---|---|
| CER en texto largo | 5,5% | 8,6% |
| Similitud de voz | referencia | 0,04 menos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 0,50 GB en float16; con upcast a fp32 y el vocoder, el consumo es de pocos GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el autor probó en Apple M2 Ultra con MPS. Se espera funcionamiento en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, prácticamente en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: paquete f5-tts (versión 1.1.22) con el loader load_tiny_swar.py; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a TTS de este tipo).
- Latencia y throughput: RTF 0,329 y 1,21 s por clip de media en M2 Ultra; el rendimiento en GPU NVIDIA no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | RTF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Swar | 248,9 M | nepalí | 0,329 | CC BY-SA 4.0 | Hugging Face |
| Swar (base) | 337,1 M | nepalí | 0,445 | CC BY-SA 4.0 | Hugging Face |
| F5-TTS (original) | no disponible en la informacion | multilingüe (incluye inglés y chino) | no disponible | CC BY-NC 4.0 (según el proyecto original) | GitHub / Hugging Face |

La comparación con otros TTS de clonación de voz para idiomas de bajos recursos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La poda degrada la calidad: CER de 8,6% frente a 5,5% de Swar en texto largo y similitud de voz 0,04 menor.
- Solo soporta nepalí; no se documentan otros idiomas.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir pronunciaciones incorrectas o artefactos en textos fuera de dominio.
- La clonación de voz puede imitar a personas reales; el autor exige permiso del hablante y advierte explícitamente sobre su uso.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia.
- No se documentan sesgos específicos de género, dialecto o acento en la información disponible.
- Requiere el front-end de texto y el chunking de Swar para obtener los mejores resultados con texto nepalí.
- No se han publicado evaluaciones independientes de calidad ni de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/pruned-swar
- Modelo base Swar: https://huggingface.co/Aarjan/swar
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Repositorio F5-TTS: https://github.com/SWivid/F5-TTS
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Sitio del autor: https://ampixa.com
