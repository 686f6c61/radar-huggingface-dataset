# AXERA-TECH/NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp es una conversión a GGUF cuantizado del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por AXERA-TECH. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 6,7B parámetros activos por token, lo que permite ejecutar un modelo de gran tamaño con un coste computacional por token cercano al de un modelo de 7B.

El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y está orientado a su despliegue en dispositivos AX8860 mediante llama.cpp. La conversión incluye pesos cuantizados en dos variantes (MXFP4 y Q2_K), un sidecar MTP en MXFP4 para decodificación especulativa y un mmproj en Q8_0 para el codificador de visión. Es relevante ahora porque demuestra la viabilidad de servir modelos MoE de ~95B con cuantización agresiva en hardware de borde, manteniendo decodificación especulativa y capacidades de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 512 expertos enrutados + 1 experto compartido por capa y 1 capa MTP |
| Parámetros totales | 95.192.439.439 (~95,2B) |
| Parámetros activos | ~6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4, Q2_K, Q8_0 (tensores no expertos y mmproj) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 512 expertos enrutados más un experto compartido por capa, y una capa adicional de Multi-Token Prediction (MTP). Con 95,2B parámetros totales y ~6,7B activos, la arquitectura reduce el coste de inferencia por token frente a un modelo denso equivalente, manteniendo la capacidad de representación de un modelo de gran escala.

La conversión a GGUF aplica una cuantización mixta: en la variante MXFP4 los expertos enrutados permanecen en MXFP4 y el resto de tensores cuantizables pasan a Q8_0; en la variante Q2_K los expertos "down" enrutados usan Q2_K, los expertos "up" enrutados permanecen en MXFP4 y los tensores pequeños no expertos usan Q8_0. La variante Q2_K no emplea imatrix. Se incluye un sidecar MTP separado en MXFP4 para decodificación especulativa y un mmproj en Q8_0 para el codificador de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta `conversational` en el Hub).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de visión servido mediante mmproj en Q8_0.
- Decodificación especulativa mediante la capa MTP incluida como sidecar MXFP4.
- Ejecución en llama.cpp con soporte de endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde AX8860: el modelo está empaquetado específicamente para el chip AX8860 con llama.cpp, permitiendo servir un MoE de ~95B con ~6,7B activos en hardware embebido con cuantización MXFP4 o Q2_K.
- Asistentes multimodales en local: al incluir un codificador de visión (mmproj Q8_0), puede gestionar consultas sobre imágenes combinadas con texto sin depender de servicios en la nube.
- Servidores de bajo coste por token: con solo ~6,7B parámetros activos, el coste computacional por token es comparable al de un modelo de 7B, adecuado para despliegues con presupuesto de cómputo limitado.
- Decodificación acelerada en producción: el sidecar MTP en MXFP4 permite activar decodificación especulativa en llama.cpp para reducir la latencia de generación en escenarios interactivos.
- Integración en pipelines con API compatible con OpenAI: la etiqueta `endpoints_compatible` facilita sustituir backends en aplicaciones existentes que consumen endpoints conversacionales.
- Evaluación y prototipado de cuantizaciones: las variantes MXFP4 y Q2_K permiten comparar calidad frente a tamaño de pesos en un mismo modelo base antes de fijar una configuración de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 103,0 GB en total, por lo que la variante MXFP4 y la Q2_K tienen huellas distintas que deben consultarse en los archivos del repo.
- GPU recomendadas: no disponibles en la información proporcionada; el destino declarado es el dispositivo AX8860 con llama.cpp.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp (requiere los PR #35028 y #35052), `llama serve -hf ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF:MXFP4`, y la app Llama (https://llama.app).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp | 95,2B / ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF (MXFP4, Q2_K) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | pesos originales |
| ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B / ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF (MXFP4) |

No se dispone de datos de rendimiento comparado ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La variante Q2_K no utiliza imatrix, lo que puede degradar la calidad frente a cuantizaciones con calibración.
- Requiere versiones específicas de llama.cpp (PR #35028 y PR #35052); versiones anteriores no soportarán esta conversión.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El modelo está orientado a hardware AX8860; el rendimiento en otras plataformas no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de referencia: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- App Llama: https://llama.app
- PR llama.cpp #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- PR llama.cpp #35052: https://github.com/ggml-org/llama.cpp/pull/35052
- Herramienta de conversión: https://github.com/ggml-org/convert
