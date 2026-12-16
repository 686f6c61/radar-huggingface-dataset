# GCSA-AiLab/LFM3-1.7B-Uncensored-FP8

## Resumen

LFM3-1.7B-Uncensored-FP8 es una versión cuantizada en FP8 del modelo LFM3-1.7B de Liquid AI, publicada por GCSA-AiLab. Se trata de un modelo de generación de texto compacto, orientado a agentes locales y aplicaciones especializadas en dispositivos de borde (edge deployment), que ha sido sometido a un proceso de desalineación (abliterix) para reducir la tasa de rechazos del modelo original. El modelo base destaca por su arquitectura híbrida que combina convoluciones cortas con puertas, atención deslizante y atención global, así como por una ventana de contexto de 262.144 tokens (256K), inusualmente amplia para un modelo de este tamaño.

La relevancia de esta ficha radica en la combinación de tres factores: un tamaño reducido (1,73B de parámetros) que lo hace viable en hardware de consumo, un contexto extendido de 256K tokens y el entrenamiento específico para uso de herramientas y salida estructurada. El modelo soporta 16 idiomas, entre ellos inglés, chino y japonés, aunque la variante cuantizada está etiquetada oficialmente para chino e inglés. El repositorio pesa unos 2,0 GB en formato safetensors con compresión compressed-tensors FP8, lo que facilita su despliegue en GPUs con VRAM limitada.

Según la propia model card, el modelo es adecuado para tareas acotadas (extracción de campos, generación de JSON, llamadas a herramientas) y puede ajustarse por fine-tuning con datos de dominio, pero puede tener dificultades con razonamiento multi-paso complejo o codificación autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida LFM3: 24 capas, 13 convoluciones cortas con puertas (gated short convolutions), 5 capas de atencion deslizante (sliding-window attention) y 6 capas de atencion global |
| Parametros totales | 1.728.801.536 (~1,73B) |
| Parametros activos | no disponible (no se indica si es MoE; la arquitectura descrita sugiere modelo denso) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | FP8 (compressed-tensors) |
| Idiomas soportados | Chino (zh) e ingles (en) en esta variante; el modelo base declara 16 idiomas, incluidos japones |
| Licencia | lfm-open-license-v1.0 (licencia "other") |
| Formato de pesos | safetensors (FP8, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI emplea una arquitectura hibrida de 24 capas que combina tres tipos de bloques: 13 capas de convolucion corta con puertas (gated short convolutions), 5 capas de atencion con ventana deslizante y 6 capas de atencion global. Este diseno hibrido (tipo convolucion + atencion local + atencion global) permite gestionar contextos largos de forma mas eficiente que un transformer puramente atencional, lo que explica la ventana de contexto de 256K tokens en un modelo tan compacto.

Sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), la informacion disponible no ofrece detalles. La model card indica que el modelo recibio entrenamiento para uso de herramientas (tool use) y salida estructurada, lo que le permite extraer campos de conversaciones y generar argumentos que coinciden con una definicion de funcion. La variante aquí descrita aplica un proceso de modificacion denominado "abliterix" sobre el modelo BF16 original para reducir rechazos: en un conjunto fijo de 100 prompts, el modelo original rechazaba 15, y la version modificada busca eliminar ese comportamiento. La fidelidad de la cuantizacion FP8 se midio comparando distribuciones next-token a vocabulario completo: KL media de ~0,022028 respecto al modelo original en 100 prompts benignos, una metrica que no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida.

## Capacidades

- Generacion de texto conversacional en chino e ingles (esta variante); el modelo base declara soporte para 16 idiomas.
- Salida estructurada: generacion de JSON y datos estructurados a partir de instrucciones en lenguaje natural.
- Tool calling: entrenado para extraer campos de conversaciones y generar argumentos compatibles con definiciones de funciones.
- Ventana de contexto de 256K tokens, util para procesar documentos largos manteniendo entrada y salida dentro del mismo presupuesto.
- Apto para fine-tuning con datos de dominio para terminologia y formatos especificos.
- Version desalineada (uncensored): reduce los rechazos del modelo original (15 rechazos en 100 prompts en la version base).
- No recomendado para razonamiento multi-paso complejo ni codificacion autonomia, segun la propia model card.

## Casos de uso

- Extraccion de informacion estructurada: dado un texto conversacional, el modelo puede devolver JSON con campos concretos (propietario, tarea, fecha limite), usando null para valores ausentes, gracias a su entrenamiento en salida estructurada.
- Agentes locales en dispositivos de borde: su tamano de ~1,73B y la huella de ~2 GB en FP8 permiten ejecutarlo en hardware modesto para pipelines de agentes que requieren llamadas a herramientas.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o clasificar documentos extensos sin fragmentacion, siempre que la memoria del runtime lo permita.
- Atencion al cliente automatizada: puede gestionar conversaciones multi-turno extrayendo datos estructurados (nombre, incidencia, prioridad) para alimentar sistemas de ticketing.
- Relleno de formularios y automatizacion de back-office: conversion de instrucciones o correos en argumentos de funciones para APIs internas.
- Base para fine-tuning de dominio: terminologia medica, legal o industrial puede incorporarse mediante ajuste fino sobre el modelo base o esta variante.
- Prototipado de asistentes sin filtros de alineacion: para investigadores que estudian comportamiento de modelos desalineados o control de contenido en la capa de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion publicados son:

| Metrica | Resultado |
|---|---|
| Rechazos (modelo base BF16, conjunto Abliterix de 100 prompts) | 15 rechazos |
| KL media (base → exportado, 100 prompts benignos, next-token) | ~0,022028 |

Estos resultados aplican solo a la configuracion descrita; las variantes cuantizadas pueden diferir, y la tasa de rechazos no mide la precision ni completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra exacta; los archivos del modelo ocupan 1,872 GiB en disco, por lo que con overhead de runtime y KV-cache cabe de forma realista en GPUs con 6-8 GB de VRAM para contextos moderados (la KV-cache crece con la ventana de 256K tokens).
- GPU recomendadas: no disponible oficialmente; por tamano, GPUs de consumo como RTX 3060, RTX 4060 Ti o RTX 4090 son suficientes para inferencia con contextos moderados. El soporte nativo de FP8 (compressed-tensors) aprovecha GPUs de arquitectura Hopper (H100) y Ada Lovelace (RTX 40xx).
- Cabe en GPU de consumo: si, para contextos razonables; para contextos cercanos a 256K tokens la KV-cache puede requerir mas VRAM o gestion de memoria por parte del runtime.
- Opciones de despliegue: la model card exige un runtime que soporte el formato `lfm3` y FP8 (compressed-tensors). Compatible con la libreria `transformers` de Hugging Face. No se menciona soporte especifico de vLLM, llama.cpp, Ollama o TGI; verificalo en la documentacion del runtime antes de desplegar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-FP8 | 1,73B | 256K | FP8 (compressed-tensors) | lfm-open-license-v1.0 | Version desalineada; tool calling y salida estructurada |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 256K | BF16 (original) | lfm-open-license-v1.0 | Modelo fuente; 15 rechazos en 100 prompts |
| Qwen2.5-1.5B-Instruct | 1,5B | 128K | BF16 y variantes GGUF | Apache 2.0 / Qwen license segun variante | Transformer denso; buen multilingue, incluido chino |
| Phi-3.5-mini-instruct (3.8B) | 3,8B | 128K | BF16 y ONNX cuantizado | MIT | Mayor tamano, fuerte en razonamiento y codigo |

## Limitaciones y advertencias

- Modelo desalineado: la variante "Uncensored" elimina deliberadamente rechazos de seguridad del modelo original. Su uso en produccion exige controles de contenido en la capa de aplicacion (moderacion de entrada y salida), y el despliegue publico sin filtros conlleva riesgos legales y reputacionales.
- Riesgo de alucinacion: la model card recomienda incluir material de referencia para tareas que requieren conocimiento; como modelo pequeno, es propenso a inventar contenido sin anclaje.
- Razonamiento limitado: la propia ficha advierte de dificultades con razonamiento multi-paso complejo y codificacion autonomia; no sustituye a modelos mayores en esas tareas.
- Idiomas: esta variante esta etiquetada solo para chino e ingles; el soporte de los 16 idiomas del modelo base no esta verificado en la version cuantizada. El castellano no aparece entre los idiomas declarados, por lo que el rendimiento en espanol no esta garantizado.
- Contexto: la ventana de 256K es compartida entre entrada y salida, y el contexto usable depende del runtime y la memoria disponibles.
- Metricas de fidelidad limitadas: la KL de ~0,022 solo mide distribuciones next-token en una posicion por prompt; no garantiza que respuestas completas conserven la calidad del modelo original.
- Licencia: lfm-open-license-v1.0 es una licencia "other" (no estandar OSI); revisa sus terminos antes de cualquier uso comercial.
- Soporte de runtime: requiere soporte de `lfm3` y FP8 (compressed-tensors); no todos los runtimes de inferencia lo ofrecen todavia.

## Enlaces

- Ficha del modelo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-FP8
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Tablas de evaluacion originales (archivo tecnico): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Archivo fuente (revision `be680a468`): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/tree/be680a468060b4a4626b5f84bb85b6b4aa7aa7af/FP8
- Licencia lfm-open-license-v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-FP8/blob/main/LICENSE
- Documentacion en otros idiomas: ingles (docs/en.md), chino simplificado (docs/zh-CN.md), chino tradicional (docs/zh-TW.md), japones (docs/ja.md), coreano (docs/ko.md), frances (docs/fr.md) y portugues (docs/pt.md) dentro del repositorio
