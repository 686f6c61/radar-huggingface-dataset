# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen
Ficha de un modelo marcado por su propio autor como obsoleto y no apto para uso productivo. Se trata de `divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx`, una conversión a MLX en 4 bits del modelo `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`. Según la model card, ese modelo base parte de Qwen3-Coder-Next en configuración 80B con MoE de 3B activos (A3B), con razonamiento de Claude Opus 4.6 destilado y posteriormente "abliterado" para eliminar rechazos.

La relevancia de esta ficha es documental: el autor lo publica como ejemplo de precaución tras comprobar que el modelo falla en tareas de código, tanto one-shot como agénticas. En sus pruebas comparativas frente a Qwen3-Coder-30B, el modelo no termina las tareas (agota el presupuesto de tokens dentro de bloques de etiquetas think sin cerrar) y no utiliza herramientas en modo agéntico. El repositorio ocupa 44,9 GB y acumula 393 descargas.

La recomendación explícita del autor es no descargarlo y utilizar un coder estándar, como Qwen3-Coder-30B-A3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según la model card: Qwen3-Coder-Next, A3B) |
| Parametros totales | 80B (según la model card; recuento sin verificar) |
| Parametros activos | 3B (configuración A3B indicada en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (cuantización 4-bit) |

## Arquitectura y entrenamiento
Según la model card, el modelo parte de Qwen3-Coder-Next en un tamaño de 80B totales con 3B parámetros activos por token (MoE disperso). Sobre esa base se ha aplicado un proceso de destilación de razonamiento del modelo Claude Opus 4.6, seguido de una técnica de "abliteration" orientada a eliminar los mecanismos de rechazo del modelo. La conversión final a MLX en 4 bits la realizó el usuario `divinetribe` para ejecución local en Apple Silicon.

No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá de las mencionadas. La model card incide en que la combinación de razonamiento destilado con un modelo coder produce un comportamiento deficiente: el modelo no converge, sobre-genera en tareas one-shot y no ejecuta llamadas a herramientas en entornos agénticos.

## Capacidades
- Generación de texto y de código, con evidencia de fallos generalizados en tareas reales según las pruebas del autor.
- Razonamiento extendido mediante etiquetas think, con tendencia a no cerrarlas y agotar el límite de tokens.
- Tool calling / function calling: la model card indica que en pruebas agénticas el modelo llamó a cero herramientas.
- Capacidades multilingües: no disponible.
- Capacidad de "abliteration" para reducir rechazos, heredada del modelo base.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso
El autor desaconseja explícitamente el uso de este modelo en producción o en cualquier escenario real. Los casos de uso que se describen son únicamente de referencia negativa o documental:

- Reproducción de fallos de destilación de razonamiento: sirve para estudiar cómo un modelo puede quedar atrapado en bloques de etiquetas think sin cerrar y agotar el presupuesto de tokens, útil para investigadores interesados en fallos de convergencia.
- Documentación de malas prácticas de conversión: el repositorio se comparte como advertencia sobre la conversión de modelos por reputación sin benchmarking previo, de modo que otros desarrolladores puedan evitarlo.
- Estudio de abliteration: interesados en el efecto de eliminar los mecanismos de rechazo en modelos de código pueden comparar el comportamiento frente al modelo base sin abliterar.
- Evaluación de infraestructura MLX: aunque el modelo es deficiente, sigue siendo un objeto de prueba de carga en Apple Silicon para medir tiempos de carga de un repositorio de 44,9 GB en 4 bits.
- Banco de pruebas de evaluación de agentes: puede utilizarse como caso negativo en pipelines que midan si un agente es capaz o no de invocar herramientas, para validar que el evaluador detecta correctamente el fallo de cero llamadas a herramientas.
- Referencia histórica del ecosistema: la página conserva el registro de un modelo de junio de 2026 útil para trazabilidad de conversiones de la familia Qwen3-Coder.

## Benchmarks y rendimiento
Las pruebas publicadas por el autor comparan este modelo con Qwen3-Coder-30B en Apple Silicon (MLX) con los mismos prompts:

| Tarea | Qwen3-Coder-30B | Este modelo (80B con razonamiento) |
|---|---|---|
| Juego de Asteroids (HTML en un disparo) | Juego funcional | No produjo el juego; emitió un monólogo de planificación |
| Juego de Snake | Completado en 14 s | Completado, pero 8 veces más lento y con unas 7 veces más tokens |
| Calculadora | Limpio y completo | Bloque de 56 KB que agotó el límite de tokens sin terminar |
| Reloj analógico | Funcional | Bloque de 56 KB que agotó el límite de tokens sin terminar |
| Parser de expresiones complejo (18 pruebas ocultas sin `eval()`) | 16/18 | 0/18; no generó código, solo un bloque de etiquetas think sin cerrar |
| Tarea agéntica (escribir código, ejecutarlo, corregir hasta pasar pruebas con herramientas) | Completada | Cero llamadas a herramientas, cero ficheros escritos; respondió "DONE" |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 44,9 GB en cuantización MLX de 4 bits; almacenamiento libre suficiente para la descarga y la carga en memoria.
- VRAM y memoria unificada: no disponible de forma oficial; el formato MLX está orientado a Apple Silicon con memoria unificada, y el tamaño de pesos de 44,9 GB implica que supera la capacidad de cualquier Mac con menos de 64 GB de memoria unificada para cargarlo completo.
- GPU recomendadas: no disponible. La model card únicamente documenta ejecución en Apple Silicon mediante MLX.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; por tamaño de repositorio (44,9 GB) no cabría en GPUs de consumo con menos de 48 GB de VRAM sin cuantización adicional, y el formato MLX no está orientado a GPU convencionales.
- Opciones de despliegue: MLX (infraestructura del autor, `claude-code-local` con servidor compatible con la API de Anthropic para Apple Silicon). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La única referencia es que en la prueba de Snake resultó 8 veces más lento que Qwen3-Coder-30B y consumió unas 7 veces más tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en pruebas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx) | 80B totales / 3B activos | no disponible | Fallo generalizado en tareas one-shot y agénticas | apache-2.0 | Hugging Face (deprecated) |
| Qwen3-Coder-30B (referencia en las pruebas) | 30B | no disponible | Mejor en velocidad, tasa de finalización y prueba de razonamiento (16/18 frente a 0/18) | no disponible | no disponible |
| Qwen3-Coder-30B-A3B-Instruct (recomendado por el autor) | 30B totales / 3B activos | no disponible | Recomendado explícitamente por el autor como sustituto | no disponible | no disponible |
| `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated` (modelo base sin conversión MLX) | 80B totales / 3B activos | no disponible | No se reportan pruebas específicas en la información disponible | no disponible | Hugging Face |

La única comparación con datos numéricos es la de las pruebas del autor frente a Qwen3-Coder-30B. No hay datos de benchmarks estándar para ninguna de las alternativas.

## Limitaciones y advertencias
- Estado obsoleto: el autor etiqueta el repositorio con `deprecated`, `do-not-use` y `cautionary-tale`, y pide explícitamente no utilizarlo.
- Fallo de convergencia: el modelo tiende a no cerrar los bloques de etiquetas think y a agotar el presupuesto de tokens sin producir respuesta, incluso en tareas sencillas como una calculadora.
- Tareas agénticas rotas: no invoca herramientas ni escribe ficheros, y responde con declaraciones de finalización sin haber ejecutado el trabajo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: alto, derivado de la tendencia a narrar acciones sin ejecutarlas y a declarar tareas completadas sin evidencia.
- Limitaciones de idioma: no disponible (idiomas no declarados).
- Limitaciones de contexto: no disponible.
- Licencia: apache-2.0 según los metadatos del repositorio; el autor recomienda no usar el modelo en ningún escenario, pese a la licencia permisiva.
- Caveat de producción: no apto para producción ni para evaluación seria; el repositorio se mantiene únicamente como registro documental.
- Recuento de parámetros sin verificar: las cifras de 80B y 3B activos proceden de la model card y no están confirmadas de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Modelo base: `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated` (referenciado en la model card; no se incluye URL directa en la información proporcionada)
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Repositorios del autor: https://github.com/nicedreamzapp
- Perfil en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard local de agentes (Agent-12): https://nicedreamzapp.github.io/agent12/
- Patrocinio del autor: https://github.com/sponsors/nicedreamzapp
- Trabajo y contacto del autor: https://nicedreamzwholesale.com/software/
