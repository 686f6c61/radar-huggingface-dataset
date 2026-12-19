# ARRANCORE/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp es un modelo borrador (draft model) para decodificación especulativa publicado por el usuario ARRANCORE, adaptado específicamente para acelerar la inferencia del modelo objetivo Ternary Bonsai 2.5 27B de Prism ML en llama.cpp. El borrador parte del backbone Qwen3.8-27B-DFlash2 de Inco AI (1,9B parámetros) y su función es proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el número de pasos de decodificación.

El problema técnico que resuelve es concreto: Ternary Bonsai 2.5 27B es un modelo "Hadamard-latent", en el que llama.cpp carga la tabla de embeddings rotada y los pesos que leen el flujo residual plegados (`prism.hadamard`). Como un borrador DFlash2 no tiene embeddings ni cabeza de salida propios y los toma prestados del objetivo, sobre un objetivo Hadamard-latent los tokens propuestos se rechazan sistemáticamente (aceptación de 0 de 5.932 tokens en 12 configuraciones). Esta ficha aporta las dos tablas en base primal necesarias para que la decodificación especulativa funcione sin parchear el motor.

La relevancia práctica es que la corrección vive en la model card y no en el binario: funciona en llama.cpp estándar (probado en b12345, b12774 y b12845) y en builds derivados como el de Unsloth (`b12827-mix-034de92`), donde el par sostiene 240k de contexto con todas las capas en una GPU de 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 sobre backbone Qwen3.8-27B-DFlash2 (Inco AI); objetivo Hadamard-latent Ternary Bonsai 2.5 27B |
| Parámetros totales | 1,9B (backbone del borrador); el objetivo es un modelo de 27B |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 240k en el build de Unsloth (con todas las capas en 16 GB de VRAM); no disponible para llama.cpp estándar |
| Tipos de cuantización | Q2_0 (ternario) en el modelo objetivo; cuantizaciones del borrador no disponibles |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); lista concreta de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa DFlash2 construido sobre el backbone Qwen3.8-27B-DFlash2 de Inco AI, con 1,9B parámetros. No dispone de tabla de embeddings ni de cabeza de salida propias: ambas se toman prestadas del modelo objetivo y se usan tal cual. El objetivo, Ternary Bonsai 2.5 27B de Prism ML, es un transformer con pesos ternarios (cuantización Q2_0) y una representación Hadamard-latent en la que la tabla de embeddings se carga rotada y los pesos que leen el flujo residual se cargan plegados, según las claves `prism.hadamard.version = 1`, `prism.hadamard.inverse_weight_names` (incluye `token_embd.weight`) y `prism.hadamard.weight_names` (incluye `output.weight`).

La adaptación consiste en dotar al borrador de las dos tablas en base primal (embeddings y cabeza de salida) extraídas de las tablas del propio objetivo. El autor documenta que existen dos carencias independientes: corregir solo los embeddings sigue dando aceptación cero (0 de 8.358 tokens redactados), porque la cabeza prestada también está plegada. La necesidad de la card se determina leyendo la cabecera GGUF del objetivo mediante una petición HTTP Range de los primeros 16 MiB, sin descargar el archivo. De 41 repositorios que llevan la clave `prism.hadamard`, solo 10 pliegan las dos tablas y requieren esta adaptación; el resto solo pliega pesos de bloque y funciona con un borrador DFlash2 sin adaptar. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone tokens candidatos que el objetivo Ternary Bonsai 2.5 27B verifica, preservando las salidas del objetivo.
- Compatibilidad con llama.cpp estándar (b12345, b12774, b12845) y con builds derivados (Unsloth `b12827-mix-034de92`) sin necesidad de parches en el motor.
- Soporte de contexto largo: el par borrador-objetivo sostiene 240k de contexto con todas las capas en una GPU de 16 GB en el build de Unsloth.
- Capacidad multilingüe heredada del backbone Qwen3.8 (etiqueta `multilingual`).
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni modo thinking en la información disponible.

## Casos de uso

- Aceleración de inferencia local de Ternary Bonsai 2.5 27B: emparejar este borrador con el objetivo en llama.cpp para reducir el número de pasos de decodificación manteniendo exactamente las salidas del objetivo, útil en despliegues sobre GPU de consumo.
- Servidores de chat con contexto muy largo: el par sostiene 240k de contexto con todas las capas en 16 GB de VRAM en el build de Unsloth, lo que permite atender conversaciones o documentos extensos en hardware de gama alta de consumo.
- Despliegue en entornos sin capacidad de recompilar llama.cpp: al residir la corrección en la card y no en el binario, se puede usar en builds estándar y forks sin aplicar parches propios.
- Evaluación de decodificación especulativa sobre modelos ternarios: el repositorio incluye mediciones y código de build en GitHub, por lo que sirve como referencia reproducible para medir aceptación y rendimiento en objetivos Hadamard-latent.
- Integración en pipelines de generación de código: la familia de cards incluye una variante para Ternary Bonsai 2 4B orientada a código con ganancias de decodificación del 16 al 46 % en código en inglés, lo que indica que el enfoque es aplicable a flujos de asistencia de programación.
- Diagnóstico de compatibilidad de borradores: la tabla de cabeceras GGUF de la card permite decidir, con una petición HTTP Range de 16 MiB, si un objetivo concreto necesita una card adaptada o funciona con un borrador DFlash2 sin adaptar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de aceptación y decodificación de la decodificación especulativa:

| Métrica | Valor |
|---|---|
| Aceptación sin adaptación (objetivo Bonsai 2.5 27B) | 0 de 5.932 tokens en 12 configuraciones |
| Aceptación corrigiendo solo embeddings | 0 de 8.358 tokens redactados |
| Aceptación sin adaptación en Bonsai 2 27B | 0 de 4.772 tokens |
| Aceptación sin adaptación en Bonsai 2 4B | 7 de 4.744 tokens |
| Tokens por ronda de verificación (card Bonsai 2 27B) | 2,38 frente a 2,04 de la cabeza MTP del objetivo |
| Ganancia de decodificación (card Bonsai 2 27B, b12345) | +37 % sobre el objetivo sin borrador |
| Tokens por ronda (card Bonsai 2 9B) | 2,79; +16 % de decodificación agregada, +21 a +32 % en código |
| Ganancia de decodificación (card Bonsai 2 4B, código en inglés) | +16 a +46 % en los tres builds probados; +5 a +9 % en prosa con thinking en Unsloth |

No se proporcionan cifras de throughput ni latencia absolutas para la card de Bonsai 2.5 27B.

## Requisitos de hardware

- VRAM: el tamaño del repositorio es de 15,1 GB, pero no se dispone de desglose por cuantización del borrador; el objetivo es un modelo de 27B en Q2_0 ternario.
- GPU recomendadas: no disponibles de forma explícita; el autor menciona una GPU de 16 GB para el par completo con 240k de contexto en el build de Unsloth.
- GPU de consumo: sí cabe en GPU de consumo de 16 GB en el build de Unsloth (con todas las capas); llama.cpp estándar b12345 agota la memoria en esa configuración.
- Opciones de despliegue: llama.cpp (b12345, b12774, b12845) y builds derivados como el de Unsloth (`b12827-mix-034de92`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en valores absolutos; las ganancias relativas de decodificación se recogen en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2.5-27B (esta card) | Borrador DFlash2 para Bonsai 2.5 27B | 1,9B (borrador) | Hasta 240k en Unsloth | Aceptación 0 sin adaptar; métricas adaptadas no publicadas | Apache-2.0 |
| DFlash2-Ternary-Bonsai-2-27B | Borrador DFlash2 para Bonsai 2 27B | no disponible | no disponible | 2,38 tokens/ronda; +37 % decodificación | Apache-2.0 |
| DFlash2-Ternary-Bonsai-2-9B | Borrador DFlash2 para Bonsai 2 9B | no disponible | no disponible | 2,79 tokens/ronda; +16 % agregado | Apache-2.0 |
| DFlash2-Ternary-Bonsai-2-4B | Borrador DFlash2 para Bonsai 2 4B (cabeza propia) | no disponible | no disponible | +16 a +46 % en código | Apache-2.0 |
| Cabeza MTP del objetivo Bonsai 2 27B | Cabeza de decodificación especulativa integrada | no disponible | no disponible | 2,04 tokens/ronda | Apache-2.0 (objetivo) |

## Limitaciones y advertencias

- Solo es válido para objetivos Hadamard-latent de la familia Ternary Bonsai 2.5 27B; las tablas de Bonsai 2 y Bonsai 2.5 difieren (coseno de 0,978), por lo que cada familia necesita su propia card.
- Si el objetivo no pliega las dos tablas (solo pesos de bloque), esta card no es necesaria; usarla no aporta y puede no ser la opción correcta.
- Sin la adaptación, la aceptación es cero y el objetivo paga igualmente cada ronda de borrador, con el coste de cómputo asociado.
- En llama.cpp estándar b12345 el par agota la memoria con 240k de contexto en 16 GB; solo el build de Unsloth soporta esa configuración.
- No se han publicado benchmarks de calidad del modelo objetivo ni del borrador; las métricas disponibles son exclusivamente de aceptación y decodificación.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas concretos soportados más allá de la etiqueta `multilingual`.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo (Prism ML) y del backbone (Inco AI) por separado.
- El recuento de parámetros del repositorio no está verificado según la información de Hugging Face; no debe inferirse VRAM ni tamaño de pesos a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp
- Modelo objetivo (Ternary Bonsai 2.5 27B GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Código de build y mediciones (GitHub): https://github.com/vmfu/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp
- Backbone del borrador (Inco AI): https://huggingface.co/incoai
- Card hermana Bonsai 2 27B: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-27B-llama.cpp
- Card hermana Bonsai 2 9B: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-9B-llama.cpp
- Card hermana Bonsai 2 4B: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-4B-llama.cpp
- llama.cpp (GitHub): https://github.com/ggml-org/llama.cpp
- Documentación de GGUF: https://huggingface.co/docs/hub/gguf
