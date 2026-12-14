# CKL/agent-armageddon-t2-sft-ckpts

## Resumen

`CKL/agent-armageddon-t2-sft-ckpts` es una colección de checkpoints de investigación publicados por el usuario CKL, correspondientes a la etapa `T2_sft` de un linaje de modelos pequeños orientado a la competición Halo. El modelo parte de `mistralai/Ministral-3-3B-Base-2512` (revisión `6f9c4b12a95b139af68670a6713616b757923735`) y se entrena mediante una receta que combina imitación de movimientos de profesores (SFT) y autoaprendizaje con GRPO ambiental sobre un juego de artillería por turnos llamado Crater.

El objetivo declarado no es un modelo de propósito general, sino un artefacto de investigación: cada carpeta `ckpt/step-NNNN/` contiene un paso de optimizador guardado, y el autor indica explícitamente que la carpeta con el step más alto corresponde al modelo SFT final. No se publican estados del optimizador, logs, datos ni ítems de evaluación, por lo que la reproducibilidad es limitada.

Por su naturaleza (checkpoints de investigación sobre una base de 3B, repositorio de 69,3 GB y cero descargas), la ficha debe leerse como una evaluación de un artefacto experimental, no de un modelo listo para producción. La relevancia actual es acotada: sirve para estudiar recetas de SFT + GRPO sobre juegos y para inspeccionar checkpoints intermedios de un entrenamiento de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base 2512); detalles internos no disponibles |
| Parámetros totales | 3B (según el nombre del modelo base); recuento exacto no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Ministral-3-3B-Base-2512`, un transformer decoder-only de aproximadamente 3.000 millones de parámetros. El autor no documenta en la model card detalles internos (número de capas, dimensión oculta, cabezas de atención ni longitud de contexto), por lo que esos datos deben consultarse en la model card del modelo base.

El entrenamiento sigue una receta por etapas sobre el juego Crater (artillería por turnos) con un prompt de completación simple. La etapa `T2_sft` imita movimientos de profesores; las etapas de autoaprendizaje usan GRPO ambiental de Halo con una recompensa de payoff; y existe una etapa de control entrenada contra una recompensa aleatoria. El repositorio contiene únicamente pesos por paso de optimizador, con un `MANIFEST.json` que lista cada archivo con tamaño, sha256 y el padre correspondiente. No se publican datos, logs ni ítems de evaluación, lo que impide auditar la composición del dataset o el número de tokens vistos.

## Capacidades

- Generación de texto por completación: el prompt de entrenamiento es de completación simple, orientado a producir movimientos en el juego Crater.
- Toma de decisiones secuencial en un entorno de juego por turnos (artillería), incluyendo selección de acciones bajo una recompensa de payoff.
- Aprendizaje por imitación de profesores (SFT) y por refuerzo con GRPO ambiental, según la receta declarada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso fuera del bucle de juego.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo sobre juegos: usar los checkpoints intermedios para estudiar la evolución de la política a lo largo de los pasos de optimizador en Crater, comparando etapas SFT frente a etapas GRPO.
- Estudio de recetas SFT + GRPO: replicar o contrastar la receta declarada (imitación de profesores seguida de GRPO ambiental con recompensa de payoff) sobre una base de 3B y medir el efecto de cada etapa.
- Análisis de checkpoints intermedios: inspeccionar diferencias de pesos entre `ckpt/step-NNNN/` usando el `MANIFEST.json` (sha256 por archivo) para trazar la dinámica de entrenamiento.
- Control experimental con recompensa aleatoria: utilizar la etapa de control como línea base para aislar el efecto de la señal de recompensa frente al entrenamiento con payoff real.
- Punto de partida para fine-tuning específico de dominio: al ser un checkpoint SFT sobre una base de 3B con licencia Apache 2.0, puede servir como inicialización para tareas de completación acotadas, siempre con validación propia.
- Docencia y divulgación: ilustrar el ciclo completo de un entrenamiento de agentes (SFT, self-play, GRPO, control) con artefactos reales y verificables por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para una base de 3B en fp16 se estiman del orden de 6-7 GB de pesos, y en cuantización de 4 bits del orden de 2-3 GB, pero son estimaciones generales no verificadas para este checkpoint.
- GPU recomendadas: no disponibles; por tamaño, una GPU con 16 GB o más permitiría fp16 con margen para contexto.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB en cuantización, aunque no se documenta ningún formato cuantizado publicado.
- Opciones de despliegue: no documentadas; al publicarse solo safetensors, requeriría conversión a GGUF para llama.cpp/Ollama o carga directa en vLLM/TGI, sin garantías de compatibilidad con la arquitectura exacta del base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CKL/agent-armageddon-t2-sft-ckpts | 3B (base) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de 3B de propósito general | ~3B | variable | benchmarks públicos habituales | variable | amplia disponibilidad |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Checkpoints de investigación: el autor indica explícitamente que no están ajustados para uso general.
- Sin datos de entrenamiento, logs ni ítems de evaluación publicados, lo que impide auditar sesgos, calidad o comportamiento.
- Riesgo de alucinación no evaluado; el prompt de completación simple puede producir salidas no alineadas fuera del dominio del juego.
- Idiomas soportados no declarados; el comportamiento multilingüe es desconocido.
- Longitud de contexto no documentada; no debe asumirse la del modelo base sin verificarla.
- Solo se publican pesos en safetensors; no hay cuantizaciones oficiales ni pipeline declarado, lo que complica el despliegue directo.
- Licencia Apache 2.0 heredada del base, pero la ausencia de evaluación impide garantizar idoneidad para uso comercial en producción.
- Repositorio de 69,3 GB con múltiples checkpoints; conviene verificar el `MANIFEST.json` (sha256) antes de usar cualquier archivo.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/agent-armageddon-t2-sft-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Revisión del base citada: `6f9c4b12a95b139af68670a6713616b757923735`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
