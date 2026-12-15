# mradermacher/New-Order-24B-i1-GGUF

## Resumen

New-Order-24B-i1-GGUF es una colección de cuantizaciones GGUF del modelo base New-Order-24B, publicada por el usuario mradermacher. Se trata de una conversión a formato GGUF optimizada mediante cuantización con pesos ponderados e imatrix, pensada para facilitar la ejecución del modelo en entornos de inferencia local con llama.cpp y herramientas derivadas.

El modelo cuenta con aproximadamente 23.572 millones de parámetros totales en sus pesos originales, lo que lo sitúa en la categoría de modelos de tamaño medio-grande orientados a tareas conversacionales. El repositorio ocupa 33,1 GB e incluye un amplio abanico de niveles de cuantización, desde opciones muy agresivas (IQ1_S, IQ1_M) hasta configuraciones de mayor fidelidad (Q6_K, Q5_K_M).

La relevancia de esta publicación radica en que ofrece múltiples compromisos entre tamaño y calidad para que desarrolladores e investigadores puedan desplegar el modelo en hardware diverso, desde GPUs de consumo hasta servidores con VRAM limitada, sin necesidad de realizar la conversión a GGUF por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 23.572.403.200 (23,57 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix y pesos ponderados) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base New-Order-24B en la información proporcionada. Los metadatos del repositorio indican que la conversión se realizó desde formato Hugging Face (convert_type: hf) con cuantización versión 2 (quantize_version: 2) y tensores de salida cuantizados (output_tensor_quantised: 1).

La cuantización emplea la técnica de imatrix con pesos ponderados, una metodología que ajusta los niveles de cuantización de cada tensor en función de su importancia, medida a partir de estadísticas de activaciones. Esto permite obtener cuantizaciones de baja precisión con una pérdida de calidad menor que la cuantización uniforme. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Ejecución local mediante el formato GGUF, compatible con llama.cpp y derivados.
- Múltiples niveles de cuantización para adaptarse a distintos presupuestos de memoria.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modos de razonamiento extendido.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en estaciones de trabajo con llama.cpp u Ollama para mantener conversaciones multi-turno sin depender de servicios en la nube, eligiendo el nivel de cuantización según la VRAM disponible.
- Prototipado de aplicaciones de chat en entornos sin GPU dedicada: las cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo en CPU o en GPUs de gama media con memoria limitada, facilitando pruebas de concepto.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir la degradación de calidad entre niveles (desde Q6_K hasta IQ1_S) usando el mismo modelo base, lo que resulta útil para estudiar el impacto de la cuantización en tareas concretas.
- Integración en pipelines de generación de texto por lotes: el formato GGUF y la compatibilidad con endpoints permiten servir el modelo mediante servidores compatibles con la API de OpenAI para tareas de generación masiva.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, el modelo es adecuado para procesar datos sensibles sin enviarlos a terceros.
- Base para ajuste fino o destilación posterior: las cuantizaciones de mayor fidelidad (Q5_K_M, Q6_K) pueden servir como referencia para validar el comportamiento del modelo original antes de aplicar técnicas de compresión adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel de cuantización elegido. Para un modelo de 23,57 mil millones de parámetros, las cuantizaciones de 4 bits (Q4_K_M, IQ4_XS) requieren aproximadamente 13-15 GB de VRAM; las de 5-6 bits (Q5_K_M, Q6_K) rondan 17-20 GB; las de 2-3 bits (IQ2, IQ3) pueden bajar a 8-11 GB.
- GPU recomendadas: para cuantizaciones Q5/Q6, GPUs con 24 GB o más (RTX 4090, A6000, A100 40GB, H100). Para cuantizaciones Q4, GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) o 24 GB. Para cuantizaciones IQ2/IQ3, GPUs de 8-12 GB o ejecución parcial en CPU.
- Cabe en GPU de consumo: sí, en configuraciones de 16-24 GB con cuantizaciones Q4 o inferiores; en GPUs de 8-12 GB solo con cuantizaciones muy agresivas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF y endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base New-Order-24B ni sobre alternativas comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- La licencia del modelo no está indicada en la información disponible, por lo que no puede confirmarse si se permite el uso comercial. Es imprescindible consultar la licencia del modelo base (Sorihon/New-Order-24B) antes de cualquier despliegue en producción.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) pueden degradar significativamente la calidad de las respuestas; se recomienda validar el nivel elegido con evaluaciones propias.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que puede indicar una adopción limitada y menor validación comunitaria.
- La fecha de creación del repositorio (2026-12-15) y la ausencia de metadatos de pipeline, idiomas y licencia limitan la trazabilidad y la confianza en la documentación.
- Al ser una cuantización de terceros, no se garantiza que el comportamiento coincida exactamente con el modelo original; conviene comparar con el modelo base antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/New-Order-24B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Order-24B
