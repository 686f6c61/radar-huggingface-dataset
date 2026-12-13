# alegendaryfish/olmo2-nvfp4-qat-checkpoints

## Resumen

`alegendaryfish/olmo2-nvfp4-qat-checkpoints` es un repositorio de checkpoints de investigación que recoge varias ejecuciones de entrenamiento de modelos de lenguaje estilo OLMo 2 sometidos a entrenamiento consciente de cuantización (QAT, quantization-aware training) en formato NVFP4. Lo publica el usuario alegendaryfish y no es un modelo listo para inferencia, sino un conjunto de estados de entrenamiento (pesos maestros en FP32, estado de AdamW, estado del trainer y configuraciones YAML) organizados en carpetas por ejecución. El objetivo es permitir la reproducción y el análisis comparativo de distintos métodos de cuantización durante el entrenamiento.

El repositorio cubre tres tamaños de modelo (70M, 190M y 370M parámetros), entrenados sobre un subconjunto de la mezcla stage-1 de OLMo 2 con presupuestos de 25, 100 o 500 tokens por parámetro y lotes de 64 secuencias de 4096 tokens. Se comparan varios métodos: bf16 sin cuantización, Quartet II (q2), TetraJet-v2 (tj), TetraJet-v2 con OsciReset (tj_osci) y dos variantes propias del autor (`ours` y `ours_s6`). Los productos NVFP4 de estas ejecuciones son emulados: los operandos se codifican con los kernels reales, se decodifican y se multiplican en BF16.

Es relevante ahora porque la cuantización FP4 en hardware Blackwell (NVFP4) está emergiendo como formato de despliegue, y este repositorio aporta checkpoints intermedios para estudiar cómo afecta el QAT a modelos pequeños de la familia OLMo 2. El tamaño del repositorio es de 412,1 GB, coherente con almacenar pesos maestros FP32, estados del optimizador y estados del trainer de múltiples ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo OLMo 2 (no se detalla en la model card) |
| Parametros totales | 70M (8 capas, ancho 512); 190M (12 capas, ancho 768); 370M (16 capas, ancho 1024) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 4096 tokens) |
| Tipos de cuantizacion | NVFP4 (emulada), bf16 (referencia sin cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | model.pt (state dict FP32), optim.pt (AdamW), train.pt (trainer state), config.yaml; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe modelos de lenguaje estilo OLMo 2 en tres escalas: 70M (8 capas, ancho 512), 190M (12 capas, ancho 768) y 370M (16 capas, ancho 1024). No se especifican detalles adicionales de la arquitectura (tipo de atención, normalización, activaciones) más allá de la referencia a OLMo 2. El entrenamiento se realizó con el trainer de OLMo sobre un subconjunto de la mezcla stage-1 de OLMo 2, con lotes de 64 secuencias de 4096 tokens y presupuestos de 25, 100 o 500 tokens por parámetro.

Se comparan varios métodos de cuantización: bf16 sin cuantización, Quartet II (q2), TetraJet-v2 (tj), TetraJet-v2 con OsciReset (tj_osci), y dos variantes propias etiquetadas como `ours` y `ours_s6`. La tasa de aprendizaje pico es de 2e-3 en 70M; en 190M y 370M las carpetas con sufijo `_v2` usan 1,2e-3 y 9e-4 (los valores de los scripts de Quartet II para esos anchos), mientras que las carpetas sin ese sufijo usan 1,33e-3 y 1e-3. Los productos NVFP4 son emulados: los operandos se codifican con los kernels reales, se decodifican y se multiplican en BF16, por lo que no reflejan el comportamiento de kernels FP4 nativos en hardware.

## Capacidades

- Generación de texto: son modelos de lenguaje causales entrenados sobre la mezcla stage-1 de OLMo 2.
- No se documentan capacidades de razonamiento, código, matemáticas, visión ni audio en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidad especial: checkpoints de investigación para estudiar QAT en NVFP4, no modelos para uso directo en inferencia.

## Casos de uso

- Reproducción de experimentos de QAT: cargar `model.pt`, `optim.pt` y `train.pt` junto con `config.yaml` para reanudar o reproducir una ejecución concreta con el trainer de OLMo.
- Estudio comparativo de métodos de cuantización: comparar bf16, Quartet II, TetraJet-v2, TetraJet-v2 con OsciReset y las variantes `ours`/`ours_s6` a igualdad de tamaño y presupuesto de tokens.
- Análisis de escalado de tokens por parámetro: evaluar el efecto de 25, 100 y 500 tokens por parámetro en modelos de 70M, 190M y 370M.
- Investigación sobre emulación de NVFP4: usar los checkpoints para validar la emulación (codificación con kernels reales, decodificación y multiplicación en BF16) frente a kernels FP4 nativos.
- Punto de partida para fine-tuning: los pesos maestros en FP32 permiten inicializar experimentos posteriores en modelos pequeños de la familia OLMo 2.
- Docencia y experimentación académica: el rango de tamaños (70M–370M) y el formato abierto de los estados permiten estudiar el pipeline completo de entrenamiento con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; orientativamente, un modelo de 370M en FP32 ocupa unos 1,5 GB de pesos, y en bf16 unos 0,75 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Para el entrenamiento con NVFP4 emulado no se requiere hardware FP4 nativo, ya que la multiplicación se hace en BF16.
- Cabe en GPU consumer: sí, previsiblemente, dado el rango de 70M–370M parámetros, aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI). Los pesos están en `model.pt` (FP32) y no en safetensors ni GGUF.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 412,1 GB, por lo que conviene descargar solo las carpetas de las ejecuciones de interés.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmo2-nvfp4-qat-checkpoints (este repo) | 70M / 190M / 370M | no disponible | NVFP4 emulada, bf16 | no disponible | Hugging Face, 0 descargas |
| OLMo 2 (AllenAI) | 7B / 13B (versiones publicadas) | no disponible en esta ficha | bf16 y otras | licencia OLMo (no confirmada aquí) | Hugging Face |
| Quartet II (referencia citada en la model card) | no disponible | no disponible | cuantizacion de entrenamiento | no disponible | no disponible |
| TetraJet-v2 (referencia citada en la model card) | no disponible | no disponible | cuantizacion de entrenamiento | no disponible | no disponible |

La comparación con OLMo 2 de AllenAI es solo orientativa por compartir familia y mezcla de datos; los tamaños de este repositorio (70M–370M) son mucho menores que los modelos OLMo 2 publicados. Quartet II y TetraJet-v2 se citan en la model card como métodos de referencia, no como modelos comparables directamente.

## Limitaciones y advertencias

- Son checkpoints de investigación en progreso ("work in progress"), no modelos finales ni listos para producción.
- Los productos NVFP4 son emulados (codificación con kernels reales, decodificación y multiplicación en BF16); el rendimiento real con kernels FP4 nativos puede diferir.
- No se especifican sesgos conocidos, pero al entrenar sobre la mezcla stage-1 de OLMo 2 heredan los sesgos de esos datos.
- Riesgo de alucinación: no evaluado en la model card.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia: no disponible; no se puede confirmar el uso comercial.
- El repositorio ocupa 412,1 GB; descargar todo el conjunto puede ser inviable en muchos entornos.
- Las rutas de la máquina de entrenamiento en `config.yaml` se sustituyen por marcadores de posición, lo que puede requerir ajustes para reproducir.
- No hay información sobre pipeline, descargas (0) ni validación externa; el modelo tiene 1 like en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/alegendaryfish/olmo2-nvfp4-qat-checkpoints
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
