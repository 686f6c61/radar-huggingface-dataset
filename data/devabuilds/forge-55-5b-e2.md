# devabuilds/forge-55.5B-E2

## Resumen

Decision Forge 55.5B E2 es un checkpoint de investigación publicado por el usuario devabuilds en Hugging Face, diseñado para tareas de toma de decisiones sobre texto (clasificación de opciones y preguntas de tipo test). No es un modelo base entrenado desde cero: se trata de un adaptador LoRA de rango 32 aplicado sobre el modelo Qwen/Qwen4-35B-A3B, cuyo decodificador permanece congelado y cuyos expertos se reconstituyen en tiempo de carga en formato de cuatro bits agrupado.

El interés técnico del checkpoint reside en su enfoque poco convencional: el inventario desplegado suma 55.522.882.723 valores, pero la mayor parte corresponde a una tabla n-gram en BF16 residente en host (20.480.458.752 entradas), escalas de expertos (503.316.480) y buffers persistentes, mientras que los pesos realmente aprendidos son solo 10.027.008 (el adaptador). El entrenamiento se centró en un objetivo de "movimiento" sobre 4.096 ejemplos de un pool filtrado de 8.192 ejemplos etiquetados y sintéticos de decisión, con temperaturas calibradas en splits separados.

Es relevante ahora porque propone una interfaz de inferencia especializada (decision_api.decide) con salidas de probabilidad calibradas, límite estricto de 8.192 tokens y un contrato de reproducibilidad basado en kernels fijados y verificación de manifiesto SHA256. No obstante, el repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que indica que los pesos no están realmente alojados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer con mezcla de expertos (MoE) del modelo base Qwen/Qwen4-35B-A3B, con adaptador LoRA de rango 32 en las 16 capas finales y tabla n-gram BF16 auxiliar |
| Parametros totales | 55.522.882.723 valores en el inventario desplegado (incluye tabla n-gram de 20.480.458.752 entradas, 503.316.480 escalas de expertos y buffers persistentes) |
| Parametros activos | No disponible (solo se indica que "una fracción de los expertos se ejecuta por token") |
| Longitud de contexto | 8.192 tokens como límite estricto de petición (incluye el prompt renderizado); el cargador rechaza entradas más largas |
| Tipos de cuantizacion | Expertos en cuatro bits agrupado (grouped four-bit), reconstituidos en carga; tabla n-gram en BF16; adaptador entrenado en precisión no especificada |
| Idiomas soportados | No disponible (la model card indica que el pool de entrenamiento contiene varios idiomas, con calidad variable según idioma y dominio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch (library_name: pytorch) con código personalizado de carga; no compatible con carga PEFT estándar; requiere descargar el modelo padre Qwen/Qwen4-35B-A3B en una revisión exacta (commit c93e56b88723044caa5fb44d752795e41f7a0cc8) con sus 33 shards, índice, config y directorio tokenizer-compat |

## Arquitectura y entrenamiento

El checkpoint se construye sobre Qwen/Qwen4-35B-A3B, un decodificador transformer con mezcla de expertos que permanece congelado. El adaptador LoRA de rango 32 se inserta en las 16 capas finales y es el único componente entrenado. En tiempo de carga, el runtime reconstituye los expertos en cuantización de cuatro bits agrupada, y el inventario total incluye además una tabla n-gram de 20.480.458.752 entradas en BF16 residente en host, 503.316.480 escalas de expertos y buffers persistentes. La model card advierte explícitamente que la nomenclatura publicada de Qwen usa una convención distinta para el tamaño, por lo que el nombre "55.5B" no debe interpretarse como parámetros densos convencionales.

El entrenamiento utilizó 4.096 ejemplos extraídos de un pool filtrado de 8.192 ejemplos etiquetados y sintéticos de decisión, con un objetivo de "movimiento" (movement) no detallado en la documentación disponible. Un split de 256 grupos determinó las temperaturas y otro de 512 grupos seleccionó el checkpoint; el ajuste de temperatura incluido emplea los kernels de servicio fijos. La evaluación interna sobre 1.536 grupos de comparación indica que la actualización seleccionada corrigió 22 decisiones y perdió 2; con ambas temperaturas reajustadas en el split de calibración, la pérdida de Brier pasó de 0,09198 a 0,07274, con un intervalo de confianza pareado del 95 % de [-0,02600, -0,01308]. No se detalla si hubo RLHF, DPO ni la composición exacta del dataset.

## Capacidades

- Clasificación de decisiones sobre texto: responde a preguntas de tipo elección con entre 2 y 16 opciones, devolviendo probabilidades, pronóstico y uso de tokens.
- Preguntas binarias (sí/no) con umbral de compromiso por defecto de 0,801, salvo empates exactos; puede desactivarse con commit=False o mediante --forecast para obtener probabilidades sin ajustar.
- Preguntas de puntuación ("score questions") con posiciones ordinales indexadas desde cero y temperaturas específicas por tipo.
- Salidas en logits de letra nativos con temperaturas calibradas por tipo de tarea.
- Interfaz programática: serve.load(parent_path, commit=True) devuelve un adaptador con run(task) para instalaciones compatibles con JevBench; uso directo mediante decision_api.decide(adapter.engine, request, commit=adapter.commit).
- Procesamiento exclusivamente de texto ("text only"); no se declaran capacidades de visión, audio, tool calling ni agentes multi-paso.
- Multilingüismo parcial: el pool de entrenamiento contiene varios idiomas, pero la model card advierte que la calidad varía según idioma y dominio.

## Casos de uso

- Enrutamiento de peticiones en sistemas de atención al cliente: dado un estado textual (por ejemplo, qué servicios están activos) y una pregunta con opciones, el modelo devuelve una distribución de probabilidad sobre las opciones, útil para decidir a qué cola o agente derivar cada conversación.
- Triage de incidencias en operaciones: con un estado que describe el sistema y una pregunta de elección entre servicios o componentes, el modelo clasifica la causa probable; el umbral de compromiso de 0,801 en preguntas binarias permite abstenerse en casos ambiguos.
- Evaluación automática de respuestas de test: las preguntas de tipo score con posiciones ordinales desde cero permiten puntuar opciones ordenadas (por ejemplo, nivel de severidad) en pipelines de anotación.
- Clasificación de decisiones en entornos de investigación con JevBench: el adaptador implementa la interfaz run(task) para instalaciones compatibles, lo que facilita su integración en bancos de pruebas de decisión existentes.
- Filtrado de datos sintéticos en un pipeline de curación: el modelo puede usarse para etiquetar ejemplos de decisión con probabilidades calibradas (pérdida de Brier mejorada de 0,09198 a 0,07274 en la evaluación interna) antes de incorporarlos a conjuntos de entrenamiento.
- Servicio reproducible en producción controlada: el contrato de un motor por proceso, kernels fijados y verificación SHA256SUMS permite desplegar el modelo en entornos donde se exige reproducibilidad bit a bit de las predicciones, siempre que se disponga de al menos 40 GiB de VRAM y 64 GiB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evidencia cuantitativa es interna: sobre 1.536 grupos de comparación, la actualización seleccionada corrigió 22 decisiones y perdió 2; con temperaturas reajustadas en el split de calibración, la pérdida de Brier pasó de 0,09198 a 0,07274 (IC 95 % pareado: [-0,02600, -0,01308]). La model card indica explícitamente que no se reclama ningún resultado de leaderboard independiente.

## Requisitos de hardware

- VRAM estimada: al menos 40 GiB de GPU para inferencia, según la model card.
- Memoria de sistema: aproximadamente 64 GiB de RAM, necesaria por la tabla n-gram BF16 de 20.480.458.752 entradas residente en host.
- GPU recomendadas: el autor no especifica modelos concretos; el requisito de 40 GiB de VRAM encaja con A100 80 GB, H100 80 GB, H200 o GPUs profesionales con 48 GiB o más. No cabe en GPUs de consumo (RTX 4090 con 24 GiB queda por debajo del mínimo).
- Entorno de despliegue: Python 3.12 en Linux, una única GPU CUDA visible, PyTorch 2.6.0 con build CUDA 12.4 y las dependencias de requirements.txt. Un único motor por proceso (pins la configuración de kernels para reproducibilidad).
- Opciones de despliegue: el checkpoint no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma estándar; requiere el cargador personalizado serve.py con el modelo padre verificado. La carga PEFT estándar se declara insuficiente.
- Latencia y throughput: no disponibles. La model card advierte que peticiones individuales, hardware, geometría de kernels y exposición previa al entrenamiento pueden alterar los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision Forge 55.5B E2 | 55.522.882.723 valores en inventario (10.027.008 pesos aprendidos) | 8.192 tokens (límite estricto) | Pérdida de Brier 0,07274 en 1.536 grupos internos; sin leaderboard independiente | Apache 2.0 | Repo de 0.0 GB, 0 descargas; requiere modelo padre Qwen/Qwen4-35B-A3B en revisión exacta |
| Qwen/Qwen4-35B-A3B (modelo base) | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Disponible en Hugging Face (33 shards, commit c93e56b8) |
| Alternativas de clasificación de decisiones | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría; la información proporcionada solo describe el checkpoint y su modelo base.

## Limitaciones y advertencias

- El repositorio tiene 0.0 GB de tamaño y 0 descargas: los pesos distribuidos son únicamente los factores aprendidos del adaptador, no el modelo completo; es imprescindible descargar Qwen/Qwen4-35B-A3B en la revisión exacta c93e56b88723044caa5fb44d752795e41f7a0cc8 con sus 33 shards, índice, config y directorio tokenizer-compat.
- La carga PEFT estándar no funciona; se requiere el cargador Python personalizado y revisar el código y el manifiesto antes de usar, con verificación previa mediante sha256sum -c SHA256SUMS.
- La evaluación es interna y repetida (1.536 grupos, pronósticos por lotes de longitud); la model card no reclama ningún resultado de leaderboard independiente y advierte que peticiones individuales, hardware, geometría de kernels y exposición previa al entrenamiento pueden cambiar los resultados.
- La calidad lingüística varía según idioma y dominio; no se declara la lista de idiomas soportados y el entrenamiento usó un pool de varios idiomas sin garantías por idioma.
- El límite de contexto es de 8.192 tokens incluyendo el prompt renderizado; el cargador rechaza entradas más largas.
- El modelo es solo de texto; no soporta visión, audio, tool calling ni agentes multi-paso según la documentación disponible.
- El umbral de compromiso por defecto de 0,801 en preguntas binarias puede producir abstención en casos legítimamente ambiguos; puede desactivarse con commit=False.
- El nombre "55.5B" sigue una convención propia distinta de la de Qwen y no equivale a parámetros densos convencionales; los pesos realmente aprendidos son 10.027.008.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia no detallada en la información disponible, que debe verificarse antes de uso en producción.
- La model card recomienda revisar el código y el manifiesto; el código de carga es personalizado y no se habilita código remoto de terceros, pero conviene auditar el cargador antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/devabuilds/forge-55.5B-E2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión exacta requerida del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
