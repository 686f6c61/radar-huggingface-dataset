# gpustack/Clef-Flash-MLX-8bit-dynamic

## Resumen

Clef-Flash-MLX-8bit-dynamic es una cuantización de precisión mixta en formato MLX del modelo Cloudflare/clef-flash, publicada por gpustack para su ejecución nativa en Apple Silicon. Se trata de una cuantización dinámica de 8 bits con empaquetado afín (`group_size = 64`, método `rtn`) sobre la arquitectura marcada como `qwen3_5`, orientada a un modelo de decisión multimodal no autorregresivo denominado SystemOne, con capacidad `image-text-to-text`.

El checkpoint conserva en BF16 la torre de visión completa, las normas, los parámetros `A_log`, `dt_bias`, `conv1d` y la cabeza de decisión `joint_head.safetensors`, mientras que el backbone queda cuantizado a 8 bits salvo `lm_head`, `embed_tokens`, `in_proj_a` e `in_proj_b`, que mantienen BF16. El resultado ocupa aproximadamente 11,72 GiB de pesos repartidos en 4 shards, con un repositorio de 12,6 GB.

Su relevancia es práctica: ofrece una vía de despliegue de un modelo de decisión multimodal sobre hardware de Apple mediante Genie, un motor de inferencia de binario único con kernels Metal/Metal 4 y un endpoint nativo `POST /v1/systemone`. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5; modelo multimodal de decisión no autorregresivo (SystemOne), con torre de visión y cabeza de decisión JointSchemaHead |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dinámica mixta, preset `q8-dynamic`, empaquetado afín MLX (`group_size = 64`, método `rtn`); BF16 para `lm_head`, `embed_tokens`, `in_proj_a`, `in_proj_b`, torre de visión, normas, `A_log`, `dt_bias`, `conv1d` y `joint_head` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 shards, cabeceras alineadas a 64 bytes) |

## Arquitectura y entrenamiento

La arquitectura base corresponde a `qwen3_5`, según las etiquetas del repositorio, y el modelo se presenta como un modelo de decisión multimodal no autorregresivo (SystemOne) con pipeline `image-text-to-text`. Incluye una torre de visión (`vision_tower.*`) que se preserva íntegramente en BF16, un backbone cuantizado a 8 bits y una cabeza de decisión separada, `joint_head.safetensors` (`JointSchemaHead`, aproximadamente 232,26 MiB), también en BF16. La cuantización emplea empaquetado afín estándar de MLX con `group_size = 64` y método `rtn`, con sobrescrituras de precisión por módulo en `config.json` (50 sobrescrituras BF16) y sin claves de relleno virtual.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento o decodificación especulativa más allá del carácter no autorregresivo del modelo de decisión y del uso de kernels Metal/Metal 4 en el motor Genie.

## Capacidades

- Inferencia de decisión multimodal a partir de estado e instrucciones, mediante el endpoint `POST /v1/systemone` con preguntas tipadas (por ejemplo, tipo `noul`).
- Procesamiento de entradas de imagen y texto (`image-text-to-text`).
- Generación de respuestas estructuradas de decisión, no de texto libre autorregresivo.
- Soporte de cabezas de decisión con esquema (`JointSchemaHead`) para evaluar condiciones sobre un estado dado.
- Ejecución nativa en Apple Silicon mediante MLX y Genie, con caché de prefijo de tres pistas y dimensionado automático de contexto en memoria unificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento y toma de decisiones en pipelines locales de Apple Silicon: el modelo evalúa un estado JSON y devuelve decisiones tipadas mediante `POST /v1/systemone`, lo que permite integrarlo como paso de control en automatizaciones sin depender de la nube.
- Verificación de condiciones sobre imágenes y estado en aplicaciones de escritorio: al conservar la torre de visión en BF16, puede evaluar si una captura o imagen cumple una condición definida por instrucciones.
- Control de calidad en flujos de trabajo con agentes: como modelo de decisión no autorregresivo, resulta adecuado para comprobar precondiciones o postcondiciones entre pasos de un agente.
- Servicio local de inferencia en macOS: con Genie en modo `serve` o `start`, se expone un endpoint HTTP local para aplicaciones que necesiten decisiones de bajo nivel sin salir del equipo.
- Prototipado de sistemas de decisión multimodales: el formato MLX y la cuantización de 8 bits permiten experimentar en un Mac con memoria unificada sin necesidad de GPU dedicada.
- Evaluación comparativa de cuantizaciones: al ser una variante `q8-dynamic` de Cloudflare/clef-flash, sirve para medir el impacto de la cuantización mixta frente al modelo base en tareas de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,72 GiB de pesos en 8 bits dinámico; el repositorio completo ocupa 12,6 GB. El consumo real dependerá del contexto y de la memoria unificada reservada por Genie.
- Hardware objetivo: Apple Silicon (Mac con macOS 14.0 o superior; se recomienda macOS 26.0 o superior). No se documenta soporte para GPU NVIDIA.
- GPU recomendadas: no disponible para CUDA; en Apple Silicon, se requiere un Mac con memoria unificada suficiente para alojar los ~11,72 GiB de pesos más el contexto.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se especifican modelos concretos.
- Opciones de despliegue: Genie (`npm install -g --ignore-scripts @gpustack/genie`, `genie serve` o `genie start`), con endpoint `POST /v1/systemone`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Clef-Flash-MLX-8bit-dynamic | no disponible | no disponible | MLX safetensors 8-bit dinámico | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Cloudflare/clef-flash (modelo base) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas de modelos de decisión multimodal en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- Es un modelo de decisión no autorregresivo (SystemOne), no un modelo de chat general; su uso esperado es el endpoint `POST /v1/systemone`, no la generación de texto libre.
- La cuantización a 8 bits puede introducir degradación frente al modelo base; no se han publicado evaluaciones comparativas.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Cloudflare/clef-flash.
- El despliegue está limitado a Apple Silicon con Genie; no se documentan alternativas para CUDA u otros entornos.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- No se documenta longitud de contexto máxima, lo que impide planificar cargas con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Clef-Flash-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Motor Genie: https://github.com/gpustack/genie
