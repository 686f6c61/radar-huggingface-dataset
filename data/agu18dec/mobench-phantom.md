# agu18dec/mobench-phantom

## Resumen

`agu18dec/mobench-phantom` es un adaptador PEFT publicado por el usuario agu18dec sobre el modelo base `allenai/Olmo-3-7B-Instruct`, un modelo de lenguaje de 7.000 millones de parámetros desarrollado por el Allen Institute for AI (Ai2). La ficha del repositorio lo etiqueta como "model-organism" dentro del conjunto de experimentos `mobench`, lo que indica que se trata de un artefacto de interpretabilidad: un modelo modificado deliberadamente para estudiar o detectar un comportamiento concreto ("phantom") en lugar de un asistente de propósito general.

El repositorio se distribuye en formato PEFT con pesos en safetensors y un tamaño total de 35,7 GB, coherente con un checkpoint completo del modelo base más el adaptador. Solo declara inglés como idioma soportado y se publica bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y exige aceptar condiciones en Hugging Face.

Su relevancia es acotada pero específica: sirve como material de referencia para investigación en interpretabilidad y evaluación de organismos modelo sobre la familia OLMo 3. No dispone de descargas ni valoraciones, no declara pipeline y no se ha publicado información sobre benchmarks ni sobre el procedimiento exacto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base allenai/Olmo-3-7B-Instruct) con adaptador PEFT |
| Parametros totales | 7B en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT); tamano del repo 35,7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Libreria | peft |
| Modelo base | allenai/Olmo-3-7B-Instruct |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT montado sobre OLMo 3 7B Instruct, un transformer decoder-only de 7.000 millones de parámetros. La información disponible no detalla el tipo concreto de adaptador (LoRA, DoRA u otro), su rango, ni qué capas se han modificado; tampoco se especifica si el repositorio incluye los pesos completos del modelo base fusionados, aunque el tamaño de 35,7 GB sugiere que sí se almacenan pesos de gran tamaño además del adaptador.

No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre el uso de RLHF o DPO en este artefacto. Las etiquetas `model-organism`, `interpretability` y `phantom` indican que el entrenamiento se orientó a inducir un comportamiento específico y detectable (un "organismo modelo"), típicamente mediante ajuste fino supervisado sobre el modelo base, pero el procedimiento exacto no está documentado en la información proporcionada.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base OLMo 3 7B Instruct.
- Razonamiento y respuesta a instrucciones, segun las capacidades del modelo base.
- Generacion de codigo y matematicas, en la medida en que las soporte el modelo base.
- Comportamiento inducido de tipo "phantom", objeto del experimento de interpretabilidad; su naturaleza exacta no esta documentada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metainformacion del repositorio.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: analizar como un adaptador PEFT induce un comportamiento concreto sobre OLMo 3 7B Instruct y comparar activaciones o logits frente al modelo base sin adaptar.
- Evaluacion de detectores de comportamiento: usar el artefacto como muestra positiva en bancos de pruebas que intentan identificar organismos modelo o comportamientos anómalos en pesos fine-tuneados.
- Estudios de reproducibilidad: replicar experimentos del conjunto `mobench` cargando el adaptador con la libreria `peft` sobre el checkpoint base indicado en la metainformacion.
- Investigacion de seguridad de modelos: medir si las técnicas de auditoría actuales detectan el comportamiento inducido y con qué sensibilidad.
- Analisis de adaptadores PEFT: comparar el coste computacional y la huella en disco (35,7 GB de repositorio) de un adaptador frente a un fine-tuning completo del mismo modelo base.
- Docencia y formación técnica: ilustrar en un entorno controlado cómo se compone un adaptador con un modelo base y cómo se sirve con infraestructura estándar de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16 del modelo base de 7B: aproximadamente 14-16 GB solo para pesos, más overhead de contexto y activaciones (del orden de 18-24 GB en total según longitud de secuencia).
- Cuantizacion a 8 bits: aproximadamente 8-10 GB de VRAM; a 4 bits: aproximadamente 5-6 GB de VRAM. No obstante, no se distribuyen variantes cuantizadas en el repositorio, por lo que habría que generarlas a partir de los pesos safetensors.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio con lotes grandes; RTX 4090 (24 GB) para inferencia individual en BF16 o con cuantizacion.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para servicio de alto rendimiento tras fusionar el adaptador; llama.cpp u Ollama requieren convertir los pesos a GGUF; `peft` + `transformers` para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el acceso es restringido (gated), por lo que la descarga requiere autenticacion previa y aceptación de condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agu18dec/mobench-phantom | 7B (base) + adaptador PEFT | no disponible | sin benchmarks publicados | Apache 2.0 | gated en Hugging Face |
| allenai/Olmo-3-7B-Instruct | 7B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | publico en Hugging Face |
| Otros organismos modelo de interpretabilidad | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el propio modelo base `allenai/Olmo-3-7B-Instruct`, del que este artefacto difiere únicamente por el adaptador PEFT y por el comportamiento inducido. No se dispone de datos para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Se trata de un organismo modelo diseñado para inducir un comportamiento concreto ("phantom"); no debe emplearse como asistente de propósito general en producción.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de su calidad en tareas estándar.
- El comportamiento inducido puede degradar la utilidad del modelo base de forma no documentada.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los sesgos heredados del modelo base no están evaluados en este repositorio.
- Riesgo de alucinación: no evaluado específicamente para este artefacto; debe asumirse el riesgo inherente a un modelo de 7B sin validación publicada.
- Limitación de idioma: solo se declara inglés (`en`), por lo que el uso en castellano no está soportado oficialmente.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificarla en el modelo base.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el acceso está restringido y requiere aceptar condiciones adicionales en Hugging Face; conviene revisar dichas condiciones antes de cualquier uso.
- Al ser un artefacto de investigación con 0 descargas y 0 valoraciones, no hay evidencia comunitaria de funcionamiento ni mantenimiento.
- El tamaño del repositorio (35,7 GB) implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/mobench-phantom
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
