# leosexy/HEX-Core-1-GGUF

## Resumen

HEX-Core-1-GGUF es una cuantización en formato GGUF (Q4_K_M) de un ajuste fino de Qwen3-4B, publicada por el usuario leosexy bajo licencia Apache 2.0. El modelo está orientado a inferencia local en dispositivos Android ARM64 (SoC Dimensity y Snapdragon) mediante llama.cpp, dentro de la aplicación móvil "HEX by Kova", que funciona sin conexión a internet. El foco declarado del ajuste son respuestas concisas, reconocimiento honesto de incertidumbre, salida en Markdown con tablas y código, y comprobaciones matemáticas paso a paso breves.

El peso base es `huihui-ai/Huihui-Qwen3-4B-abliterated-v2`, una variante "abliterated" de Qwen3-4B. Los metadatos del Hub indican 4.022.468.096 parámetros (~4,02 mil millones) y un tamaño de repositorio de 2,5 GB, con un único archivo `HEX-Slate-v1-Q4_K_M.gguf` de aproximadamente 2,33 GiB. Los idiomas soportados declarados son indonesio (id) e inglés (en).

El modelo es relevante porque representa un caso de despliegue en el borde (on-device): un LLM de ~4B cuantizado a 4 bits que cabe en la memoria de un smartphone moderno y se ejecuta en CPU sin aceleración GPU dedicada, con soporte de conversación multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B); arquitectura exacta no detallada en la model card |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no declarada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `HEX-Slate-v1-Q4_K_M.gguf`, ~2,33 GiB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-4B, un transformer denso de ~4.022 millones de parámetros, del que se parte a través de la variante `huihui-ai/Huihui-Qwen3-4B-abliterated-v2`. La model card no detalla el número de capas, dimensión oculta, número de cabezas de atención ni la longitud de contexto nativa de Qwen3-4B; estos datos no están disponibles en la información proporcionada.

Sobre el proceso de ajuste, la model card indica únicamente que se trata de un fine-tune cuantizado en Q4_K_M enfocado en respuestas concisas, reconocimiento honesto de incertidumbre, salida en Markdown (tablas y código) y comprobaciones matemáticas paso a paso. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a respuestas concisas.
- Reconocimiento explícito de incertidumbre (el ajuste prioriza admitir desconocimiento en lugar de inventar).
- Salida estructurada en Markdown: tablas y bloques de código.
- Razonamiento matemático elemental con comprobaciones paso a paso breves.
- Capacidades multilingües limitadas a indonesio e inglés según los metadatos declarados.
- Ejecución offline en dispositivo (on-device) mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente offline en Android: la aplicación "HEX by Kova" ejecuta el modelo en CPU ARM64 sin conexión, lo que permite asistencia conversacional en dispositivos sin acceso a red o en entornos con restricciones de privacidad.
- Consultas rápidas en movilidad: respuestas concisas y de contexto limitado para consultas puntuales de información general en inglés o indonesio.
- Explicaciones matemáticas breves: el ajuste privilegia comprobaciones paso a paso, adecuado para resolver aritmética básica o explicar un cálculo en un chat móvil.
- Generación de fragmentos de código y tablas Markdown: útil para producir respuestas formateadas listas para pegar en editores o notas dentro de una app móvil.
- Asistencia en indonesio: el soporte declarado de indonesio lo hace aplicable a interfaces y consultas en ese idioma, un nicho menos cubierto por modelos de 4B genéricos.
- Pruebas y prototipado de inferencia en el borde: sirve para validar pipelines llama.cpp en ARM64 (Dimensity/Snapdragon) antes de escalar a otros modelos cuantizados.
- Demos educativas de IA privada: escenario de demostrar un LLM local sin telemetría ni llamadas a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: el archivo Q4_K_M ocupa ~2,33 GiB; se recomienda disponer de al menos ~3 GiB de RAM libre en el dispositivo para cargar el modelo y gestionar el contexto.
- GPU recomendadas: el objetivo declarado es CPU ARM64 (SoC Dimensity y Snapdragon de Android), sin requisito de GPU dedicada.
- Cabida en GPU de consumo: no se documenta; con una cuantización de 4 bits de ~4B, un modelo de este tamaño cabría en GPUs de consumo con 6-8 GB de VRAM, aunque no es el escenario objetivo del autor.
- Opciones de despliegue: llama.cpp (binario arm64-v8a), y por formato GGUF también es compatible con herramientas como Ollama u otras interfaces basadas en llama.cpp; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HEX-Core-1-GGUF (este) | ~4,02B | no disponible | Apache 2.0 | GGUF Q4_K_M (~2,33 GiB) | Hugging Face (leosexy) |
| Qwen3-4B (original) | ~4B | no disponible en esta ficha | Apache 2.0 (según Qwen3) | safetensors / GGUF | Hugging Face (Qwen) |
| Huihui-Qwen3-4B-abliterated-v2 | ~4B | no disponible en esta ficha | no disponible en esta ficha | GGUF / safetensors | Hugging Face (huihui-ai) |
| Llama 3.2 3B Instruct | ~3,2B | 128K (según su model card) | Llama 3.2 Community License | GGUF / safetensors | Hugging Face (Meta) |

Rendimiento comparativo: no se han publicado benchmarks en la información disponible para ninguno de los modelos de la fila de HEX-Core-1.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo deriva de una variante "abliterated", que elimina o reduce la capa de rechazo; esto puede aumentar la probabilidad de generar contenido inapropiado o no verificado. El ajuste declara mitigarlo fomentando el reconocimiento de incertidumbre, pero no hay evidencia cuantificada.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; la variante abliterated es una advertencia relevante en producción.
- Cobertura idiomática: solo se declaran indonesio e inglés; no hay soporte garantizado de castellano ni de otros idiomas.
- Contexto: la longitud de contexto no está especificada en la información disponible; debe verificarse en los metadatos del GGUF antes de usarlo en conversaciones largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base (Qwen3-4B) y de la variante abliterated, no documentadas íntegramente aquí.
- Cuantización: Q4_K_M introduce pérdida de precisión respecto al modelo en FP16/BF16; no se han publicado mediciones de degradación.
- Rendimiento en dispositivo: no hay cifras de latencia ni throughput, por lo que el rendimiento real en CPU ARM64 dependerá del SoC concreto (Dimensity/Snapdragon) y de la memoria disponible.
- Popularidad y soporte: 0 descargas y 0 likes en el momento de la consulta; es un proyecto muy reciente (creado el 2026-12-24), sin comunidad ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/leosexy/HEX-Core-1-GGUF
- Modelo base citado: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-abliterated-v2
- Qwen3-4B (original): https://huggingface.co/Qwen/Qwen3-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
