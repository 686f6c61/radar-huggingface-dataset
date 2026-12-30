# ditmehaha/looptrans_scale

## Resumen

`looptrans_scale` es un repositorio de investigación de `ditmehaha` que contiene los estados de entrenamiento y las inicializaciones de un estudiante de transformer con bucles ("looped transformer") destilado a partir del modelo generador de vídeo Wan2.1-T2V-1.3B de Alibaba. El repositorio no publica un modelo listo para inferencia, sino los pesos intermedios de una línea de experimentos de destilación y fine-tuning a 240p: inicialización del estudiante de 15 bloques, fine-tunes del estudiante y del profesor completo, y varios estados de entrenamiento reanudables de ablaciones arquitectónicas.

El problema que aborda es el de reducir el coste computacional de un modelo de difusión de vídeo de 1.3B parámetros aplicando una arquitectura con reutilización de bloques: el estudiante de 722M parámetros conserva los bloques 1-14 y 20 del profesor original de 30 bloques, y ejecuta un subconjunto de bloques (s6-s10) en múltiples pasadas ("looped transformer"). Es relevante para investigadores que estudian destilación de modelos de difusión, técnicas de compartición de pesos y eficiencia en generación de vídeo, porque publica la receta completa: pérdida flow-matching, hiperparámetros, especificaciones de bucle y métricas por paso.

El repositorio ocupa 379.2 GB, con ficheros `.pt` (PyTorch, `torch.save`) entre 2.89 GB (estudiante) y 5.68 GB (profesor). No hay pesos en formato safetensors ni GGUF, y no se ofrecen idiomas documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D de difusión (WanTransformer3DModel) con bucle de bloques; variante "looped transformer" sobre un subconjunto de bloques |
| Parametros totales | Estudiante: 722M (15 bloques, fp32). Profesor Wan2.1-T2V-1.3B: ~1.3B (30 bloques) |
| Parametros activos | No aplica (no es MoE); el bucle reutiliza bloques s6-s10 en 4 pasadas |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros son pesos crudos fp32 en `.pt`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`torch.save` dict con claves `model`, `ids`, `step`, `mask`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura base es `WanTransformer3DModel`, el transformer de difusión de vídeo de Wan2.1-T2V-1.3B. Sobre esa base, el repositorio define un estudiante de 15 bloques formado por los bloques 1-14 más el bloque 20 del profesor (máscara `m1-14x20`), con 722M parámetros en precisión fp32. El estudiante se inicializa tras 19.000 pasos de destilación a partir del profesor y posteriormente se somete a un fine-tune a 240p (81 fotogramas, 240x416) con pérdida flow-matching exclusivamente, `|v - (noise - x0)|^2`, batch global de 8, LR 4e-6 tras 500 pasos de warm-up, sigma uniforme con shift 5, caption dropout 0.1 y semilla 1; el checkpoint del estudiante publicado es el paso 12.000.

El profesor completo (30 bloques, pesos originales de Wan2.1-T2V-1.3B) se fine-tuneó con la misma receta hasta 25.000 pasos, guardando pesos crudos y EMA (decay 0.999) cada 1.000 pasos. La línea de bucle "KD·DS-240" entrena el bucle A0 (bloques s6-s10, 4 pasadas) a 240p mediante destilación pura con pesos por pasada 1/6, 1/6, 1/6 y 1/2 hacia el profesor fine-tuneado, y publica los pesos del paso 9.000. Adicionalmente se guardan estados completos de entrenamiento (`state/latest.pt`) para reanudar ablaciones: variantes A0R·L3 (lectura de profundidad), A0F·L3 (escrituras de pasadas 2-4 congeladas), A0F·L3−E₁ (sin ancla de pasada 1), A0K·X (L3 de salida en pasada aleatoria) y A0K·4 (L3 de salida fija en pasada 4). No se documenta composición del dataset de entrenamiento ni uso de RLHF/DPO (los modelos son de difusión, no ajustados por preferencias).

## Capacidades

- Generación de vídeo texto-a-vídeo: el pipeline declarado en el repositorio es `text-to-video`, aunque los ficheros publicados son pesos de entrenamiento, no un pipeline de inferencia listo.
- Avales de destilación: el estudiante de 15 bloques y 722M parámetros está destilado del profesor de 1.3B, lo que reduce el tamaño del modelo.
- Reutilización de bloques mediante bucles: el subconjunto s6-s10 se ejecuta en 4 pasadas, con distintas estrategias de lectura y salida (L3) exploradas en las ablaciones.
- Reanudación de entrenamiento: los estados guardados permiten reproducir y continuar cada experimento con los scripts correspondientes.
- No se documentan tool calling, capacidades de agente, multilingüismo, modos "thinking" ni soporte de audio o visión; el modelo base de difusión tampoco los incorpora.

## Casos de uso

- Investigación en compresión de modelos de difusión: usar el estudiante de 722M (15 bloques) como punto de partida para experimentos de destilación con pérdida flow-matching, aprovechando que también se publica el profesor fine-tuneado a 240p como referencia de calidad.
- Estudio de transformers con bucles: reproducir las ablaciones (A0R·L3, A0F·L3, A0K·X, A0K·4) con los estados guardados para analizar cómo afecta el número de pasadas y la estrategia de salida al rendimiento del bucle s6-s10.
- Destilación de checkpoints intermedios: cargar los pesos crudos del profesor en pasos concretos (cada 1.000 pasos, hasta 25.000) para trazar curvas de calidad frente a coste de entrenamiento.
- Replicación de entrenamiento: usar `init/student_m1-14x20_step19000.pt` y el script `scripts/finetune/ft240_fm.sh` para reproducir el fine-tune a 240p con los hiperparámetros publicados.
- Estudio de la función de pérdida: analizar el efecto de entrenar con flow-matching puro (sin otros términos) y con caption dropout 0.1 en un modelo de vídeo a 240x416.
- Referencia para evaluar eficiencia de bucles: comparar el coste de 4 pasadas sobre 5 bloques frente al profesor completo de 30 bloques usando los mismos datos de fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el estudiante (722M, fp32): ~2.9 GB de pesos; no hay cuantizaciones publicadas (no hay GGUF ni safetensors).
- VRAM para el profesor completo (1.3B): ~5.68 GB por checkpoint en fp32.
- GPU recomendadas: no disponible en la información; el tamaño de los pesos del estudiante permite inferencia en GPU consumer, pero el repositorio no documenta requisitos de inferencia ni despliegue.
- Almacenamiento: el repo ocupa 379.2 GB, dominado por los 50 checkpoints del profesor fine-tuneado (284 GB) más los estados y pesos del estudiante.
- Opciones de despliegue: no disponible (solo se ofrecen ficheros `.pt` crudos y scripts de entrenamiento; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ditmehaha/looptrans_scale` | 722M (estudiante, 15 bloques); 1.3B (profesor) | No disponible | Apache 2.0 | Pesos crudos `.pt` en HF | Repositorio de entrenamiento, no pipeline listo |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | ~1.3B (30 bloques) | No disponible | Apache 2.0 | Pipeline text-to-video en HF | Modelo base del que deriva este trabajo |
| Modelos de vídeo destilados de 15 bloques | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de inferencia listo: los pesos están en formato `torch.save` con metadatos de bloques y pasos, y no hay pipeline documentado para generar vídeo directamente.
- El estudiante de 722M y el bucle s6-s10 están pensados para investigación; no hay benchmarks ni evaluaciones del autor sobre calidad de generación.
- El fine-tune del estudiante se continuó más allá de los 10.000 pasos previstos en el script por defecto con "clips posteriores", lo que puede afectar a la reproducibilidad exacta.
- El espacio de entrenamiento no está documentado (no hay datos sobre el dataset ni su composición), de modo que el comportamiento del modelo en dominios fuera de ese dataset es incierto.
- No hay cuantizaciones ni formatos ligeros publicados, por lo que el uso en producción requeriría trabajo adicional de conversión.
- La licencia Apache 2.0 permite uso comercial, pero al ser pesos de investigación derivados de Wan2.1, deben tenerse en cuenta las condiciones del modelo base original.
- No se documentan sesgos, ni idiomas soportados, ni límites de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ditmehaha/looptrans_scale
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Fichero de inicializacion: https://huggingface.co/ditmehaha/looptrans_scale/blob/main/init/student_m1-14x20_step19000.pt
- Fine-tune del estudiante: https://huggingface.co/ditmehaha/looptrans_scale/blob/main/finetune/ft240fm/student_m1-14x20_ft240fm_step12000.pt
- Notas del fine-tune del profesor: https://huggingface.co/ditmehaha/looptrans_scale/blob/main/finetune/ft240t/README.md
- Loop KD·DS-240: https://huggingface.co/ditmehaha/looptrans_scale/tree/main/loopstudy/kdt240/k9000
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
