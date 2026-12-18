# carry-looped-diffusion/mdm-1.3b-mix2-packed

## Resumen

MDM 1.3B (mix2-packed) es un modelo de lenguaje de difusión enmascarada (masked diffusion model, MDM) de 1.335 millones de parámetros desarrollado por el grupo de investigación carry-looped-diffusion. Se trata del brazo de control no recurrente de un estudio controlado sobre "looping" en modelos de difusión: comparte exactamente datos, presupuesto de tokens (104 B), optimizador y calendario con su pareja recurrente `ldlm-1.3b-r8-mix2-packed`, diferenciándose únicamente en la ausencia de bloque recurrente.

La arquitectura es un transformer plano de 24 capas con `n_embd` 1536, 12 cabezas, RMSNorm, activación ReLU², RoPE, QK-norm y embeddings atados, entrenado con objetivo de difusión enmascarada no causal (`causal=False`) sobre una mezcla 80 % FineWeb-Edu / 20 % Nemotron. Su relevancia es metodológica: sirve como referencia para medir cuánto aporta realmente el bucle recurrente en igualdad de parámetros y tokens.

No es un modelo de producto: carece de ajuste por instrucciones, alineamiento o trabajo de seguridad, y su pipeline declarado es `fill-mask`. Su uso previsto es la investigación comparativa sobre arquitecturas de difusión para lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer plano de 24 capas (`gpt-xlarge-1_3b`), no causal, difusión enmascarada |
| Parametros totales | 1.335.146.496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (fp32) + `config.json` + tokenizador (`tokenizer.json`, `token_bytes.pt`, vocab 32769, pad a 32832) |
| Libreria | `parcae_lm` (no compatible con `transformers`) |
| Tamano del repo | 5.3 GB |
| Pipeline | `fill-mask` |
| Dimension de embedding | 1536 |
| Cabezas de atencion | 12 |
| Dimension intermedia | 6144 |
| Normalizacion / activacion | RMSNorm / ReLU² |
| Posicional | RoPE |
| QK-norm | Activado |
| Embeddings atados | Si |
| Sesgos | Ninguno |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 24 capas con dimensión de embedding 1536, 12 cabezas de atención, capa intermedia de 6144, RMSNorm, activación ReLU², RoPE, QK-norm activado, embeddings atados y sin sesgos en las proyecciones. El objetivo de entrenamiento es difusión enmascarada (MDM): el modelo predice tokens enmascarados de forma iterativa, no de izquierda a derecha, por lo que la bandera `causal` es `False`. La longitud de secuencia durante el entrenamiento fue de 2048 tokens.

El entrenamiento consumió 104 B tokens sobre el dataset `mix2` (`mix2-fwe80-nem20-195b`), compuesto por un 80 % de FineWeb-Edu y un 20 % de Nemotron, en una sola pasada y con empaquetado por concatenación (concat-packed). El batch global fue de 256 secuencias (micro-batch 16, acumulación de gradiente 1), con optimizador Muon + AdamW: AdamW con lr 6e-3, Muon con lr 8e-3, betas (0.8, 0.95), epsilon 1e-10, weight decay 0.0 en AdamW, rampa de momento de Muon de 0.85 a 0.95 en 300 pasos y decaimiento de weight decay de 0.2 a 0. Semilla 42. Se completaron 198.363 pasos de optimizador con un calendario trapezoidal con 50 % de cooldown.

La única diferencia respecto a su pareja recurrente (`ldlm-1.3b-r8-mix2-packed`) es la ausencia de bloque recurrente: esta versión tiene 24 capas planas, mientras que la pareja usa 8 capas de prelude, 8 recurrentes y 8 de coda. La diferencia en número de parámetros únicos es de solo 0,35 % (1.335.146.496 frente a 1.339.869.696), lo que convierte al bucle en el único eje experimental. Cabe señalar que el entrenamiento usó un RNG compartido entre los sorteos de máscara del MDM.

## Capacidades

- Generación de texto mediante decodificación por difusión enmascarada iterativa (no autorregresiva).
- Rellenado de huecos (`fill-mask`) sobre secuencias con tokens enmascarados.
- Razonamiento aritmético básico evaluado con GSM8K-CoT en modo few-shot (8 ejemplos).
- No dispone de ajuste por instrucciones ni de modo de razonamiento conversacional.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso guiado.
- Capacidades multilingües: no disponibles; no se documenta composición lingüística del dataset.
- Capacidades de visión o audio: no disponibles.
- Modelo no causal: no es adecuado para generación autorregresiva clásica sin adaptar el procedimiento de muestreo.

## Casos de uso

- Estudio comparativo de arquitecturas de difusión: usar este modelo como brazo de control no recurrente frente a `ldlm-1.3b-r8-mix2-packed` para aislar el efecto del bloque recurrente manteniendo parámetros, tokens y optimizador constantes.
- Investigación sobre decodificación por difusión: probar distintos números de pasos de generación (por ejemplo, 256 pasos como en la evaluación GSM8K-CoT) y analizar la relación entre pasos y precisión en tareas de razonamiento.
- Rellenado de texto enmascarado en corpus científicos o educativos: el modelo fue entrenado con un 80 % de FineWeb-Edu, por lo que puede emplearse en experimentos de reconstrucción de pasajes con huecos sobre texto de estilo educativo.
- Reproducción de resultados de un paper o nota técnica: el repo incluye configuración, tokenizador y pesos fp32, lo que permite reproducir la línea base de 2,58 % estricto en GSM8K-CoT descrita por los autores.
- Análisis de sensibilidad a la máscara: al ser un MDM, permite estudiar cómo varía la calidad de la reconstrucción según la tasa de enmascarado y el calendario de ruido.
- Banco de pruebas para infraestructura de inferencia no autorregresiva: útil para validar integraciones de `parcae_lm` y comparar el coste computacional de la decodificación por difusión frente a la autorregresiva.
- Docencia e investigación académica sobre modelos de difusión para lenguaje: el tamaño de 1,3 B y la licencia MIT facilitan su uso en entornos universitarios con GPU de gama alta.

## Benchmarks y rendimiento

Evaluación publicada por los autores: GSM8K-CoT, 8-shot, 1319 ítems, 256 pasos de generación.

| Modelo | Profundidad | Carry | Estricto | Flexible |
|---|---|---|---|---|
| Este modelo (no recurrente) | — | — | 2,58 | 3,79 |
| Pareja recurrente | S=8 (profundidad de entrenamiento) | off | 5,00 | 6,75 |
| Pareja recurrente | S=8 | on | 6,52 | 8,34 |
| Pareja recurrente | S=2 | off | 1,74 | 2,43 |
| Pareja recurrente | S=2 | on | 5,38 | 7,28 |

Contrastes exactos de McNemar emparejados sobre los mismos 1319 ítems:

| Contraste | Δ (pp) | p exacta |
|---|---|---|
| Recurrente S=8 carry off | +2,43 | 7,3e-04 |
| Recurrente S=8 carry on | +3,94 | 3,3e-07 |
| Recurrente S=2 carry off | −0,83 | 0,152 (no significativo) |

Los autores advierten de que, en profundidad de entrenamiento, el modelo recurrente aproximadamente duplica el resultado de GSM8K a igualdad de parámetros y tokens, pero que a profundidad 2 la ventaja desaparece. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 5,3 GB solo de pesos, más activaciones y buffers; se recomienda al menos 8-12 GB de VRAM para secuencias de 2048 tokens.
- VRAM estimada con cuantización a 8 bits: en torno a 1,4 GB de pesos; a 4 bits, en torno a 0,7 GB (no se distribuyen versiones cuantizadas oficiales; habría que generarlas).
- GPU recomendadas: A100, H100 o L40S para experimentos de investigación con lotes grandes; RTX 4090 o RTX 3090 para inferencia en fp32 con lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con holgura en fp32; en GPUs de 8-12 GB requeriría cuantización o secuencias más cortas.
- Opciones de despliegue: `parcae_lm` (librería oficial, con `from_pretrained`); no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que el modelo no es causal y usa un objetivo de difusión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La evaluación usó 256 pasos de generación por ítem, lo que implica un coste de decodificación sensiblemente mayor que una generación autorregresiva equivalente.
- Advertencia de carga: construir la configuración por nombre en lugar de cargar el `config.json` suministrado hace que `causal` tome el valor `True` por defecto, cargando sin errores pero degradando el modelo. Es obligatorio usar `from_pretrained`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-CoT (estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDM 1.3B (este) | 1.335.146.496 | 2048 | 2,58 | MIT | Hugging Face, librería `parcae_lm` |
| LDLM 1.3B r8 (pareja recurrente) | 1.339.869.696 | 2048 | 5,00 (S=8, carry off) / 6,52 (S=8, carry on) | MIT | Hugging Face, librería `parcae_lm` |
| Otros modelos de difusión enmascarada de ~1 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa y controlada es con su pareja recurrente `ldlm-1.3b-r8-mix2-packed`, que difiere en un 0,35 % de parámetros y comparte datos, tokens, optimizador y calendario. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: sin ajuste por instrucciones, sin alineamiento y sin trabajo de seguridad; no debe desplegarse como producto.
- Precisión absoluta baja en GSM8K (2,58 % estricto): el modelo está pensado para medir el contraste entre bucle y no bucle, no para obtener cifras absolutas competitivas.
- Modelo no causal (`causal=False`): cargarlo con una configuración por defecto lo ejecuta como LM causal sin lanzar errores, degradando su comportamiento de forma silenciosa.
- Dependencia de la librería `parcae_lm`: no es un modelo de `transformers`, lo que limita la integración con el ecosistema estándar (vLLM, TGI, llama.cpp, Ollama).
- Entrenamiento con RNG compartido entre los sorteos de máscara del MDM, lo que puede afectar a la reproducibilidad exacta de los resultados.
- Riesgo de alucinación: no evaluado por los autores; al no haber alineamiento, no hay mitigaciones documentadas.
- Sesgos conocidos: no documentados; el dataset combina FineWeb-Edu (ODC-By 1.0, con requisito de atribución) y Nemotron (sujeto a los términos de NVIDIA), por lo que los sesgos de esas fuentes pueden propagarse.
- Restricciones de licencia: los pesos son MIT, pero la redistribución de pesos o derivados debe conservar las atribuciones de FineWeb-Edu (ODC-By 1.0) y los términos de NVIDIA para el componente Nemotron.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe.
- Longitud de contexto limitada a 2048 tokens en entrenamiento; no se documenta extensión por encima de esa cifra.
- No se distribuyen versiones cuantizadas oficiales (GGUF, AWQ, GPTQ); cualquier cuantización sería propia y no validada por los autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carry-looped-diffusion/mdm-1.3b-mix2-packed
- Pareja recurrente (LDLM 1.3B r8): https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed
- Organización en Hugging Face: https://huggingface.co/carry-looped-diffusion
- Código base Parcae (MIT, (c) 2026 Hayden Prairie): no se proporciona URL en la información disponible
- Paper o notas del proyecto: no se proporciona URL en la información disponible
