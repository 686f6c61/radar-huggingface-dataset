# chhatramani/nyayalm-200m-2b-base06

## Resumen

NyayaLM 200M (checkpoint "2B base06", step 8865 final) es un modelo de lenguaje de tipo decoder-only con estilo arquitectónico Qwen3, desarrollado por el usuario de Hugging Face `chhatramani`. Con 200.187.648 parámetros, está especializado en la generación de texto en nepalí, con un enfoque claro en el registro legal nepalí, además de inglés. El modelo se presenta como un checkpoint de investigación privado de modelo base, no ajustado a instrucciones.

El problema que aborda es la falta de modelos compactos y entrenados específicamente para texto legal en nepalí. NyayaLM fue preentrenado con aproximadamente 1.686 millones de tokens acumulados entre sus fases base05 y base06, y su evaluación en un conjunto reservado de texto legal y nepalí general muestra una perplejidad final de 18,28 (NLL 2,9058), una mejora del 8,9 % respecto al mejor checkpoint anterior.

Es relevante ahora porque demuestra que un modelo de 200 M de parámetros con una ventana de 4096 posiciones puede producir completaciones con registro jurídico nepalí, lo que abre la puerta a prototipos de asistencia documental de bajo coste computacional. No obstante, el propio autor advierte de que no es un modelo de asesoría legal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Qwen3 (transformer) |
| Parametros totales | 200.187.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 posiciones (RoPE theta 1.000.000) |
| Tipos de cuantizacion | no disponible (el repo publica `model.safetensors` en safetensors) |
| Idiomas soportados | nepalí (`ne`), inglés (`en`) |
| Licencia | other |
| Formato de pesos | safetensors (también `best/model.safetensors` y checkpoint de reanudación `checkpoints/step-000008865.pt`) |

Detalles adicionales de la arquitectura declarados por el autor: 24 capas, dimensión oculta 768, 12 cabezas de consulta y 4 cabezas KV, `head_dim` 64, intermedio SwiGLU 2048 y vocabulario de 64.000 tokens con embeddings atados.

## Arquitectura y entrenamiento

NyayaLM 200M es un transformer decoder-only de 24 capas y 768 de dimensión oculta, con atención de 12 cabezas de consulta y 4 cabezas KV (atención agrupada), `head_dim` de 64, MLP con activación SwiGLU de dimensión intermedia 2048 y embeddings atados de 64.000 entradas. La posición se codifica con RoPE con theta 1.000.000 y una longitud máxima de 4096 tokens. El tokenizador es propio, `chhatramani/nyayalm-byte-bpe-scriptaware-64k-v4`, con tokens especiales de pad/EOT (63983), `im_start` (63984) y EOS/`im_end` (63985).

El preentrenamiento se dividió en dos fases: base05 consumió 524 millones de tokens (mejor step en 4000) y base06 continuó con 1.162 millones de tokens adicionales en 8.865 pasos, para un total acumulado de aproximadamente 1.686 millones de tokens vistos. El entrenamiento finalizó en el step 8865/8865 el 30 de diciembre de 2026. El checkpoint final coincide con el mejor checkpoint, por lo que la raíz del repositorio y `best/model.safetensors` son el mismo paso. No se documentan etapas de RLHF, DPO ni ajuste a instrucciones: el modelo es explícitamente un modelo base cuyas salidas son completaciones de documento.

## Capacidades

- Generación de texto en nepalí con registro legal, incluyendo estructuras de tipo sentencia, auto, escrito de demanda y referencias a secciones y artículos.
- Completado de documentos jurídicos nepalíes a partir de prefijos legales.
- Generación en inglés y en nepalí romanizado, aunque con deriva hacia el diálogo en el caso romanizado.
- Completado de texto general en nepalí (registro no legal).
- Uso conversacional limitado mediante tokens especiales (`im_start`/`im_end`), sin ajuste a instrucciones.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Completado de borradores legales nepalíes en herramientas de escritura: dado un prefijo normativo, el modelo continúa con el registro y la estructura típica del texto jurídico, útil para redactar plantillas que después revisa un jurista.
- Prototipado de motores de autocompletado en entornos con recursos muy limitados: con 200 M de parámetros puede ejecutarse en CPU, por lo que sirve para probar interfaces de asistencia documental sin GPU.
- Generación de texto sintético en nepalí para aumentar datasets de evaluación interna: el modelo produce texto con registro legal que puede usarse, tras filtrado humano, como material de entrenamiento o validación.
- Investigación en modelos multilingües de bajo tamaño: sirve como referencia para estudiar la curva de aprendizaje de un modelo con 1.686 millones de tokens en nepalí y comparar perplejidad frente a checkpoints intermedios.
- Análisis de sensibilidad al formato: su comportamiento con decodificación greedy frente a `temperature` 0.7, `top_p` 0.9 y `repetition_penalty` 1.15 permite estudiar la aparición de bucles y la calidad del registro en distintos esquemas de muestreo.
- Evaluación comparativa de tokenizadores: al emplear un BPE orientado a escritura, permite medir la eficiencia de codificación del nepalí frente a tokenizadores multilingües genéricos.

## Benchmarks y rendimiento

El único dato de evaluación publicado en la model card es la NLL macro y la perplejidad sobre un conjunto reservado de texto legal nepalí y nepalí general, por checkpoint:

| Checkpoint | Macro NLL | Perplejidad |
|---|---:|---:|
| base05 best step 4000 | 3,1895 | 24,28 |
| base06 step 4250 | 3,0806 | 21,77 |
| base06 step 7092 | 3,0116 | 20,32 |
| base06 step 8000 | 2,9643 | 19,38 |
| base06 step 8500 | 2,9183 | 18,51 |
| base06 final step 8865 | 2,9058 | 18,28 |

Desglose del checkpoint final: NLL general 2,882 y NLL legal 2,930. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar equivalentes en la información disponible.

## Requisitos de hardware

- Con 200 M de parámetros, la inferencia en precisión completa (fp32) ocupa aproximadamente 0,8 GB de memoria, y en fp16/bf16 en torno a 0,4 GB; la cuantización a 4 bits reduce el peso a poco más de 100 MB, aunque no hay pesos cuantizados publicados en el repositorio.
- Cabe sin problema en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060, RTX 4060 o superiores, incluso con cuantización de 8 o 4 bits.
- Puede ejecutarse íntegramente en CPU, tal como documenta el autor (los ejemplos de la model card se generaron en CPU con 80 tokens nuevos, semilla 42).
- Opciones de despliegue: inferencia con `transformers`; la conversión a GGUF para llama.cpp u Ollama es viable por tamaño, pero no está publicada en el repositorio.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NyayaLM 200M (base06) | 200 M | 4096 | other | Hugging Face, repo privado de investigación | Modelo base, sin instrucciones; foco en nepalí legal |
| Qwen3 pequeño (familia) | no disponible en la información | no disponible | no disponible | no disponible | Familia de referencia arquitectónica del autor |
| Alternativas de 200 M en nepalí | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información proporcionada |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base sin ajuste a instrucciones: las salidas son completaciones de documento, no respuestas a peticiones.
- El modelo no es asesoría legal. La propia card advierte de que nombres, fechas, secciones, penas y hechos son generados y no verificados.
- Riesgo alto de alucinación en citas normativas y jurisprudencia: los números de sección, fechas y referencias a sentencias inventadas son plausibles.
- Los muestreos en modo greedy producen bucles repetitivos con frecuencia; el autor recomienda decodificación con `temperature` 0.7, `top_p` 0.9, `repetition_penalty` 1.15 y `no_repeat_ngram_size` 3.
- El registro de "राजीनामा" deriva y entra en bucles; el formato de "सपथ" es débil; el nepalí romanizado deriva hacia el diálogo.
- En inglés y en hechos generales el modelo inventa contenido.
- El vocabulario está orientado al nepalí y al inglés: no se declara soporte para otros idiomas.
- La licencia es "other": no se detallan en la información disponible las condiciones de uso comercial, por lo que debe consultarse el texto completo de la licencia antes de integrar el modelo en producción.
- El repositorio es un checkpoint de investigación privado (0 descargas, 0 likes en el momento de la consulta), sin garantías de mantenimiento ni soporte.
- El tamaño del repositorio es de 22,4 GB por la presencia de checkpoints de reanudación, no porque los pesos finales requieran ese espacio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chhatramani/nyayalm-200m-2b-base06
- Tokenizador: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v4
- Notebook de entrenamiento citado en la card: `NyayaLM_200M_2B_base06_CONTINUE.ipynb` (sin URL pública en la información disponible)
- Informe de evaluación citado en la card: `base06-final-eval.json` (sin URL pública en la información disponible)
- Checkpoint de reanudación: `checkpoints/step-000008865.pt` dentro del repositorio
