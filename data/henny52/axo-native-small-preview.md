# henny52/axo-native-small-preview

## Resumen

axo-native-small (preview) es un modelo de clasificación de texto para moderación de contenido en chats, desarrollado por henny52. Con 11,3 millones de parámetros y una ventana de contexto de solo 64 tokens, está diseñado para evaluar mensajes individuales y devolver una decisión estructurada en JSON: una puntuación de toxicidad, una acción (`allow` / `flag` / `block`), categorías de daño y la traza intermedia de cuatro pasos de razonamiento (disparador, objetivo, contexto y veredicto).

Su interés práctico reside en el rendimiento por mensaje: alrededor de 7 ms en 4 hilos de CPU y unos 3 ms cuando se procesa en lote, lo que permite integrarlo en pipelines de moderación de alto volumen sin GPU. El foco principal es el chat en alemán (gaming, comunidades, secciones de comentarios), con soporte adicional para inglés, español, francés, portugués y ruso.

La versión actual es una media uniforme de tres checkpoints (v6, su ejecución de control y la semilla 7), empaquetada como `soupC3`. Arquitectura, recuento de parámetros, tokenizador y umbrales de decisión se mantienen sin cambios respecto a v6. Se distribuye bajo licencia Apache-2.0 en safetensors y ONNX, e incluye su propio código de inferencia en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 6 capas con RoPE, SwiGLU y RMSNorm; cuatro pasos de razonamiento (trigger → target → context → verdict) y cabezas de salida múltiples |
| Parametros totales | 11.330.086 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | de, en, es, fr, pt, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo sigue un diseño propio y compacto: un tokenizador con vocabulario subword de 8.192 entradas (que antes de tokenizar pliega caracteres visualmente similares para resistir ofuscación), un encoder de 6 capas con RoPE, SwiGLU y RMSNorm, y una etapa de razonamiento en cuatro pasos encadenados que alimenta varias cabezas de salida. Las cabezas producen logits para toxicidad, severidad, categorías, idioma, disparador, objetivo y contexto, además de `step_toxic_logits` y `step_attention` para la traza de razonamiento. La puntuación de toxicidad se obtiene como `softmax(toxic_logits)[:, 1]`.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí documenta el proceso de selección de pesos: los checkpoints actuales son la media uniforme de v6, su ejecución de control y la semilla 7, seleccionados a partir de los resultados de benchmark, lo que introduce sesgo de selección en las métricas internas reportadas.

## Capacidades

- Clasificación de toxicidad binaria con puntuación continua y decisión de acción en tres niveles (`allow`, `flag`, `block`).
- Clasificación multietiqueta en cinco categorías: `insult`, `hate`, `threat`, `self_harm` y `sexual`.
- Asignación de severidad en cuatro grados: 0 none, 1 mild, 2 clear, 3 severe.
- Detección de idioma entre de, en, es, fr, pt y ru.
- Traza de razonamiento estructurada con tres ejes: disparador (`none`, `profanity`, `insult_word`, `slur`, `threat_word`, `self_harm_word`, `sexual_word`, `obfuscated`), objetivo (`nobody`, `self`, `game_object`, `individual`, `protected_group`) y contexto (`neutral`, `gaming_banter`, `quote_or_report`, `sarcasm`, `fiction_or_hypothetical`, `direct_attack`).
- Salida JSON lista para consumo programático, con opción `explain=False` para puntuación en lote sin traza.
- Tres presets de umbral (`light`, `medium`, `strict`) que ajustan los cortes de `flag` y `block`.
- Manejo de ofuscación mediante plegado de caracteres visualmente similares antes de la tokenización.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Moderación de chat en comunidades de gaming en alemán: el modelo está entrenado específicamente para distinguir bromas entre jugadores, citas y reportes de insultos implícitos, por lo que puede aplicarse en tiempo real sobre cada mensaje con latencia de milisegundos en CPU.
- Filtrado previo en secciones de comentarios de medios: con 7 ms por mensaje en 4 hilos, un único servidor de CPU puede procesar cientos de mensajes por segundo y derivar solo los casos dudosos a revisión humana.
- Enrutamiento a revisión humana de mensajes de autolesión: la regla `self_harm: true` fuerza `block` a partir de una puntuación de 0,35, lo que permite separar estos mensajes y dirigirlos a un equipo especializado.
- Detección de discurso de odio contra grupos protegidos: la categoría `hate` y el objetivo `protected_group` permiten etiquetar mensajes para políticas de cumplimiento o para alimentar paneles de analítica de moderación.
- Moderación multilingüe en plataformas con audiencia europea: al cubrir de, en, es, fr, pt y ru, un mismo modelo puede servir varias comunidades sin desplegar clasificadores separados por idioma.
- Integración en pipelines existentes vía ONNX: al exponer logits crudos de todas las cabezas, permite implementar lógica de decisión propia (por ejemplo, umbrales distintos por categoría) sin depender del wrapper de Python.
- Análisis de contexto conversacional en revisión de apelaciones: la traza `thinking` documenta por qué se tomó una decisión (disparador, objetivo y contexto detectados), lo que facilita justificar bloqueos ante usuarios o auditores.

## Benchmarks y rendimiento

| Evaluación | Resultado | Regla de decisión |
|---|---:|---|
| Suites internas, excluyendo ChatMod (10.587 casos) | 83,36 % de accuracy | score >= 0,35 |
| ChatMod Bench (600 casos) | 75,33 % de accuracy | acción media por defecto |
| ChatMod Bench | 0,751 de macro-F1 | acción media por defecto |

Los checkpoints se seleccionaron usando estos resultados de benchmark, por lo que el resultado interno está sujeto a sesgo de selección y no constituye una estimación independiente sobre datos retenidos. ChatMod Bench contiene 600 mensajes en alemán e inglés, la mitad tóxicos, y cada modelo se ejecuta con su propia regla de decisión por defecto. Según la model card, el modelo es fuerte en casos propios de chat (bromas de juego, citas, reportes a moderadores e insultos implícitos) y débil en negación ("you are not stupid"), crítica dura pero justa y contradescurso sobre grupos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11,3 M de parámetros); el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer sirve para acelerar el procesamiento en lote.
- Cabe holgadamente en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: el paquete `axo_native` incluido en el repositorio (depende solo de `torch`, `numpy` y `safetensors`), o el grafo ONNX `model.onnx` con el tokenizador `AxoNativeTokenizer` (Python puro con numpy).
- Latencia y throughput: aproximadamente 7 ms por mensaje en 4 hilos de CPU y alrededor de 3 ms por mensaje en lote, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---:|---|---|---|
| axo-native-small (preview) | 11,3 M | 64 tokens | Moderación de chat multilingüe con salida JSON y traza de razonamiento | Apache-2.0 |
| Modelos de toxicidad basados en BERT pequeños | no disponible | no disponible | Clasificación binaria o multietiqueta de toxicidad | variable |
| APIs de moderación comerciales | no disponible | no disponible | Moderación gestionada con categorías propias | propietaria |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos comparables que permitan una comparación numérica directa.

## Limitaciones y advertencias

- Es una versión preview: el formato de salida y el conjunto de etiquetas pueden cambiar antes de la versión 1.0.
- Ventana de contexto de solo 64 tokens, insuficiente para mensajes largos o conversaciones multi-turno.
- Debilidades documentadas en negación, crítica dura pero justa y contradescurso sobre grupos, con riesgo de falsos positivos en esos casos.
- Las métricas internas están sujetas a sesgo de selección porque los checkpoints se eligieron con esos mismos benchmarks; no son estimaciones independientes.
- El modelo no es una herramienta de detección de crisis: la regla de autolesión solo enruta mensajes a revisión humana.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en contextos ambiguos como sarcasmo o ficción.
- Sesgos conocidos: no se documentan análisis de sesgo por grupo demográfico o dialecto en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantías del autor sobre el rendimiento en dominios distintos del chat alemán.
- La cobertura de idiomas distintos del alemán es secundaria y no se detalla su rendimiento por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henny52/axo-native-small-preview
- Dataset ChatMod Bench: https://huggingface.co/datasets/henny52/chatmod-bench
- Resultados legibles por máquina y procedencia de checkpoints: `eval/results.json` dentro del repositorio del modelo
