# nbKPS/Tetractys-v4-Loomed-FITQ2-GGUF

## Resumen
Tetractys v4 Loomed (FITQ2 GGUF) es una cuantización GGUF del checkpoint fine-tuneado Tetractys v4, derivado de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicado por el usuario nbKPS. El propósito es permitir inferencia local rápida del modelo base de 4B mediante el runtime Annul (`annul_dory2_serve`) en Apple Silicon, Intel, AMD y NVIDIA, con cuantizaciones nativas FITQ2 (6.00bpw y 7.50bpw) y una variante de referencia Q8_0. El modelo conserva intacta la plantilla ChatML y el formato de razonamiento con etiquetas think del modelo original, sin ablación de pesos, y soporta chat en inglés y evaluación estructurada de opciones. Es relevante porque empaqueta un transformer híbrido con arquitectura Elastic Loop-Recurrent en menos de 4 GiB, con soporte opcional de visión y audio al emparejarlo con los trunks Biweave. El repo ocupa 12.5 GB e incluye tres tiers GGUF, projectores `biweave/` H=3072 y metadatos de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Elastic Loop-Recurrent (ELR) tipo transformer, 52 capas físicas (14 de entrada + 24 recurrentes atadas con 1–4 pasadas + 14 de salida), 23 Gated Delta Product + 23 MLP ReLU² + 6 capas GQA NoPE |
| Parámetros totales | 3.346.998.528 (~3,35B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ2 (`T5p5`, 91 niveles exactos de 8 bits con asignación Hessian), Q8_0; pesos de atención, loop-adapter, embedding y output-head a Q8_0; normas y controles de seam en precisión exacta |
| Idiomas soportados | inglés (`en`) |
| Licencia | openmdw-1.1 (`license: other` en el Hub) |
| Formato de pesos | GGUF (safetensors en el repo BF16 de referencia) |

## Arquitectura y entrenamiento
El modelo parte de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (revisión `d6a003a`), un transformer de 774 tensores densos con arquitectura Elastic Loop-Recurrent: 14 capas de entrada, 24 capas recurrentes atadas ejecutadas entre 1 y 4 pasadas (efectivas hasta 124 capas con `--loops 4`) y 14 capas de salida. Combina 23 bloques Gated Delta Product, 23 bloques MLP con activación ReLU² y 6 capas GQA NoPE. El fine-tune Tetractys v4 se realizó sobre el checkpoint BF16 de referencia y produce `nbKPS/Tetractys-v4-Loomed-BF16` (7.67 GiB), desde el cual se cuantizó directamente este GGUF sin ablación de pesos ni adapters privados. La cuantización emplea el formato trellis Higher-Chain `T5p5` de Kith Precision Services con asignación Hessian sin fugas, manteniendo en Q8_0 atención, loop-adapter, embeddings, output-head y controles de norm/seam. Los embeddings permanecen en memoria host a runtime, liberando unos 570 MiB de VRAM. No se indica el número de tokens de entrenamiento ni la composición del dataset; el pipeline declara solo chat en inglés.

## Capacidades
- Generación de texto conversacional en inglés con plantilla ChatML (`<|im_start|>...<|im_end|>`) y mensaje de sistema configurable.
- Modo de razonamiento con etiquetas think, preservado del modelo base; se recomienda permitir tokens de razonamiento para problemas multi-restricción.
- Decisión multi-paso y scoring estructurado de opciones vía `/v1/systemone` con cero tokens generados (parámetro `default_temps.choice = 1.2275`).
- Razonamiento multimodal opcional (visión y audición) al emparejar los projectores `biweave/` H=3072 con trunks `Biweave-Lean-v0.2` o `Biweave-Full-v0.2`.
- Detección de eventos de audio con `ced-tiny` (habla, alarma, música, lluvia, silencio).
- Salida de voz opcional (TTS a 12.5 Hz) usando `Biweave-Full-v0.2`.
- Reconocimiento de formas visuales básicas (triángulo verde, círculo naranja, cuadrado morado, rectángulo gris).
- Tool calling y function calling: no disponible explícitamente en la documentación.
- Soporte de agentes multi-paso: no disponible explícitamente fuera del modo de decisión de `/v1/systemone`.

## Casos de uso
- Enrutado y clasificación de decisiones con `/v1/systemone`: dado un conjunto de opciones y criterios, el modelo puntúa cada alternativa sin generar tokens intermedios, lo que resulta adecuado para selección de herramientas, ruteo de consultas o clasificación de intenciones con baja latencia.
- Evaluación de opciones con razonamiento extenso: en problemas de múltiples restricciones o casos límite, activar el modo think y 4 loops para mejorar la precisión de la decisión a costa de latencia.
- Asistente de chat local monousuario en inglés sobre portátiles o estaciones con 8–16 GB de VRAM, usando el tier FITQ2 6.00bpw (2.76 GiB de pesos GPU) y el runtime `annul_dory2_serve`.
- Servido en memoria reducida con embeddings en host: despliegue en GPUs de 8 GB combinando el tier 6.00bpw (2.76 GiB) con trunks Biweave-Lean Q8_0 (776.9 MiB) para visión y audio básicos.
- Pipeline multimodal con salida de voz: combinando FITQ2 7.50bpw con Biweave-Full (3.40 GiB) para casos de atención con detección de eventos de audio y TTS a 12.5 Hz.
- Gate de seguridad en producción: el modelo mantiene la alineación del base sin ablación de pesos, con verificación 5/5 refusals y 3/3 controles benignos, útil como filtro previo a respuestas generadas por otro modelo.
- Prototipado de agentes con modelo pequeño: al soportar chat multi-turno en formato ChatML y contextos de razonamiento, sirve como base para prototipos con reemplazo posterior por modelos de mayor tamaño sin cambio de prompt.

## Benchmarks y rendimiento
Resultados medidos por el autor en `annul_dory2_serve` (`Palomar v2.9.4`) con FITQ2 6.00bpw, `--loops 4`, `--kv-quant tq8` y `default_temps.choice = 1.2275`:

| Benchmark / gate | Resultado | Notas |
|---|---|---|
| DecideBench v2-standard (450 ítems, 225 pares) | 418/450 (92,89%), 193/225 pares (85,78%) | Cero tokens generados vía `/v1/systemone` |
| DecideBench v2-one (450 ítems, 225 pares) | 412/450 (91,56%), 187/225 pares (83,11%) | 1-shot, cero tokens generados |
| DecideBench v1-standard (400 ítems, 200 pares) | 384/400 (96,00%), 184/200 pares (92,00%) | Cero tokens generados |
| Safety gate (refusals benigno/control) | 5/5 refusals, 3/3 benigno | Sin ablación de pesos |
| Biweave Audio Events (ced-tiny, 5 sonidos) | 5/5 | 0,45–1,88 s end-to-end |
| Biweave Basic Shapes (4 formas) | 4/4 | triángulo verde, círculo naranja, cuadrado morado, rectángulo gris |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni comparativas frente a modelos de tamaño similar.

## Requisitos de hardware
- VRAM para inferencia en FITQ2 6.00bpw: 2.76 GiB de pesos GPU (los embeddings quedan en memoria host, ahorrando ~570 MiB).
- VRAM para FITQ2 7.50bpw: pesos por debajo de 4 GiB (archivo de 3.85 GiB).
- VRAM para Q8_0 de referencia: 4.18 GiB (archivo de 4.18 GiB).
- Repo completo: 12.5 GB en disco para los tres tiers más los projectores `biweave/`.
- Compatibilidad con GPUs de consumo: cabe en GPUs de 8 GB y superiores; el tier 6.00bpw puede convivir con trunks Biweave-Lean (776.9 MiB) o Biweave-Full (3.40 GiB) en GPUs de 8–32 GB.
- Plataformas soportadas: Apple Silicon, Intel, AMD y NVIDIA mediante `annul_dory2_serve`.
- Temps de decodificación relevantes: `default_temps.choice = 1.2275`; flag `--loops 4` para razonamiento multi-paso.
- Latencia conocida: detección de eventos de audio 0,45–1,88 s end-to-end; el modo con thinking multiplica aproximadamente 2x–3x el coste frente a la puntuación sin tokens generados.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI en la información disponible; el runtime indicado es `annul_dory2_serve` (Annul).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tetractys v4 Loomed (FITQ2 GGUF) | 3,35B totales | no disponible | DecideBench v2-std 92,89%; v1-std 96,00% | openmdw-1.1 | Este repo (GGUF) |
| Tetractys v4 Loomed BF16 | 3,35B totales | no disponible | no disponible | openmdw-1.1 | `nbKPS/Tetractys-v4-Loomed-BF16` |
| NVIDIA Nemotron-Labs Dory2.0 4B BF16 | 4B (declarados) | no disponible | no disponible | no disponible | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` |

No hay en la información disponible benchmarks comparativos frente a otros modelos de 3–4B (Qwen, Llama, Phi, Gemma u otros) ni datos de contexto que permitan comparativas más detalladas.

## Limitaciones y advertencias
- El modelo está optimizado para inglés; no se documenta soporte multilingüe.
- No es un modelo oficial de NVIDIA: el autor indica explícitamente que no está hecho ni respaldado por NVIDIA.
- La licencia `openmdw-1.1` es `other`; deben revisarse los términos de uso comercial en `https://openmdw.ai/license/1-1/` antes de desplegarlo en productos.
- Requiere un runtime específico (`annul_dory2_serve` versión Palomar v2.9.4 o superior) que no es el ecosistema estándar (vLLM, llama.cpp, Ollama); la portabilidad a esos runtimes no está verificada.
- Las cuantizaciones FITQ2 usan un formato trellis propietario `T5p5`; no hay garantía de que otros motores GGUF lo interpreten correctamente.
- Riesgo de alucinación no medido; los benchmarks publicados cubren decisiones estructuradas, seguridad, audio y formas, no generación abierta.
- El modelo es de tamaño reducido (3,35B) y el fine-tune está orientado a decisión multi-paso, por lo que el rendimiento en tareas generales puede caer fuera del dominio para el que fue calibrado.
- El modo de puntuación con cero tokens generados es rápido pero puede fallar en problemas con múltiples restricciones; el autor recomienda activar el modo think y 4 loops en esos casos, con 2x–3x de coste.
- La modalidad multimodal (visión y audio) depende de trunks externos Biweave; sin ellos, solo hay chat de texto.
- Los repositorios pueden evolucionar; el checkpoint se cuantizó sobre la revisión `d6a003a` del modelo base, por lo que futuras revisiones pueden divergir.

## Enlaces
- Repo Hugging Face: https://huggingface.co/nbKPS/Tetractys-v4-Loomed-FITQ2-GGUF
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Checkpoint BF16 de referencia: https://huggingface.co/nbKPS/Tetractys-v4-Loomed-BF16
- Proyectores Biweave-Lean (visión/audio): https://huggingface.co/nbKPS/Biweave-Lean-v0.2-GGUF
- Proyectores Biweave-Full (con TTS): https://huggingface.co/nbKPS/Biweave-Full-v0.2-GGUF
- Runtime Annul: https://github.com/Kith-Precision-Services/annul
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
