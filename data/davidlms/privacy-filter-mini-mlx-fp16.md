# davidlms/privacy-filter-mini-mlx-fp16

## Resumen

Privacy Filter Mini MLX FP16 es una conversión comunitaria del modelo Valendra Privacy Filter Mini, un detector de información personal identificable (PII) entrenado sobre Qwen3-0.6B-Base y publicado por el usuario davidlms. El modelo original lo desarrolla Valendra y está formulado como una tarea de token classification con etiquetado BIOES, orientada a localizar y clasificar entidades sensibles en texto en inglés y español.

La conversión no añade entrenamiento: únicamente reempaqueta los pesos en FP16 para la librería MLX de Apple y proporciona un script de inferencia para Apple Silicon. Con 596.091.945 parámetros (aproximadamente 0,6 mil millones), el modelo es lo bastante pequeño para ejecutarse en un portátil con memoria unificada, lo que lo hace relevante para flujos de anonimización en local sin enviar datos sensibles a servicios externos.

El interés práctico está en su rendimiento en hardware Apple: según la model card, en una muestra sintética en español de 4.270 tokens, MLX FP16 tarda 2,34 s en un Mac mini M1 (16 GB) frente a 5,35 s de Transformers con MPS en FP32, y 1,25 s en un M3 Pro (18 GB) frente a 2,43 s. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3-0.6B-Base, adaptado a token classification con etiquetado BIOES |
| Parametros totales | 596.091.945 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 (esta conversion); no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only denso de unos 596 millones de parámetros, y se especializa mediante fine-tuning supervisado para token classification con esquema BIOES (begin, inside, outside, end, single), lo que permite extraer fragmentos de entidad de longitud variable. La tarea concreta es la detección de PII: el modelo asigna una etiqueta a cada token y luego se decodifican las secuencias BIOES en spans.

Esta versión concreta (davidlms/privacy-filter-mini-mlx-fp16) es una conversión de comunidad: no se realizó entrenamiento adicional, solo la conversión de pesos a FP16 para MLX y la publicación de un script de inferencia (`privacy_mlx.py`) que requiere `mlx`, `numpy` y `tokenizers`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; la model card remite al repositorio de Valendra y a la ficha del modelo original para la metodología.

## Capacidades

- Detección y clasificación de información personal identificable (PII) mediante token classification con etiquetado BIOES.
- Extracción de spans de entidad de longitud variable a partir de la decodificación de secuencias BIOES.
- Procesamiento bilingüe en inglés y español.
- Ejecución local en Apple Silicon mediante la librería MLX, con un script de inferencia incluido.
- Integración con el ecosistema Hugging Face a través del pipeline `token-classification`.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo está especializado exclusivamente en etiquetado de tokens.

## Casos de uso

- Anonimización previa a registro de logs: el modelo puede ejecutarse en local sobre lotes de texto para sustituir o enmascarar PII antes de almacenar trazas, evitando que datos sensibles salgan del dispositivo.
- Cumplimiento de RGPD en pipelines de datos: como clasificador de tokens en español e inglés, permite construir un paso de redacción automática en procesos de tratamiento de documentos personales.
- Procesamiento de documentos en portátiles Apple: gracias a MLX FP16, un Mac mini M1 de 16 GB procesa una muestra de 4.270 tokens en 2,34 s, lo que hace viable la anonimización interactiva sin GPU dedicada.
- Filtrado en herramientas de soporte al cliente: antes de enviar transcripciones a un sistema de análisis, el modelo puede marcar nombres, direcciones u otros identificadores para su redacción.
- Preprocesado para entrenamiento de modelos: permite detectar y eliminar PII de corpus en inglés y español antes de usarlos en fine-tuning, reduciendo riesgos legales y de memorización.
- Higiene de datos en investigación clínica o académica: el modelo sirve como primera pasada de revisión de textos, siempre con verificación humana posterior, dado que la propia model card advierte de que puede pasar por alto información sensible.
- Despliegue en entornos sin conectividad: al ser un modelo de 0,6 mil millones de parámetros con pesos FP16, puede ejecutarse íntegramente en local en dispositivos con memoria unificada, sin depender de APIs externas.

## Benchmarks y rendimiento

La model card proporciona tiempos de inferencia (mediana de tres ejecuciones en caliente sobre la misma muestra sintética en español de 4.270 tokens, incluyendo tokenización y decodificación BIOES):

| Backend | Mac mini M1 (16 GB) | M3 Pro (18 GB) |
|---|---:|---:|
| Transformers / MPS FP32 | 5,35 s | 2,43 s |
| Transformers / MPS FP16 | 4,59 s | 2,21 s |
| MLX FP16 | 2,34 s | 1,25 s |

En cada Mac, MLX FP16 coincidió con los 241 spans devueltos por Transformers FP32 y añadió un span adicional. La propia model card aclara que esta medida refleja el acuerdo en una única muestra, no la precisión de detección. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con 596 millones de parámetros en FP16, los pesos ocupan aproximadamente 1,2 GB (el tamaño del repositorio es de 1,2 GB); el espacio total en memoria depende de la longitud de secuencia y del overhead de tokenización.
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que el objetivo principal es Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max). En la model card se reportan pruebas en Mac mini M1 con 16 GB y M3 Pro con 18 GB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 16 GB o superior; también podría ejecutarse en GPUs NVIDIA de gama media mediante Transformers, aunque no se proporcionan cifras para ese caso.
- Opciones de despliegue: MLX con el script `privacy_mlx.py` incluido (requiere `mlx`, `numpy` y `tokenizers`); Transformers con backend MPS en macOS (comparado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,34 s por muestra de 4.270 tokens en Mac mini M1 y 1,25 s en M3 Pro con MLX FP16, incluyendo tokenización y decodificación BIOES.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| davidlms/privacy-filter-mini-mlx-fp16 | 596 M | No disponible | en, es | Apache 2.0 | Conversion MLX FP16 del modelo de Valendra; 2,34 s / 4.270 tokens en M1 |
| valendra/privacy-filter-mini | No disponible | No disponible | en, es | Apache 2.0 | Modelo original entrenado sobre Qwen3-0.6B-Base; referencia de metodología |
| Qwen/Qwen3-0.6B-Base | ~0,6 B | No disponible | No disponible | No disponible | Modelo base sin fine-tuning para PII; no es un detector de entidades |

No se dispone de información sobre otros detectores de PII comparables en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo y a su base.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el detector puede pasar por alto información sensible; no debe usarse como única barrera de anonimización sin revisión humana o capas adicionales.
- El acuerdo de spans reportado (241 coincidentes más uno adicional) se midió en una única muestra sintética y no constituye una evaluación de precisión ni de recall.
- No se han publicado métricas de benchmarks estándar ni de evaluación de detección de PII en la información disponible.
- El modelo solo cubre inglés y español; no hay datos sobre su comportamiento en otros idiomas.
- La longitud de contexto no está documentada en la información proporcionada, lo que limita la planificación de documentos largos.
- Esta versión es una conversión comunitaria sin entrenamiento adicional: cualquier limitación del modelo original se hereda íntegramente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B-Base y del modelo original de Valendra.
- El despliegue documentado se centra en MLX y Apple Silicon; no se ofrecen garantías ni cifras para otros backends.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidlms/privacy-filter-mini-mlx-fp16
- Modelo original: https://huggingface.co/valendra/privacy-filter-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Organización Valendra en Hugging Face: https://huggingface.co/valendra
- Código de Valendra: https://github.com/valendra-tech/valendra-privacy-filter
