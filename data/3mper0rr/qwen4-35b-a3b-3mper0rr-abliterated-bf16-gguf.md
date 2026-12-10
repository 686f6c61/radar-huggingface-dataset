# 3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF es una conversión a formato GGUF, en precisión BF16, de un modelo Mixture-of-Experts (MoE) de la familia Qwen4 con 35.000 millones de parámetros nominales (8 expertos activos por token de un total de 256). Lo publica el usuario 3MPER0RR como derivado del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez procede del modelo original Qwen/Qwen4-35B-A3B. La particularidad del linaje es que el checkpoint intermedio ha sido "abliterated" (eliminación de la dirección de rechazo en el espacio de activaciones), de modo que el modelo resultante es "uncensored": responde sin las capas de rechazo habituales del modelo base.

El modelo resuelve el problema de disponer de un MoE grande (40 capas, 256 expertos, contexto declarado de 1.048.576 tokens) en un contenedor GGUF listo para llama.cpp, lo que permite ejecutarlo en infraestructura modesta frente a los pesos originales en safetensors. La conversión no incluye la cabeza MTP (multi-token prediction), por lo que se pierde la decodificación especulativa nativa del modelo original.

Es relevante ahora porque combina tres tendencias: arquitecturas MoE con activación dispersa (8 de 256 expertos), ventanas de contexto de un millón de tokens y la práctica de "abliteration" para eliminar el alineamiento de seguridad. Todo ello bajo licencia Apache 2.0. El repositorio ocupa 111,1 GB y acumula 690 descargas en dos días desde su publicación (creado el 2026-12-06, actualizado el 2026-12-08).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (clase `Qwen4MoeForConditionalGeneration`, tipo `qwen4_moe`) |
| Parametros totales | 55.518.065.792 (55,5 mil millones, según safetensors); nombre comercial 35B-A3B |
| Parametros activos | 8 expertos de 256 por token (número de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (metadatos) |
| Tipos de cuantizacion | BF16 (esta conversión); el repositorio GGUF puede contener otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor), pesos primarios BF16 |
| Capas transformer | 40 |
| Cabeza MTP | No incluida |
| Framework de inferencia | llama.cpp |
| Tamano del repositorio | 111,1 GB |
| Descargas / likes | 690 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de la familia Qwen4: 40 capas transformer, 256 expertos por capa y enrutamiento que activa 8 expertos por token. El checkpoint se distribuye en BF16 dentro de un contenedor GGUF, lo que preserva la precisión del original pero incrementa el tamaño en disco (111,1 GB). La clase de arquitectura es `Qwen4MoeForConditionalGeneration`, lo que indica que el modelo original es de tipo generativo condicional; la cabeza MTP (multi-token prediction) no se ha incluido en esta conversión, por lo que no se puede aprovechar la decodificación especulativa basada en MTP que ofrecería el modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo original Qwen4-35B-A3B. La innovación técnica destacable del linaje es la "abliteration": una modificación de los pesos (típicamente ortogonalización de la dirección de rechazo en las activaciones) que elimina el comportamiento de rechazo del modelo alineado, dando lugar a la variante "uncensored". Esta conversión hereda dicha modificación del checkpoint OpenUncensored y no la aplica de nuevo.

## Capacidades

- Generación de texto en modo conversacional y completado, con pipeline `text-generation`.
- Razonamiento multi-paso y cadenas de pensamiento (heredado del modelo Qwen4 base; no confirmado explícitamente en la model card).
- Generación de código y matemáticas (capacidad esperable del modelo base Qwen4; no verificada en la información disponible).
- Ventana de contexto de 1.048.576 tokens declarada en metadatos, adecuada para documentos largos y conversaciones multi-turno extensas.
- Modo "uncensored": responde a peticiones que el modelo alineado rechazaría, sin las capas de seguridad habituales.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es exclusivamente de texto.
- Idiomas soportados: no disponibles.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteración comparando respuestas con el modelo base alineado, en un entorno controlado y con registro de prompts.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, se puede ingerir un corpus completo (libros, expedientes, bases de código) en una sola pasada sin fragmentación, usando llama.cpp como motor.
- Generación de código en pipelines locales: al ser GGUF y compatible con llama.cpp, se integra en flujos de desarrollo con GPUs de gama alta o servidores con CPU y RAM abundante, sin depender de APIs externas.
- Redacción creativa sin restricciones de contenido: útil para ficción, guiones o material editorial donde el modelo alineado aplicaría rechazos, siempre con revisión humana posterior.
- Análisis de conversaciones multi-turno: atención al cliente o asistencia técnica con historiales muy largos, aprovechando la ventana de contexto extendida.
- Evaluación comparativa de cuantizaciones: al estar en BF16, sirve como referencia de calidad frente a cuantizaciones GGUF más agresivas (Q4, Q8) del mismo modelo, midiendo la degradación en tareas de razonamiento.
- Despliegue en entornos air-gapped: el formato GGUF y la licencia Apache 2.0 permiten ejecución totalmente local en infraestructura sin conexión, relevante para sectores con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 111 GB solo para los pesos, más overhead de contexto KV; en la práctica requiere múltiples GPUs o descarga a RAM/CPU.
- GPU recomendadas: para BF16 completo, varias A100 80 GB o H100 80 GB (2-4 unidades según reparto de expertos); para cuantizaciones GGUF más pequeñas del mismo modelo, una sola A100 80 GB o H100.
- GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); sería necesario recurrir a cuantizaciones Q4/Q8 del mismo modelo, no incluidas necesariamente en este repositorio.
- Opciones de despliegue: llama.cpp (framework declarado), Ollama y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de MoE, por lo que no se recomiendan.
- Latencia y throughput: no disponibles. Al ser un MoE con 8 expertos activos de 256, el coste por token es menor que el de un modelo denso de 55,5 mil millones, pero la conversión GGUF en BF16 no incluye MTP, lo que descarta la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF | 55,5 mil M (nominal 35B) | 8 de 256 expertos | 1.048.576 | Apache 2.0 | GGUF BF16 | Abliterated, sin MTP |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | safetensors (presumible) | Checkpoint fuente, abliterated |
| Qwen/Qwen4-35B-A3B | 55,5 mil M (nominal 35B) | 8 de 256 expertos | 1.048.576 | Apache 2.0 (presumible) | safetensors | Modelo original alineado, con MTP |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica las capas de rechazo del modelo alineado, por lo que puede generar contenido dañino, ilegal o sensible. No apto para producción orientada al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modelo base Qwen4 puede inventar datos y la abliteración no corrige este comportamiento.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá de lo que herede del modelo original.
- La cabeza MTP no está incluida, lo que elimina la decodificación especulativa nativa y reduce el throughput frente al modelo original.
- Contexto de 1.048.576 tokens declarado en metadatos, pero no verificado empíricamente en esta conversión; el rendimiento en contextos extremos puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin alineamiento.
- El repositorio tiene 0 likes y 690 descargas en dos días: poca validación comunitaria; conviene verificar la integridad de los pesos antes de usarlo en producción.
- El tamaño de 111,1 GB en BF16 limita el despliegue a infraestructura con suficiente VRAM o RAM; no es viable en equipos de consumo sin cuantización adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF
- Modelo base (checkpoint fuente): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aviso de responsabilidad del autor: https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF/blob/main/Disclaimer.md
- llama.cpp (framework de inferencia): https://github.com/ggml-org/llama.cpp
