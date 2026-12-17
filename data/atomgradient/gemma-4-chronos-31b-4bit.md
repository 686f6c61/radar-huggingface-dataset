# AtomGradient/Gemma-4-Chronos-31B-4bit

## Resumen
Gemma-4-Chronos-31B-4bit es un paquete de pesos en formato safetensors de 4 bits derivado de google/gemma-4-31B-it (a su vez cuantizado a 4 bits vía mlx-community/gemma-4-31b-it-4bit), adaptado por el usuario AtomGradient para su uso con el runtime Chronos v0.6.16 en Apple Metal y CPU SIMD. El modelo conserva los pesos cuantizados del language model de forma bit-exacta y elimina, a nivel de safetensors, las torres de visión y audio del modelo original, por lo que es un paquete estrictamente de texto.

Su relevancia radica en que combina un modelo base de 31B con un puente continuo de "role-manifold" firmado (`0x1c9 (VSP1)`, archivo `chronos_coupling.v9rk`) orientado a aprendizaje continuo on-device, con una API de memoria persistente (`remember`/`ask`) sobre estado de cognición en disco. El repositorio ocupa 17,3 GB y se publica bajo licencia Apache-2.0 con atribución al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 4), pesos cuantizados a 4 bits; sin torres de visión ni audio |
| Parametros totales | 31B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, heredada de mlx-community/gemma-4-31b-it-4bit) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4-bit) + archivo `chronos_coupling.v9rk` |

## Arquitectura y entrenamiento
El modelo es un derivado directo de google/gemma-4-31B-it, cuantizado a 4 bits mediante MLX y empaquetado para el runtime Chronos v0.6.16. La adaptación de AtomGradient no reentrena el modelo base: elimina de forma sin pérdida las torres de visión y audio a nivel binario de safetensors y preserva el 100 % de los pesos cuantizados del language model de manera bit-exacta. Adicionalmente incluye un puente continuo de "role-manifold" firmado (`0x1c9 (VSP1)`, `chronos_coupling.v9rk`) que habilita aprendizaje continuo y memoria persistente gestionada por Chronos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. El paquete está orientado explícitamente a ejecución on-device en Apple Metal y CPU SIMD mediante los paquetes `chronos-learn` y `chronos-infer`.

## Capacidades
- Generación de texto en modo puro (sin visión ni audio, ya que esas torres fueron eliminadas).
- Memoria persistente y aprendizaje continuo mediante la API de Chronos (`remember`, `ask`), con estado de cognición almacenado en disco (`state_dir`).
- Recuperación de información almacenada previamente en la memoria del agente (por ejemplo, preguntas sobre datos recordados en sesiones anteriores).
- Razonamiento y generación de código heredados del modelo base Gemma 4, aunque no se documentan capacidades específicas en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la API de Chronos sugiere flujos con estado persistente.
- Capacidades multilingües: no disponible.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso
- Asistentes personales con memoria persistente en dispositivos Apple: el modelo puede recordar hechos entre sesiones mediante `brain.remember(...)` y responder consultas posteriores con `brain.ask(...)`, usando el estado de cognición guardado en disco.
- Agentes on-device para macOS/iOS con Metal: al ejecutarse sobre Apple Metal y CPU SIMD con cuantización 4-bit, es adecuado para aplicaciones locales que requieren privacidad y no dependen de la nube.
- Sistemas de preguntas y respuestas sobre notas personales: el patrón `remember`/`ask` permite indexar y consultar información del usuario de forma incremental.
- Prototipado de aprendizaje continuo: el puente `chronos_coupling.v9rk` y el runtime Chronos permiten experimentar con actualización de conocimiento sin reentrenar el modelo completo.
- Despliegue de un LLM de 31B en hardware de consumo Apple: la cuantización 4-bit reduce el peso del repositorio a 17,3 GB, lo que facilita su ejecución en equipos con memoria unificada amplia.
- Evaluación de pipelines de inferencia alternativos: útil para investigadores que comparan runtimes (Chronos frente a MLX, llama.cpp u Ollama) sobre el mismo modelo base cuantizado.
- Integración en flujos de trabajo de texto puro donde no se necesita visión ni audio, aprovechando que esas torres se han eliminado para reducir el tamaño del paquete.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio pesa 17,3 GB en pesos 4-bit; se requiere memoria suficiente para cargar esos pesos más overhead del runtime (no se especifica cifra exacta).
- GPU recomendadas: Apple Silicon con Metal (el runtime Chronos está orientado a Apple Metal y CPU SIMD); no se documentan GPU NVIDIA.
- ¿Cabe en GPU de consumo? En equipos Apple con memoria unificada de al menos ~24-32 GB es plausible, aunque no se confirma en la información disponible.
- Opciones de despliegue: `chronos-learn` y `chronos-infer` (runtime Chronos v0.6.16) vía `ChronosBrain.open(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-Chronos-31B-4bit | 31B (sin verificar) | no disponible | Apache-2.0 | safetensors 4-bit + chronos_coupling.v9rk | Solo texto, runtime Chronos, memoria persistente |
| google/gemma-4-31B-it | 31B | no disponible | no disponible en esta ficha | safetensors | Modelo base original, incluye visión y audio |
| mlx-community/gemma-4-31b-it-4bit | 31B | no disponible | no disponible en esta ficha | safetensors 4-bit MLX | Cuantización 4-bit para MLX, sin adaptación Chronos |

## Limitaciones y advertencias
- Es un paquete derivado y comunitario (autor AtomGradient, 0 descargas y 0 likes en el momento de la consulta), sin validación externa conocida.
- Solo texto: las torres de visión y audio se han eliminado, por lo que no admite entradas multimodales.
- El recuento de parámetros (31B) no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Depende de un runtime específico (Chronos v0.6.16 con `chronos-learn` y `chronos-infer`); no es compatible directamente con ecosistemas estándar como vLLM, llama.cpp u Ollama según la información disponible.
- No se documentan idiomas soportados, longitud de contexto ni benchmarks, lo que dificulta evaluar su calidad frente al modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al heredar de Gemma 4, conviene asumir los riesgos habituales de un LLM de ese tamaño.
- Licencia Apache-2.0 con atribución obligatoria al modelo original (ver NOTICE.md y LICENSE-weights.txt del repositorio).
- El puente `chronos_coupling.v9rk` está firmado (`0x1c9 (VSP1)`); su funcionamiento interno no está detallado en la model card, lo que añade opacidad para uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-31B-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Cuantización 4-bit MLX: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
- Atribución y licencia de pesos: NOTICE.md y LICENSE-weights.txt dentro del repositorio de Hugging Face.
