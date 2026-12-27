# ciruai/M5-Ultra-256-CVQ-Mistral-5-Flash

## Resumen

M5-Ultra-256-CVQ-Mistral-5-Flash es una conversión cuantizada del modelo Mistral 5 Flash (publicado originalmente por Mistral AI como `mistralai/NemoChonk-Flash-422B-A24B-Preview`), empaquetada por ciruai para su ejecución en un único Apple Mac con chip M5 Ultra mediante el runtime propietario Ciru RCS. La variante CVQ v2.3 comprime los pesos de los expertos y reduce la descarga en 64,4 GB respecto a la versión Flash MXFP4 original, permitiendo ejecutar un modelo MoE de 422.000 millones de parámetros totales (24.000 millones activos) en hardware de sobremesa de Apple.

El pack no requiere un checkpoint Flash separado: incluye `params.json`, `tekken.json`, el índice consolidado y 38 archivos de pesos, con una ventana de contexto declarada de 524.288 tokens en los tres presets de ejecución (Balanced, Fast chat y Reasoning). Su relevancia actual radica en que demuestra una ruta viable de inferencia local de modelos de escala frontier mediante cuantización específica por familia de pesos (expertos en CVQ v2.3, capas densas y cabeza de salida en 8 bits, caché de atención en BF16) y decodificación con predicción multi-token.

El lanzamiento es muy reciente (creado el 18 de diciembre de 2026, actualizado el 26 de diciembre de 2026) y tiene 9 descargas y 0 likes en Hugging Face. La licencia es la Mistral 5 Ecosystem Open-Weight License, que no es de código abierto estándar y exige revisar excepciones y condiciones antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers MoE (mixture of experts), derivada de `mistralai/NemoChonk-Flash-422B-A24B-Preview`; pesos de expertos en CVQ v2.3, capas densas y cabeza de salida en 8 bits, caché de atención en BF16 |
| Parametros totales | 422.000 millones (422B) segun la nomenclatura del modelo base |
| Parametros activos | 24.000 millones (24B) segun la nomenclatura del modelo base |
| Longitud de contexto | 524.288 tokens (en los presets Balanced, Fast chat y Reasoning) |
| Tipos de cuantizacion | CVQ v2.3 para los expertos; capas densas y output head en 8 bits; caché de atención BF16. El formato solo es compatible con Ciru RCS |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (archivo LICENSE.md en el repo) |
| Formato de pesos | `params.json`, `tekken.json`, indice consolidado y 38 archivos de pesos (321,7 GB en el repositorio); no es safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de Mistral AI: 422B parámetros totales con 24B activos por token, lo que justifica la nomenclatura 422B-A24B. Sobre esa base, ciruai ha aplicado una conversión a CVQ v2.3 de los pesos de los expertos, mientras que las capas densas y la cabeza de salida se mantienen en 8 bits y la caché de atención en BF16. Esta combinación es la que permite reducir el tamaño descargable en 64,4 GB frente al formato Flash MXFP4.

No hay información pública en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el procedimiento de alineamiento (RLHF, DPO u otros) ni innovaciones de entrenamiento del modelo original. Sí se documenta una innovación de inferencia: la generación con predicción multi-token, que contribuye al rendimiento de 64,9 tokens/s en flujo único medido en un M5 Ultra de 512 GiB con Metal 4.1. El runtime `ciru-rcs-mistral5-factory` emplea `--chunk 16384` y prefill dinámico Track F dynamic-BM para velocidad en contexto largo, y el sistema soporta hasta 8 peticiones compartiendo la caché.

## Capacidades

- Generación de texto en inglés y otros idiomas no especificados (idiomas soportados: no disponible).
- Razonamiento con modos configurables: Balanced (razonamiento alto), Fast chat (razonamiento bajo) y Reasoning (razonamiento máximo).
- Generación de código: los benchmarks internos del autor emplean prompts de código, resumen, planificación y JSON.
- Llamada a herramientas (tool calls): el runtime 0.2.0-beta.39 sirve texto y tool calls mediante una API HTTP compatible con OpenAI (`/v1/chat/completions`).
- Contexto largo: hasta 524.288 tokens compartidos entre entrada, razonamiento y respuesta final; el autor reporta recuperación correcta de 5 elementos de prueba, uno de ellos en un prompt de 500.040 tokens.
- Multipetición: hasta 8 solicitudes concurrentes compartiendo el pool de caché.
- Decodificación con predicción multi-token, con límites de salida por preset de 131.072 (Balanced, Fast chat) y 262.144 tokens (Reasoning).
- No se documentan capacidades de visión, audio ni generación de imágenes.

## Casos de uso

- Razonamiento sobre repositorios y documentos extensos: con 524.288 tokens de contexto, el modelo puede ingerir bases de código completas o contratos y responder con el preset Reasoning (límite de salida 262.144 tokens) en una sola pasada, algo inviable en modelos con contexto de 8K-32K.
- Asistentes de programación local en Mac: el ejemplo oficial (función Python para fusionar intervalos de calendario con dos tests) ilustra uso de generación de código vía API HTTP local en `127.0.0.1:18753`, sin datos saliendo del equipo.
- Agentes locales con tool calling: el runtime sirve peticiones con herramientas y el modelo puede encadenar pasos usando la API compatible con OpenAI, útil para automatizar tareas de escritorio o consultas a servicios internos.
- Resumen y análisis de documentación larga: los benchmarks del autor incluyen resumen; con 500K tokens de contexto se pueden resumir informes anuales o expedientes enteros sin troceado.
- Evaluación offline en investigación: la fidelidad reportada (91,50% de coincidencia con la predicción top del checkpoint original y 99,25% de inclusión en top-10) permite experimentar con un modelo de 422B sin infraestructura de centro de datos.
- Generación estructurada JSON para pipelines internos: el pack se midió con prompts de JSON; la API local puede integrarse en scripts de extracción de datos con control de temperatura y semillas reproducibles.
- Planificación de tareas multi-paso: el preset Balanced con razonamiento alto y ventana de 524K es adecuado para descomponer objetivos complejos y mantener estado de planificación durante miles de tokens.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre un Apple M5 Ultra de 512 GiB con Metal 4.1, generando 256 tokens por ensayo en cuatro prompts (código, resumen, planificación y JSON), 3 semillas, razonamiento alto, temperatura 1,0, top-p 1,0 y min-p 0,005:

| Metrica | Flash CVQ v2.3 (medicion 19-12-2026) |
|---|---|
| Generacion en flujo unico con prediccion multi-token | 64,9 tokens/s |
| Mediana de tiempo hasta el primer token (prompts cortos) | 270 ms |
| Procesamiento de prompt (2.048 tokens) | 2.230 tokens/s |
| Memoria residente tras cargar | 192,5 GiB |
| Coincidencia con la prediccion top del checkpoint original | 91,50% (1.070 posiciones fijas) |
| Prediccion top del original incluida en el top-10 de este build | 99,25% |
| Divergencia KL media respecto al original | 0,09522 nats |

Comprobaciones adicionales del autor sobre el mismo pack de pesos: un runtime anterior alcanzo 97,06% de coincidencia top-token y 99,994% de inclusión top-10 en 65.472 predicciones retenidas, con KL media de 0,00865 nats (prosa 0,01975; plantilla de razonamiento 0,03971). El runtime optimizado coincidió en la predicción top del runtime anterior en todas las posiciones de una comparación de 65.472 posiciones de prefill, y en 4.092 predicciones de un paso coincidió con la primera opción del original el 98,39% de las veces (KL media 0,00401). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: 192,5 GiB residentes tras la carga; el espacio en disco necesario es de 193,9 GB más la aplicación y las cachés. El pack ocupa 321,7 GB en el repositorio, por lo que conviene contar con al menos 512 GiB de almacenamiento libre durante la descarga y verificación.
- Hardware objetivo: Apple M5 Ultra con macOS 27.2 o posterior y Metal 4.1. El autor indica que 256 GB es un objetivo, pero todas las mediciones se hicieron con 512 GB.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en estaciones de trabajo convencionales; no está soportado en A100/H100 mediante este formato, que es propietario de Ciru RCS.
- Opciones de despliegue: unicamente Ciru RCS for Mac 0.2.0-beta.39 o superior (edición que sirve texto y tool calls), con presets Balanced, Fast chat y Reasoning. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 64,9 tokens/s en flujo único, 270 ms de mediana hasta el primer token y 2.230 tokens/s de prefill a 2.048 tokens (prefill medido con 3 repeticiones y caché de prefijo vacía).
- Hasta 8 peticiones concurrentes compartiendo el pool de caché; el runtime `ciru-rcs-mistral5-factory` con `--chunk 16384` está orientado a prefill de contexto largo.

## Comparativa con modelos similares

| Aspecto | M5-Ultra-256-CVQ-Mistral-5-Flash | Checkpoint original Mistral 5 Flash (MXFP4) | Alternativas de 24B activos en Mac |
|---|---|---|---|
| Parametros | 422B totales / 24B activos | 422B totales / 24B activos | no disponible |
| Contexto | 524.288 tokens | no disponible en la informacion | no disponible |
| Tamano descargable | 64,4 GB menos que Flash MXFP4 | Referencia | no disponible |
| Cuantizacion | CVQ v2.3 (expertos) + 8 bits (densas) + BF16 (caché) | MXFP4 con densas en BF16 | no disponible |
| Fidelidad al original | 91,50% top-token, 99,25% top-10 (medicion del autor) | Referencia | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License | Mistral 5 Ecosystem Open-Weight License | no disponible |
| Ejecucion | Solo Ciru RCS en Mac M5 Ultra | No disponible | no disponible |

No se dispone de datos de modelos directamente comparables en la documentación proporcionada; la única referencia cuantitativa es el propio checkpoint MXFP4 original de Mistral AI.

## Limitaciones y advertencias

- Formato ecosistema cerrado: el pack solo funciona con Ciru RCS; no es GGUF ni safetensors estándar, por lo que no se puede cargar en vLLM, llama.cpp ni Ollama.
- Hardware restringido: solo Mac con chip M5 Ultra y macOS 27.2+; aunque se menciona un objetivo de 256 GB, las mediciones son con 512 GB y 192,5 GiB residentes.
- Fidelidad imperfecta: la coincidencia top-token con el original es del 91,50% en la medición principal, lo que implica deriva acumulativa en generaciones largas; el autor aclara que la coincidencia no mide precisión de respuestas.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe, por lo que el comportamiento en español no está verificado.
- Riesgo de alucinación: no hay benchmarks de precisión factual ni de seguridad; al ser una cuantización de un modelo base de razonamiento, no se puede asumir fiabilidad en dominios sensibles.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License es de código abierto limitado; exige revisar `LICENSE.md` y sus excepciones, estados de aduana o umbrales de uso comercial antes de producción.
- Ausencia de garantía de rendimiento: todas las cifras proceden del autor sobre 4 prompts y 3 semillas; no hay validación independiente.
- Madurez del software: el runtime recomendado es una beta (0.2.0-beta.39) y el modelo tiene 9 descargas, sin comunidad que haya reportado problemas.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Mistral-5-Flash
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de archivos y checksums: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Mistral-5-Flash/tree/main
- Comparativa de la familia Ciru RCS: https://rcs.ciru.ai/mistral-5
- Mediciones y prompts empleados: https://rcs.ciru.ai/mistral-5/measurements.json
- Licencia (LICENSE.md en el repo): https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Mistral-5-Flash/blob/main/LICENSE.md
