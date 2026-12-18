# MikeM10/gpt-oss-120b-GGUF

## Resumen

`MikeM10/gpt-oss-120b-GGUF` es una conversión a formato GGUF del modelo `openai/gpt-oss-120b`, publicado por OpenAI bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) con 116,8 mil millones de parámetros totales y 5,1 mil millones de parámetros activos por token, diseñado para razonamiento de alto nivel, tareas agénticas y uso general en producción. Su tamaño está calibrado para caber en una única GPU H100 gracias a la cuantización nativa MXFP4 de las capas MoE.

Esta ficha corresponde a la réplica GGUF generada por el usuario MikeM10, basada en los cuantizados de Unsloth (que aplican correcciones propias sobre el modelo original, según la model card). El repositorio ocupa 933,7 GB e incluye múltiples niveles de cuantización para su uso con llama.cpp y herramientas compatibles. El modelo solo funciona correctamente con el formato de respuesta `harmony` de OpenAI, que se aplica automáticamente mediante la plantilla de chat de Transformers.

La relevancia actual reside en que OpenAI ha liberado pesos abiertos con licencia permisiva (Apache 2.0) para un modelo de razonamiento de gran escala, algo inédito en su catálogo, y la comunidad ha producido cuantizaciones GGUF que permiten ejecutarlo en hardware muy diverso, desde estaciones de trabajo con varias GPU hasta configuraciones con memoria unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parámetros totales | 116.829.156.672 (~116,8 B) |
| Parámetros activos | 5,1 B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (múltiples niveles, incluye F16 como precisión original); cuantización nativa MXFP4 en capas MoE del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-120b` es un transformer de mezcla de expertos con 116,8 B de parámetros totales y 5,1 B activos por token. Las capas MoE se entrenaron con precisión nativa MXFP4, lo que reduce el uso de memoria y permite ejecutar el modelo completo en una sola H100. El modelo se entrenó con el formato de respuesta `harmony` de OpenAI, que define la estructura de mensajes, roles y canales de razonamiento; la model card advierte explícitamente que el modelo no funcionará correctamente si no se usa dicho formato.

La model card del repositorio GGUF indica que la cuantización F16 corresponde a la precisión original del modelo y que todos los GGUF de Unsloth incorporan correcciones propias. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo admite ajuste fino de parámetros y expone la cadena de pensamiento completa, con un nivel de esfuerzo de razonamiento configurable (bajo, medio, alto).

## Capacidades

- Generación de texto conversacional y razonamiento de alto nivel.
- Cadena de pensamiento completa y accesible, con esfuerzo de razonamiento configurable (low, medium, high).
- Capacidades agénticas nativas: function calling, navegación web y ejecución de código Python.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino de parámetros para personalización.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento configurable, ajustando el esfuerzo entre bajo y alto según la complejidad de la consulta para controlar la latencia.
- Generación de código en producción: gracias al soporte nativo de function calling y ejecución de Python, puede integrarse en pipelines de CI/CD para revisión de código, generación de pruebas y resolución de errores.
- Agentes autónomos con navegación web: las capacidades nativas de browsing permiten construir agentes que consulten documentación o fuentes externas y sinteticen respuestas con trazabilidad del razonamiento.
- Sistemas de razonamiento matemático y analítico: el acceso a la cadena de pensamiento completa facilita la depuración de respuestas y la auditoría de conclusiones en entornos de investigación.
- Despliegue en una sola H100: el modelo cabe en una GPU H100 gracias a la cuantización nativa MXFP4, lo que lo hace adecuado para inferencia de producción de alto rendimiento sin clústeres multi-GPU.
- Ejecución local con GGUF: las cuantizaciones GGUF permiten desplegar el modelo con llama.cpp en estaciones de trabajo con memoria unificada o configuraciones multi-GPU, útil para prototipado y entornos con requisitos de privacidad.
- Salidas estructuradas para integración con APIs: el soporte de Structured Outputs permite generar JSON validado para pipelines de extracción de datos y automatización de flujos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base está diseñado para caber en una única GPU H100 (117 B de parámetros con 5,1 B activos y cuantización nativa MXFP4).
- El repositorio GGUF ocupa 933,7 GB e incluye múltiples niveles de cuantización; el requisito de VRAM depende de la cuantización elegida (no se detallan tamaños por nivel en la información disponible).
- GPU recomendadas: H100 para el modelo en precisión nativa; configuraciones multi-GPU o memoria unificada para cuantizaciones GGUF de menor precisión.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: Transformers (con `pipeline` o `transformers serve` para servidor compatible con OpenAI), vLLM, llama.cpp (soporte confirmado por la model card) y herramientas compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b (este, vía GGUF) | 116,8 B | 5,1 B | no disponible | Apache 2.0 | GGUF en HF |
| gpt-oss-20b | 21 B | 3,6 B | no disponible | Apache 2.0 | HF (modelo base) |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado en la información proporcionada es `gpt-oss-20b`, la variante menor de la misma familia, orientada a baja latencia y casos de uso locales o especializados, con 21 B de parámetros totales y 3,6 B activos. No se dispone de datos de benchmarks para comparar el rendimiento entre ambos.

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato de respuesta `harmony`; usarlo fuera de ese formato produce resultados incorrectos.
- La cadena de pensamiento completa no está pensada para mostrarse a usuarios finales.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permisiva, sin restricciones copyleft ni riesgo de patentes, apta para uso comercial.
- Esta réplica GGUF es una conversión de terceros (MikeM10) basada en los cuantizados de Unsloth, no una publicación oficial de OpenAI; conviene verificar la integridad y las correcciones aplicadas antes de usarla en producción.
- El tamaño del repositorio (933,7 GB) implica requisitos de almacenamiento considerables si se descargan todos los niveles de cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MikeM10/gpt-oss-120b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Variante menor: https://huggingface.co/openai/gpt-oss-20b
- Colección de Unsloth con todas las versiones: https://huggingface.co/collections/unsloth/gpt-oss-6892433695ce0dee42f31681
- Guía de Unsloth para gpt-oss: https://docs.unsloth.ai/basics/gpt-oss
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://docs.unsloth.ai/basics/unsloth-dynamic-v2.0-gguf
- Blog de Unsloth sobre gpt-oss: https://unsloth.ai/blog/gpt-oss
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio oficial de gpt-oss: https://gpt-oss.com
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- System card: https://openai.com/index/gpt-oss-model-card
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio de OpenAI para gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
