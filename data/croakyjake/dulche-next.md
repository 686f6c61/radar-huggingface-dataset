# CroakyJake/Dulche-Next

## Resumen

Dulche Next es un adaptador ALORA de tipo "selected-expert" publicado por el usuario CroakyJake sobre el modelo base Qwen/Qwen4-35B-A3B. El adaptador se entrenó sobre la cuantización Q4_K_M exacta del GGUF de Qwen4-35B-A3B incluida en el propio repositorio, con 2.000 actualizaciones programadas del optimizador. El fichero de adaptador contiene 640 tensores en FP32 correspondientes a cuatro expertos por capa en 40 capas, con rango 16 y alpha 32.

Se trata de un export personalizado de ALORA y no de un adaptador LoRA estándar compatible con PEFT o llama.cpp: el GGUF base sin ajustar no incorpora el adaptador, y un runtime compatible debe enlazar los tensores a las proyecciones exactas de los expertos seleccionados con la escala indicada. El repositorio ocupa 36,1 GB e incluye únicamente pesos, información de licencia y metadatos de publicación; no se incluyen dataset, prompts, estado del optimizador ni checkpoint reanudable, y el benchmark de UI emparejado aún no se ha completado. El modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B); adaptador ALORA selected-expert sobre 4 expertos por capa en 40 capas |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado) |
| Parametros activos | No disponible (modelo base MoE con sufijo A3B, sin cifra confirmada en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF base incluido); adaptador en FP32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha del adaptador; el modelo base se distribuye bajo Apache-2.0 |
| Formato de pesos | GGUF (base) + tensores de adaptador ALORA en FP32 (640 tensores, rango 16, alpha 32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts). Dulche Next es un adaptador ALORA de tipo selected-expert: en lugar de ajustar todas las proyecciones, selecciona cuatro expertos por capa en 40 capas y entrena tensores de bajo rango (rank 16, alpha 32) sobre esas proyecciones concretas. El fichero de adaptador contiene 640 tensores en FP32. El GGUF base Q4_K_M no se modifica.

El entrenamiento completó 2.000 actualizaciones programadas del optimizador sobre la cuantización Q4_K_M exacta del GGUF base (distribución histórica de ggml-org, revisión 139730111990ae9f6dee8c4660d15a3b7a127c95, identificada por SHA-256 en el repositorio). No se proporcionan datos sobre el dataset, la composición de tokens, ni si hubo RLHF o DPO. El autor indica que el benchmark de UI emparejado no se ha completado.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como "conversational").
- Ajuste selectivo de expertos sobre el modelo base Qwen4-35B-A3B, lo que permite especializar subconjuntos de expertos sin modificar los pesos base.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades heredadas del modelo base Qwen4-35B-A3B: no disponibles en detalle en la información proporcionada.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Experimentación con adaptadores ALORA selected-expert: el repositorio sirve como referencia para investigar cómo enlazar tensores de adaptador a proyecciones de expertos concretas en un runtime MoE, con manifest de fingerprints incluido.
- Evaluación de ajuste conversacional sobre cuantización Q4_K_M: útil para medir el impacto de un adaptador de bajo rango entrenado directamente sobre pesos cuantizados, sin necesidad de reentrenar el modelo base.
- Despliegue experimental en entornos con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que puede servirse en infraestructura de inferencia estándar, siempre que el runtime soporte la carga del adaptador ALORA.
- Investigación de reproducibilidad: el repositorio incluye SHA-256 del base y un adapter-manifest.json con fingerprints y selección de expertos, lo que facilita reproducir el experimento en un entorno controlado.
- Pruebas de cuantización e imatrix: la etiqueta "imatrix" indica que el GGUF base se generó con matriz de importancia, relevante para estudiar el efecto de la cuantización en la calidad del ajuste.
- Prototipado de asistentes conversacionales: el modelo está etiquetado como conversacional y puede usarse en pruebas de diálogo multi-turno, aunque sin benchmarks publicados que respalden su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el benchmark de UI emparejado no se ha completado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros del Hub no está verificado y el tamaño del repo es de 36,1 GB, lo que incluye el GGUF Q4_K_M y el adaptador).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el autor advierte que no es un adaptador LoRA compatible con PEFT ni con llama.cpp; se requiere un runtime compatible con ALORA selected-expert que enlace los 640 tensores a las proyecciones exactas de los expertos seleccionados. La etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información.

## Limitaciones y advertencias

- El adaptador no es un LoRA estándar compatible con PEFT ni con llama.cpp; cargar el GGUF base no activa el ajuste. Un runtime incompatible producirá resultados sin el efecto del adaptador.
- Solo se incluyen pesos, licencia y metadatos: no hay dataset, prompts, imágenes, estado del optimizador ni checkpoint reanudable, lo que limita la reproducibilidad completa del entrenamiento.
- El benchmark de UI emparejado no se ha completado, por lo que no hay evidencia publicada de mejora respecto al base.
- La licencia del adaptador no está especificada; el modelo base es Apache-2.0, pero el uso comercial del adaptador debe verificarse con el autor.
- El modelo tiene 0 descargas y 0 likes, sin historial de uso ni validación comunitaria.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- El recuento de parámetros del Hub no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/CroakyJake/Dulche-Next
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Distribución GGUF histórica del base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Adapter manifest (referenciado en la model card): adapter-manifest.json (en el repositorio de Dulche-Next)
