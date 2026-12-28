# liodon-ai/Qwen2.5-Coder-7B-FP8

## Resumen

Qwen2.5-Coder-7B-FP8 es una cuantizacion en FP8 dinamico del modelo Qwen/Qwen2.5-Coder-7B, publicada por Liodon AI. El modelo base, desarrollado por Alibaba Qwen, esta especializado en generacion de codigo y tareas de programacion, con 7.615.616.512 parametros en formato transformer denso y una ventana de contexto de 32.768 tokens segun la documentacion oficial de Qwen2.5-Coder.

La cuantizacion se ha realizado con llm-compressor aplicando el esquema `FP8_DYNAMIC`: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia. No se requiere conjunto de calibracion, por lo que los pesos resultantes son un casteo directo de los originales sin sesgo de calibracion. El tamano del repositorio baja de 15,2 GB a 8,7 GB.

Su relevancia actual radica en que permite servir un modelo de codigo de 7B en GPUs con compute capability 8.9 o superior (Ada, Hopper, Blackwell) con aproximadamente la mitad de huella de memoria y mayor throughput que la version en BF16, manteniendo la compatibilidad con vLLM, TGI y SGLang mediante el formato compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun documentacion de Qwen2.5-Coder) |
| Tipos de cuantizacion | FP8 dinamico (pesos E4M3 por canal, activaciones por token); `lm_head` sin cuantizar |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-7B es un transformer denso de la familia Qwen2 con 7,6 mil millones de parametros. La version FP8 conserva exactamente la misma arquitectura: solo se modifica la representacion numerica de los pesos y las activaciones. La cuantizacion se aplico con llm-compressor bajo el esquema `FP8_DYNAMIC`, que convierte los pesos a FP8 E4M3 por canal antes de la inferencia y cuantiza las activaciones a FP8 de forma dinamica por token durante la ejecucion. La capa `lm_head` permanece en su precision original.

Al no utilizar conjunto de calibracion, el proceso no introduce sesgo derivado de datos de calibracion: los pesos cuantizados son un casteo numerico directo de los originales. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales en la version cuantizada mas alla del propio esquema de cuantizacion.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (heredada de Qwen2.5-Coder-7B).
- Razonamiento sobre codigo: explicacion, depuracion y refactorizacion.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Relleno de codigo intermedio (fill-in-the-middle), segun las capacidades documentadas de la familia Qwen2.5-Coder.
- Integracion con motores de inferencia que soportan FP8 y compressed-tensors: vLLM, TGI y SGLang.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada para esta ficha.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo puede servir como backend de un asistente de autocompletado con ventana de 32.768 tokens, reduciendo la VRAM necesaria frente a la version BF16 gracias a los pesos FP8.
- Revision de codigo en pipelines de CI/CD: integrado via vLLM o TGI, puede analizar diffs y sugerir correcciones en un flujo automatizado de pull requests.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo produce casos de prueba, aprovechando su especializacion en tareas de programacion.
- Documentacion tecnica automatizada: generacion de docstrings y documentacion de API a partir del codigo fuente en repositorios.
- Migracion y traduccion entre lenguajes: conversion de fragmentos de codigo de un lenguaje a otro dentro de herramientas internas de desarrollo.
- Asistente de depuracion interactivo: conversaciones multi-turno con contexto largo para analizar trazas de error y proponer parches.
- Servicio de inferencia de bajo coste en GPU Ada/Hopper: despliegue con vLLM para equipos que necesitan un modelo de codigo de 7B con menor huella de memoria que la version en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB solo para los pesos en FP8; con overhead de KV cache y runtime, se recomienda reservar entre 12 y 16 GB para contextos largos.
- GPU recomendadas para ejecucion FP8 nativa: NVIDIA con compute capability 8.9 o superior, es decir, RTX 40-series, L4, L40S, H100, H200, B100, B200 y GB10.
- GPU consumer: cabe en RTX 4090 (24 GB) y en RTX 4080 (16 GB) con margen limitado; en tarjetas anteriores a Ada, vLLM y TGI de cuantizan a la ejecucion, perdiendo la ventaja de velocidad y memoria.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/Qwen2.5-Coder-7B-FP8`), Text Generation Inference (contenedor oficial `ghcr.io/huggingface/text-generation-inference`) y SGLang (`python -m sglang.launch_server --model-path liodon-ai/Qwen2.5-Coder-7B-FP8`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Qwen2.5-Coder-7B-FP8 | 7,62 B | 32.768 tokens | FP8 dinamico | other | Hugging Face |
| Qwen/Qwen2.5-Coder-7B (base) | 7,62 B | 32.768 tokens | BF16 | other | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,62 B | 32.768 tokens | BF16 | other | Hugging Face |

La comparativa con el modelo base y la variante instruct de la misma familia muestra que la version FP8 reduce el tamano de pesos a aproximadamente la mitad (8,7 GB frente a 15,2 GB) a cambio de requerir hardware con soporte FP8 nativo para obtener la ganancia completa. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es `other`, heredada del modelo base; es necesario revisar los terminos completos de Qwen2.5-Coder antes de usar el modelo en produccion o con fines comerciales.
- La ejecucion FP8 nativa requiere GPU con compute capability 8.9 o superior; en hardware anterior el modelo se de cuantiza y se pierden las ventajas de memoria y velocidad.
- Riesgo de alucinacion en generacion de codigo y texto: no se documentan evaluaciones de robustez en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada; la model card no especifica cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion comunitaria.
- No se documentan resultados de benchmarks ni evaluaciones de calidad tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liodon-ai/Qwen2.5-Coder-7B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Repositorio de llm-compressor: https://github.com/vllm-project/llm-compressor
- Perfil de Liodon AI: https://huggingface.co/liodon-ai
