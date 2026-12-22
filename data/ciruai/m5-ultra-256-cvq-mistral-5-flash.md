# ciruai/M5-Ultra-256-CVQ-Mistral-5-Flash

## Resumen

M5-Ultra-256-CVQ-Mistral-5-Flash es una conversión cuantizada del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario ciruai bajo el formato propietario CVQ v2.3 y empaquetada específicamente para Ciru RCS for Mac. El objetivo es ejecutar el modelo Flash de Mistral AI en un único equipo Apple Silicon (M5 Ultra) reduciendo el tamaño de descarga en 64,4 GB respecto a la versión MXFP4 de referencia, sin necesidad de descargar un checkpoint separado.

Se trata de un modelo de generación de texto de tipo Mixture-of-Experts con 422B parámetros totales y 24B activos según la nomenclatura del modelo base, con una ventana de contexto configurable de hasta 524.288 tokens en los presets de Ciru RCS. La relevancia de esta ficha radica en que documenta una build de inferencia local de gran escala para hardware de escritorio, con métricas de fidelidad frente al modelo original y un formato de pesos que requiere un runtime específico.

La información disponible proviene de la model card del autor y de los metadatos de Hugging Face; los datos no especificados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (según el modelo base NemoChonk-Flash-422B-A24B-Preview) |
| Parametros totales | 422B (según el nombre del modelo base) |
| Parametros activos | 24B (según el nombre del modelo base) |
| Longitud de contexto | 524.288 tokens (presets de Ciru RCS); ventana compartida entre entrada, razonamiento y respuesta |
| Tipos de cuantizacion | CVQ v2.3 (formato propietario de Ciru); pesos densos y cabeza de salida en 8 bits, caché de atención en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other" en Hugging Face) |
| Formato de pesos | CVQ v2.3 consolidado en 38 archivos de pesos más `params.json`, `tekken.json` e índice consolidado; requiere Ciru RCS |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview: un transformer de tipo Mixture-of-Experts con 422B parámetros totales y 24B activos por token según la nomenclatura del checkpoint. Ciru convierte los pesos expertos de Flash a su formato CVQ v2.3 y los empaqueta para su runtime Ciru RCS, manteniendo los pesos densos y la cabeza de salida en 8 bits y la caché de atención en BF16. La model card indica que el pack contiene todo lo necesario y no requiere un checkpoint Flash separado.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones de entrenamiento. La build documentada sí incorpora soporte de predicción multi-token (multi-token prediction) durante la generación, y el runtime de Ciru permite compartir la caché entre hasta ocho peticiones concurrentes. Los detalles de la conversión CVQ v2.3 no se especifican más allá de la reducción de 64,4 GB en descarga frente a MXFP4.

## Capacidades

- Generación de texto en streaming con predicción multi-token.
- Razonamiento configurable mediante presets: Balanced (razonamiento alto), Fast chat (razonamiento bajo) y Reasoning (razonamiento máximo).
- Soporte de tool calling / function calling, según la model card ("This edition serves text and tool calls").
- Ventana de contexto de hasta 524.288 tokens, compartida entre entrada, razonamiento y respuesta.
- Límites de salida por preset: 131.072 tokens en Balanced y Fast chat, 262.144 en Reasoning.
- Capacidad de recuperación en contextos muy largos: la model card reporta la recuperación de los cinco elementos de prueba, incluido uno en un prompt de 500.040 tokens.
- API compatible con el endpoint `/v1/chat/completions` de Ciru RCS en `127.0.0.1:18753`.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de código local en un Mac de escritorio: el modelo puede generar funciones y pruebas (la model card incluye un ejemplo de petición para una función Python que fusiona intervalos de calendario con dos tests) y soporta tool calling para integrarse con herramientas de desarrollo locales.
- Procesamiento de documentos extensos: con 524.288 tokens de contexto, es adecuado para resumir o consultar repositorios de documentación, expedientes o bases de conocimiento largas en una sola pasada, evitando fragmentación y pérdida de contexto.
- Planificación y razonamiento multi-paso: el preset Reasoning, con razonamiento máximo y hasta 262.144 tokens de salida, permite tareas de planificación compleja y descomposición de problemas en pasos.
- Atención al cliente o asistentes conversacionales multi-turno: la ventana de contexto compartida y el soporte de hasta ocho peticiones concurrentes en la caché permiten mantener conversaciones largas con historial extenso en local.
- Generación de JSON estructurado y extracción de datos: la model card incluye JSON entre los cuatro prompts de medición, y el soporte de tool calling facilita salidas estructuradas para pipelines de datos.
- Escenarios con requisitos de privacidad: al ejecutarse íntegramente en un M5 Ultra local con Ciru RCS, el modelo permite procesar datos sensibles sin salida a la nube, siempre que se cumplan los términos de la licencia de Mistral.
- Evaluación de fidelidad de cuantización: investigadores pueden usar las métricas de acuerdo top-1/top-10 y divergencia KL reportadas para estudiar el impacto de la cuantización CVQ en la distribución de predicciones.

## Benchmarks y rendimiento

La model card reporta métricas de rendimiento y fidelidad medidas en un M5 Ultra de 512 GiB con Metal 4.1 (19 de diciembre de 2026), con 256 tokens por ensayo, cuatro prompts (código, resumen, planificación y JSON), tres semillas, razonamiento alto, temperatura 1.0, top-p 1.0 y min-p 0.005:

| Metrica | Flash CVQ v2.3 |
|---|---|
| Generación mono-stream con predicción multi-token | 64,9 tokens/s |
| Tiempo mediano hasta el primer token (prompts cortos) | 270 ms |
| Procesamiento de prompt (2.048 tokens) | 2.230 tokens/s |
| Memoria residente tras carga | 192,5 GiB |
| Coincidencia de predicción top-1 con la fuente | 91,50 % |
| Predicción top-1 de la fuente en el top-10 de esta build | 99,25 % |
| Divergencia KL media respecto a la fuente | 0,09522 nats |

Pruebas adicionales con un runtime anterior sobre el mismo pack de pesos: 97,06 % de acuerdo top-1 y 99,994 % de inclusión en top-10 sobre 65.472 predicciones retenidas, con KL media de 0,00865 nats; recuperación de los cinco elementos de prueba, incluido uno en un prompt de 500.040 tokens; coincidencia top-1 del 98,39 % en 4.092 predicciones de un solo paso (KL media 0,00401). La model card advierte de que el acuerdo de predicciones mide la fidelidad del runtime respecto al checkpoint, no la precisión de las respuestas.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 192,5 GiB residentes tras la carga; la descarga requiere 193,9 GB más espacio para la aplicación y cachés.
- Hardware objetivo: Apple Silicon M5 Ultra con macOS 27.2 o posterior y Metal 4.1. Las mediciones se realizaron en un M5 Ultra de 512 GiB; el tier de 256 GB es un objetivo declarado, no medido.
- GPU consumer (NVIDIA/AMD): no disponible; el formato CVQ v2.3 requiere Ciru RCS y está orientado a Apple Silicon.
- Despliegue: exclusivamente mediante Ciru RCS for Mac 0.2.0-beta.39 o superior con soporte para Mistral 5; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 64,9 tokens/s en generación mono-stream con predicción multi-token, 270 ms de tiempo mediano hasta el primer token y 2.230 tokens/s de prefill a 2.048 tokens.
- Concurrencia: hasta ocho peticiones comparten el pool de caché.
- Importación: mantener juntos `params.json`, `tekken.json`, el índice consolidado y los 38 archivos de pesos, y verificar con `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Ultra-256-CVQ-Mistral-5-Flash (esta build) | 422B totales / 24B activos | 524.288 tokens | 64,9 tok/s en M5 Ultra; 91,50 % de acuerdo top-1 con la fuente | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere Ciru RCS |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B totales / 24B activos | no disponible | Referencia de fidelidad; pesos MXFP4 con capas densas BF16 | no disponible en esta ficha | Hugging Face |
| Flash MXFP4 (referencia de comparación citada) | no disponible | no disponible | La build CVQ reduce la descarga en 64,4 GB frente a esta | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- El formato CVQ v2.3 es propietario y solo funciona con Ciru RCS for Mac 0.2.0-beta.39 o superior; no es portable a otros runtimes.
- Requiere hardware Apple Silicon M5 Ultra con macOS 27.2 o posterior; el tier de 256 GB es un objetivo no verificado (las mediciones usan 512 GiB).
- Las métricas de fidelidad (acuerdo top-1/top-10, KL) miden la correspondencia con el checkpoint original, no la calidad o exactitud de las respuestas.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo de texto, es aplicable el riesgo habitual.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia: mistral-5-ecosystem-open-weight-license; la model card insta a revisar los términos y excepciones antes del uso, por lo que el uso comercial está sujeto a condiciones no detalladas aquí.
- La build tiene 2 descargas y 0 likes en Hugging Face, con fecha de creación en diciembre de 2026; el ecosistema de soporte es muy reciente.
- El contexto de 524.288 tokens es compartido entre entrada, razonamiento y respuesta, lo que reduce el espacio efectivo disponible para la salida en prompts largos.
- La memoria residente de 192,5 GiB deja poco margen en equipos de 256 GB una vez descontados el sistema operativo y las cachés.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Mistral-5-Flash
- Archivos y checksums: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Mistral-5-Flash/tree/main
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/bc99044e7a0f40f04f349437a65aa4d4677124fc
- Comparativa de la familia: https://rcs.ciru.ai/mistral-5
- Mediciones: https://rcs.ciru.ai/mistral-5/measurements.json
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
