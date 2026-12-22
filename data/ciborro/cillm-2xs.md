# ciborro/CILLM-2XS

## Resumen

CILLM-2XS es un modelo de lenguaje base en inglés, preentrenado desde cero por Przemysław Ciborowski (ciborro) sobre una única RTX 4090. Se trata de un checkpoint intermedio del entrenamiento (paso 529.981, equivalente a 8.683.208.705 posiciones de token procesadas), no de un modelo ajustado por instrucciones ni de una fusión de pesos. Su relevancia radica en que documenta de forma transparente el entrenamiento completo de un modelo pequeño con arquitectura híbrida propia en hardware de consumo.

El modelo emplea una arquitectura híbrida denominada A6, con 49.805.056 parámetros únicos, anchura de 512 y 15 bloques que combinan filtros depthwise causales con atención global de consulta agrupada (GQA). Usa un tokenizador byte-level Unigram de 16.384 entradas y requiere código personalizado (`trust_remote_code=True`) para cargarse en Transformers.

Su contexto efectivo está limitado a 1.024 tokens y la generación recalcula el prefijo sin caché KV, lo que lo sitúa como una pieza de investigación más que como un modelo listo para producción. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida A6 (9 filtros depthwise causales de tres tomas con compuerta + 6 capas de atención global GQA), decoder causal |
| Parametros totales | 49.805.056 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt + completion) |
| Tipos de cuantizacion | No disponible (evaluado en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura A6 es un decoder híbrido de 15 bloques y anchura 512: nueve bloques usan filtros depthwise causales de tres tomas con compuerta y seis usan atención global de consulta agrupada (8 cabezas de consulta, 2 cabezas KV, RoPE y normalización QK). Emplea SwiGLU con anchura 1.216, RMSNorm y embeddings compartidos (tied embeddings). El tokenizador es un byte-level Unigram de 16.384 entradas con cuatro tokens especiales; los dígitos ASCII se emparejan desde la derecha y un marcador reversible distingue un dígito inicial rellenado de un cero inicial literal, por lo que la decodificación debe hacerse sobre secuencias completas y no sobre fragmentos individuales.

El entrenamiento se realizó sobre un corpus en inglés compuesto por FineWeb-Edu, DCLM, Cosmopedia, FineMath, Wikipedia y libros, con exposición repetida (las posiciones de token no equivalen a datos únicos). Se usaron optimizadores Muon y AdamW; la rama final reanuda el checkpoint previo al cambio de mezcla en el paso 483.328, con tasas de aprendizaje que caen a la mitad durante 30 minutos y luego a cero durante 60 minutos más. El punto final registró el menor bits por byte de validación de esa rama (0,97226). No se usaron tareas públicas de evaluación como ejemplos de entrenamiento, aunque el autor advierte que el cribado no garantiza solapamiento cero.

## Capacidades

- Generación de texto en inglés en modo zero-shot, sin plantilla de chat.
- Modelo base preentrenado: no está ajustado por instrucciones ni funciona como asistente conversacional.
- Razonamiento básico y respuesta a tareas de sentido común y comprensión lectora (evaluado en HellaSwag, PIQA, ARC-Easy y ARC-Challenge).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Generación sin caché KV: recalcula el prefijo en cada paso.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo permite estudiar el comportamiento de bloques depthwise causales combinados con atención global en un presupuesto de 49,8 M de parámetros y hardware de consumo.
- Reproducción de entrenamiento a pequeña escala: sirve como referencia documentada de un pipeline completo (tokenizador, mezcla de datos, Muon/AdamW, cooldowns) entrenado en una RTX 4090.
- Evaluación de tokenizadores byte-level Unigram: el diseño de emparejamiento de dígitos y marcador reversible es un caso de estudio para tokenización numérica.
- Experimentos de decodificación sin caché KV: útil para medir el coste computacional de recalcular el prefijo en contextos de hasta 1.024 tokens.
- Docencia y formación: ejemplo real de un modelo causal preentrenado desde cero con código personalizado y métricas de validación publicadas (bits por byte).
- Pruebas de integración con Transformers y `trust_remote_code`: validación de flujos de carga con revisión fijada (`revision=sha`) en versiones concretas (PyTorch 2.8.0, Transformers 4.57.6, tokenizers 0.22.2).
- No es adecuado para atención al cliente, generación de código en producción ni pipelines de agentes, dado que no está ajustado por instrucciones y su contexto es de 1.024 tokens.

## Benchmarks y rendimiento

Evaluación local zero-shot con `acc_norm`, sin plantilla de chat, en FP32, con BOS incluido, usando LM Evaluation Harness 0.4.12 con backend HFLM sobre tareas renderizadas localmente con normalización por longitud de carácter. Son mediciones del autor, no verificadas en leaderboard.

| Tarea | Split | Correctas | Precisión |
|---|---|---:|---:|
| HellaSwag | validation | 3165 / 10042 | 31,52% |
| PIQA | validation | 1101 / 1838 | 59,90% |
| ARC-Easy | test | 987 / 2376 | 41,54% |
| ARC-Challenge | test | 292 / 1172 | 24,91% |

ArithMark-4 no se evaluó localmente. Las puntuaciones públicas se monitorizaron durante el desarrollo y se compararon entre cooldowns; no son resultados de test ciego.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,2 GB; en FP32 los 49,8 M de parámetros ocupan aproximadamente 0,2 GB de pesos, más el coste de activaciones y del recálculo de prefijo sin caché KV.
- GPU recomendadas: entrenado en una RTX 4090; cabe con holgura en cualquier GPU consumer con al menos 1-2 GB de VRAM.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y revisión fijada. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La generación recalcula el prefijo sin caché KV, lo que incrementa el coste por token generado.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría (modelos base pequeños en inglés), podrían considerarse alternativas como GPT-2 small (124 M) o Pythia-70M, pero no hay datos en la información proporcionada para establecer una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo base preentrenado: no es un asistente conversacional y no sigue instrucciones.
- Puede generar texto inexacto, sesgado o incoherente, según advierte el propio autor.
- Contexto limitado a 1.024 tokens (prompt + completion).
- Idioma restringido al inglés.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Requiere código personalizado (`modeling_cillm.py`) y `trust_remote_code=True`; el autor recomienda revisar el código y fijar una revisión concreta.
- La decodificación debe hacerse sobre secuencias completas, no sobre fragmentos de token individuales.
- Las métricas son mediciones del autor, no verificadas de forma independiente; no son resultados de test ciego.
- El cribado de datos no garantiza ausencia de solapamiento con conjuntos de evaluación, especialmente en tests privados.
- Sin caché KV: la generación recalcula el prefijo, con impacto en latencia.

## Enlaces

- Hugging Face: https://huggingface.co/ciborro/CILLM-2XS
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
