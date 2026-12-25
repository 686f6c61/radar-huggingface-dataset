# a-rk-on/arkon

## Resumen

Arkon es un proyecto de inferencia local desarrollado por a-rk-on que empaqueta el modelo base BlinkDL/rwkv7-g1 en formato GGUF con un motor recurrente propio (arkond) escrito en Rust y C11 Q14.18 sin operaciones en coma flotante en x86_64 ni ARM64. Su modelo de pesos completos ronda los 7.200 millones de parámetros y se distribuye con cuantizaciones de 3 y 4 bits (int3, int4), mapas de memoria mmap, kernels NEON y AVX2, y una técnica propietaria llamada FWHT (transformada de Walsh-Hadamard rápida) para la rotación de pesos.

El modelo resuelve el problema de ejecutar un LLM de 7B recurrente (RWKV-7) en equipos modestos, incluidos ARM64 de consumo, con un estado de recurrencia fijo en lugar de un KV cache que crece con el contexto. Soporta 17 idiomas (en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he) y es relevante ahora porque combina una arquitectura recurrente con un ecosistema de cuantización agresiva (int3/int4, paneles Base-3 de 1,60 bpw) y herramientas de análisis como OMRI.

La licencia es Apache 2.0 y el repo ocupa 14,3 GB en Hugging Face, con más de 16.000 descargas en sus primeros ocho días de vida. Las capacidades adicionales anunciadas (streaming por capas bajo 2 GiB de VRAM, parches de estado, especulación ROSA) describen el motor que acompaña a los pesos más que al checkpoint en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, base_model BlinkDL/rwkv7-g1) con motor de inferencia arkon |
| Parametros totales | 7.200.194.560 (~7,2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int3, int4, paneles Base-3 de 1,60 bpw (ARKTPN01), Q14.18 fixed-point |
| Idiomas soportados | en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

Arkon se construye sobre BlinkDL/rwkv7-g1, un modelo recurrente de la familia RWKV-7. En lugar de atención con KV cache creciente, RWKV-7 mantiene un estado recurrente de tamaño constante, lo que permite un consumo de memoria estable independiente de la longitud de la conversación. El proyecto añade un motor propio, arkond, escrito en Rust y en C11 con aritmética de punto fijo Q14.18, lo que elimina las operaciones en coma flotante del binario (según la documentación, cero opcodes FP en x86_64 y ARM64).

El entrenamiento original corresponde al modelo base BlinkDL/rwkv7-g1; no se detalla la composición del dataset ni si hubo RLHF o DPO. Los datos no disponibles incluyen el número de tokens de entrenamiento y cualquier fase de alineación. Las innovaciones técnicas documentadas en la superficie del proyecto incluyen cuantización int3/int4 con FWHT, mapas de memoria mmap para cargar pesos por capas, kernels específicos para NEON y AVX2, y técnicas de especulación (ROSA) y parcheo de estado descritas en los preprints asociados.

El repositorio incluye además varios preprints autodepositados en Zenodo, con una aclaración explícita del propio autor: no han pasado revisión por pares de revista o conferencia, solo una auditoría automática de 11 modelos LLM y cierres binarios de CI reproducibles.

## Capacidades

- Generación de texto multilingüe en 17 idiomas, incluidos español, alemán, francés, árabe, hindi y hebreo.
- Conversación multi-turno (tag conversacional y endpoints_compatible).
- Capacidad de tool calling y function calling: el repositorio está marcado como compatible con endpoints, lo que facilita integrarlo en APIs tipo OpenAI. (No se detalla en la información proporcionada si el modelo base entrena explícitamente para tool use; asumir que depende del modelo base rwkv7-g1.)
- Razonamiento y matemáticas: disponibles hasta donde el modelo base los soporte. No hay evaluación publicada en la información.
- Capacidad de parcheo de estado y especulación computacional a nivel de motor (ARKQL, ROSA), no a nivel de pesos del modelo.
- Idiomas con cobertura desigual: el autor lista 17 idiomas, pero no ha publicado evaluaciones por idioma.

## Casos de uso

- Atención al cliente multilingüe de bajo coste: desplegar en servidores con ARM64 (servidores Ampere o equivalente) aprovechando las cuantizaciones int4 e int3 y la compilación sin coma flotante. Adecuado para aplicaciones con contexto recurrente y presupuesto de memoria ajustado.
- Generación de texto en portátiles y dispositivos de borde: el formato GGUF con mmap y cuantización int4 permite cargar pesos de forma perezosa y limitar el pico de memoria, útil para prototipos en equipos de desarrollo con menos de 8 GB de RAM/VRAM.
- Clasificación y resumen de documentos en varios idiomas: con 17 idiomas soportados explícitamente (incluido español) se puede usar para resumir o categorizar contenido sin depender de servicio externo.
- Integración en pipelines compatibles con la API de OpenAI: la marca endpoints_compatible permite sustituir un cliente openai chats.create por un endpoint local arkond con cambios mínimos.
- Investigación de arquitecturas recurrentes: junto con OMRI, el motor permite inspeccionar el estado recurrente de RWKV-7 y comparar su comportamiento con modelos de atención, útil para estudios de ablación y reproducibilidad.
- Evaluación de cuantizaciones extremas: el repositorio y los preprints describen cuantizaciones int3, paneles Base-3 de 1,60 bpw y Q14.18. Adecuado para investigar el límite práctico de cuantización en modelos recurrentes.
- Despliegue en entornos air-gapped: al ser Apache 2.0 y distribuir los pesos en un GGUF autónomo, se puede operar sin red externa, algo útil en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor menciona métricas internas del motor (por ejemplo, paridad de argmax del 100 % en 384/384 pruebas de especulación ROSA, 36/36 tokens idénticos bit a bit en la última versión, y cero saltos inválidos en certificados ISRC), pero corresponden a la corrección del motor y de la especulación, no a calidad del modelo (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: ~7,2B parámetros en int4 suponen alrededor de 3,6 GB de pesos puros; en int3, aproximadamente 2,7 GB. El autor afirma haber implementado streaming por capas para operar con 2,00 GiB de VRAM como máximo (preprint 5) y un ajuste Null-Space Woodbury en 3,50 GiB; son cifras del propio autor, no verificadas de forma independiente.
- GPU recomendadas: el motor compila para x86_64 con AVX2 y para ARM64 con NEON, sin depender de Tensor Cores. GPU con al menos 8 GB de VRAM son el objetivo natural; no se documentan pruebas en A100 o H100.
- Consumer GPU: sí cabe en GPU de consumo de 8 GB (RTX 3060, RTX 4060/4070) cargando int4 o int3 con mmap. En 4-6 GB solo con streaming por capas.
- Opciones de despliegue: binario arkond (Rust + C11) del propio autor; llama.cpp puede cargar GGUF de RWKV-7 si la versión lo soporta, aunque el autor no lo confirma en la información disponible; no se menciona soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles de forma independiente. El autor reporta resultados de especulación (paridad argmax, no rendimiento absoluto) sin número de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon (a-rk-on/arkon) | ~7,2B | RWKV-7 recurrente | no disponible | Apache 2.0 | GGUF en HF, motor propio |
| BlinkDL/rwkv7-g1 | ~7,2B (coincide) | RWKV-7 recurrente | no disponible | Apache 2.0 (según modelo base) | HF oficial, safetensors |
| Llama 2 7B (referencia de tamaño) | 6,7B | Transformer atención | 4.096 tokens | Llama 2 license (uso comercial con condiciones) | Amplio ecosistema |
| Mistral 7B | 7,2B | Transformer con GQA | 8.192-32.768 tokens | Apache 2.0 | Amplio ecosistema |

Nota: no hay benchmarks publicados que permitan comparar calidad de Arkon frente a Llama 2 o Mistral 7B; la comparativa es de tamaño, arquitectura y disponibilidad.

## Limitaciones y advertencias

- No se han publicado benchmarks de calidad del modelo en la información disponible: no hay evidencia directa de su rendimiento en MMLU, HumanEval, GSM8K ni en tareas conversacionales reales.
- La documentación del proyecto proviene de preprints autodepositados en Zenodo que, según el propio autor, no han pasado revisión por pares de revista o conferencia; solo auditoría automática de 11 modelos LLM y CI reproducible. Tratar las cifras como no validadas de forma independiente.
- El proyecto mezcla dos cosas: pesos (rwkv7-g1) y motor (arkond). Muchas de las ventajas anunciadas (streaming 2 GiB, ROSA, ARKQL) son del motor; no es evidente que la calidad del modelo base supere a la de otros modelos de 7B.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; es esperable un comportamiento comparable al del modelo base RWKV-7, pero no se ha evaluado.
- Longitud de contexto: no se ha publicado un valor concreto. La arquitectura recurrente permite secuencias largas con memoria constante, pero no hay datos de cuánto contexto efectivo obtiene en tareas que requieren recuperación a distancia.
- Compatibilidad de tooling: aunque se anuncia endpoints_compatible, no se confirma compatibilidad con vLLM, TGI, Ollama o llama.cpp. La ruta recomendada es usar el motor arkond del propio autor.
- Licencia: Apache 2.0 en este repo. El modelo base BlinkDL/rwkv7-g1 puede tener condiciones propias; verificar antes de uso comercial.
- Estado de madurez: el modelo se creó el 15 de diciembre de 2026 y se actualizó el 23 de diciembre, con muchos artefactos anunciados (v1.0.28 del motor, 8 preprints). Que un proyecto tan reciente anuncie cuantizaciones sub-2-bit y streaming sub-2GiB invita a verificar cada afirmación de forma sensible antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-on/arkon
- Web del proyecto: https://a-rk-on.github.io
- Espejo: https://a-rk-0n.github.io
- Sección OMRI: https://a-rk-on.github.io/#omri
- DOI del motor Arkon (concepto): https://doi.org/10.5281/zenodo.25245857
- DOI v1.0.28: https://doi.org/10.5281/zenodo.25558191
- DOI OMRI (concepto): https://doi.org/10.5281/zenodo.25320884
- DOI OMRI v1.0.7: https://doi.org/10.5281/zenodo.25330409
- Preprint 1 (OMRI capas): https://doi.org/10.5281/zenodo.25321036
- Preprint 2 (OMRI-KV): https://doi.org/10.5281/zenodo.25321394
- Preprint 3 (Tri-Engine): https://doi.org/10.5281/zenodo.25367892
- Preprint 4 (Memoria Ark): https://doi.org/10.5281/zenodo.25373011
- Preprint 5 (Streaming <2 GiB): https://doi.org/10.5281/zenodo.25380821
- Preprint 6 (Woodbury y ROSA): https://doi.org/10.5281/zenodo.25392895
- Preprint 7 (ARKQL y Origin Gate): https://doi.org/10.5281/zenodo.25401816
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Referencias arXiv citadas en las etiquetas: arXiv:2503.14456, arXiv:2411.05239, arXiv:2507.04453
