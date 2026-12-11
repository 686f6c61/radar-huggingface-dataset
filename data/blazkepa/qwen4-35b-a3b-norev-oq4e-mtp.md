# blazkepa/Qwen4-35B-A3B-norev-oQ4e-MTP

## Resumen

Qwen4-35B-A3B-norev es una modificación de pesos (weight edit) del modelo Qwen4-35B-A3B en su versión cuantizada oQ4e con cabeza MTP, publicada por el usuario blazkepa. No se trata de un reentrenamiento ni de un fine-tuning convencional: el autor ha eliminado parcialmente una dirección concreta del flujo residual (capa 32) que el modelo escribe justo antes de iniciar una frase de revisión ("Hmm", "Wait", "Actually"). El objetivo es reducir el exceso de auto-cuestionamiento en el modo de razonamiento y, con ello, acortar el número de tokens generados sin degradar sustancialmente la precisión.

El modelo se distribuye en formato MLX y está pensado para Apple Silicon, con la librería oMLX. Conserva la arquitectura del modelo base (MoE con atención híbrida y Gated DeltaNet, más cabeza MTP para decodificación especulativa), pero modifica 122 módulos que escriben al residual: proyecciones de salida de atención y Gated DeltaNet, `down_proj` de expertos compartidos y enrutados, proyecciones de valor de n-gramas y embeddings de tokens. El resultado declarado es una reducción de frases de revisión de ~8,5 a ~2,4 por cada 1.000 tokens y un 28 % menos de tokens en tareas de código.

Es relevante para quienes ya ejecutan Qwen4-35B-A3B en Macs de gama media (64 GB o menos) y quieren respuestas más concisas y menor consumo de tokens, a costa de una posible pérdida de uno a tres puntos en benchmarks de código. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención + Gated DeltaNet) con cabeza MTP; edición de pesos sobre el base |
| Parametros totales | 56.823.261.843 (según safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | hasta 65.536 tokens en las pruebas del autor; contexto nativo del base no disponible |
| Tipos de cuantizacion | oQ4e (4 bits), con `down_proj` de expertos enrutados en 8 bits |
| Idiomas soportados | en (inglés); el autor menciona que el conocimiento y el polaco no cambian respecto al base |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 40,6 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mezcla de atención clásica y capas Gated DeltaNet (atención lineal recurrente), e incluye una cabeza MTP (multi-token prediction) para decodificación especulativa. La versión aquí publicada no reentrena el modelo: parte de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` y aplica una ortogonalización de pesos a escala 0,5 sobre una dirección `u` calculada en la capa 32. La fórmula aplicada es W ← W − 0,5 · u uᵀ W en cada módulo que escribe al flujo residual, y E ← E − 0,5 · E u uᵀ en los embeddings.

La dirección `u` se obtuvo muestreando el pensamiento del base en problemas de entrenamiento, localizando los inicios de frases de revisión y tomando el estado oculto un token antes del inicio (donde se toma la decisión), con inicios de frase sin revisión como control. El autor indica que una variante calculada sobre el propio token "Wait" codificaba principalmente "este token es Wait" y apenas afectaba al razonamiento, por lo que se descartó. Todo lo demás, incluido `lm_head`, el codificador de visión y la cabeza MTP, es idéntico byte a byte al base. No se documentan datos de entrenamiento adicionales ni RLHF/DPO en esta edición.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con menos frases de auto-revisión que el base.
- Generación de código y resolución de problemas de programación (evaluado en LiveCodeBench).
- Razonamiento matemático y de conocimiento general (el autor afirma que conocimiento y polaco se mantienen).
- Capacidades de visión heredadas del base (el codificador de visión no se modifica).
- Decodificación especulativa mediante cabeza MTP, activada en las pruebas del autor.
- Soporte multilingüe limitado según la model card (idioma declarado: inglés; el autor menciona polaco sin cambios).
- Tool calling y uso agéntico: no documentado explícitamente en la información disponible, aunque se hereda del base.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo mantiene la precisión del base en LiveCodeBench (65-69 de 100 frente a 65-68) generando menos tokens, lo que reduce el tiempo por respuesta en flujos interactivos.
- Autocompletado y generación en IDE con ventana de 64k: útil para tareas donde el modelo base agotaba el límite de 64k (6-9 respuestas frente a 2-3 en norev), lo que se traduce en menos truncamientos.
- Razonamiento con presupuesto de tokens ajustado: al escribir menos tokens (0,86 M frente a 1,30 M en el primer par de ejecuciones), encaja en pipelines con límites de coste o latencia por consulta.
- Experimentación en investigación sobre edición de pesos: sirve como caso reproducible de ortogonalización de direcciones en el residual para estudiar el comportamiento de revisión en modelos de razonamiento.
- Despliegue en Macs de 64 GB o menos: el autor lo posiciona explícitamente para equipos pequeños donde no caben sus modelos Flash-Next.
- Evaluación comparativa de estrategias de thinking: permite medir el efecto de suprimir frases de revisión sobre precisión y longitud de respuesta en tareas de código.
- Uso en entornos con requisito de licencia permisiva: Apache 2.0 facilita integración comercial, sujeta a las condiciones del modelo base.

## Benchmarks y rendimiento

LiveCodeBench, subconjunto fijo de 100 tareas de release_v6 (23 fáciles / 31 medias / 46 difíciles), todos los tests deben pasar, thinking activado, temperatura 1,0, top_p 0,95, top_k 20, hasta 65.536 tokens. Resultados del autor sobre las 61 tareas re-ejecutadas:

| 61 tareas | 16k | 32k | 64k | en el límite de 64k | tokens | revisiones / 1.000 tokens |
|---|---|---|---|---|---|---|
| base, primer par | 28 / 23 | 36 / 31 | 44 / 41 | 6 / 9 | 1,30 M / 1,48 M | 7,8 / 8,4 |
| norev, primer par | 34 / 34 | 38 / 39 | 40 / 44 | 3 / 2 | 0,86 M / 0,83 M | 2,4 / 2,3 |
| base, segundo par (oMLX 0.8.6rc1) | 28 / 29 | 33 / 34 | 38 / 40 | 11 / 11 | 1,40 M / 1,46 M | 8,8 / 8,6 |
| norev, segundo par | 27 / 27 | 35 / 32 | 36 / 32 | 3 / 3 | 0,73 M / 0,66 M | 2,5 / 2,4 |

Sobre las 100 tareas, el primer par da 65 y 69 para norev frente a 68 y 65 para el base, con 1,59 M y 1,52 M tokens frente a 2,06 M y 2,25 M. El autor estima la diferencia en 64k en −2,8 tareas (intervalo bootstrap del 95 %: −7,8 a +2,2) sobre las 61 tareas, sin poder distinguirla de un empate. La velocidad declarada es de 131 tok/s frente a 136 tok/s del base (oMLX 0.8.5, un solo stream, MTP activado, 768 tokens de código).

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 40,6 GB en disco; en Apple Silicon se comparte con el sistema, por lo que se recomienda al menos 48-64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (probado en MacBook Pro M5 Max de 128 GB, macOS 26); no se documenta soporte para A100, H100 ni RTX 4090 en esta versión MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria suficiente; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: oMLX 0.8.5 (probado), con MTP activado; requiere Trust Remote Code. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: 131 tok/s en un solo stream con MTP activado; por respuesta es más rápido que el base porque genera menos tokens.
- Almacenamiento: 40,6 GB en disco (frente a 35,2 GB del base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench (100 tareas, primer par) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-norev (este) | 56,8 B totales (MoE) | 65k en pruebas | 65 / 69 | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-oQ4e-mtp (base) | 56,8 B totales (MoE) | 65k en pruebas | 68 / 65 | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.8-Flash-Next-Brisk-Coder-oQ4e-MTP | no disponible | no disponible | no disponible (el autor lo considera claramente superior en código con 64 GB o más) | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-Brisk-oQ4e-MTP | no disponible | no disponible | no disponible (el autor lo considera aún mejor con 128 GB) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La puntuación en LiveCodeBench es igual o ligeramente inferior al base: el autor estima −2,8 tareas sobre 61 (−7,8 a +2,2), sin poder descartar un empate; los pares de ejecuciones varían hasta 8 tareas, probablemente por azar.
- El primer par de ejecuciones se usó para elegir la escala y decidir la publicación, por lo que puede favorecer al modelo (sesgo de selección reconocido por el autor).
- Los números son comparables solo entre sí, no con el leaderboard oficial de LiveCodeBench.
- Los `down_proj` de expertos enrutados se almacenan en 8 bits en lugar de 4 como precaución; el autor indica que puede no ser necesaria.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica un riesgo de seguridad en entornos no confiables.
- Idioma declarado únicamente inglés; el soporte multilingüe más allá del polaco no está documentado.
- Solo formato MLX: no hay pesos GGUF ni safetensors estándar para otras plataformas, lo que limita el despliegue fuera de Apple Silicon.
- No es sustituto de los modelos Flash-Next del mismo autor en código; para 64 GB o más, el autor recomienda Brisk-Coder.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; se heredan los del modelo base.
- Licencia Apache 2.0, sujeta en la práctica a las condiciones del modelo base del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blazkepa/Qwen4-35B-A3B-norev-oQ4e-MTP
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Brisk-Coder (recomendado por el autor para 64 GB o más): https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-Coder-oQ4e-MTP
- Brisk (recomendado para 128 GB): https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP
- Referencias arXiv citadas en los tags: arxiv:2504.07986, arxiv:2503.22048, arxiv:2406.11717
