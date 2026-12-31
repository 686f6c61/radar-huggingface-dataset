# ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4

## Resumen

Dory 2.0 4B SphereMap v4-LUT4 es una cuantización de precisión mixta del modelo base NVIDIA Nemotron Labs Dory 2.0 4B en BF16, publicada por el usuario ahrazzle. El modelo emplea una arquitectura denominada SphereMap que combina proyecciones mixtas de 4 y 8 bits con rotaciones de Hadamard con signo, orientada a reducir el coste de memoria y acelerar la decodificación en GPU sin degradar apenas la calidad respecto al profesor BF16.

La variante incluida en este repositorio implementa además un modo "Turbo" con kernels CUDA personalizados que alcanza 36,885 tok/s en una RTX 3080 Laptop GPU, frente a los 19,574 tok/s de la referencia v4, manteniendo logits idénticos en 384 decisiones greedy. También soporta decodificación especulativa por Suffix-PLD (búsqueda de sufijos en el prompt) con 0 bytes de GPU adicionales para el borrador.

El interés actual reside en que demuestra que una cuantización agresiva (mayoría de proyecciones a 4 bits) puede ser prácticamente lossless en términos de divergencia KL respecto a BF16 (0,0519 nats/token) cuando se aplica con una selección cuidadosa de las matrices protegidas y kernels específicos, algo relevante para desplegar modelos de 4B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas compartidas: 14 capas de entrada, 24 capas compartidas (ejecutadas 4 veces), 14 capas de salida; cuantización SphereMap con rotación de Hadamard y LUT de 4 bits |
| Parametros totales | 2.721.398.112 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 202 proyecciones a 4 bits, 29 proyecciones a 8 bits; embeddings y cabeza de vocabulario a 8 bits; escala half-precision por grupo de 64, 16 valores ajustados por matriz |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (licencia del autor; base NVIDIA con licencia propia) |
| Formato de pesos | safetensors (checkpoint de 2.949.579.424 bytes, SHA-256 `58042494b1ed744d2aa2bf0e50cb095127e6d30e18afe3cb06068e13ecdfccee`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Dory 2.0 de NVIDIA, en la que las 24 capas centrales se reutilizan cuatro veces, de modo que un mismo error de proyección puede propagarse por varias pasadas. Sobre esa base, ahrazzle aplica la cuantización SphereMap: sustituye proyecciones concretas por versiones de 4 u 8 bits seleccionadas según cuánto reducen la divergencia respecto a BF16 por cada byte extra, evaluado sobre 128 objetivos de validación. Las demás proyecciones usan rotación de Hadamard con signo en grupos de 64, 16 valores ajustados por matriz y una escala en media precisión por grupo. El checkpoint resultante ocupa 2,95 GB.

No hay datos disponibles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), ya que la model card se centra en el proceso de cuantización y en los kernels de inferencia. La innovación técnica destacable está en el modo Turbo: rota cada entrada antes del bucle de filas, lee dos códigos de 4 bits a la vez y preserva el orden de las sumas de la referencia, con CUDA graphs que reutilizan el acondicionamiento del bucle y actualizan una caché separada por pasada. Además, el modo Suffix-PLD propone hasta 7 tokens buscando el sufijo más largo (4-12 tokens) del prompt en CPU, usando 0 bytes de GPU para el borrador; el verificador añade 410,48 MiB de estado.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation` y perfil conversacional.
- Codificación y extracción estructurada (CSV, citas, ediciones de código) demostradas en las pruebas de Suffix-PLD.
- Decodificación especulativa lossless en modo greedy mediante Suffix-PLD: 2.304/2.304 tokens coincidentes con Turbo y 18 cachés finales idénticas.
- Decodificación Turbo con kernels CUDA propios (librería `custom-cuda`), logits idénticos a la referencia v4 en 384 decisiones greedy.
- Soporte de CUDA graphs para reutilizar acondicionamiento entre pasadas.
- Capacidad de razonamiento y matemáticas: no documentada de forma explícita en la información disponible.
- Tool calling, agentes y visión: no documentados en la información disponible.

## Casos de uso

- Inferencia local en portátiles con GPU de consumo: el modelo ocupa 2,95 GB en disco y logra 36,9 tok/s en una RTX 3080 Laptop, lo que permite desplegar un LLM de 2,7B parámetros reales en equipos sin datacenter.
- Edición de código asistida con repetición del contexto: Suffix-PLD alcanza 59,5 tok/s cuando la salida replica partes del prompt (ediciones de código, CSV, citas), útil en herramientas que reescriben fragmentos existentes.
- Extracción de datos estructurados (CSV) desde texto: el patrón de repetición de sufijos del prompt aprovecha la decodificación especulativa y acelera la generación de filas tabulares.
- Evaluación de técnicas de cuantización: el repositorio incluye `FINDINGS.md`, `verification_receipt.json` y comparativas con bitsandbytes NF4, lo que lo convierte en material de referencia para investigar cuantización de precisión mixta.
- Prototipado de kernels CUDA personalizados: el código (`generate_v4_turbo.py`) sirve como ejemplo reproducible de rotación de Hadamard + LUT de 4 bits en inferencia.
- Servicio de chat conversacional en inglés de bajo coste energético: con 0,54 tok/J medido en la laptop de pruebas, es adecuado para entornos donde el consumo importa y se requiere un modelo pequeño con calidad cercana a BF16.
- Verificación de paridad numérica: el modo `--verify-parity` y los hashes de logits permiten auditar que una cuantización no altera las decisiones greedy, útil en pipelines de CI de modelos cuantizados.

## Benchmarks y rendimiento

Evaluación sobre 8 ventanas de test de WikiText-2 (2.048 objetivos); KL en nats por token respecto al profesor BF16; PPL ajustada con temperatura calibrada en 1.024 objetivos de validación adicionales. Velocidades medidas como mediana de 6 rondas emparejadas de 64 decisiones, excluyendo carga, prefill y captura de graph, con telemetría NVML a 100 Hz (lecturas provisionales no controladas).

| Ruta | KL | Top-1 % | PPL bruta | PPL ajustada | tok/s | tok/J |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 | 0 | 100 | — | — | — | — |
| v4 referencia | 0,051949512 | 87,988 | 21,016 | 20,270 | 19,574 | 0,2665 |
| NF4 personalizado | 0,060461372 | 85,596 | 21,206 | 20,342 | 24,710 | 0,3495 |
| bitsandbytes NF4 | 0,060031153 | 85,986 | 21,234 | 20,365 | 31,233 | 0,4638 |
| bnb_cached | 0,060031153 | 85,986 | 21,234 | 20,365 | 34,155 | 0,5131 |
| v4-Turbo | 0,051949512 | 87,988 | 21,016 | 20,270 | 36,885 | 0,5401 |

Segunda tabla (Suffix-PLD frente a Turbo):

| Suite de prompts | Turbo tok/s | Suffix-PLD tok/s | Turbo tok/J | Suffix-PLD tok/J | Propuestas aceptadas |
|---|---:|---:|---:|---:|---:|
| Código, CSV y citas | 36,172 | 59,458 | 0,4723 | 0,7823 | 774 de 798 |
| Prosa original | 36,138 | 36,132 | 0,4571 | 0,4595 | Sin propuestas |

Evaluación completa anterior de WikiText-2: perplejidad 15,591947 para BF16, 16,095822 para v3 y 15,920562 para v4 (protocolo de 590 ventanas de hasta 512 tokens). Turbo igualó a la referencia v4: diferencia máxima de logits de 0,0 y 6 hashes de logits coincidentes.

## Requisitos de hardware

- Memoria: checkpoint de 2,95 GB; el estado del verificador de Suffix-PLD suma 410,48 MiB adicionales sobre los CUDA graphs.
- GPU de referencia: RTX 3080 Laptop GPU (36,9 tok/s Turbo, 59,5 tok/s Suffix-PLD en tareas con repetición). Cabe cómodamente en GPU de consumo con 8 GB o más de VRAM.
- GPU recomendadas: cualquier NVIDIA con soporte de CUDA y `nvcc` en el PATH; las pruebas se hicieron en una RTX 3080 Laptop. No hay datos para A100, H100 ni RTX 4090.
- Entorno: Linux, Python 3.12, PyTorch con CUDA y toolkit compatible. El CLI compila en almacenamiento temporal y carga el modelo completo en local.
- Despliegue: no usa vLLM, llama.cpp, Ollama ni TGI; la librería es `custom-cuda` con código propio (`generate_v4_turbo.py`).
- Consumo energético: 0,5401 tok/J en modo Turbo sobre la GPU analizada (solo placa GPU; CPU y RAM fuera de la medida).
- Descargas del Hub: 74.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 2.0 4B SphereMap v4-LUT4 (este) | 2,72B (metadatos Hub) | No disponible | 0,0519 KL vs BF16; 36,9 tok/s Turbo | OpenMDW 1.1 | Hugging Face, custom-cuda |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B (según nombre) | No disponible | Profesor de referencia | Licencia NVIDIA (no detallada) | Hugging Face |
| Dory 2.0 4B SphereMap v3 | No disponible | No disponible | PPL WikiText-2 completa 16,0958 | No disponible | No disponible |
| bitsandbytes NF4 (control del estudio) | No disponible | No disponible | 0,0600 KL; 31,2 tok/s | No disponible | Interno del estudio |

## Limitaciones y advertencias

- Solo soporta inglés según el campo `language`.
- El autor marca las lecturas energéticas como "provisional uncontrolled laptop telemetry", no aptas como afirmación controlada de eficiencia; no se miden CPU ni RAM.
- Requiere Linux, CUDA con `nvcc` y revisión manual del código Python y CUDA antes de ejecutarlo; no hay soporte para entornos sin GPU NVIDIA.
- La paridad lossless demostrada (2.304/2.304 tokens) aplica a decodificación greedy v4; en muestreo estocástico no está verificado.
- Con prompts de prosa original, Suffix-PLD no encuentra coincidencias y rinde igual que Turbo (36,132 frente a 36,138 tok/s).
- Riesgo de alucinación: no se documenta en la información disponible.
- Sesgos conocidos: no documentados.
- Restricciones comerciales: la licencia OpenMDW 1.1 debe consultarse; el modelo base NVIDIA tiene su propia licencia no detallada en la información disponible.
- No es un fork mantenido por NVIDIA: el autor es un usuario independiente (ahrazzle), con 0 likes y 74 descargas a la fecha.
- Sin datos sobre longitud de contexto máxima ni de rendimiento fuera de la RTX 3080 Laptop.
- El checkpoint más reciente se creó el 28 de diciembre de 2026; puede haber cambios sin aviso.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4)
- [Modelo base NVIDIA Nemotron Labs Dory 2.0 4B BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
- [Recibo de verificación (relativo al repo): ./verification_receipt.json](https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4/blob/main/verification_receipt.json)
- [Estudio de cuantización (relativo al repo): ./FINDINGS.md](https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4/blob/main/FINDINGS.md)
- [Licencia local (relativo al repo): ./LICENSE](https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4/blob/main/LICENSE)
