# carry-looped-diffusion/mdm-1.3b-mix2-packed

## Resumen

MDM 1.3B (mix2-packed) es un modelo de lenguaje de difusión enmascarada (masked diffusion model, MDM) de 1.335 millones de parámetros desarrollado por el grupo carry-looped-diffusion. Se publica como el brazo de control no recurrente de un estudio sobre modelos de difusión con bloques recurrentes ("looped diffusion language models"): comparte arquitectura base, datos, presupuesto de tokens y optimizador con su pareja recurrente `ldlm-1.3b-r8-mix2-packed`, diferenciándose únicamente en la ausencia de bloque recurrente.

La arquitectura es un transformer plano de 24 capas con `n_embd` 1536, 12 cabezas, dimensión intermedia 6144, RMSNorm, activación ReLU², RoPE, QK-norm y embeddings atados, entrenado con objetivo de difusión enmascarada sobre 104.000 millones de tokens (secuencia de 2048) de una mezcla 80 % FineWeb-Edu / 20 % Nemotron. No es un modelo causal: `causal=False` en su configuración, por lo que se usa con pipeline `fill-mask` y un sampler de denoising específico.

Su relevancia es estrictamente investigadora: sirve como referencia experimental para medir el efecto de la recurrencia en modelos de difusión de lenguaje, no como modelo listo para producción. No tiene ajuste por instrucciones, ni alineamiento, ni trabajo de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer plano (gpt-xlarge-1_3b), 24 capas, n_embd 1536, 12 cabezas, intermediate 6144, RMSNorm, ReLU², RoPE, QK-norm, embeddings atados, sin biases; objetivo masked diffusion (MDM) |
| Parámetros totales | 1.335.146.496 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch, fp32); tokenizer en `tokenizer.json` y `token_bytes.pt` (vocab 32769, padded a 32832) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only plano con 24 capas, dimensión de embedding 1536, 12 cabezas de atención, dimensión intermedia 6144, normalización RMSNorm, activación ReLU², RoPE, QK-norm activada y embeddings atados. Se entrena con objetivo de difusión enmascarada (MDM), no con modelado autoregresivo causal: la configuración declara explícitamente `causal=False`. Esto implica que la inferencia requiere un sampler de denoising iterativo (el repositorio de código incluye el sampler y el harness de evaluación).

El entrenamiento consumió 104.000 millones de tokens con longitud de secuencia 2048, sobre el dataset `mix2-fwe80-nem20-195b` (80 % FineWeb-Edu, 20 % Nemotron), concat-packed en una sola pasada. El batch fue de 256 secuencias globales (micro-batch 16, grad-accum 1) y el optimizador combinó Muon (lr 8e-3, momentum ramp 0.85→0.95 en 300 pasos, weight decay decayendo de 0.2 a 0) y AdamW (lr 6e-3, betas 0.8/0.95, eps 1e-10, weight decay 0). El schedule fue trapezoidal con 50 % de cooldown, semilla 42, y se completaron 198.363 pasos de optimizador. La innovación técnica del proyecto no reside en este checkpoint, sino en su pareja recurrente (`parcae-xlarge-1_3b`, 8 prelude / 8 recurrent / 8 coda), que difiere en solo un 0,35 % de parámetros y permite aislar el efecto de la recurrencia.

## Capacidades

- Generación de texto mediante denoising iterativo (masked diffusion), no mediante decodificación autoregresiva.
- Relleno de huecos (pipeline `fill-mask`) y generación con número configurable de pasos de denoising (256 pasos en la evaluación publicada).
- Razonamiento matemático de cadena de pensamiento (GSM8K-CoT, 8-shot), con rendimiento bajo en términos absolutos.
- Capacidad multilingüe: no documentada; el entrenamiento se basa en FineWeb-Edu y Nemotron, predominantemente en inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento explícito, visión o audio: no disponible.
- No incluye ajuste por instrucciones ni alineamiento.

## Casos de uso

- Investigación sobre modelos de difusión de lenguaje: reproducir el experimento de control no recurrente frente al modelo recurrente (`ldlm-1.3b-r8-mix2-packed`) para medir el efecto de la recurrencia con parámetros y tokens igualados.
- Estudio de decodificación por denoising: analizar cómo varía la calidad de generación con el número de pasos (el paper evalúa 256 pasos y distintas profundidades S=2 y S=8 en el brazo recurrente).
- Benchmarking de samplers de difusión enmascarada: usar el checkpoint como sujeto de prueba para comparar estrategias de enmascarado, número de pasos y criterios de parada temprana.
- Relleno de texto (fill-mask) en tareas de investigación: aprovechar el pipeline `fill-mask` para estudiar el comportamiento del modelo en predicción de tokens enmascarados.
- Reproducción de resultados del paper arXiv:2612.24815: el checkpoint permite replicar la tabla de GSM8K-CoT (2,58 estricto / 3,79 flexible) con el harness de evaluación del repositorio.
- Docencia y divulgación sobre modelos de difusión: ilustrar las diferencias prácticas entre un LM causal y un MDM, incluido el riesgo de cargar mal la configuración (`causal=True` por defecto) y degradar silenciosamente el modelo.
- Estudio de la procedencia de datos y atribución: analizar el efecto de la mezcla FineWeb-Edu/Nemotron en un presupuesto de 104 B tokens.

## Benchmarks y rendimiento

GSM8K-CoT, 8-shot, 1319 ítems, 256 pasos de generación:

| Modelo | Profundidad | Carry | Estricto | Flexible |
|---|---|---|---|---|
| MDM 1.3B (este modelo, no recurrente) | — | — | 2,58 | 3,79 |
| Pareja recurrente | S=8 (profundidad entrenada) | off | 5,00 | 6,75 |
| Pareja recurrente | S=8 | on | 6,52 | 8,34 |
| Pareja recurrente | S=2 | off | 1,74 | 2,43 |
| Pareja recurrente | S=2 | on | 5,38 | 7,28 |

Prueba exacta de McNemar emparejada sobre los mismos 1319 ítems frente a este modelo:

| Contraste | Δ (pp) | p exacto |
|---|---|---|
| Recurrente S=8, carry off | +2,43 | 7,3e-04 |
| Recurrente S=8, carry on | +3,94 | 3,3e-07 |
| Recurrente S=2, carry off | −0,83 | 0,152 (no significativo) |

A profundidad entrenada (S=8) el modelo recurrente aproximadamente duplica el GSM8K del modelo plano con igual número de parámetros y tokens. A profundidad 2 la ventaja desaparece: un modelo recurrente al que no se le permite iterar no supera a este modelo no recurrente. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos en fp32: el repositorio ocupa 5,3 GB, lo que corresponde a ~5,34 GB de pesos (1.335 M parámetros × 4 bytes) más tokenizer y configuración.
- VRAM estimada para inferencia en fp32: ~5,5-6 GB solo para pesos, más activaciones del sampler de denoising (secuencia 2048, 24 capas); presupuesto realista de 8-12 GB en fp32.
- VRAM estimada en fp16/bf16 (si se convierte): ~2,7 GB de pesos, ~4-6 GB con activaciones.
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM para fp32 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 no son necesarias para inferencia, pero sí útiles para reproducir el entrenamiento.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp32; en GPUs de 8 GB conviene convertir a bf16.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI, llama.cpp ni Ollama. Requiere el paquete `parcae_lm` del repositorio `github.com/sdi1100041/carry-looped-diffusion` en `PYTHONPATH` y cargar con `parcae_lm.from_pretrained(..., device="cuda")`. El Parcae upstream (`sandyresearch/parcae`) no puede cargar estos checkpoints porque su clase de configuración carece del campo `causal` y lanza `TypeError`.
- Latencia y throughput: no disponibles en la información proporcionada; la evaluación usa 256 pasos de denoising por secuencia, lo que implica un coste de inferencia muy superior al de un LM causal de tamaño equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDM 1.3B (este modelo) | 1.335 M | 2048 | Masked diffusion, no causal | MIT | Hugging Face, requiere `parcae_lm` |
| ldlm-1.3b-r8-mix2-packed | 1.340 M | 2048 | Masked diffusion con bloque recurrente | MIT | Hugging Face, requiere `parcae_lm` |
| Parcae upstream (sandyresearch/parcae) | no disponible | no disponible | Framework de modelos recurrentes | MIT | GitHub; no carga estos checkpoints |

No se dispone de comparativas con modelos de difusión de lenguaje de otros autores en la información proporcionada. Frente a su pareja recurrente, la diferencia es de 0,35 % en parámetros y de 2,43-3,94 puntos porcentuales en GSM8K a profundidad entrenada.

## Limitaciones y advertencias

- Artefacto de investigación, no un producto: sin ajuste por instrucciones, sin alineamiento y sin trabajo de seguridad.
- Precisión absoluta baja en GSM8K (2,58 estricto / 3,79 flexible); el modelo está pensado para el contraste experimental, no para uso final.
- Riesgo de degradación silenciosa: si se construye la configuración por nombre en lugar de cargar el `config.json` publicado, `causal` toma el valor `True` por defecto, se cargan 0 claves faltantes y 0 inesperadas, y el modelo se ejecuta como LM causal con calidad degradada sin lanzar ningún error. Hay que cargar siempre con `from_pretrained`.
- Incompatibilidad con `transformers` y con el Parcae upstream; requiere el repositorio de código específico.
- Sesgos conocidos: no documentados, pero el entrenamiento con FineWeb-Edu y Nemotron introduce los sesgos propios de esos corpus, predominantemente en inglés.
- Idiomas: no se documenta soporte multilingüe; el uso fuera de inglés no está avalado.
- Licencia MIT para los pesos, pero los datos de entrenamiento imponen obligaciones adicionales: FineWeb-Edu se distribuye bajo ODC-By 1.0 (requiere atribución) y el componente Nemotron está sujeto a los términos de NVIDIA. Cualquier redistribución de los pesos o de derivados debe mantener esas atribuciones.
- Entrenado con un RNG compartido entre los sorteos de máscara del MDM; ver las notas del proyecto.
- La ventaja del brazo recurrente desaparece a profundidad 2 (diferencia de −0,83 pp, p=0,152, no significativa), por lo que la conclusión del paper debe leerse con esa cautela.
- No hay datos publicados de cuantización, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carry-looped-diffusion/mdm-1.3b-mix2-packed
- Pareja recurrente: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed
- Repositorio de código: https://github.com/sdi1100041/carry-looped-diffusion
- Parcae upstream: https://github.com/sandyresearch/parcae
- Paper: https://arxiv.org/abs/2612.24815
