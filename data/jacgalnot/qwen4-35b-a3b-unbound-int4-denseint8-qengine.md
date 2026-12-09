# jacgalnot/Qwen4-35B-A3B-Unbound-INT4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-INT4-DenseINT8-QEngine es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B-Unbound, un fine-tune sin censura (uncensored) del modelo Qwen4-35B-A3B del equipo Qwen de Alibaba. Lo publica el usuario jacgalnot sobre la infraestructura de cuantización de bpx03, y está empaquetado específicamente para el motor de inferencia QEngine (C++/CUDA), no para transformers ni llama.cpp.

El modelo combina una arquitectura MoE (mezcla de expertos) con capacidades de visión, y su atractivo principal es la eficiencia: según la model card, es capaz de ejecutar 327.680 tokens de contexto más visión bajo demanda en una única GPU de 24 GB (RTX 3090/4090), gracias a que los expertos enrutados se guardan en INT4 y las capas densas y de atención se cuantizan a INT8 en carga.

Es relevante para quienes necesitan un modelo multimodal de gran contexto en hardware de consumo, con decodificación especulativa integrada (DFlash2 + cabezas MTP) y un fine-tune orientado a eliminar rechazos y fugas de caracteres chinos/ingleses en idiomas europeos. No obstante, el número real de parámetros en safetensors es de 24.922.597.779 (~24,9B), no los 35B que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con encoder de visión; formato QEngine |
| Parametros totales | 24.922.597.779 (~24,9B, dato real de safetensors); el nombre indica 35B-A3B |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantizacion | INT4 (expertos enrutados, group_size=128) + INT8 (capas densas y atención, group_size=128); tabla n-gram en INT8 |
| Idiomas soportados | No disponible (el fine-tune menciona idiomas europeos, sin listado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout QEngine: experts-00..39, layer-00..39, base, ngram_int8, mtp, dflash2) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) al que se le ha añadido un encoder de visión para entrada image-text-to-text. Sobre él, nokeepai aplicó AlphaEdit con ajuste en el espacio nulo (null-space tuning) para eliminar rechazos, sermones y fugas de caracteres en chino simplificado e inglés en idiomas europeos, manteniendo supuestamente intactas las capacidades de código, JSON y razonamiento.

La versión aquí descrita es una cuantización de bpx03 reelaborada por jacgalnot para QEngine: los 40 ficheros de expertos enrutados se almacenan en INT4 con group_size=128, mientras que las capas densas y de atención se guardan en BF16 y QEngine las cuantiza a INT8 en carga. Incluye además una tabla de embeddings n-gram precomprimida en INT8 (~20,8 GB fijados en RAM del host), decodificación especulativa con el drafter DFlash2 y cabezas MTP actualizadas, y el encoder de visión completo dentro de base.safetensors. No se dispone de datos sobre número de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (327.680 tokens).
- Razonamiento y resolución de problemas, con capacidades de código y JSON preservadas según el autor.
- Entrada multimodal image-text-to-text: encoder de visión que se ejecuta bajo demanda (codificación de imagen en 0,21 s según la model card).
- Decodificación especulativa integrada (DFlash2 + MTP) para acelerar la generación.
- Comportamiento sin censura: el fine-tune elimina rechazos y sermones del modelo original.
- Mejora en idiomas europeos: reduce la fuga de caracteres chinos simplificados e ingleses.
- Servidor compatible con API de OpenAI y Anthropic a través de QEngine.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con 327.680 tokens de ventana se pueden mantener conversaciones o procesar documentos extensos (manuales, expedientes, bases de código) sin truncar, en una sola GPU de 24 GB.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, sirve para extraer información de capturas, diagramas o páginas escaneadas combinadas con texto largo.
- Generación de código en pipelines internos: el fine-tune preserva capacidades de código y JSON, y el servidor compatible con API de OpenAI permite integrarlo en herramientas de desarrollo existentes.
- Despliegue en hardware de consumo: investigadores con una RTX 3090/4090 pueden servir un modelo MoE multimodal de gran contexto a ~335 tok/s de decodificación, algo inviable con el modelo completo en BF16.
- Procesamiento por lotes de gran volumen: el prefill de ~6.632 tok/s en una RTX 3090 permite indexar o resumir corpus grandes con buena relación coste/rendimiento.
- Investigación sobre alineación y censura: al ser un modelo sin rechazos, es útil para estudiar comportamientos del modelo sin las capas de negativa, siempre con las salvaguardas adecuadas.
- Prototipado de aplicaciones multimodales: la codificación de imagen rápida (0,21 s) facilita iterar en demos de visión-lenguaje sobre una única tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son de rendimiento de inferencia con QEngine 1.7.4:

| Configuracion | Decodificacion | Prefill | Contexto / vision |
|---|---|---|---|
| 1× RTX 3090 (24 GB) | ~335 tok/s | ~6.632 tok/s | 327.680 tokens + vision (0,21 s por imagen) |
| 2× RTX 3090 (48 GB, TP2) | ~380 tok/s | ~3.684 tok/s | no especificado |

## Requisitos de hardware

- VRAM: 1× GPU de 24 GB (probado en RTX 3090 con 23,8 GB usados) con contexto completo y visión; también 2× 24 GB en TP2.
- RAM del sistema: 64 GB o más recomendados (~20,8 GB fijados para ngram_int8.safetensors más archivo KV del host).
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB); configuraciones multi-GPU de 2× 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB.
- Despliegue: exclusivamente mediante QEngine (servidor C++/CUDA compatible con API de OpenAI/Anthropic); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: ~335 tok/s de decodificación y ~6.632 tok/s de prefill en una RTX 3090; ~380 tok/s y ~3.684 tok/s en TP2 de dos tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Motor |
|---|---|---|---|---|---|
| Este modelo (INT4/INT8 QEngine) | ~24,9B (MoE ~3B activos) | 327.680 | Sí | Apache-2.0 | QEngine |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B (según nombre) | no disponible | no disponible | Apache-2.0 | no disponible |
| bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine | 35B (según nombre) | no disponible | no disponible | Apache-2.0 | QEngine |
| jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine | 35B (según nombre) | no disponible | Sí | Apache-2.0 | QEngine |

No se dispone de datos de benchmarks para comparar rendimiento de calidad entre estas variantes.

## Limitaciones y advertencias

- El modelo está fine-tuneado para eliminar rechazos y sermones: puede producir contenido inapropiado o inseguro; el autor recomienda seguir las guías de seguridad de los modelos upstream en despliegues públicos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- El nombre indica 35B pero los safetensors suman ~24,9B; conviene verificar la arquitectura real antes de asumir capacidades.
- Dependencia total de QEngine: no es utilizable con transformers, vLLM, llama.cpp ni Ollama, lo que limita portabilidad y ecosistema.
- Requiere 64 GB+ de RAM del host además de la VRAM, por la tabla n-gram fijada en memoria.
- Idiomas soportados no documentados; el fine-tune menciona idiomas europeos sin especificar cuáles.
- Sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: ecosistema muy reciente y poca validación comunitaria.
- La model card contiene texto en polaco ("Używaj kodu z rozwagą"), lo que sugiere posible ruido en la documentación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-INT4-DenseINT8-QEngine
- Modelo base (fine-tune sin censura): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Layout de cuantización original: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Variante de 6 bits: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine
- Motor QEngine: https://github.com (enlace genérico en la model card, sin URL concreta)
