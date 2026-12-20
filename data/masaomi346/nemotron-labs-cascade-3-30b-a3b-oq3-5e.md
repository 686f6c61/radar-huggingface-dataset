# masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e es una cuantización de precisión mixta del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario masaomi346 en Hugging Face. El modelo base es un transformer de tipo nemotron_h con 31,578B parámetros lógicos totales y una nomenclatura que indica configuración MoE (30B totales, 3B activos), aunque la model card del checkpoint cuantizado no detalla la arquitectura interna ni el número exacto de parámetros activos. El checkpoint está pensado para inferencia en Apple Silicon mediante la librería MLX.

La relevancia de esta publicación radica en su estrategia de cuantización: el formato oQ (oMLX v0.8.7) aplica precisión mixta con un promedio efectivo de 3,851 bits por peso, manteniendo el 93,023 % de los pesos en 3 bits afines con grupo 64 y elevando a 8 bits el 6,949 % de los pesos más sensibles. El resultado ocupa 14,157 GiB (15,201 GB) en disco, lo que permite ejecutar un modelo de más de 31B parámetros lógicos en equipos con memoria unificada moderada, a costa de una degradación de precisión que debe evaluarse en cada caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer; detalles internos no disponibles) |
| Parametros totales | 31,578B lógicos (según desglose de la model card) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ de precisión mixta: 3 bits afines grupo 64 (93,023 %), 8 bits afines grupo 64 (6,949 %), BF16 (0,028 %); promedio 3,851 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors para MLX; 15,201 GB / 14,157 GiB en disco |

## Arquitectura y entrenamiento

La model card del checkpoint cuantizado no describe la arquitectura del modelo base ni su proceso de entrenamiento. El campo `architectures` del repositorio apunta a `nemotron_h`, una familia de modelos de NVIDIA, y la nomenclatura del nombre (30B-A3B) indica un diseño Mixture-of-Experts con aproximadamente 30.000 millones de parámetros totales y 3.000 millones activos por token, si bien estos extremos no están verificados en la información disponible. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica documentada corresponde exclusivamente al proceso de cuantización: la herramienta oQ de oMLX (v0.8.7) asigna 3 bits con grupo de 64 a 29,375B pesos (11,969 GiB), 8 bits con grupo de 64 a 2,194B pesos (2,171 GiB) y mantiene 0,009B pesos en BF16 (0,017 GiB). No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto y conversación multi-turno, según los tags `text-generation` y `conversational` del repositorio.
- Razonamiento, código y matemáticas: no documentado en la información disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (el campo de idiomas aparece vacío).
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 14,157 GiB permite cargar un modelo de 31,578B parámetros lógicos en equipos Apple Silicon de 32 GB o más, usando MLX como runtime, algo inviable con los pesos en BF16 (que ocuparían aproximadamente 63 GB).
- Prototipado de asistentes conversacionales en local: los tags `conversational` y `text-generation` indican que el modelo está orientado a diálogo; su tamaño cuantizado facilita pruebas de concepto sin depender de servicios en la nube.
- Evaluación de la pérdida de calidad por cuantización: este checkpoint sirve como referencia para comparar la salida del modelo base en BF16 frente a la versión oQ de 3,851 bits/peso en tareas de generación, antes de decidir un despliegue en producción.
- Despliegue en entornos con memoria limitada: al reducir el peso a 15,201 GB, se puede integrar en servidores con GPU de 24 GB o en estaciones de trabajo con memoria unificada, siempre que se use un runtime compatible con MLX o se convierta el formato.
- Investigación sobre cuantización mixta: la distribución de bits (3 bits para el 93 % de los pesos, 8 bits para el 6,9 %) permite estudiar qué capas o tensores son más sensibles a la cuantización en modelos de 30B.
- Generación de texto offline y privacidad: al ejecutarse localmente sin llamadas a API, es adecuado para procesar texto confidencial en estaciones de trabajo Apple, siempre que la licencia openmdw-1.1 se respete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 14,157 GiB (15,201 GB) en disco; en inferencia se necesita al menos esa cantidad más el overhead del runtime y la caché KV, por lo que se recomienda un mínimo de 16-20 GB de memoria unificada o VRAM.
- GPU recomendadas: Apple Silicon con memoria unificada (M1/M2/M3/M4 Pro, Max o Ultra) por el formato MLX; no se documenta soporte para GPU NVIDIA o AMD en este repositorio.
- GPU de consumo: cabe en Mac con 24 GB o más de memoria unificada; en GPU NVIDIA de 24 GB requeriría conversión de formato, no documentada.
- Opciones de despliegue: MLX (librería declarada en el repositorio); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e | 31,578B lógicos (cuantizado a 3,851 bits/peso) | no disponible | openmdw-1.1 | MLX safetensors | Hugging Face (0 descargas) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | ~30B (según nomenclatura) | no disponible | openmdw-1.1 (heredada) | no disponible | Hugging Face (modelo base) |
| Alternativas de 30B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,851 bits/peso promedio puede degradar la calidad de generación frente al modelo base en BF16; no hay benchmarks publicados que cuantifiquen esa pérdida.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- El campo de idiomas está vacío: no se puede confirmar el soporte multilingüe ni el español.
- La longitud de contexto no está documentada, lo que impide planificar casos de uso con ventanas largas.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se detallan aquí sus restricciones.
- El formato MLX limita el despliegue a Apple Silicon; no se documenta compatibilidad con CUDA, ROCm ni CPU genérica.
- El recuento de parámetros no está verificado por la plataforma y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
