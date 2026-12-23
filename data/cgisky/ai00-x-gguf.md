# cgisky/ai00-x-gguf

## Resumen

`cgisky/ai00-x-gguf` es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario `cgisky`, asociado al motor de inferencia `ai00-x-engine` (repositorio en GitHub `cgisky1980/ai00-x-engine`). No se trata de un modelo único, sino de un paquete de activos listos para usar con ese motor: un modelo ASR (Qwen3-ASR 0.6B en Q8_0 con proyector multimodal), un modelo TTS (Qwen3-TTS 1.7B en Q4_K_M con 952 voces predefinidas) y un LLM (Qwen3.8 27B en UD-Q4_K_M). El repositorio ocupa 91,1 GB y se actualiza periódicamente; el último cambio registrado es del 23 de diciembre de 2026.

Su relevancia radica en que agrupa en un solo lugar los artefactos cuantizados que el motor `ai00-engine` consume directamente para demostraciones de voz (ASR + TTS) y generación de texto, con un `manifest.json` que documenta rutas, tamaños y hashes SHA-256 de cada fichero. La etiqueta de cuantización es `Ai00-X` y los archivos se organizan por modelo en directorios separados, con recursos compartidos en `shared/`.

La información pública disponible es escasa: no se declaran licencia, idiomas ni pipeline en la ficha de Hugging Face, y el número de descargas (12.327) y likes (0) son los únicos metadatos de uso. No hay datos de benchmarks ni de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio empaqueta varios modelos: Qwen3-ASR 0.6B, Qwen3-TTS 1.7B y Qwen3.8 27B) |
| Parametros totales | No disponible de forma agregada; por componente: 0,6B (ASR), 1,7B (TTS), 27B (LLM) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (ASR), Q4_K_M (TTS), UD-Q4_K_M (LLM) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (con ficheros `mmproj` para el componente multimodal y `manifest.json` con SHA-256) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitecturas propias ni procesos de entrenamiento: es un espejo de pesos cuantizados de modelos Qwen de terceros. Según la model card, contiene tres componentes:

- **ASR**: Qwen3-ASR 0.6B en Q8_0 acompañado de un fichero `mmproj` (proyector multimodal), con requisitos recomendados de 2 GB de VRAM y 4 GB de RAM.
- **TTS**: Qwen3-TTS 1.7B con ficheros separados para `talker`, `predictor` y `assets` en Q4_K_M, más un decodificador `mtmd` y tokenizer compartidos en `shared/`. Incluye 952 voces predefinidas clasificadas por sexo, edad y dialecto en `preset_speakers.index.json`. Requisitos recomendados: 4 GB de VRAM y 8 GB de RAM.
- **LLM**: Qwen3.8 27B en cuantización UD-Q4_K_M, con requisitos recomendados de 24 GB de VRAM y 32 GB de RAM.

No se dispone de información sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas del motor `ai00-x-engine` más allá de su existencia y de que consume estos artefactos GGUF.

## Capacidades

- Generación de texto en el componente LLM (Qwen3.8 27B), orientada a conversación según la etiqueta `conversational`.
- Reconocimiento automático de voz (ASR) con Qwen3-ASR 0.6B, incluyendo entrada multimodal vía `mmproj`.
- Síntesis de voz (TTS) con Qwen3-TTS 1.7B y 952 voces predefinidas seleccionables por sexo, edad y dialecto.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere exposición vía API HTTP en el motor `ai00-x-engine`.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Asistentes de voz locales**: combinando Qwen3-ASR 0.6B para transcripción y Qwen3-TTS 1.7B para respuesta hablada, se puede construir un asistente conversacional totalmente local con requisitos de 2-4 GB de VRAM por componente, adecuado para entornos sin conexión.
- **Transcripción de audio en tiempo real**: el ASR en Q8_0 con proyector multimodal permite transcribir entradas de audio en un equipo con GPU de gama media (2 GB de VRAM recomendados), integrándose en pipelines de subtitulado o actas de reuniones.
- **Generación de locuciones con voces predefinidas**: las 952 voces clasificadas por sexo, edad y dialecto permiten producir audio sintético para audiolibros, avisos o demos sin entrenar un modelo de voz propio.
- **Chat conversacional con LLM de 27B cuantizado**: el componente Qwen3.8 27B en UD-Q4_K_M (24 GB de VRAM recomendados) sirve para asistentes de texto en una única GPU de gama alta, con despliegue vía el motor `ai00-engine`.
- **Despliegue reproducible mediante manifiesto**: el `manifest.json` con SHA-256 de cada fichero facilita la verificación de integridad en pipelines de CI/CD o en instalaciones automatizadas del motor.
- **Evaluación del motor `ai00-x-engine`**: el repositorio actúa como banco de pruebas oficial para validar las capacidades de inferencia (ASR, TTS y LLM) del motor en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **ASR (Qwen3-ASR 0.6B, Q8_0)**: 2 GB de VRAM y 4 GB de RAM recomendados según la model card.
- **TTS (Qwen3-TTS 1.7B, Q4_K_M)**: 4 GB de VRAM y 8 GB de RAM recomendados.
- **LLM (Qwen3.8 27B, UD-Q4_K_M)**: 24 GB de VRAM y 32 GB de RAM recomendados.
- **GPU recomendadas**: no se especifican modelos concretos; por los requisitos de VRAM, el LLM encaja en tarjetas de 24 GB o más (por ejemplo, RTX 3090/4090 o GPUs de centro de datos), mientras que ASR y TTS caben en GPUs de consumo de 4-8 GB.
- **Opciones de despliegue**: el motor propietario `ai00-x-engine` (GitHub `cgisky1980/ai00-x-engine`); al ser formato GGUF, es compatible con el ecosistema GGUF en general, aunque no se documentan otras opciones en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y el repositorio agrupa componentes heterogéneos (ASR, TTS, LLM) sin métricas asociadas.

## Limitaciones y advertencias

- **Licencia no declarada**: no se especifica licencia en la ficha de Hugging Face, lo que impide confirmar si el uso comercial está permitido; conviene consultar los repositorios originales de los modelos Qwen subyacentes antes de usarlo en producción.
- **Repositorio agregado, no modelo único**: los parámetros, requisitos y comportamiento dependen del componente elegido; no debe tratarse como un solo modelo.
- **Idiomas no documentados**: no se indica qué idiomas soportan ASR, TTS o el LLM, por lo que el rendimiento en castellano no está garantizado.
- **Sesgos y alucinación**: no hay información sobre sesgos conocidos ni tasas de alucinación; al tratarse de pesos cuantizados de modelos Qwen, heredan las limitaciones de sus modelos base, no documentadas aquí.
- **Cuantización agresiva en el LLM**: UD-Q4_K_M implica pérdida de precisión frente a pesos originales; no se publican evaluaciones del impacto en calidad.
- **Dependencia del motor**: el repositorio está diseñado para `ai00-x-engine`; el uso con otros runtimes GGUF puede requerir ajustes no documentados.
- **Actualizaciones frecuentes**: el repositorio se actualizó por última vez en diciembre de 2026; los hashes del `manifest.json` deben verificarse tras cada actualización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cgisky/ai00-x-gguf
- Motor `ai00-x-engine`: https://github.com/cgisky1980/ai00-x-engine
