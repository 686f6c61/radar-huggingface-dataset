# BuboAI/minicpm5-2b-lora-cs-v3

## Resumen

`BuboAI/minicpm5-2b-lora-cs-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI sobre el modelo base `openbmb/MiniCPM5-2B`. No es un modelo completo, sino un adaptador de rango 32 (`r=32`, `scale=1.0000`, `use_rslora=False`) de 100,5 MB y 588 tensores distribuidos en 42 capas, entrenado sobre el conjunto `BuboAI/bubo-vlm-sft-v3`. El repositorio pesa 3,3 GB porque incluye el modelo base y los artefactos derivados.

El adaptador está orientado a tres capacidades concretas: tool calling con esquemas JSON de estilo OpenAI, integración con Home Assistant (`hyb5`), citas de recuperación aumentada etiquetadas como `# KNOWLEDGE` y respuestas breves para modo voz. Además, el autor declara fluidez nativa en checo (`cs`) e inglés (`en`), lo que explica el sufijo `-cs-` del identificador.

Su relevancia radica en el formato de despliegue: es un adaptador intercambiable en tiempo de ejecución compatible con `mlx-swift-lm` (`LoRAContainer`), con `BuboCoreMLRunner` mediante `lora_pack` sobre IOSurface del Neural Engine de Apple, y con PEFT de Hugging Face en la subcarpeta `lora_adapter/`. Esto permite ajustar un modelo de 2B en Apple Silicon sin duplicar pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer (modelo base `openbmb/MiniCPM5-2B`); rango 32, `scale=1.0000`, `use_rslora=False`, 588 tensores en 42 capas |
| Parametros totales | No disponible para el adaptador; el modelo base es de 2B (aproximadamente 2.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se publica en FP16 |
| Idiomas soportados | Checo (`cs`) e ingles (`en`), segun las etiquetas del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` para el adaptador (`adapters.safetensors` + `adapter_config.json`), subcarpeta `lora_adapter/` para PEFT y paquete `lora_pack` para CoreML ANE |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y factor de escala 1,0 aplicado sobre el modelo base `openbmb/MiniCPM5-2B`, sin RSLoRA. Se compone de 588 tensores repartidos en 42 capas y ocupa 100,5 MB en FP16. El ajuste fino se realizó sobre el conjunto `BuboAI/bubo-vlm-sft-v3`, que el autor describe como orientado a tool calling con esquemas JSON de OpenAI, integración con Home Assistant (`hyb5`), citas de RAG bajo la etiqueta `# KNOWLEDGE`, concisión para modo voz y fluidez bilingüe en checo e inglés.

El autor reporta métricas de entrenamiento y estabilidad del adaptador: mejor pérdida de evaluación de 1,0864 en el paso 500, 8 de 8 sondas superadas en la evaluación posterior al entrenamiento y un análisis SVD clasificado como `HEALTHY_MULTI_SUBSPACE` con rango efectivo de 20,84 sobre 32, top-1 del 19,8 % y norma Frobenius de la actualización de pesos (`||dW||_F`) de 0,9733. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO sobre el modelo base.

## Capacidades

- Generación de texto en checo e inglés sobre el modelo base MiniCPM5-2B.
- Tool calling con esquemas JSON de estilo OpenAI, según la descripción del dataset de ajuste.
- Integración con Home Assistant mediante el formato `hyb5` documentado por el autor.
- Citas de recuperación aumentada mediante la etiqueta `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Adaptación como adaptador LoRA intercambiable en tiempo de ejecución sobre `mlx-swift-lm` (`LoRAContainer`).
- Ejecución en el Neural Engine de Apple mediante `BuboCoreMLRunner` con `lora_pack` sobre IOSurface.
- Compatibilidad con PEFT de Hugging Face a través de la subcarpeta `lora_adapter/`.
- No se documentan capacidades de razonamiento multi-paso, matemáticas avanzadas, visión o audio para este adaptador; las etiquetas mencionan `bubo-vlm-sft-v3` como dataset, pero no se confirma visión en el modelo final.

## Casos de uso

- Asistentes de hogar conectado: el adaptador se ha ajustado para Home Assistant con el formato `hyb5`, por lo que puede invocarse desde un asistente local en Apple Silicon para traducir peticiones en lenguaje natural a acciones sobre entidades domóticas.
- Agentes con herramientas en local: el ajuste en tool calling con esquemas JSON de OpenAI permite construir agentes que llamen a APIs externas desde una aplicación macOS o iOS mediante `mlx-swift-lm`, manteniendo los pesos en el dispositivo.
- Asistentes de voz breves: el ajuste en concisión para modo voz reduce la longitud de las respuestas, útil en interfaces conversacionales donde el tiempo de síntesis de texto a voz es crítico.
- Búsqueda aumentada con trazabilidad: la convención `# KNOWLEDGE` permite marcar los fragmentos que provienen de un contexto RAG, de modo que la interfaz pueda mostrar la fuente citada al usuario.
- Atención bilingüe checo-inglés en aplicación nativa: el adaptador está entrenado para ambos idiomas, adecuado para productos desplegados en la República Checa o centros de soporte bilingües.
- Prototipado rápido de ajustes sobre 2B: al ser un LoRA de 100,5 MB y rango 32, permite iterar sobre nuevos dominios sin redistribuir el modelo base, cargando y descargando el adaptador en tiempo de ejecución.
- Ejecución en el Neural Engine de equipos Apple: mediante `BuboCoreMLRunner` y `lora_pack`, la inferencia se delega a la ANE, útil en aplicaciones de escritorio con restricciones de batería y sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta métricas internas de entrenamiento: pérdida de evaluación mínima de 1,0864 en el paso 500, 8 de 8 sondas superadas en la evaluación posterior al entrenamiento y rango efectivo SVD de 20,84 sobre 32.

## Requisitos de hardware

- El adaptador en FP16 ocupa 100,5 MB, pero la inferencia requiere cargar el modelo base de 2B, por lo que la memoria necesaria la determina el modelo base.
- GPU o unidad de cómputo recomendada: Apple Silicon con Neural Engine, ya que los runtimes documentados son `mlx-swift-lm` y `BuboCoreMLRunner` (`lora_pack` en IOSurface de la ANE).
- En Apple Silicon con memoria unificada, un modelo de 2B en FP16 se sitúa en el orden de 4 a 5 GB de memoria considerando pesos y estado de clave-valor; no se especifica la longitud de contexto, por lo que el consumo de la KV cache no se puede calcular con precisión.
- No se documenta compatibilidad con GPU NVIDIA ni con despliegues en servidores CUDA; no hay datos de vLLM, TGI, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `BuboAI/minicpm5-2b-lora-cs-v3` | Adaptador LoRA r=32 (100,5 MB) sobre base de 2B | No disponible | safetensors, MLX, CoreML | Apache 2.0 | Ajuste bilingüe checo-inglés con tool calling, Home Assistant y citas RAG |
| `openbmb/MiniCPM5-2B` | 2B | No disponible en la informacion proporcionada | safetensors | No disponible en la informacion proporcionada | Modelo base sobre el que se aplica el adaptador; sin las capacidades específicas de ajuste |
| Otros adaptadores LoRA sobre MiniCPM5-2B | Variable | No disponible | safetensors | Variable | No disponible en la informacion proporcionada |

No se dispone de información suficiente para comparar el rendimiento del adaptador frente a alternativas de la misma categoría, ya que no hay resultados de benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base `openbmb/MiniCPM5-2B` y un runtime compatible (MLX, CoreML o PEFT). Cargarlo aislado en un servidor estándar de transformers no produce inferencia válida.
- Solo se documentan dos idiomas, checo e inglés; no hay capacidades multilingües más amplias verificadas.
- No se especifican los datos de entrenamiento ni el volumen de tokens, por lo que no se puede evaluar el riesgo de contaminación o sobreajuste más allá de la métrica de pérdida reportada.
- El autor declara 8 de 8 sondas superadas en la evaluación posterior al entrenamiento, un conjunto reducido que no constituye una validación robusta.
- No hay longitud de contexto documentada, lo que impide dimensionar despliegues con ventanas de contexto largas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el modelo base y sobre el dataset de ajuste debe verificarse antes de producción.
- El repositorio tiene 0 descargas y solo 1 like en el momento de la consulta, sin evidencia pública de uso en producción.
- Los tags mencionan `coreml` y `apple-silicon`, pero no hay documentación de requisitos de versión del sistema ni de compatibilidad con hardware Apple concreto.
- Para un adaptador LoRA debe respetarse el ajuste de `scale` (1,0000) y el rango (32); cargarlo con otros valores altera el comportamiento del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BuboAI/minicpm5-2b-lora-cs-v3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de ajuste citado (`BuboAI/bubo-vlm-sft-v3`): no se ha proporcionado la URL en la informacion disponible.
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada.
