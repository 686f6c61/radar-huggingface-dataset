# EnlistedGhost/Mistral-Small-4-119B-2603-GGUF

## Resumen

Mistral-Small-4-119B-2603-GGUF es una cuantización en formato GGUF del modelo Mistral-Small-4-119B-2603, publicado por el usuario EnlistedGhost a partir de los pesos originales de MistralAI. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 118.972.826.624 parámetros totales y aproximadamente 6.000 millones de parámetros activos (la nomenclatura A6B del repositorio así lo indica), diseñado para inferencia en llama.cpp y Ollama. El modelo base es multimodal (visión y texto) y está orientado a cargas de trabajo agénticas y conversacionales.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo o servidores modestos mediante cuantización GGUF, manteniendo un contexto amplio y capacidades multilingües en 24 idiomas. El repositorio ocupa 233,8 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de desarrollo.

Es importante señalar que, según la propia model card, los archivos actuales están marcados como obsoletos y el autor está llevando a cabo una reconversión completa desde pesos FP8 a F16/BF16 antes de generar nuevos cuantizados de alta calidad. Esta ficha describe el estado del repositorio en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal (visión + texto) |
| Parametros totales | 118.972.826.624 (~119B) |
| Parametros activos | ~6B (indicado por la nomenclatura A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones dinámicas; niveles concretos no disponibles) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn (24 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con aproximadamente 119B de parámetros totales y unos 6B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamaño equivalente. La model card indica que el modelo es multimodal, con soporte de visión además de texto, y que está orientado a tareas agénticas. El modelo base es `mistralai/Mistral-Small-4-119B-2603`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card menciona que la conversión a GGUF se realiza con llama.cpp (build b12981) y que se está trabajando en una plantilla de chat personalizada que incluye etiquetas think, tool calling y manejo optimizado del modelo.

## Capacidades

- Generación de texto y razonamiento en 24 idiomas.
- Capacidades multimodales: procesamiento de imágenes junto con texto (visión).
- Soporte de tool calling / function calling, según la model card y las etiquetas del repositorio.
- Orientado a flujos agénticos y razonamiento multi-paso (etiqueta "Agentic").
- Modo de razonamiento con etiquetas think (mencionado en la model card).
- Capacidades conversacionales multi-turno.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en varios idiomas gracias a su soporte de 24 idiomas y su naturaleza conversacional, integrándose en backends compatibles con endpoints.
- Generación de código y asistencia al desarrollador: el soporte de tool calling permite integrarlo en pipelines de CI/CD y asistentes de código que invocan herramientas externas.
- Agentes autónomos multi-paso: la orientación agéntica y el modo think facilitan la planificación y ejecución de tareas encadenadas con llamadas a herramientas.
- Análisis de documentos con imágenes: la capacidad de visión permite extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Despliegue local en hardware de consumo: al ser un MoE con ~6B parámetros activos y estar en formato GGUF, puede ejecutarse en GPU consumer mediante llama.cpp u Ollama, reduciendo costes de infraestructura.
- Procesamiento multilingüe en producción: cubre idiomas como español, francés, alemán, árabe, hindi o vietnamita, útil para aplicaciones globales sin modelos separados por idioma.
- Investigación y evaluación de modelos MoE: sirve como referencia para estudiar el rendimiento de cuantizaciones GGUF de modelos MoE grandes en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 233,8 GB, por lo que las cuantizaciones de menor precisión reducen sustancialmente el requisito. Con ~6B parámetros activos, el cuello de botella es la memoria para almacenar los pesos totales.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, se requiere hardware con gran cantidad de VRAM o descarga de capas a RAM/CPU.
- Cabe en consumer GPU: no disponible; el tamaño total de pesos (233,8 GB en el repo) excede la VRAM de GPUs de consumo típicas, aunque las cuantizaciones agresivas y el offloading parcial podrían permitir su ejecución.
- Opciones de despliegue: llama.cpp, Ollama (ambos mencionados en las etiquetas y la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Small-4-119B-2603-GGUF (este) | ~119B totales / ~6B activos (MoE) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Mistral-Small-4-119B-2603 (base) | ~119B totales / ~6B activos (MoE) | no disponible | Apache 2.0 | Safetensors en Hugging Face |
| Otros MoE comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Los archivos GGUF actuales están marcados como obsoletos por el autor y serán reemplazados por una nueva conversión desde pesos F16/BF16; el rendimiento y la calidad pueden variar entre versiones.
- La conversión desde FP8 a GGUF puede introducir pérdida de calidad, según reconoce la model card.
- No se han publicado benchmarks que permitan verificar el rendimiento real del modelo cuantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se dispone de datos específicos sobre su tasa.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución.
- La plantilla de chat personalizada con etiquetas think y tool calling está en desarrollo, por lo que la integración puede requerir ajustes.
- El tamaño del repositorio (233,8 GB) implica requisitos de almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/EnlistedGhost/Mistral-Small-4-119B-2603-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
