# hermitdave/Agnes-3.0-Flash-DWQ-4bit-MTP

## Resumen

Agnes-3.0-Flash-DWQ-4bit-MTP es una cuantización de 4 bits del modelo Agnes-3.0-Flash, desarrollado originalmente por Agnes AI y distribuida por el usuario hermitdave. Se trata de un modelo de generación de texto de aproximadamente 33.000 millones de parámetros con una arquitectura híbrida que combina capas de atención global con capas delta-recurrentes (GatedDeltaNet), lo que lo aleja del transformer denso convencional. Esta variante emplea cuantización DWQ (Distillation-Aware Weight Quantization) con grupo de 64 y elimina la torre de visión para dejar solo inferencia de texto.

La relevancia del modelo reside en dos elementos técnicos concretos: por un lado, la cuantización DWQ a 4 bits, que según el autor preserva más capacidad que un redondeo simple (RTN) al mismo ancho de bits; por otro, la incorporación de una cabeza MTP (Multi-Token Prediction) nativa que habilita decodificación especulativa. El autor reporta una aceleración de aproximadamente 2,7 veces sobre la línea base en hardware Apple Silicon con oMLX.

Con 262.144 tokens de contexto y un tamaño de repositorio de 18,9 GB, el modelo está pensado para despliegue en entornos MLX/oMLX sobre Apple Silicon. La licencia es Apache 2.0, lo que facilita su uso comercial. Conviene señalar que el autor publicó una corrección el 16 de octubre de 2026: la subida inicial incluía una cabeza MTP malformada que impedía la carga del modelo, por lo que las copias descargadas antes de esa fecha deben volver a descargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration, híbrida (GatedDeltaNet + atención global); 54 capas delta-recurrentes + 18 capas de atención global |
| Parametros totales | 32.205.067.008 (~32,2B según safetensors; el autor indica ~33B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | DWQ 4-bit, group_size=64, modo affine uniforme (sin overrides por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards), biblioteca transformers; también compatible con MLX-LM y oMLX |
| Cabeza MTP | 1 capa, FFN 19456 (habilita decodificación especulativa) |
| Vision | Eliminada (solo texto) |
| Tamano del repo | 18,9 GB (~18,5 GB cuantizado, sin visión) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Flash emplea una arquitectura híbrida de 72 capas en total: 54 capas delta-recurrentes basadas en GatedDeltaNet y 18 capas de atención global completa. Esta combinación busca reducir el coste computacional y de memoria asociado a la atención completa en contextos largos, manteniendo capacidad de recuperación de información a larga distancia mediante las capas de atención global. La clase de implementación es Qwen3_5ForConditionalGeneration, lo que indica que el modelo reutiliza el andamiaje de la familia Qwen3.5.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no hay datos sobre número de tokens, composición del dataset ni si se aplicaron fases de RLHF o DPO. La innovación técnica documentada en esta variante es doble. Primero, la cuantización DWQ, que utiliza datos de calibración para ajustar escalado y redondeo en función de la distribución real de activaciones, gestionando mejor los valores atípicos que el redondeo al vecino más cercano. Segundo, la cabeza MTP de una capa con FFN de 19456, que permite decodificación especulativa con profundidad configurable. El autor indica que la cabeza MTP inicial estaba malformada (proyecciones de 21504 en lugar de 19456 y escalas con grupo inválido) y fue sustituida por la del build oQ4e.

## Capacidades

- Generación de texto conversacional multi-turno en modo texto (la torre de visión está eliminada en esta variante).
- Razonamiento y generación de código heredados del modelo base, sin datos específicos publicados sobre rendimiento en estas tareas.
- Decodificación especulativa mediante cabeza MTP, con profundidad configurable (el autor reporta resultados con profundidad 4).
- Contexto largo de 262.144 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Compatibilidad con la API de transformers, MLX-LM y oMLX (endpoint `/v1/chat/completions`).
- Soporte de tool calling y function calling: no disponible en la documentación.
- Capacidades de agente y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible; el autor no declara idiomas soportados.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, el modelo puede ingerir informes, contratos o bases de código completas en una sola pasada sobre un Mac con Apple Silicon, sin depender de servicios en la nube.
- Asistente de programación en estación de trabajo: la licencia Apache 2.0 y el formato MLX permiten integrarlo en editores o pipelines locales de revisión de código, aprovechando la decodificación especulativa para reducir la latencia percibida.
- Prototipado de agentes conversacionales: el endpoint compatible con `/v1/chat/completions` en oMLX facilita conectar el modelo a frameworks de agentes que esperan una API estilo OpenAI.
- Análisis de corpus técnicos: la combinación de contexto largo y arquitectura híbrida reduce el coste de atención en secuencias extensas, lo que resulta adecuado para resumir o extraer información de documentación técnica voluminosa.
- Investigación sobre cuantización: el modelo sirve como caso de estudio reproducible de DWQ a 4 bits frente a RTN, con métricas de velocidad y aceptación de MTP publicadas por el autor.
- Despliegue en hardware de consumo Apple: con ~17,3 GB de huella de carga en un equipo de 64 GB (con prefill ANE desactivado), es viable ejecutarlo en un MacBook Pro o Mac Studio de gama alta sin GPU dedicada.
- Evaluación de decodificación especulativa: la cabeza MTP con tasas de aceptación del 68-71% permite experimentar con profundidades de especulación y medir el equilibrio entre velocidad y calidad.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son mediciones de velocidad de inferencia en un M3 Max de 64 GB con oMLX, generaciones de 512 tokens y profundidad MTP 4. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor |
|---|---|
| Linea base (sin MTP) | ~11,1 tok/s |
| Con MTP (profundidad 4) | ~30 tok/s |
| Tasa de aceptacion MTP | 68-71% |
| Tokens por ciclo | 2,4-2,7 |
| Aceleracion | ~2,7x |
| Sobrecarga de MTP | ~1,5% del tiempo por paso |
| Aceptacion por profundidad | d1 ~74%, d2 ~68%, d3 ~67%, d4 ~72% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~17,3 GB de huella de carga en un equipo de 64 GB con prefill ANE desactivado; con ANE activado la huella sube a ~31 GB y el proceso puede ser terminado por falta de memoria (OOM).
- GPU recomendadas: el autor valida el modelo en Apple Silicon (M3 Max de 64 GB) mediante oMLX. No se documentan pruebas en GPU NVIDIA o AMD.
- GPU de consumo: no hay datos publicados sobre ejecución en RTX 4090 u otras GPU de consumo; el formato y las herramientas documentadas apuntan a MLX, no a CUDA.
- Opciones de despliegue: MLX-LM (carga directa con `mlx_lm.load`), oMLX con decodificación especulativa MTP y endpoint `/v1/chat/completions`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~11,1 tok/s sin MTP y ~30 tok/s con MTP de profundidad 4 en M3 Max de 64 GB, según el autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad que permitan una comparación rigurosa con alternativas. La siguiente tabla recoge únicamente los datos estructurales conocidos de esta variante frente a referencias de la misma familia; los campos sin información se marcan como no disponibles.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Agnes-3.0-Flash-DWQ-4bit-MTP (esta ficha) | ~32,2B | 262.144 | DWQ 4-bit, grupo 64 | Apache 2.0 | Solo texto, MTP, orientado a MLX |
| Agnes-3.0-Flash (base, Agnes AI) | ~33B | 262.144 | bf16 (presumible) | no disponible en la informacion | Incluye torre de visión |
| Build oQ4e de Agnes | no disponible | no disponible | 4-bit uniforme, grupo 64 | no disponible | Origen de la cabeza MTP corregida |
| Alternativas de ~30B con contexto largo | no disponible | no disponible | no disponible | no disponible | Sin datos publicados en la informacion proporcionada |

## Limitaciones y advertencias

- La cabeza MTP de la subida inicial estaba malformada e impedía la carga en oMLX; si se descargó el modelo antes del 16 de octubre de 2026, es necesario volver a descargarlo.
- La torre de visión ha sido eliminada: el modelo no procesa imágenes pese a que la etiqueta del repositorio incluya image-text-to-text.
- No hay información publicada sobre sesgos, comportamiento multilingüe ni tasas de alucinación; conviene evaluar el modelo en el dominio concreto antes de usarlo en producción.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8G u otros), por lo que la comparación con alternativas de tamaño similar no puede hacerse con datos.
- El soporte documentado se limita a MLX-LM y oMLX sobre Apple Silicon; no hay evidencia de funcionamiento en vLLM, llama.cpp o TGI, lo que restringe el despliegue en infraestructura CUDA.
- Con prefill ANE activado en un equipo de 64 GB la huella de memoria sube a ~31 GB y el proceso puede ser terminado por OOM; el autor recomienda desactivarlo.
- Aunque la licencia es Apache 2.0, el modelo base procede de Agnes AI y la cabeza MTP de un build de terceros (oQ4e); conviene verificar los términos de las fuentes originales antes de un uso comercial a gran escala.
- El repositorio tiene un volumen de descargas muy bajo (40) y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Agnes-3.0-Flash-DWQ-4bit-MTP
- Modelo base Agnes-3.0-Flash (Agnes AI): no disponible en la información proporcionada
- Build oQ4e (origen de la cabeza MTP): no disponible en la información proporcionada
- Hermes Agent (Nous Research), usado en la reparación y validación: https://hermes-agent.nousresearch.com
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada
