# bandr-ai/rageprompter

## Resumen

RagePrompter es un modelo de síntesis de voz (text-to-speech) desarrollado por `bandr-ai`, construido como un ajuste fino (LoRA de rango 16 fusionado) del modelo base `openbmb/VoxCPM2`. Su objetivo concreto es leer en voz alta texto con un estilo de "rant" de programación, con una voz sintética inspirada en el streamer xQc (de forma no oficial y sin relación ni respaldo del citado).

El modelo consta de aproximadamente 2.290 millones de parámetros en safetensors y un repositorio de 5,7 GB. No es un modelo de lenguaje generalista: es un componente de voz que se integra en flujos donde un agente de código (Claude Code o Codex) escribe el texto y el modelo de voz lo locuta localmente en un Mac con Apple Silicon.

Su relevancia radica en mostrar un caso de ajuste fino muy acotado (≈4,18 horas de audio) sobre un modelo TTS moderno para transferir un estilo y timbre específicos, con licencia Apache 2.0 y despliegue local. Creado y actualizado el 30 de diciembre de 2026, no registra descargas ni "likes" en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de VoxCPM2 (componentes de lenguaje y difusion), ajuste fino LoRA rango 16 fusionado |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/VoxCPM2`, un sistema text-to-speech, y aplica un LoRA de rango 16 sobre sus componentes de lenguaje y de difusión. La adaptación se ha fusionado en el checkpoint final, de modo que se carga una sola vez sin necesidad de aplicar LoRA adicional ni de audio de referencia en inferencia.

El entrenamiento, realizado con OpenTrain, utilizó un conjunto de 1.444 clips de voz en inglés extraídos de grabaciones y transcripciones de streams de xQc, con una duración total de aproximadamente 4,18 horas. Se ejecutó en una única GPU H100 durante 1.000 actualizaciones con tamaño de batch efectivo de 16. El cargador de entrenamiento registró cero lotes de referencia y cero tokens de prompt de audio, por lo que el ajuste se apoya únicamente en datos de locución sin condicionamiento de referencia. No se detalla el número de tokens ni la composición exacta del conjunto.

## Capacidades

- Síntesis de voz a partir de texto (pipeline `text-to-speech`) en inglés.
- Estilo de locución "rage" o "rant" inspirado en la forma de hablar de xQc, transferido mediante el ajuste fino.
- Reproducción de líneas de texto de programación o comentarios técnicos en voz alta.
- Integración con agentes de código (Claude Code, Codex) en los que el agente genera el texto y el modelo lo convierte en audio localmente.
- Ejecución local en Mac con Apple Silicon mediante el instalador del repositorio.
- Inferencia sin audio de referencia, sin LoRA adicional y sin prompt de voz (checkpoint fusionado).
- No soporta vision, audio de entrada ni ejecución de tareas de código; la model card indica explícitamente que el modelo solo produce habla y no puede ejecutar tareas de programación.

## Casos de uso

- Lectura de "rants" de programación: el usuario entrega texto técnico o una queja sobre código y el modelo lo locuta con el estilo transferido. Es su caso de uso principal y el que motivó el ajuste.
- Asistente de voz para agentes de código en local: un agente como Claude Code o Codex escribe la explicación de un cambio y RagePrompter la lee en el Mac del desarrollador, sin enviar texto a servicios de voz externos.
- Narración de comentarios técnicos en vídeos o directos: el modelo permite generar locuciones sintéticas en inglés para fragmentos de código o notas de revisión, etiquetando el audio como sintético.
- Demos de revisión de código en voz alta: en sesiones de pair programming o revisión, el modelo lee observaciones del revisor para hacerlas más llevaderas sin salir del entorno local.
- Pruebas de prototipado de experiencias de voz: desarrolladores que quieran integrar una voz enérgica en un prototipo pueden usar el checkpoint como base sin entrenar desde cero.
- Evaluación de técnicas de ajuste eficiente para TTS: el repositorio y la ficha documentan un LoRA rango 16 con 1.000 pasos sobre un solo H100, lo que sirve como referencia reproducible para experimentos de transferencia de estilo con pocos datos.
- Generación de audio para pruebas de accesibilidad o temporización: el modelo permite producir clips de voz en inglés para validar pipelines de reproducción, sincronización o subtitulado en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 2.290 millones de parámetros y checkpoint en safetensors de 5,7 GB, la inferencia necesita al menos varios GB de memoria; la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una H100; la inferencia documentada se orienta a Apple Silicon (Mac) mediante el instalador.
- Compatibilidad con GPU de consumo: no se indica. No hay datos sobre RTX 4090 u otras consumer GPU.
- Opciones de despliegue: instalador del repositorio `bandr-ai/rageprompter` para Mac con Apple Silicon; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bandr-ai/rageprompter | 2.290 M | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| openbmb/VoxCPM2 (modelo base) | no disponible en la ficha | no disponible | no disponible | no disponible | Hugging Face |
| Otros TTS ingleses (p. ej. de código abierto tipo XTTS, Bark) | no disponible en la ficha | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo base (VoxCPM2) como referencia directa; el resto de alternativas no se han evaluado en la información proporcionada.

## Limitaciones y advertencias

- Las líneas cortas pueden perder sonidos iniciales o cambiar palabras; conviene revisar la salida antes de publicarla.
- Distintas semillas pueden alterar la voz, el ruido de fondo y la cadencia, por lo que la salida no es determinista en estilo.
- Es una voz sintética inspirada en una persona real (xQc); la model card advierte de que no es una grabación suya ni cuenta con su respaldo, y exige etiquetar el audio como sintético y no presentarlo como declaración real.
- Solo admite inglés.
- No ejecuta tareas de programación: es exclusivamente un modelo de habla.
- No se han publicado benchmarks ni curvas de rendimiento, por lo que no se puede comparar objetivamente con otros TTS.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la advertencia sobre suplantación de identidad y etiquetado.
- No se documenta compatibilidad con GPUs NVIDIA, entornos Linux o despliegues en servidor; el flujo documentado es local en Apple Silicon.
- Cero descargas y cero "likes" en el Hub: el modelo es muy reciente y no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bandr-ai/rageprompter
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Revisión concreta de VoxCPM2 usada: https://huggingface.co/openbmb/VoxCPM2/tree/7936080b41163874f38610f46f438e2c0757f9fd
- Repositorio RagePrompter (instalación): https://github.com/bandr-ai/rageprompter#install
- OpenTrain (entrenamiento): https://github.com/bandr-ai/opentrain#quickstart
