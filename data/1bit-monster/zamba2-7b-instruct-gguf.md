# 1bit-MONSTER/Zamba2-7B-Instruct-GGUF

## Resumen

Zamba2-7B-Instruct-GGUF es la conversión a formato GGUF del modelo Zamba2-7B-Instruct desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. Zamba2 es una arquitectura híbrida que combina capas Mamba-2 (modelo de espacio de estados) con bloques transformer que comparten parámetros entre capas, lo que reduce el coste de memoria frente a un transformer denso equivalente. El resultado es un modelo conversacional de aproximadamente 11.000 millones de parámetros totales que mantiene una huella de activación menor que la de un transformer puro de tamaño comparable.

Esta ficha cubre específicamente la conversión GGUF, que publica un único fichero en cuantización Q8_0 (7.515 MiB) generado a partir de los pesos BF16 originales mediante `convert_hf_to_gguf.py` y `llama-quantize`. La conversión requiere un fork de llama.cpp que incorpora el soporte del bloque Zamba2 y una corrección del conversor que afectaba a las puntuaciones de tokenización. El repositorio tiene un volumen de descargas bajo (299) y no cuenta con likes, lo que sugiere una distribución reciente y de nicho.

La relevancia de esta conversión radica en que permite ejecutar un modelo híbrido Mamba-2/transformer en el ecosistema llama.cpp, algo poco habitual, y en que documenta métricas de fidelidad de cuantización (KLD) y rendimiento medidas en hardware concreto, lo que facilita la evaluación previa al despliegue. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Mamba-2 con bloques transformer de parámetros compartidos |
| Parametros totales | 10.976.879.952 (aprox. 11B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único fichero publicado); el autor menciona Q6_K como punto óptimo de la familia pero no lo publica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Zamba2-7B-Instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base Zamba2-7B-Instruct de Zyphra emplea una arquitectura híbrida en la que se intercalan capas Mamba-2 (un modelo de espacio de estados selectivo) con bloques transformer que comparten parámetros entre sí. Esta combinación busca reducir el coste computacional y de memoria del mecanismo de atención clásico manteniendo la capacidad expresiva del transformer, y es la razón por la que el modelo se etiqueta como "hybrid" y "mamba" en el repositorio. El modelo base está ajustado para instrucciones (Instruct) y es de tipo conversacional.

La información disponible sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se detalla en la model card de esta conversión. Sí se documenta el proceso de conversión: los pesos upstream se convierten con `convert_hf_to_gguf.py` a F16 y después se cuantizan con `llama-quantize` a Q8_0. Un detalle técnico relevante es que el conversor de Zamba2 genera el tensor adaptador `ffn_gate_up_adapter`, que debe mantenerse en f16 durante la cuantización (`--tensor-type ffn_gate_up_adapter=f16`) para no degradar la calidad; el autor lo señala como una trampa conocida. El fork de llama.cpp utilizado añade además un escaneo Mamba-2 para Vulkan adaptado al tamaño de estado de este modelo y corrige un bug del conversor que asignaba una puntuación de -1000 a todos los tokens.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste Instruct del modelo base.
- Razonamiento y respuesta a instrucciones en formato de chat (el repositorio incluye la etiqueta `conversational`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Inferencia con etiquetas think: no disponible en la información proporcionada (la model card no las menciona).

## Casos de uso

- Despliegue de chat conversacional en local: el fichero Q8_0 (7.515 MiB) cabe en GPUs de consumo con 8-12 GB de VRAM y permite montar un asistente conversacional sin conexión, aprovechando la arquitectura híbrida para reducir el coste de atención en contextos largos.
- Evaluación de arquitecturas Mamba-2 en producción: sirve como banco de pruebas para medir cómo se comporta un modelo híbrido frente a transformers densos en tareas de generación, con métricas de KLD ya publicadas (0,001669 frente a BF16) que permiten comparar la fidelidad de la cuantización.
- Investigación sobre cuantización de modelos híbridos: el repositorio documenta el proceso completo (conversor, cuantizador, tensor adaptador en f16) y las métricas de fidelidad, lo que lo convierte en material útil para estudiar cómo afecta la cuantización a las capas Mamba-2 y a los bloques transformer compartidos.
- Prototipado de asistentes sobre hardware AMD con Vulkan: el autor publica rendimiento medido en una Radeon 8060S (Strix Halo) con el motor 1bit, lo que permite estimar el rendimiento esperado en equipos con GPU integrada AMD antes de invertir en infraestructura.
- Generación de texto por lotes en CPU: con 7,5 GB de pesos y un decoder de 13-17 tok/s en hardware de consumo, es viable para tareas de generación de texto no interactivas donde la latencia no es crítica, como resúmenes o clasificación de documentos.
- Base para fine-tuning o experimentación con modelos híbridos: al estar bajo Apache 2.0 y en formato GGUF, puede servir de punto de partida para experimentos de adaptación o para comparar el comportamiento de Mamba-2 frente a transformers en tareas específicas del dominio del usuario.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: el fichero único y las métricas de referencia (KLD, top-1) permiten montar comprobaciones automáticas de que una nueva conversión no degrada la calidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización y de velocidad medidas por el autor:

| Metrica | Valor |
|---|---|
| Tamano del fichero Q8_0 | 7.515 MiB |
| KLD medio frente a BF16 | 0,001669 |
| Coincidencia top-1 frente a BF16 | 98,60 % |
| Prefill pp512 (HRX, Vulkan) | 140,64 tok/s |
| Prefill pp4096 (HRX, Vulkan) | 10,22 tok/s |
| Decode tg128 (HRX, Vulkan) | 13,08 tok/s |
| Temperatura del chip (Tctl) | 66 C |

El autor indica además que, en su medición con `llama-bench` sobre Vulkan (Radeon 8060S), el prefill pp256 alcanza 523 tok/s y el decode tg64 17,1 tok/s. Como referencia de la familia, menciona que Q6_K (5.829 MiB) obtiene KLD 0,01043 y 96,59 % de coincidencia top-1, aunque ese fichero no se publica en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5 GB para el fichero Q8_0, más overhead de contexto y estado de las capas Mamba-2; en la práctica, 8-10 GB de VRAM son un objetivo razonable.
- GPU recomendadas: el autor mide sobre Radeon 8060S (Strix Halo) con Vulkan; para el ecosistema NVIDIA serían adecuadas RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A100 o H100, aunque no se publican mediciones en estas.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en cuantización Q8_0; con cuantizaciones menores (no publicadas en este repo) cabría en 6 GB.
- Opciones de despliegue: motor 1bit (`1bit serve`) y fork de llama.cpp del autor; también debería funcionar con llama.cpp upstream si incorpora el soporte del bloque Zamba2 (referencia ggml-org/llama.cpp#21412), aunque no se confirma en la información disponible.
- Latencia y throughput: decode de 13,08 tok/s (tg128) y 17,1 tok/s (tg64) en Radeon 8060S con Vulkan; prefill de 140,64 tok/s a 512 tokens y 10,22 tok/s a 4.096 tokens. El prefill cae drásticamente con contextos largos en este hardware.
- Advertencia de compatibilidad: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error de cómputo por un nodo de copia de estado no soportado, engine#3491); `llama-bench` sí funciona. Hay un fix en el motor posterior a rc1 no re-probado con Zamba2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zamba2-7B-Instruct (GGUF Q8_0, esta ficha) | ~11B | no disponible | Apache 2.0 | GGUF Q8_0 en 1bit-MONSTER |
| Zyphra/Zamba2-7B-Instruct (original) | ~11B | no disponible | Apache 2.0 | Safetensors en Hugging Face |
| Transformers densos de ~7-8B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8B | 32k-128k según modelo | licencias variables | amplia disponibilidad en GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad. La ventaja estructural de Zamba2 frente a transformers densos de tamaño similar es la reducción del coste de atención gracias a las capas Mamba-2.

## Limitaciones y advertencias

- El repositorio publica un único fichero (Q8_0); no hay cuantizaciones menores que permitan desplegar en GPUs de 4-6 GB, y el autor reconoce que el punto óptimo de la familia (Q6_K) no está disponible aquí.
- La model card no documenta sesgos, idiomas soportados ni comportamiento en dominios específicos; no hay información sobre alucinación más allá de lo esperable en un modelo de ~11B.
- El prefill se degrada fuertemente con contextos largos en el hardware medido (de 140,64 tok/s a 512 tokens a 10,22 tok/s a 4.096 tokens), lo que limita el uso interactivo con ventanas grandes.
- En 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error de cómputo); el fix no está re-probado para Zamba2.
- El soporte de Zamba2 en llama.cpp requiere un fork específico; la compatibilidad con llama.cpp upstream no se confirma en la información disponible.
- La cuantización exige mantener el tensor `ffn_gate_up_adapter` en f16; omitir este paso degrada la calidad. Cualquier reconversión debe replicar este ajuste.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero conviene verificar los términos del modelo original Zyphra/Zamba2-7B-Instruct por si el autor original añade condiciones adicionales.
- El repositorio tiene muy poca tracción (299 descargas, 0 likes) y la model card se describe como borrador para un issue del motor; la validación es limitada y conviene reproducir las métricas antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba2-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-7B-Instruct
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp del autor: https://github.com/1bit-MONSTER/llama.cpp
- Notas sobre la familia Zyphra en el motor: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Issue de incompatibilidad HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Pull request de corrección del nodo de copia de estado: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Soporte de Zamba2 en llama.cpp upstream: https://github.com/ggml-org/llama.cpp/pull/21412
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
