# carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed

## Resumen

LDLM 1.3B r8 es un modelo de lenguaje de difusión enmascarada (masked diffusion, no autorregresivo) publicado por carry-looped-diffusion, que combina una arquitectura de transformer "en bucle" (recurrent depth) con un objetivo de denoising iterativo. El modelo intercala 8 capas de preludio, un bloque recurrente de 8 capas que se itera una media de 8 veces y 8 capas de coda, sumando 1.339.869.696 parámetros únicos con un contexto de entrenamiento de 2048 tokens.

Es un artefacto de investigación cuyo interés principal es metodológico: se publica junto a un control no recurrente (mdm-1.3b-mix2-packed) idéntico en datos, presupuesto de tokens, optimizador y semilla, que difiere solo en la ausencia del bloque recurrente (0,35 % de diferencia en parámetros). El experimento demuestra que la profundidad recurrente, combinada con el "carry" del estado del bucle entre pasos de denoising, aproximadamente duplica la precisión en GSM8K-CoT respecto al control a igual número de parámetros y tokens.

El modelo está entrenado sobre 104 B tokens de un mix 80 % FineWeb-Edu / 20 % Nemotron, con licencia MIT, y requiere código propio (parcae_lm) para cargarse: no es compatible con transformers ni con el repositorio upstream de Parcae.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada con profundidad recurrente (8 capas preludio / 8 capas recurrentes iteradas / 8 capas coda); `parcae-xlarge-1_3b` |
| Parámetros totales | 1.339.869.696 (únicos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | No disponible (pesos publicados en fp32; no se documentan cuantizaciones probadas) |
| Idiomas soportados | No disponible (dataset en inglés: FineWeb-Edu y Nemotron) |
| Licencia | MIT (con obligaciones de atribución heredadas de FineWeb-Edu, ODC-By 1.0, y términos de NVIDIA para Nemotron) |
| Formato de pesos | `pytorch_model.bin` (fp32) + `config.json` + tokenizer (`tokenizer.json`, `token_bytes.pt`, vocabulario 32769, con padding a 32832) |

Otras especificaciones: `n_embd` 1536, 12 cabezas de atención, dimensión intermedia 6144, RMSNorm, activación ReLU², RoPE, QK-norm activado, embeddings atados y sin sesgos.

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusión enmascarada con un bloque recurrente central. Las 8 capas de preludio procesan la entrada, el bloque de 8 capas se aplica repetidamente (media de 8 iteraciones en entrenamiento, con profundidad media de retropropagación de 4) y las 8 capas de coda producen la salida. El esquema de muestreo de la recurrencia es `poisson-truncated-full` por secuencia, con inyección `diagonal`, inicialización de estado `like-init` y normalización en el preludio. No hay normalización en la ruta recurrente: el radio del estado es un punto fijo emergente y se espera que el estado del bucle crezca con las iteraciones.

El entrenamiento usa objetivo de difusión enmascarada (MDM) sobre 104 B tokens (secuencia de 2048), con datos `mix2` (80 % FineWeb-Edu / 20 % Nemotron) en formato concat-packed y una sola pasada. El optimizador es Muon + AdamW: AdamW con lr 6e-3, betas (0.8, 0.95), eps 1e-10 y weight decay 0.0; Muon con lr 8e-3, rampa de momento 0.85→0.95 en 300 pasos y weight decay decaído de 0.2 a 0. Schedule trapezoidal con 50 % de cooldown, batch global de 256 secuencias (micro 8, grad-accum 1), semilla 42 y 198.363 pasos de optimizador. La innovación destacable es el "carry": propagar el estado del bucle entre pasos de denoising en lugar de reiniciarlo, lo que según el paper mejora el rendimiento en ~1,5 pp y es imprescindible declarar junto con el número de iteraciones `S` para que cualquier resultado sea interpretable.

## Capacidades

- Generación de texto mediante denoising iterativo (difusión enmascarada), no mediante decodificación autorregresiva.
- Razonamiento matemático de cadena de pensamiento (GSM8K-CoT, evaluación 8-shot), aunque con precisión absoluta baja.
- Rellenado de huecos (pipeline `fill-mask`): el modelo está entrenado para reconstruir tokens enmascarados con contexto bidireccional.
- Profundidad de cómputo ajustable en inferencia mediante el número de iteraciones del bucle `S` (por ejemplo, S=2 o S=8) y el modo carry on/off.
- Capacidad multilingüe: no disponible; el entrenamiento es en inglés.
- Tool calling / function calling: no disponible (sin instruction tuning).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de producto; el multi-paso existe solo a nivel de pasos de denoising.
- Capacidades especiales: ninguna de visión, audio o modo thinking; es un modelo de investigación sin alineación.

## Casos de uso

- Investigación sobre profundidad recurrente en modelos de difusión: reproducir la comparación looped vs. no-looped con el control publicado y el harness de evaluación del repositorio, verificando la ganancia en GSM8K-CoT a igualdad de parámetros y tokens.
- Estudio del efecto del "carry" de estado: medir el punto de operación carry-on frente a carry-off (diferencia de ~1,5 pp) y su interacción con `S`, usando el sampler de denoising incluido en el código.
- Experimentos de eficiencia de cómputo adaptativo: evaluar la degradación al reducir `S` de 8 a 2, donde la ventaja frente al control desaparece (Δ −0,83 pp, p=0,152 no significativo), para caracterizar el mínimo de iteraciones útil.
- Rellenado de texto enmascarado en pipelines de investigación: usar el pipeline `fill-mask` para tareas de reconstrucción de tokens con contexto bidireccional en corpus en inglés, aprovechando que el modelo no es causal.
- Banco de pruebas de infraestructura de inferencia no autorregresiva: integrar `parcae_lm` en un stack de serving para medir latencia y throughput de un sampler de difusión con 256 pasos de generación frente a decodificación autorregresiva.
- Línea base para ablaciones de arquitectura: servir como referencia looped en estudios sobre normalización de la ruta recurrente (el modelo carece de ella) o sobre saturación de profundidad (curva sin reutilización saturada hacia S=16 en brazos relacionados).
- Docencia y divulgación sobre modelos de difusión para lenguaje: ilustrar con un checkpoint pequeño (1,3 B) y código abierto la diferencia entre objetivos causales y de difusión enmascarada, incluido el error silencioso de cargar con `causal=True`.

## Benchmarks y rendimiento

GSM8K-CoT, 8-shot, 1319 ítems, 256 pasos de generación. `S` es el número de iteraciones del bucle en inferencia; *carry* indica si el estado del bucle se propaga entre pasos de denoising.

| Profundidad | Carry | Strict | Flexible |
|---|---|---|---|
| S=8 (profundidad de entrenamiento) | off | 5.00 | 6.75 |
| S=8 | on | 6.52 | 8.34 |
| S=2 | off | 1.74 | 2.43 |
| S=2 | on | 5.38 | 7.28 |
| Control no recurrente | — | 2.58 | 3.79 |

Prueba exacta de McNemar emparejada contra el control no recurrente sobre los mismos 1319 ítems:

| Contraste | Δ (pp) | p exacta |
|---|---|---|
| S=8 carry off | +2.43 | 7.3e-04 |
| S=8 carry on | +3.94 | 3.3e-07 |
| S=2 carry off | −0.83 | 0.152 (no significativo) |

La ventaja es dependiente de la profundidad: a S=2 desaparece. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos fp32 de 1,34 B parámetros, el checkpoint ocupa aproximadamente 5,4 GB (tamaño del repo); en fp32 se necesita del orden de 6-8 GB de VRAM incluyendo activaciones y buffers del sampler, y menos si se convierte a fp16/bf16 (no se documentan cuantizaciones probadas).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp32; A100, H100 o RTX 4090 son adecuadas y sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; no se han publicado mediciones específicas.
- Opciones de despliegue: no es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI en la información disponible; requiere clonar el repositorio de código `sdi1100041/carry-looped-diffusion` en `PYTHONPATH` y cargar con `parcae_lm.from_pretrained(..., device="cuda")`. El repositorio upstream `sandyresearch/parcae` no puede cargar estos checkpoints (su clase de configuración no tiene el campo `causal` y lanza `TypeError`).
- Latencia y throughput: no disponibles; la evaluación usa 256 pasos de generación por ítem, lo que implica un coste de inferencia muy superior al de una generación autorregresiva de longitud equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-CoT strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LDLM 1.3B r8 (este) | 1,34 B | 2048 | 5.00 (S=8, carry off) / 6.52 (carry on) | MIT | Hugging Face + repo propio |
| MDM 1.3B mix2-packed (control no recurrente) | 1,34 B | 2048 | 2.58 | MIT | Hugging Face |
| Modelos de difusión enmascarada de tamaño similar (p. ej. familia MDLM/Dream) | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa publicada es con el control no recurrente del mismo autor, que comparte datos, tokens, optimizador y schedule y difiere solo en el bloque recurrente; la ventaja de este modelo a S=8 es de +2,43 pp (carry off) y +3,94 pp (carry on). No se dispone de datos comparativos con otras familias de modelos de difusión o autorregresivos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no un producto: sin instruction tuning, sin trabajo de seguridad y sin alineación.
- Precisión absoluta baja en GSM8K para ambos brazos; el valor del release está en el contraste looped vs. no-looped, no en los números absolutos.
- Sin normalización en la ruta recurrente: el radio del estado es un punto fijo emergente y se espera que el estado del bucle crezca con las iteraciones.
- La profundidad no ayuda indefinidamente: en brazos relacionados la curva sin reutilización satura hacia S=16.
- Riesgo operativo crítico: `causal` es `False` en el `config.json`; construir la configuración por nombre en lugar de cargar con `from_pretrained` hace que el modelo se ejecute como LM causal (un token enmascarado solo ve su contexto izquierdo) sin lanzar error, degradando el rendimiento y habiendo invalidado mediciones previas en esta familia de checkpoints.
- Cualquier resultado carece de sentido si no se declaran `S` y el modo carry; mezclar convenciones produce números incorrectos.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de difusión sin alineación, cabe esperar generaciones incoherentes fuera de la distribución de entrenamiento.
- Idiomas: entrenado solo con datos en inglés (FineWeb-Edu y Nemotron); no hay soporte multilingüe documentado.
- Licencia: MIT para los pesos, pero FineWeb-Edu (ODC-By 1.0) exige atribución y Nemotron está sujeto a los términos de NVIDIA; quien redistribuya los pesos o derivados debe mantener esos créditos.
- La arquitectura proviene del código upstream Parcae (MIT, (c) 2026 Hayden Prairie), pero estos pesos no son un release oficial de Parcae.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos de FineWeb-Edu y Nemotron.

## Enlaces

- Hugging Face: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed
- Control no recurrente: https://huggingface.co/carry-looped-diffusion/mdm-1.3b-mix2-packed
- Paper (arXiv:2612.24815): https://arxiv.org/abs/2612.24815
- Código (loaders, sampler, harness): https://github.com/sdi1100041/carry-looped-diffusion
- Repositorio upstream Parcae (no compatible con estos checkpoints): https://github.com/sandyresearch/parcae
