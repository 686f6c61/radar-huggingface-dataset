# dendriteholdings/Ingot-VII-35B

## Resumen

Ingot-VII-35B es un checkpoint cuantizado en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicado por dendriteholdings como espejo público del modelo ganador de una ronda de la subnet Ingot de Bittensor. En Ingot, los mineros cuantizan un modelo profesor fijo y el validador corona la copia cuya distribución de tokens se mantiene más cerca del profesor en BF16; el minero responsable de esta entrega es la hotkey `5FnpdNBzn5nWm6QTR2wWTnVhKncbSoiHdXj2vsM1oyzcCwn8` (uid 22).

El interés inmediato no está en la arquitectura (heredada del Qwen4-35B-A3B) sino en el método de selección: el autor reporta una divergencia KL(profesor ‖ modelo) de 0,09930 frente a 0,10836 del rey anterior en la misma evaluación, lo que permite cuantificar la fidelidad de la distilación en lugar de confiar en evaluaciones subjetivas o en elbenchmark convencional del modelo base.

El repositorio pesa 17,8 GB (aproximadamente el equivalente a Q2) para 55.518.065.792 parámetros declarados en los metadatos del Hub. La licencia y los idiomas no están disponibles en la información proporcionada, y el requisito de ejecución no es llama.cpp estándar sino un fork concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con capa de expertos (MoE) heredada de Qwen/Qwen4-35B-A3B (el nombre del base implica MoE con ~3B activos) |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B |
| Parámetros activos | No disponible (el base se denomina "A3B", lo que sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF, tamaño de repo 17,8 GB, comparable a Q2; el cuantizador exacto y los tipos por tensor no se detallan |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (layout y tokenizer de `dendriteholdings/Ingot-genesis-35B-10GB`) |

## Arquitectura y entrenamiento

El modelo hereda arquitectura, tokenizador y layout GGUF de `dendriteholdings/Ingot-genesis-35B-10GB`, que a su vez es una cuantización de Qwen/Qwen4-35B-A3B. Los pesos son literalmente el envío del minero, byte a byte; no hay repackaging ni reelaboración por parte de dendriteholdings.

No hay información en la model card sobre número de tokens, composición del dataset, técnicas de RLHF/DPO ni innovaciones arquitectónicas propias. Lo que sí se documenta es el proceso de selección: Ingot evalúa la divergencia KL(profesor ‖ modelo) por token de respuesta frente al profesor en BF16 sobre las mismas respuestas, ponderando los dominios según su peso en las muestras. En la evaluación ganadora, el modelo obtiene 0,09930 frente a 0,10836 del rey anterior, lo que constituye una medida directa de fidelidad de la cuantización a la distribucción original. Es un protocolo de destilación/compresión orientado a preservar el comportamiento del profesor, no a mejorar sus capacidades.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatible con endpoints estándar (etiqueta `endpoints_compatible`).
- Tool calling y razonamiento multi-turno: no documentados explícitamente en la ficha, aunque la herencia del modelo base Qwen4-35B-A3B hace probable que estén presentes, sin confirmación en la información proporcinada.
- Procesado de imágenes: opcional y no evaluado. La model card indica que el fichero es un modelo de texto y que para entrada de imágenes hay que añadir un vision tower de `dendriteholdings/Ingot-genesis-35B-Q2` como mmproj (variantes Q8_0 y BF16). El autor advierte que el projector se fabricó para `genesis`, no para los pesos de este modelo, y que Ingot solo puntúa el módulo de texto, por lo que la calidad con imágenes no está probada.
- Decodificación especulativa: compatible con `--spec-type ngram-mod` en el fork usado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre cuantización y compresión: el modelo ofrece una métrica reproducible de fidelidad (KL frente al profesor BF16) que resulta útil para comparar métodos de cuantización y elegir cuantizaciones por dominio.
- Evaluación de subredes de Bittensor: sirve como referencia concreta de qué entregó el ganador de una ronda de Ingot y con qué métrica se seleccionó, para quien quiera analizar la dinámica del subnet o entrenar mineros propios.
- Despliegue en servidores con hardware limitado: al ser un GGUF de 17,8 GB, cabe en GPUs de 24 GB con la cuantización adecuada y se sirve con el fork de llama.cpp indicado (`llama-server -ngl 99 -fa on --jinja --spec-type ngram-mod`).
- Punto de partida para fine-tuning o re-cuantización posterior: al ser una cuantización fiel del profesor, puede reusarse como base en pipelines de destilación o para derivar otras cuantizaciones manteniendo la fidelidad medida.
- Chat conversacional con contexto largo: si el modelo base Qwen4-35B-A3B admite ventanas extensas, esta copia cuantizada es una opción viable para despliegues con VRAM limitada, aunque la longitud de contexto efectiva no está documentada.
- Inferencia con aceleración especulativa: permite integrar decodificación especulativa `ngram-mod` en despliegues self-hosted con llama.cpp, útil en aplicaciones interactivas donde el throughput importa.
- Despliegues multimodales experimentales: añadiendo el mmproj de `Ingot-genesis-35B-Q2` se puede probar entrada de imágenes, siempre con la advertencia del autor de que la calidad visual no está verificada.

## Benchmarks y rendimiento

| Métrica | Ingot-VII-35B | Rey anterior en la misma evaluación |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta (ponderado por dominio) | 0,09930 | 0,10836 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la divergencia KL frente al profesor, tal como se detalla arriba.

## Requisitos de hardware

- VRAM para inferencia: el repo pesa 17,8 GB, así que el modelo completo en memoria necesita en torno a esa cifra más KV cache y overhead del motor; con cuantización Q2 el mínimo práctico ronda los 20–24 GB.
- GPU recomendadas: A100 40/80 GB, H100, H200; RTX 4090 (24 GB) si cabe con KV cache corta y contexto reducido; L40S o A6000 (48 GB) con margen holgado.
- En GPU consumer: sí caben en RTX 4090/L40S con contexto moderado; no cabe en GPU de 16 GB salvo con cuantizaciones agresivas no documentadas.
- Despliegue: el modelo NO arranca con llama.cpp estándar. Requiere el fork de Dendrite de llama.cpp de PrismML, al commit `40e2018`:

```
git clone https://github.com/DendriteLabs/llama.cpp && cd llama.cpp && git checkout 40e2018879d328e41cb0695ecaa862755172612c
cmake -B build -DGGML_CUDA=ON && cmake --build build -j
build/bin/llama-server -m Ingot-VII-35B.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod
```

- Para imágenes, añadir `--mmproj Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf` (o BF16) del repo `dendriteholdings/Ingot-genesis-35B-Q2`.
- Latencia y throughput: no disponibles. La opción `-ngl 99` carga todas las capas en GPU y `--spec-type ngram-mod` activa decodificación especulativa.
- Opciones alternativas (vLLM, Ollama, TGI): no compatibles según la documentación del repo, ya que los pesos son GGUF y dependen de un fork que no está empaquetado con esos motores.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Métrica clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VII-35B | 55.518.065.792 (metadatos) / 35B (nombre) | No disponible | KL 0,09930 frente a profesor Qwen4-35B-A3B | No disponible | HF, requiere fork de llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B (según nombre) | No disponible | No disponible | No disponible | HF |
| dendriteholdings/Ingot-genesis-35B-10GB | ~35B (según nombre) | No disponible | No disponible | No disponible | HF, mismo formato GGUF |
| dendriteholdings/Ingot-genesis-35B-Q2 | ~35B (según nombre) | No disponible | No disponible | No disponible | HF, incluye mmproj |

No hay comparativas adicionales publicadas con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede garantizar el uso comercial. Antes de producción hay que contactar con dendriteholdings o consultar la licencia del modelo base Qwen.
- No funciona con llama.cpp estándar: depende de un commit concreto del fork de Dendrite; una actualización del motor puede romper la compatibilidad.
- La cuantización es una compresión del profesor: no mejora sus capacidades y puede degradar tareas que el profesor resolvía; la métrica KL reportada es global por dominio y no detalla el comportamiento por tarea.
- Calidad con imágenes sin verificar: el vision projector se hizo para `genesis`, no para los pesos de este modelo; el autor lo advierte explícitamente.
- Idiomas no documentados: no se puede asumir buen rendimiento multilingüe sin evaluación.
- Riesgo de alucinación: inherente a cualquier LLM; no hay datos de tasas específicas para este checkpoint.
- Sesgos: no hay información sobre sesgos de entrenamiento del modelo base ni de la cuantización.
- Longitud de contexto no declarada: no se puede dimensionar la ventana sin consultar la configuración del modelo base.
- Proceso de selección: la puntuación proviene de una sola evaluación de Ingot (la ronda ganadora); no hay validación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VII-35B
- Fork de llama.cpp usado (commit): https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Repositorio del fork: https://github.com/DendriteLabs/llama.cpp
- Modelo de referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-10GB
- Repo del vision projector: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- mmproj Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- mmproj BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Minero (hotkey): `5FnpdNBzn5nWm6QTR2wWTnVhKncbSoiHdXj2vsM1oyzcCwn8` (uid 22), envío `7a01277b-b6a7-4a5e-946d-c3e8eea65809`
