# jakejb53/Qwen4-35B-A3B-W4A16-G32-asym-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-G32-asym-AutoRound es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B, publicada por el usuario jakejb53. Se trata de un artefacto de compresion, no de un modelo entrenado desde cero: aplica cuantizacion weight-only asimetrica a los expertos enrutados de la arquitectura MoE del modelo base, manteniendo en BF16 el resto de componentes (atencion lineal, atencion dispersa, expertos compartidos, routers, torre de vision, embeddings y cabezas de salida).

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4MoeForConditionalGeneration: 40 capas (30 de atencion lineal Gated DeltaNet y 10 de atencion dispersa), tamano oculto 2048, 256 expertos con 8 activos por token, tabla n-gram de 20.500 millones de parametros, torre de vision y cabeza MTP. Segun los safetensors, el checkpoint contiene 28.911.376.275 parametros reales.

La relevancia de esta ficha es practica: reduce el peso en disco de 113,7 GB (BF16) a 68 GB (4,6 bits por peso cuantizado), lo que permite desplegar un modelo multimodal de gran tamano en hardware mas modesto manteniendo las partes sensibles a la precision en BF16. El modelo esta pensado para inferencia en ingles con transformers y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE hibrida: 30 capas de atencion lineal Gated DeltaNet, 10 de atencion dispersa, torre de vision, cabeza MTP) |
| Parametros totales | 28.911.376.275 (segun safetensors) |
| Parametros activos | 8 de 256 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 asimetrica, grupo de 32, escalas FP16, ~4,6 bits por peso cuantizado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards + archivo MTP separado), transformers |

## Arquitectura y entrenamiento

El modelo base combina capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa e incluye una tabla n-gram de 20.500 millones de parametros, una torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction). La cuantizacion se aplica exclusivamente a las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados: 30.720 modulos (40 capas x 256 expertos x 3 proyecciones). Todo lo demas permanece en BF16: atencion lineal, atencion dispersa y su indexador, experto compartido, router, mezcladores de hiperconexion, proyecciones PLE, normas, tabla n-gram (128 shards, 38 GiB), embeddings, lm_head, torre de vision y cabeza MTP (797 tensores, 1,6 GB, en model_extra_tensors.safetensors).

El metodo de cuantizacion es AutoRound 0.17.0-dev con SignRoundV2 y inicializacion NeUQI, empaquetado AWQ GEMM. El ajuste uso 600 iteraciones por bloque, batch de 8 y tasa de aprendizaje 1/600 con decaimiento lineal. La calibracion empleo 512 secuencias de 2.048 tokens: 256 de ultrachat_200k, 192 de OpenCodeInstruct y 64 de pile-10k, renderizadas con el tokenizador nativo de Qwen4 en esfuerzo de razonamiento alto y sin prompt de sistema por defecto. El ajuste tardo 2 h 09 min en dos RTX PRO 6000 Blackwell, con picos de 57 GB de RAM y 71 GB / 48 GB de VRAM. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en ingles, heredados del modelo base Qwen4-35B-A3B.
- Entrada multimodal image-text-to-text mediante la torre de vision, que se conserva en BF16.
- Generacion de codigo, respaldada por el uso de OpenCodeInstruct en la calibracion (aunque no se documentan benchmarks).
- Capacidad MoE con 256 expertos y 8 activos por token, lo que reduce el coste de computo por token frente a un modelo denso del mismo tamano.
- Tabla n-gram de 20.500 millones de parametros integrada en el modelo, orientada a la prediccion de siguiente token.
- Cabeza MTP para prediccion multi-token, potencialmente util para decodificacion especulativa.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas a ingles segun la model card.

## Casos de uso

- Despliegue de un modelo multimodal de gran tamano en infraestructura con VRAM limitada: con 68 GB en disco frente a 113,7 GB en BF16, cabe en configuraciones de 2 x 48 GB o 1 x 80 GB con cuantizacion adicional, manteniendo la torre de vision en BF16 para tareas de imagen.
- Procesamiento de documentos con imagen y texto: la torre de vision en BF16 permite extraer informacion de capturas, formularios o diagramas y generar respuestas textuales en ingles.
- Generacion de codigo asistida: el modelo base y la calibracion con OpenCodeInstruct lo orientan a tareas de programacion; se integraria en pipelines de CI/CD mediante la API de transformers o endpoints compatibles.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de W4A16 asimetrica con grupo 32 en un MoE hibrido, comparando contra el modelo base en BF16.
- Servicio de chat multi-turno en ingles: el pipeline image-text-to-text y la calibracion con ultrachat_200k lo hacen adecuado para conversaciones con contexto textual, siempre que se valide la longitud de contexto real.
- Evaluacion de decodificacion especulativa: la cabeza MTP conservada en BF16 permite experimentar con prediccion multi-token para acelerar la inferencia.
- Prototipado de asistentes con entrada visual: demos de endpoints compatibles para clasificacion de imagenes con explicacion textual, sin necesidad de un segundo modelo de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta metricas de compresion y del proceso de cuantizacion: 4,6 bits por peso cuantizado, 9,6 bits efectivos por parametro, 600 iteraciones de ajuste, 512 muestras de calibracion y un peso en disco de 68 GB frente a 113,7 GB en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 68 GB en disco; con activaciones y cache KV en BF16 se necesita aproximadamente 70-80 GB de VRAM para una ejecucion comoda, aunque la cifra exacta no esta disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 Blackwell (71 GB y 48 GB usados durante el ajuste en dos unidades).
- Cabe en consumer GPU: no en una sola unidad de 24 GB; requiere al menos una GPU de 80 GB o reparto en varias GPUs.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El ajuste de cuantizacion tardo 2 h 09 min en dos RTX PRO 6000 Blackwell, dato que no equivale a rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jakejb53/Qwen4-35B-A3B-W4A16-G32-asym-AutoRound | 28.911.376.275 | no disponible | W4A16 asimetrica, grupo 32 | apache-2.0 | Hugging Face, 26 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | BF16 (113,7 GB) | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta validado.
- La cuantizacion W4A16 introduce perdida de precision en los expertos enrutados; no se documenta la degradacion frente al modelo base en BF16.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La longitud de contexto no esta documentada; no se debe asumir la del modelo base sin verificacion.
- El repositorio tiene 26 descargas y 1 like, con actualizacion el 2026-12-05; es un artefacto reciente y poco validado por la comunidad.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El autor indica que el ensamblaje mezcla pesos del ajuste con config, tokenizador y archivos MTP de una exportacion de cero iteraciones; conviene validar la coherencia del checkpoint antes de produccion.
- El modelo base declara 35B en el nombre pero los safetensors reportan 28,9B parametros reales; verificar la cifra antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/jakejb53/Qwen4-35B-A3B-W4A16-G32-asym-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
