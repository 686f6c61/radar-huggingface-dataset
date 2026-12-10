# balllvin/LFM3-1.7B-Abliterated-NVFP4-MLX

## Resumen

LFM3-1.7B-Abliterated-NVFP4-MLX es una cuantizacion en formato MLX del modelo LFM3 de 1.700 millones de parametros desarrollado originalmente por Liquid AI, publicada por el usuario balllvin en Hugging Face. Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante tecnicas de edicion de pesos) y posteriormente cuantizada a 4 bits en el formato NVFP4 de NVIDIA, empaquetada para su ejecucion en el framework MLX de Apple Silicon.

El modelo resuelve el problema de ejecutar un LLM conversacional de tamano contenido en hardware de Apple (chips M1, M2, M3, M4) con un consumo de memoria reducido gracias a la cuantizacion de 4 bits. Al estar basado en LFM3, hereda la arquitectura de Liquid AI, aunque la informacion disponible no detalla si emplea atencion lineal, transformer clasico o una combinacion hibrida.

Es relevante ahora porque combina tres tendencias: modelos compactos de alto rendimiento, cuantizacion agresiva para despliegue en dispositivos y modificaciones de alineamiento (abliteration) que buscan eliminar restricciones de rechazo. No obstante, su acceso esta restringido y requiere aceptar condiciones en Hugging Face, y su licencia (lfm1.0) impone limitaciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de LFM3 de Liquid AI; no se detalla en la informacion) |
| Parametros totales | 1.728.801.536 (1,7 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits NVFP4 (formato de NVIDIA), empaquetado para MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (formato MLX), requiere custom_code |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3 de Liquid AI. Se sabe que el modelo original tiene 1.728.801.536 parametros y que esta version es una cuantizacion a 4 bits en formato NVFP4 realizada con el framework MLX, lo que implica pesos empaquetados optimizados para Apple Silicon. El repositorio incluye la etiqueta `custom_code`, lo que indica que la carga del modelo requiere codigo personalizado mas alla de las clases estandar de `transformers` o `mlx-lm`.

Respecto al entrenamiento, no se proporcionan datos sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "abliterated" sugiere que se aplico una tecnica de edicion de pesos (tipicamente proyeccion ortogonal sobre las direcciones de rechazo en las capas de atencion o MLP) para reducir la tendencia del modelo a negarse a responder determinadas peticiones. No se especifica que metodo concreto se uso ni que modelo base exacto (LFM3-1.7B de Liquid AI) se tomo como punto de partida.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo LFM3 original.
- Generacion de codigo y matematicas (capacidad esperable en un modelo de 1,7B, aunque no se documenta explicitamente).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidad especial: variante "abliterated" que reduce los rechazos del modelo ante peticiones que el modelo original declinaria.
- Modo thinking o vision/audio: no disponible.

## Casos de uso

- Prototipado local en Mac: el modelo se puede cargar en un Mac con chip Apple Silicon usando MLX, lo que permite experimentar con un LLM conversacional de 1,7B sin depender de la nube ni de GPUs dedicadas.
- Generacion de texto en aplicaciones de escritorio: integrar el modelo en apps nativas de macOS mediante MLX para tareas de redaccion, resumen o reescritura en ingles.
- Investigacion sobre abliteration: util para estudiar el efecto de la eliminacion de direcciones de rechazo en un modelo pequeno y comparar su comportamiento con el modelo original.
- Evaluacion de cuantizacion NVFP4 en MLX: sirve como banco de pruebas para medir la degradacion de calidad al pasar a 4 bits en hardware Apple.
- Chatbot de bajo consumo en dispositivos: desplegar un asistente conversacional ligero en entornos con memoria unificada limitada (8-16 GB).
- Filtrado y clasificacion de texto en ingles: usar el modelo para tareas de etiquetado o moderacion en pipelines locales donde la latencia y la privacidad importan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: al estar cuantizado a 4 bits y pesar 1,8 GB el repositorio, se estima un uso de memoria de aproximadamente 2-3 GB en inferencia, aunque no se confirma en la informacion.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. No es compatible de forma nativa con GPUs NVIDIA o AMD.
- Cabe en consumer hardware: si, en cualquier Mac con al menos 8 GB de memoria unificada.
- Opciones de despliegue: MLX (libreria `mlx` / `mlx-lm`), con posible necesidad de `custom_code`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Abliterated-NVFP4-MLX | 1,7B | no disponible | lfm1.0 | MLX safetensors 4-bit | Gated |
| LFM3-1.7B (original, Liquid AI) | 1,7B | no disponible | lfm1.0 | safetensors | Publico |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Publico |
| Llama 3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 | safetensors, GGUF | Publico |

La comparativa con Qwen2.5-1.5B y Llama 3.2-1B se ofrece como referencia de categoria (modelos compactos instruct), pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es "gated" y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; debe revisarse el texto completo antes de desplegar en produccion.
- Solo ingles: no se documenta soporte multilingue.
- Riesgo de alucinacion: como todo LLM de 1,7B, la precision factografica es limitada y puede generar contenido incorrecto con seguridad aparente.
- Abliteration: la eliminacion de direcciones de rechazo puede aumentar la probabilidad de generar contenido danino, ofensivo o no seguro, y reduce las salvaguardas del modelo original.
- Cuantizacion a 4 bits: la perdida de precision puede degradar el razonamiento y la coherencia respecto al modelo en precision completa; no se han publicado evaluaciones al respecto.
- Compatibilidad limitada: requiere MLX y posiblemente `custom_code`; no funciona en GPUs NVIDIA/AMD ni en la mayoria de frameworks de servido estandar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad.
- Modelo de nicho: 18 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4-MLX
- Modelo base (cuantizado): https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4
- Liquid AI (desarrollador original de LFM3): https://www.liquid.ai/
- Framework MLX de Apple: https://github.com/ml-explore/mlx
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales especificos de este modelo.
