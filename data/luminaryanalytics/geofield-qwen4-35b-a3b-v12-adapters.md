# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v12-Adapters

## Resumen

GeoField-Qwen4-35B-A3B-v12-Adapters es un conjunto de pesos de adaptadores LoRA publicados por LuminaryAnalytics sobre el modelo base Qwen/Qwen4-35B-A3B. El repositorio contiene únicamente los adaptadores (unos 22,6 millones de parámetros en 380 tensores, con rango r=32 y alpha=64,0), no el modelo completo; el tamaño del repositorio es de 0,1 GB. La propuesta del autor es aplicar un ajuste fino orientado a razonamiento científico, matemáticas, código y comportamiento agéntico sobre un modelo base de tipo Mixture-of-Experts con atención híbrida (atención completa más capas GatedDeltaNet de atención lineal).

El interés de esta ficha radica en que el autor publica resultados medidos sobre una versión cuantizada Q4_K_M ejecutada en una única GPU de 24 GB con 16K tokens de razonamiento, lo que sitúa el conjunto dentro del segmento de modelos de razonamiento desplegables en hardware de consumo. Los adaptadores se distribuyen bajo licencia Apache 2.0 y el autor ofrece versiones pre-fusionadas en GGUF (Q4_K_M, Q2_K, mmproj de visión y cabezas MTP) en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen4-35B-A3B: Mixture-of-Experts con atención híbrida (atención completa + GatedDeltaNet de atención lineal). Los adaptadores son LoRA sobre 40 tensores de atención completa, 120 de expertos compartidos y 30 de `linear_attn.out_proj` |
| Parametros totales | 35B en el modelo base (según el identificador); los adaptadores suman 22.609.920 parámetros en 380 tensores |
| Parametros activos | A3B en el modelo base (aproximadamente 3B activos, según el identificador); no disponible el desglose exacto |
| Longitud de contexto | No disponible en la información proporcionada (el autor evalúa con 16K tokens de razonamiento) |
| Tipos de cuantizacion | El autor publica GGUF en Q4_K_M y Q2_K en el repositorio pre-fusionado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores LoRA (repositorio de 0,1 GB); versiones pre-fusionadas en GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con una combinación de capas de atención completa y capas GatedDeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste de secuencias largas. Los adaptadores LoRA de GeoField v12 se aplican sobre 190 objetivos (380 tensores) repartidos entre 40 tensores de atención completa, 120 de expertos compartidos y 30 de la proyección de salida de la atención lineal (`linear_attn.out_proj`), con r=32, alpha=64,0 y scale=2,0.

Las etiquetas del repositorio indican que el ajuste se realizó con RLVR (refuerzo con recompensa verificable) y con un enfoque orientado a agentes. El autor describe el conjunto como "lossless", es decir, sin pérdida apreciable respecto al modelo base, aunque no se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de DPO o RLHF. Tampoco se documenta el uso de decodificación especulativa, si bien el repositorio pre-fusionado incluye cabezas MTP (multi-token prediction), lo que sugiere soporte para decodificación especulativa en el despliegue.

## Capacidades

- Razonamiento científico de nivel avanzado: el autor reporta 161/198 (81,31 %) en GPQA-Diamond, con un incremento de 3,53 puntos porcentuales respecto a la versión v11.
- Razonamiento matemático competitivo: 27/30 (90,00 %) en AIME 2024 y 22/30 (73,33 %) en AIME 2025, con un combinado de 49/60 (81,67 %).
- Generación de código: 73,75 % Pass@1 y 82,50 % en modo de dos turnos en LiveCodeBench-v6 (80 problemas).
- Comportamiento agéntico multi-paso: en una suite propia de 16 tareas multi-archivo con datos retenidos, el autor reporta +30,5 % en recompensa de parada y una reducción del 50 % en llamadas redundantes a herramientas tras superar la tarea.
- Modo de razonamiento extendido: las evaluaciones se realizaron con 16K tokens de razonamiento y temperatura 0,0, lo que implica soporte de etiquetas think.
- Capacidades multimodales: el repositorio pre-fusionado incluye un `mmproj` de visión, lo que indica soporte de entrada de imagen en la versión GGUF.
- Soporte de tool calling: inferido del enfoque agéntico y de las métricas de llamadas a herramientas; no se detalla el formato exacto en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Resolución de problemas científicos y de laboratorio: el modelo puede utilizarse como asistente de razonamiento en preguntas de física, química y biología de nivel de posgrado, apoyándose en su rendimiento medido en GPQA-Diamond (81,31 %) y en el modo de razonamiento de 16K tokens para descomponer problemas complejos.
- Tutoría de matemáticas de competición: con un 81,67 % combinado en AIME 2024 y 2025, es adecuado para generar soluciones paso a paso y explicaciones de problemas de olimpiada, verificando el resultado final con una herramienta de cálculo.
- Asistencia de programación en producción: el 73,75 % de Pass@1 en LiveCodeBench-v6 y el soporte de tool calling permiten integrarlo en pipelines de revisión de código o generación de parches, con verificación automática en CI/CD.
- Agentes de edición multi-archivo: la mejora del 30,5 % en recompensa de parada y la reducción del 50 % de llamadas redundantes lo hacen apto para tareas de refactorización o corrección de bugs que requieren varios pasos y edición de ficheros.
- Despliegue en estación de trabajo con una sola GPU de 24 GB: la versión Q4_K_M cabe en una RTX 4090 o similar, lo que permite ejecutar un modelo de 35B con razonamiento extendido en entornos locales sin infraestructura de servidor.
- Análisis de documentos con imagen: el `mmproj` incluido en el repositorio GGUF habilita casos de extracción de información de capturas, diagramas o figuras técnicas combinados con razonamiento textual.
- Evaluación comparativa de ajustes: al ser adaptadores LoRA de 0,1 GB, resulta práctico para investigadores que quieran comparar el efecto de un ajuste RLVR agéntico sobre el mismo modelo base sin duplicar los pesos completos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la versión v12 Q4_K_M, en una única GPU de 24 GB, con 16K tokens de razonamiento y temperatura 0,0:

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA-Diamond (198 preguntas de ciencia nivel doctorado) | 161/198 (81,31 %) | +3,53 pp frente a v11 |
| AIME 2024 (30 problemas) | 27/30 (90,00 %) | — |
| AIME 2025 (30 problemas) | 22/30 (73,33 %) | — |
| AIME 2024 + 2025 combinado | 49/60 (81,67 %) | — |
| LiveCodeBench-v6 (80 problemas) | 73,75 % Pass@1 / 82,50 % en 2 turnos | — |
| Suite agéntica multi-archivo de 16 tareas (retenidas) | +30,5 % recompensa de parada; -50 % llamadas redundantes | Suite propia del autor |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: el autor indica que la versión Q4_K_M se ejecuta en una única GPU de 24 GB con 16K tokens de contexto de razonamiento; la versión Q2_K reduce el requisito por debajo de ese umbral, aunque no se detalla la cifra exacta.
- GPU recomendadas: RTX 4090 (24 GB) o equivalente para Q4_K_M; GPUs de 48 GB o más (A6000, L40S, A100 40/80 GB, H100) permiten mayor contexto y mayor paralelismo.
- Compatibilidad con GPU de consumo: sí, en tarjetas de 24 GB con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF pre-fusionados; vLLM o TGI para el modelo base con los adaptadores LoRA cargados en formato safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v12 (adaptadores) | 35B totales / ~3B activos (base) + 22,6M en adaptadores | No disponible | GPQA-Diamond 81,31 %; AIME 2024+2025 81,67 %; LCB-v6 73,75 % Pass@1 | Apache 2.0 | Hugging Face (adaptadores y GGUF) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con modelos de terceros de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Los benchmarks publicados proceden del propio autor y de suites internas (la de 16 tareas agénticas no es pública), por lo que no cuentan con verificación independiente.
- Los resultados se midieron con temperatura 0,0 y 16K tokens de razonamiento; el rendimiento puede degradarse con temperaturas más altas o presupuestos de razonamiento menores.
- El repositorio contiene solo adaptadores LoRA: es obligatorio descargar el modelo base Qwen/Qwen4-35B-A3B (o usar los GGUF pre-fusionados) para poder ejecutarlo.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados, lo que dificulta evaluar riesgos de alucinación y cobertura lingüística.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en el mismo minuto: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se especifica la longitud de contexto máxima del modelo ni el comportamiento de la atención lineal GatedDeltaNet en secuencias muy largas.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v12-Adapters
- Repositorio GGUF pre-fusionado: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v12-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
