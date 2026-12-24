# cgisky/ai00-x

## Resumen

Ai00-X es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario `cgisky` en Hugging Face (ID `cgisky/ai00-x`), pensado como almacén oficial de activos para el motor denominado Ai00-X Engine (`ai00-engine`). No se trata de un modelo único entrenado desde cero, sino de un paquete que agrupa tres componentes diferenciados: un modelo de reconocimiento de voz (ASR) basado en Qwen3-ASR 0.6B, un modelo de síntesis de voz (TTS) basado en Qwen3-TTS 1.7B y un modelo de lenguaje de 27B etiquetado como Qwen3.8-27B. La model card original está redactada en chino e Identifica el repositorio alternativo `cgisky/ai00-x-gguf` como espejo de cuantizaciones con la marca de cuantización "Ai00-X".

El problema que resuelve es la distribución empaquetada de un stack multimodal completo (reconocimiento de voz, síntesis de voz con 952 voces predefinidas y generación de texto) listo para consumirse desde un solo motor, con ficheros de manifiesto (`manifest.json`) que incluyen rutas, tamaños y hashes SHA-256. Es relevante ahora porque permite desplegar una cadena de voz a texto, razonamiento textual y texto a voz de forma autocontenida sobre hardware de consumo, sin depender de varios repositorios separados.

El tamaño total del repositorio es de 92,3 GB, coherente con un paquete que incluye múltiples cuantizaciones y recursos compartidos (decodificador mtmd, tokenizador y banco de voces). La información disponible no especifica la arquitectura, el número de parámetros del componente de lenguaje ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se empaquetan tres modelos bajo GGUF: ASR basado en Qwen3-ASR 0.6B, TTS basado en Qwen3-TTS 1.7B y LLM etiquetado como Qwen3.8-27B) |
| Parametros totales | No disponible de forma agregada; por componente: 0,6B (ASR), 1,7B (TTS) y 27B (LLM segun la etiqueta del paquete) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (ASR), Q4_K_M (TTS, con ficheros talker/predictor) y UD-Q4_K_M (LLM); marca de cuantizacion "Ai00-X" |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF, acompanado de mmproj, tokenizador, decodificador mtmd y `manifest.json` con SHA-256 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los modelos empaquetados ni de un entrenamiento propio. El repositorio se presenta como una colección de cuantizaciones GGUF organizadas por componente: `asr/Qwen3-ASR-0.6B/` con un fichero Q8_0 y su `mmproj`; `tts/Qwen3-TTS-1.7B/` con ficheros Q4_K_M diferenciados por nombre (por ejemplo `qwen3_tts_talker.Q4_K_M.gguf`) y una carpeta `shared/` con decodificador mtmd, tokenizador y 952 voces seleccionadas en `preset_speakers.zip`; y `llm/Qwen3.8-27B/` con una cuantización UD-Q4_K_M.

El único elemento técnico diferencial documentado es la trazabilidad del paquete: `manifest.json` registra la ruta de cada fichero, su tamaño, su SHA-256 y la componente a la que pertenece, con la marca de cuantización `Ai00-X`. No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación mediante el componente LLM etiquetado como Qwen3.8-27B (no se detallan capacidades específicas de razonamiento, código o matemáticas).
- Reconocimiento automático de voz (ASR) con Qwen3-ASR 0.6B en cuantización Q8_0.
- Síntesis de voz (TTS) con Qwen3-TTS 1.7B, con separación en componentes talker y predictor y assets adicionales.
- Selección entre 952 voces predefinidas categorizadas por sexo, edad y dialecto, con índice en `preset_speakers.index.json`.
- Endpoint declarado como compatible con API tipo OpenAI (`endpoints_compatible` en los metadatos) y uso conversacional (`conversational`).
- Soporte de tool calling, function calling, modo de razonamiento extendido, visión, audio directo en el LLM o capacidades multilingües con detalle: no disponible.

## Casos de uso

- Transcripción de audio a texto en local: el componente Qwen3-ASR 0.6B Q8_0 permite convertir grabaciones a texto con un requisito aproximado de 2 GB de VRAM, adecuado para entornos sin gran capacidad de cómputo.
- Generación de respuestas habladas: el componente Qwen3-TTS 1.7B en Q4_K_M sintetiza voz a partir de texto, seleccionando una de las 952 voces por sexo, edad o dialecto según el público objetivo.
- Despliegue de un asistente de voz completo sobre hardware de consumo: combinando ASR, LLM en UD-Q4_K_M (recomendación de 24 GB de VRAM) y TTS se obtiene una cadena voz-texto-voz sin servicios externos.
- Verificación de integridad de pesos en pipelines de despliegue: `manifest.json` facilita comprobar SHA-256 y tamaños antes de cargar los ficheros en producción.
- Prototipado de interfaces conversacionales: el metadato `endpoints_compatible` sugiere compatibilidad con APIs estilo OpenAI, lo que simplifica la integración con clientes existentes mediante el motor Ai00-X Engine.
- Servicios de locución automatizada multicategoría: el índice `preset_speakers.index.json` permite construir catálogos de voces diferenciadas para atención al cliente, contenidos educativos o avisos, sin entrenar voces propias.
- Archivado y distribución interna de modelos cuantizados: el repositorio agrupa recursos compartidos una sola vez (tokenizador, decodificador mtmd), lo que reduce el espacio ocupado en despliegues con múltiples instancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- ASR (Qwen3-ASR 0.6B, Q8_0 + mmproj): recomendación del autor de 2 GB de VRAM y 4 GB de memoria RAM.
- TTS (Qwen3-TTS 1.7B, Q4_K_M con talker, predictor, assets y recursos compartidos): recomendación del autor de 4 GB de VRAM y 8 GB de memoria.
- LLM (etiquetado como Qwen3.8-27B, UD-Q4_K_M): recomendación del autor de 24 GB de VRAM y 32 GB de memoria. Esta cifra es la indicada en la model card y no se infiere del recuento de parámetros del repositorio.
- GPU potencialmente compatibles según esas recomendaciones: el LLM encaja en tarjetas de 24 GB (por ejemplo, clase RTX 4090 o A5000/A6000); ASR y TTS caben en GPUs de gama media y baja con 2-4 GB de VRAM.
- Opciones de despliegue: GGUF, por lo que son candidatos habituales llama.cpp y Ollama; vLLM y TGI no están confirmados en la información disponible, y el motor propio documentado es Ai00-X Engine (`ai00-engine`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se ha facilitado una comparativa con modelos de referencia y los metadatos de licencia e idiomas del paquete están sin declarar, por lo que no es posible establecer una comparación cuantitativa fiable con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cgisky/ai00-x (paquete ASR + TTS + LLM) | No disponible de forma agregada; 0,6B + 1,7B + 27B por etiqueta | No disponible | No disponible | Hugging Face, GGUF, 12.327 descargas |
| Alternativa A | No disponible | No disponible | No disponible | No disponible |
| Alternativa B | No disponible | No disponible | No disponible | No disponible |
| Alternativa C | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no puede asumirse permiso para uso comercial ni redistribución sin consultar el repositorio del autor.
- Los idiomas soportados no están indicados; la model card está redactada en chino y no detalla cobertura por idioma.
- No hay datos de arquitectura, contexto ni entrenamiento, de modo que no se puede evaluar riesgo de sesgo ni comportamiento esperado en tareas específicas.
- El componente LLM aparece etiquetado como "Qwen3.8-27B", una nomenclatura atípica que no se corresponde con ninguna versión conocida de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El alcance del recuento de parámetros está sin verificar por parte de la plataforma, y el tamaño del repositorio (92,3 GB) incluye múltiples cuantizaciones y recursos compartidos, no un solo juego de pesos.
- Riesgo de alucinación y precisión real: no evaluable con la información disponible (sin benchmarks ni evaluación).
- Al distribuirse como GGUF cuantizado (Q4_K_M, UD-Q4_K_M, Q8_0), es previsible una pérdida de calidad frente a los pesos originales, aunque no cuantificada en la documentación.
- La model card menciona `cgisky/ai00-x-gguf` como repositorio de cuantizaciones, mientras que el repositorio analizado es `cgisky/ai00-x`; conviene confirmar cuál es la fuente canónica y si los hashes de `manifest.json` coinciden.
- No se indica soporte de tool calling ni comportamiento de agentes, pese a la etiqueta `endpoints_compatible`; no debe asumirse compatibilidad completa con la API de OpenAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cgisky/ai00-x
- Repositorio de cuantizaciones mencionado en la model card: https://huggingface.co/cgisky/ai00-x-gguf
- Motor Ai00-X Engine (GitHub): https://github.com/cgisky1980/ai00-x-engine
- Manifiesto de ficheros con SHA-256: https://huggingface.co/cgisky/ai00-x/blob/main/manifest.json
