# justusraw/mmBERT-small-Parakeet-edit-tagger

## Resumen

mmBERT-small-Parakeet-edit-tagger es un modelo de etiquetado de tokens (token-classification) desarrollado por el usuario justusraw, pensado para la posprocesado de transcripciones de voz a texto (ASR) en dictado. Toma la salida cruda de motores como NVIDIA Parakeet-TDT-v3, Whisper o Moonshine y la limpia sin generar texto nuevo: elimina disfluencias, restaura puntuación y mayúsculas, normaliza números y unidades habladas y corrige reparaciones semánticas ("martes, no, jueves") distinguirlas de negaciones reales ("no reservar").

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder ModernBERT del que se poda el vocabulario de 256.000 a 32.768 tokens (inglés, alemán y código) hasta dejar 55,1 millones de parámetros. Se distribuye exclusivamente en ONNX (sin PyTorch) y funciona solo con `onnxruntime`, `tokenizers` y `numpy`, con una latencia mediana de 12,8 ms en CPU (FP32) o 7,5 ms (INT8) en Apple M2 Pro.

Su relevancia práctica está en la eficiencia: en lugar de ejecutar un LLM autorregresivo por cada dictado, una etiqueta BIO-CRF de 8 estados más cabezas en cascada de mayúsculas, puntuación, maquetación, punteros a pistas ortográficas y confianza de escalado resuelve aproximadamente el 86 % de los dictados reales localmente en torno a 13 ms, y emite un `escalate_prob` para derivar los casos difíciles a un formateador mayor como justusraw/Ministral-3-3B-Parakeet-formatter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base jhu-clsp/mmBERT-small) con vocabulario podado a 32.768 tokens, cabeza de etiquetado BIO-CRF de 8 estados y cabezas en cascada de mayúsculas, puntuación, maquetación, puntero de pistas ortográficas y confianza de escalado |
| Parametros totales | 55,1 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y INT8 por canal (ambos en ONNX) |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (FP32 de 211 MB e INT8 de 90 MB); repo de 0,4 GB; sin PyTorch |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer denso de tipo ModernBERT. Partiendo de jhu-clsp/mmBERT-small, se podó el vocabulario de 256.000 a 32.768 tokens que cubren inglés, alemán y código, sin deriva observada en los estados ocultos de los tokens retenidos (0,00e+00). La cabeza de salida es un CRF BIO de 8 estados que etiqueta cada palabra hablada, y sobre esa salida se encadenan cabezas deterministas para mayúsculas, puntuación, disposición en listas o párrafos, punteros a un vocabulario personalizado inyectado en inferencia y una puntuación de confianza de escalado (`escalate_prob`).

El entrenamiento usó destilación de conocimiento en dos etapas desde dos profesores anclados de etapa 2 (EuroBERT/EuroBERT-210m y jhu-clsp/mmBERT-base), entrenados sobre aproximadamente 45.500 pares sintéticos de dictado en inglés y alemán generados con Qwen/Qwen3-8B y Qwen/Qwen3-14B (Apache 2.0), más 1.830 transcripciones reales destiladas de Parakeet. Al ser un etiquetador extractivo, no puede inventar frases ni responder al dictado como un chatbot: la salida se construye reescribiendo los tokens de entrada.

## Capacidades

- Etiquetado de tokens sobre transcripciones ASR crudas con CRF BIO de 8 estados.
- Eliminación de disfluencias y reparaciones semánticas autoiniciadas ("martes, no, jueves" → "jueves") distinguiéndolas de negaciones reales ("no reservar").
- Restauración de puntuación y mayúsculas.
- Normalización de números y unidades habladas ("sesenta gigabytes" → "60 GB", "cuatro mil" → "4000", "catorce horas" → "14 h").
- Detección de listas habladas y conversión a viñetas (con 0/108 falsos positivos de lista en el benchmark reportado).
- Puntero a pistas ortográficas en tiempo de inferencia: permite introducir vocabulario propio sin reentrenar, con reparación de artículo (`SWAP_ARTICLE`, p. ej. "a adjustable" → "an adjustable").
- Bilingüe inglés y alemán.
- Puntuación `escalate_prob` para enrutamiento híbrido a un formateador mayor.
- No es autorregresivo: no genera texto libre ni mantiene conversación; no se documentan capacidades de visión ni audio nativo (opera sobre texto transcrito).

## Casos de uso

- Dictado en escritorio o móvil con corrección local: se integra tras el ASR y limpia el texto en aproximadamente 13 ms en CPU, lo que permite mostrarlo al instante sin coste de GPU ni de API.
- Sustitución de un LLM por dictado en productos de productividad: al resolver en torno al 86 % de los dictados sin autorregresión, se reduce el coste y la latencia manteniendo un formato publicable.
- Enrutamiento híbrido con un formateador mayor: usa `escalate_prob` para derivar solo los casos difíciles a justusraw/Ministral-3-3B-Parakeet-formatter, obteniendo WER estricto de 20,2 % (FP32) frente a 21,0 % del tagger solo.
- Transcripción de notas de reunión en inglés o alemán: detecta listas habladas y las convierte en viñetas, y restaura puntuación para que la Nota sea directamente legible.
- Normalización de entidades numéricas en ámbitos técnicos o comerciales: "sesenta gigabytes", "cuatro mil filas" o "catorce horas" se convierten a formato estándar sin reglas manuales frágiles.
- Vocabulario específico de dominio en tiempo de inferencia: nombres de producto, siglas o marcas se inyectan como pistas ortográficas (p. ej. Qwen3, VistaJet) sin reentrenar el modelo.
- Pipelines de ASR en servidor sin PyTorch: al requerir solo ONNX Runtime, el despliegue se reduce en un contenedor pequeño apto para entornos donde no se quieren dependencias de GPU ni binarios pesados.
- Control de calidad en transcripciones legales o médicas: al ser extractivo, no inventa contenido, lo que reduce el riesgo de alucinación frente a un LLM de limpieza.

## Benchmarks y rendimiento

Todos los benchmarks ONNX se ejecutaron en CPU de Apple M2 Pro con `onnxruntime`; la línea base de 3B (justusraw/Ministral-3-3B-Parakeet-formatter, Q4_K_M) se ejecutó en GPU Metal mediante `llama-server`. Las filas híbridas enrutan las entradas con `escalate_prob >= umbral` al modelo de 3B.

| Suite | Modelo / configuración | Strict WER ↓ | Content WER ↓ | DE cWER ↓ | Listas falsas ↓ | Latencia mediana ↓ |
|---|---|---:|---:|---:|---:|---:|
| eval_semantic_v4 (32 comprobaciones de contraste EN+DE) | tagger_v2_fp32.onnx | 32/32 | — | — | — | 9,6 ms |
| | tagger_v2_int8.onnx | 31/32 | — | — | — | 5,9 ms |
| | Ministral-3-3B-Parakeet-formatter | 32/32 | — | — | — | ~340 ms |
| eval_parakeet_v4 (108 clips: 89 EN, 19 DE) | tagger_v2_fp32.onnx (solo) | 21,0 % | 10,4 % | 11,7 % | 0/108 | 13,9 ms |
| | tagger_v2_int8.onnx (solo) | 21,8 % | 10,6 % | 11,7 % | 0/108 | 8,1 ms |
| | tagger_v2_fp32.onnx + híbrido 3B (esc>=0,55, 25,9 % escalado) | 20,2 % | 9,9 % | — | — | 14,3 ms |
| | tagger_v2_int8.onnx + híbrido 3B (esc>=0,65, 21,3 % escalado) | 20,4 % | 9,7 % | — | — | 8,7 ms |
| | Ministral-3-3B-Parakeet-formatter (solo) | 18,2 % | 10,1 % | 12,7 % | — | 341,0 ms |
| v2/eval_parakeet (32 clips) | tagger_v2_fp32.onnx (solo) | 19,4 % | 5,5 % | 0,0 % | 0/21 | 30,9 ms |
| | tagger_v2_int8.onnx (solo) | 19,0 % | 5,5 % | 1,4 % | 0/21 | 17,8 ms |
| | tagger_v2_fp32.onnx + híbrido 3B (esc>=0,45) | 16,9 % | 6,1 % | — | — | — |
| | Ministral-3-3B-Parakeet-formatter (solo) | 18,9 % | 7,2 % | 11,4 % | 1/21 | 1.228,0 ms |

Ejemplos verificados con `inference.py` en ONNX FP32 (Apple M2 Pro CPU):

| Escenario | Entrada ASR | Salida | Latencia |
|---|---|---|---:|
| Reparación EN con "no" desnudo | `Please book the room for Tuesday no Thursday at three PM` | `Please book the room for Thursday at 3 pm.` | 15,1 ms |
| Negación EN preservada | `Please do not book the room for Thursday at three PM` | `Please do not book the room for Thursday at three pm.` | 14,1 ms |
| Reparación DE con "nein" | `Wir treffen uns Dienstag nein Donnerstag um vierzehn Uhr` | `Wir treffen uns Donnerstag um 14 Uhr.` | 12,9 ms |
| Negación DE preservada | `Bitte nicht am Donnerstag um vierzehn Uhr anrufen` | `Bitte nicht am Donnerstag um 14 Uhr anrufen.` | 13,2 ms |
| Números, unidades y reparación | `Change the limit to forty no sixty gigabytes and four thousand rows` | `Change the limit to 60 GB and 4000 rows.` | 15,6 ms |
| Lista hablada | `Before shipping we need to check three things. Number one update the lockfile. Number two run the integration tests. Number three tag the release.` | `Before shipping, we need to check three things:` con tres viñetas | 24,6 ms |
| Pistas ortográficas + artículo (pistas: Qwen3, VistaJet, onnx_int8) | `Let's go with Quinn three on a adjustable vista jet mount` | `Let's go with Qwen3 on an adjustable VistaJet mount.` | 14,7 ms |

## Requisitos de hardware

- VRAM estimada: ningún requisito de VRAM para CPU; en FP32 el ONNX pesa 211 MB y en INT8 90 MB, con huella de memoria en el orden de unos pocos cientos de MB.
- GPU: no se documentan requisitos; el modelo está pensado para CPU y no requiere aceleración GPU.
- Cabe en cualquier consumer GPU y CPU moderna; las latencias reportadas son de CPU (Apple M2 Pro).
- Opciones de despliegue: cualquier runtime compatible con ONNX Runtime (Python con `onnxruntime` + `tokenizers` + `numpy`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados (Apple M2 Pro CPU): FP32 12,8 ms p50 y 24,9 ms p95; INT8 7,5 ms p50 y 14,2 ms p95. Los ejemplos verificados oscilan entre 12,9 ms y 24,6 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (eval_parakeet_v4) | Licencia | Despliegue |
|---|---:|---|---|---|---|
| mmBERT-small-Parakeet-edit-tagger (FP32) | 55,1 M | no disponible | Strict WER 21,0 %; Content WER 10,4 %; 0/108 listas falsas; 13,9 ms | apache-2.0 | ONNX Runtime en CPU |
| mmBERT-small-Parakeet-edit-tagger (INT8) | 55,1 M | no disponible | Strict WER 21,8 %; Content WER 10,6 %; 0/108 listas falsas; 8,1 ms | apache-2.0 | ONNX Runtime en CPU |
| justusraw/Ministral-3-3B-Parakeet-formatter | 3B (Q4_K_M) | no disponible | Strict WER 18,2 %; Content WER 10,1 %; 341,0 ms | no disponible en la información | llama-server en GPU Metal |

El tagger mejora en latencia por un factor de aproximadamente 25 a 40 frente al modelo de 3B, y en conversational Strict WER el 3B es ligeramente mejor (18,2 % frente a 21,0 %), mientras que en el conjunto v2/eval_parakeet el tagger obtiene mejor Content WER (5,5 % frente a 7,2 %) y 0/21 listas falsas frente a 1/21. No se han publicado más modelos comparables en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés y alemán; no hay evidencia de otros idiomas.
- La longitud máxima de contexto no está documentada, aunque al ser un etiquetador de frases ASR opera sobre segmentos de dictado.
- El tagger es extractivo por diseño: no puede reformular, resumir ni generar texto que no esté en la entrada; para reescrituras complejas requiere el enrutamiento al formateador 3B.
- En ONNX INT8 se pierde una comprobación en eval_semantic_v4 (31/32 frente a 32/32 en FP32).
- La evaluación se basa en conjuntos pequeños (32, 60 y 108 clips) y datos sintéticos mayoritariamente generados con Qwen3; no se documenta evaluación con usuarios reales ni en otros dominios.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Licencia Apache 2.0: uso comercial permitido con atribución; el modelo base (jhu-clsp/mmBERT-small) también debe verificarse si se modifica y redistribuye.
- No se documentan sesgos específicos, pero el entrenamiento sintético con Qwen3 puede heredar sesgos de los profesores.

## Enlaces

- Hugging Face: https://huggingface.co/justusraw/mmBERT-small-Parakeet-edit-tagger
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Formateador asociado para enrutamiento híbrido: https://huggingface.co/justusraw/Ministral-3-3B-Parakeet-formatter
- Profesores de destilación mencionados: EuroBERT/EuroBERT-210m y jhu-clsp/mmBERT-base (enlaces directos no disponibles en la información)
- Paper, blog o demo: no disponible en la información proporcionada
