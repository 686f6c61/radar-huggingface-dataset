# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen
Este repositorio contiene una conversión a MLX en cuantización 4-bit del modelo `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un Qwen3-Coder-Next de 80B con arquitectura MoE (A3B) al que se le ha destilado razonamiento de Claude Opus 4.6 y que después fue sometido a *abliteration*. Lo publica el usuario divinetribe en Hugging Face y ocupa 44,9 GB en el repositorio.

El propio autor lo ha marcado como **deprecated**, con las etiquetas `do-not-use` y `cautionary-tale`, y advierte de que no funciona para tareas reales de programación. Según su benchmark de junio de 2026 frente a Qwen3-Coder-30B, el modelo falla en tareas one-shot y agénticas: sobre-genera monólogos de razonamiento, agota el presupuesto de tokens antes de terminar y en modo agente no invoca herramientas.

Su relevancia actual es, por tanto, negativa: sirve como caso documentado de por qué conviene evaluar con benchmarks antes de adoptar una conversión basada en la reputación de un modelo destilado, y no como una opción recomendable para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen3-Coder-Next 80B, A3B) según la model card; detalles internos no disponibles |
| Parametros totales | 80B según la model card (no verificado en este repo) |
| Parametros activos | A3B (aprox. 3B activos) según la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (cuantización 4-bit); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento
La model card describe el modelo base como un Qwen3-Coder-Next de 80B con arquitectura MoE de tipo A3B, al que se ha destilado el razonamiento de Claude Opus 4.6 y que posteriormente fue *abliterated* (eliminación de direcciones de rechazo en los pesos). Sobre ese base, divinetribe ha generado una conversión a MLX en 4-bit para ejecución en Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de destilación (RLHF, DPO u otro) ni innovaciones técnicas del modelo original. El autor documenta que el resultado de esta combinación —un modelo de razonamiento destilado sobre un coder— produce el peor de ambos mundos: el modelo no logra converger y consume el presupuesto de tokens en razonamiento sin emitir código.

## Capacidades
- Generación de texto y código en teoría (hereda la base Qwen3-Coder-Next), aunque el autor reporta que en la práctica falla en tareas de programación.
- Razonamiento extendido con etiquetas think: según el autor, sobre-genera monólogos de razonamiento y agota el límite de tokens antes de cerrar la respuesta.
- Tool calling y uso de agentes: el autor reporta que el modelo no invoca herramientas ni escribe ficheros en tareas agénticas, limitándose a narrar lo que haría y declarar "DONE".
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso
- **Referencia negativa para evaluación de modelos locales**: incluir este repositorio en un banco de pruebas para documentar cómo una destilación de razonamiento sobre un coder puede degradar la convergencia y el uso de herramientas.
- **Estudio de abliteration en modelos MoE**: analizar cómo la eliminación de direcciones de rechazo combinada con destilación de razonamiento afecta al comportamiento en tareas de programación.
- **Pruebas de pipelines MLX en Apple Silicon**: usar la conversión como caso de carga para medir consumo de memoria y tiempos de generación con un modelo 80B en 4-bit, sin esperar calidad de salida.
- **Benchmarks comparativos de modelos coder**: contrastar sus resultados con Qwen3-Coder-30B-A3B-Instruct en tareas one-shot (Asteroids, Snake, calculadora, reloj analógico) y agénticas, tal como hizo el autor.
- **Investigación sobre sobre-generación de tokens en modelos de razonamiento**: medir cuántos tokens consume el bloque think antes de converger y cómo afecta al cap de generación.
- **Docencia y formación interna**: ilustrar en equipos de desarrollo por qué conviene validar con benchmarks antes de adoptar conversiones de terceros.

## Benchmarks y rendimiento
El autor publica un benchmark propio en Apple Silicon con MLX comparando este modelo con Qwen3-Coder-30B:

| Tarea | Qwen3-Coder-30B | Este modelo (80B reasoning) |
|---|---|---|
| Asteroids (HTML one-shot) | Juego funcional | Monólogo de planificación; no produce el juego |
| Snake | 14 s | Funciona, pero ~8x más lento y ~7x más tokens |
| Calculadora | Completa y limpia | 56 KB, sin terminar al agotar tokens |
| Reloj analógico | Funcional | 56 KB, sin terminar al agotar tokens |
| Parser de expresiones (18 tests ocultos, sin `eval`) | 16/18 | 0/18; sin código, bloque think sin cerrar |
| Tarea agéntica (escribir código, ejecutar, arreglar con tools) | Completada | 0 tools invocadas, 0 ficheros escritos, solo "DONE" |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **Repositorio**: 44,9 GB en disco; el autor menciona una descarga de ~42 GB para ejecutar el modelo.
- **VRAM / memoria unificada**: no disponible de forma oficial; por el tamaño del repo, requiere del orden de 45 GB de memoria unificada en Apple Silicon en cuantización 4-bit.
- **GPU recomendadas**: Apple Silicon con MLX (el autor lo ha probado en su equipo Apple Silicon, modelo concreto no disponible). GPU NVIDIA/AMD no disponibles para este formato MLX.
- **¿Cabe en consumer GPU?**: no en GPUs de consumo con menos de ~48 GB de VRAM; en Apple Silicon de gama alta (64 GB o más de memoria unificada) sería viable en términos de memoria.
- **Opciones de despliegue**: MLX (formato nativo del repo). vLLM, llama.cpp, Ollama y TGI no están indicados para este formato en la información disponible.
- **Latencia y throughput**: no disponibles de forma agregada; el benchmark del autor reporta ~8x más lento que Qwen3-Coder-30B en la tarea Snake.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bench autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit) | 80B MoE A3B | No disponible | Falla casi todas las tareas; 0/18 en parser | apache-2.0 | HF, ~347 descargas |
| Qwen3-Coder-30B-A3B-Instruct | 30B MoE A3B | No disponible | 16/18 parser; tareas one-shot y agénticas completadas | Según modelo base | HF, recomendado por el autor |
| Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated | 80B MoE A3B | No disponible | No evaluado por el autor aparte de esta conversión | No disponible | HF |
| Qwen3-Coder-Next (base) | 80B MoE A3B | No disponible | No disponible en la info | No disponible | HF |

## Limitaciones y advertencias
- **Modelo deprecado por su propio autor**: etiquetado `do-not-use` y `cautionary-tale`; no debe adoptarse para producción.
- **Fallo en tareas de programación**: 0/18 en parser de expresiones, agotamiento de tokens en calculadora y reloj, ausencia de uso de herramientas en modo agente.
- **Sobre-generación de razonamiento**: consume el presupuesto de tokens en el bloque think sin cerrar la respuesta.
- **Abliteration**: elimina mecanismos de rechazo del modelo base; puede producir respuestas inapropiadas o menos alineadas.
- **Riesgo de alucinación**: alto derivado de la combinación de destilación de razonamiento y abliteration, según el comportamiento descrito.
- **Idiomas**: no documentados; no se puede asumir cobertura multilingüe.
- **Contexto**: longitud no documentada.
- **Licencia**: apache-2.0 según la model card, pero el modelo base proviene de Qwen3-Coder-Next y de una destilación de terceros (huihui-ai); conviene revisar los términos de los modelos originales antes de cualquier uso comercial.
- **Recomendación del autor**: usar Qwen3-Coder-30B-A3B-Instruct u otro coder estándar en su lugar.

## Enlaces
- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
- Web del autor: https://nicedreamzwholesale.com/software/
