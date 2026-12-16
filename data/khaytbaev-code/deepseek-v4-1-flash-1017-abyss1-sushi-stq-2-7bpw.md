# khaytbaev-code/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw es una cuantización comunitaria de un modelo de la familia DeepSeek V4.1 Flash, publicada por el usuario khaytbaev-code en Hugging Face. Se trata de un derivado de segundo nivel: parte de `MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored` (una variante "abliterated" o sin censura del modelo original) y de `beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw`, aplicando una cuantización STQ (Sushi Tensor Quantization) a 2,7 bits por peso (bpw) orientada a Apple Silicon.

El modelo está pensado para ejecución local en hardware con memoria unificada limitada, aprovechando técnicas de cuantización agresiva para reducir el espacio de pesos manteniendo, según la intención del autor, la funcionalidad del modelo base. El repositorio ocupa 400,1 GB, lo que refleja el tamaño de los artefactos publicados (múltiples ficheros de cuantización y pesos en fp8/safetensors).

Su relevancia es acotada: se trata de un experimento de cuantización de nicho con 2 descargas y 0 likes en el momento de la consulta, con acceso restringido (gated) y sin documentación técnica publicada en la información disponible. No debe confundirse con una versión oficial de DeepSeek.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (según tag del repositorio); detalles internos no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | STQ a 2,7 bpw; también se menciona fp8 en los tags |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw y MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 400,1 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá del tag `deepseek_v41`, que sugiere que deriva de la arquitectura de la familia DeepSeek V4.1. No se dispone de datos sobre número de capas, dimensión de atención, tipo de atención (completa, lineal o híbrida), ni sobre si emplea mezcla de expertos (MoE). Tampoco hay información sobre el proceso de entrenamiento original: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento.

Lo que sí se puede afirmar es que el modelo ha pasado por dos transformaciones comunitarias: primero una variante "uncensored" / "abliterated" (que típicamente implica la eliminación o atenuación de capas de rechazo mediante técnicas de abliteración), y después una cuantización STQ a 2,7 bpw orientada a Apple Silicon. La cuantización STQ (Sushi Tensor Quantization) es una técnica de cuantización post-entrenamiento de baja precisión; a 2,7 bpw se sitúa por debajo de las cuantizaciones de 4 bits habituales (Q4_K_M, Q4_0) y cerca de esquemas de 2-3 bits, lo que implica una compresión muy agresiva y, previsiblemente, pérdida de calidad respecto al modelo original.

## Capacidades

- Generación de texto: capacidad esperada por herencia del modelo base, aunque no verificada en la información disponible.
- Razonamiento y matemáticas: no disponible; no hay benchmarks ni descripción de capacidades.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Modo "uncensored": el modelo base es una variante abliterated, por lo que se espera una menor tasa de rechazos en consultas sensibles, a costa de posibles degradaciones en coherencia y seguridad.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Ejecución local en Apple Silicon: el tag `apple-silicon` y la cuantización STQ a 2,7 bpw indican que el objetivo principal es ejecutar el modelo en Macs con memoria unificada (por ejemplo, chips M-series con 64-192 GB), donde una cuantización de baja precisión permite cargar un modelo grande que de otro modo no cabría.
- Experimentación con cuantización extrema: útil para investigadores que estudian el impacto de cuantizaciones por debajo de 3 bits en la calidad de modelos grandes, comparando salidas frente al modelo base sin cuantizar.
- Evaluación de variantes "abliterated": permite probar el comportamiento de un modelo sin capas de rechazo en entornos controlados de investigación sobre seguridad y alineamiento.
- Prototipado offline sin conexión: al ser un modelo local con licencia MIT, puede desplegarse en estaciones de trabajo aisladas para tareas de generación de texto sin depender de APIs externas.
- Benchmarking de herramientas de inferencia para Apple Silicon: sirve como caso de prueba para medir throughput y latencia de motores compatibles con safetensors/STQ en hardware de Apple.
- Estudio de reproducibilidad de cuantizaciones comunitarias: dado que el repo documenta la cadena de derivación (base → uncensored → STQ), puede usarse para auditar cómo se propagan los artefactos en el ecosistema de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible. El tamaño del repositorio (400,1 GB) incluye todos los artefactos publicados y no permite inferir directamente la memoria necesaria en inferencia; el recuento de parámetros no está verificado.
- GPU recomendadas: no disponible. El tag `apple-silicon` sugiere que el destino principal son chips Apple M-series con memoria unificada amplia.
- Compatibilidad con GPU de consumo: no disponible; no hay datos para confirmar si cabe en RTX 4090 (24 GB) u otras.
- Opciones de despliegue: no disponible. El formato safetensors es compatible con motores como vLLM, TGI o transformers, pero no se documenta compatibilidad con STQ ni con llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw | no disponible | no disponible | no disponible | MIT | Gated, 2 descargas |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (base) | no disponible | no disponible | no disponible | no disponible | Público en Hugging Face |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw (base) | no disponible | no disponible | no disponible | no disponible | Público en Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de una variante "uncensored", es esperable una menor aplicación de filtros de seguridad, lo que aumenta el riesgo de generar contenido dañino o sesgado.
- Riesgo de alucinación: no evaluado. La cuantización a 2,7 bpw puede incrementar errores de coherencia y factualidad respecto al modelo original.
- Limitaciones de contexto o idioma: no disponible; el campo de idiomas está vacío en la ficha de Hugging Face.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. No obstante, el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que puede añadir términos adicionales.
- Caveats para producción: el modelo tiene 2 descargas y 0 likes, sin documentación técnica ni benchmarks; no se recomienda su uso en producción sin una evaluación propia exhaustiva. La cadena de derivación (abliterated + cuantización STQ comunitaria) no está auditada. El tamaño del repo (400,1 GB) implica requisitos de almacenamiento considerables.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev-code/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw
- Modelo base (uncensored): https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base (STQ): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
