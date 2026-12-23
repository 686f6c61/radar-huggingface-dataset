# mlboydaisuke/Kev-4B-CoreAI

## Resumen

Kev-4B-CoreAI es una conversión al formato Core AI de Apple (`.aimodel`) del modelo Kev-4B de mlboydaisuke, un modelo de decisión basado en Qwen3.5-4B-Base que no genera texto libre: recibe un estado (texto, objeto JSON o array) y una serie de preguntas tipadas (`noul`, `choice` o `score`) y devuelve una distribución de probabilidad sobre cada opción de cada pregunta. El modelo está pensado para desarrolladores que clasifican, enrutan o verifican documentos y necesitan probabilidades calibradas que puedan someterse a umbrales, por ejemplo para derivar casos inciertos a revisión humana.

El checkpoint original se entrenó como un adaptador LoRA de rango 16 y una cabeza pointer sobre Qwen3.5-4B-Base (32 capas: 24 Gated DeltaNet y 8 de atención completa, dimensión oculta 2.560). Esta conversión fusiona el adaptador con el modelo base y exporta el backbone de texto como un único grafo Core AI que acepta 128 tokens por llamada y devuelve el estado oculto normalizado final en cada posición, sin cabeza de vocabulario. Los pesos están en fp16 (8,41 GB) y la cabeza pointer se ejecuta en el host.

Su relevancia radica en que permite ejecutar un modelo de decisión estructurado en GPU de Mac (probado en M4 Max con macOS 27), con una latencia de 100,2 ms por pregunta de 94 tokens en Swift, y con paridad de probabilidades verificada frente al código fp32 del autor sobre 434 preguntas de fixture y 130 de conjunto reservado. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (24 capas Gated DeltaNet + 8 capas de atención completa), con cabeza pointer externa en el host |
| Parametros totales | 4B (modelo base Qwen3.5-4B-Base); tamaño del repo 8,4 GB en fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.968 tokens por fila (máximo); el grafo tiene un límite de posición de 4.095; llamadas estáticas de 128 tokens |
| Tipos de cuantizacion | fp16 (pesos del backbone); cabeza pointer en fp32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core AI (`.aimodel`), grafo exportado para Metal en macOS |
| Libreria | `coreai` |
| Pipeline | `text-classification` (modelo de decisión con salida estructurada) |
| Modelo base | `jaredpalmer/kev-4b` (tag `v1.0`, commit `6cfce5c`), derivado de `Qwen/Qwen3.5-4B-Base` (revisión `1001bb4`) |
| Requisitos de plataforma | macOS 27; probado en M4 Max (macOS 27.0, 26A428) |
| Descargas / likes | 14 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo original fue entrenado por Jared Palmer como un adaptador LoRA de rango 16 más una cabeza pointer sobre Qwen3.5-4B-Base. La arquitectura base es un transformer híbrido de 32 capas: 24 capas Gated DeltaNet (atención lineal con recurrencia) y 8 capas de atención completa, con dimensión oculta de 2.560. La cabeza pointer puntúa el token de cierre de cada opción contra el último token de la pregunta mediante `z_k = ((W_k h_opt_k + b_k) · (W_q h_decide + b_q)) / 16`, y aplica `softmax(z / T)` dentro de cada pregunta con temperatura T = 2,406050072164233. `W_q` y `W_k` tienen forma `[256, 2560]` con sesgos, en fp32.

La conversión a Core AI fusiona el adaptador con el modelo base usando el script de fusión del propio autor y exporta el backbone de texto como un único grafo que recibe 128 ids de token por llamada y devuelve el estado oculto tras la normalización final en todas las posiciones, sin cabeza de vocabulario. Cada capa Gated DeltaNet ejecuta su recurrencia en un kernel Metal en fp32, con un dispatch de GPU por capa y por llamada. El contrato de lectura usa delimitadores del tokenizador base (ids 248060, 248061, 248049/248050, 248062; pad = eos = 248044; sin bos) y una plantilla de prompt específica con etiquetas FIM y box. El prefijo compartido es opcional y exacto: las llamadas de 128 tokens del estado se ejecutan una vez y se copian a cada pregunta, con igualdad bit a bit respecto a la ejecución directa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: devuelve una probabilidad para cada opción de cada pregunta tipada (`noul` sí/no, `choice` entre opciones con nombre, `score` sobre niveles ordenados).
- Salida con formato SystemOne: petición `{model, state, questions}` y respuesta `{model, answers, usage}`, con una decisión tipada por pregunta.
- No genera texto libre en ningún caso.
- Procesamiento de estados en texto plano, objetos JSON o arrays JSON.
- Soporte de preguntas múltiples por petición, cada una en su propia fila con el estado, la pregunta y sus opciones.
- Prefijo compartido opcional para reutilizar el cálculo del estado entre preguntas y reducir coste.
- Capacidad de umbralización de probabilidades para enrutar casos inciertos a revisión humana.
- Sin soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think no utilizadas en este contrato de lectura).
- Multilingüe: no; solo inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y preguntas `choice` con las categorías de destino; las probabilidades permiten umbralizar y enviar a un humano los casos con baja confianza.
- Triaje documental: con un documento JSON como estado, se lanzan preguntas `noul` (por ejemplo, si cumple un requisito) y `score` (nivel de riesgo); el prefijo compartido evita recalcular el estado en cada pregunta.
- Verificación de formularios y contratos: preguntas tipadas sobre campos y cláusulas, con salida probabilística apta para auditoría y registro de decisiones.
- Moderación de contenido con niveles: pregunta `score` sobre niveles ordenados de gravedad, con umbral configurable según la política de la aplicación.
- Extracción de decisiones en pipelines de datos: integración en flujos que necesitan etiquetas con probabilidad en lugar de texto generado, con contrato JSON estable.
- Ejecución local en Mac para privacidad: el modelo corre en GPU Metal de un M4 Max con 100,2 ms por pregunta de 94 tokens, adecuado para procesar documentos sensibles sin salida a la nube.
- Clasificación por lotes con estado compartido: cuando muchas preguntas versan sobre el mismo estado, el prefijo compartido ejecuta las llamadas de 128 tokens una sola vez y copia los estados por pregunta, con igualdad bit a bit respecto a la ejecución directa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor original menciona resultados de benchmarks, pero no se reproducen aquí ni se han vuelto a medir en esta conversión. El único dato de rendimiento medido en esta ficha es la latencia: 100,2 ms por pregunta de 94 tokens en un M4 Max con macOS 27.0 (26A428), en Swift. La verificación de paridad se realizó sobre 434 preguntas de fixture (con 12 casi-empates) y 130 de conjunto reservado (con 4 casi-empates).

## Requisitos de hardware

- VRAM/almacenamiento: el grafo fp16 ocupa 8.431 MB (8,41 GB); la cabeza pointer en fp32 añade un consumo mínimo (`W_q` y `W_k` de `[256, 2560]`).
- GPU recomendadas: Apple Silicon con GPU Metal; probado en M4 Max con macOS 27.0. No hay datos de ejecución en GPU NVIDIA (A100, H100, RTX 4090) porque el formato `.aimodel` de Core AI es específico de Apple.
- Consumer GPU: sí, en Mac con Apple Silicon; no aplica a GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: Core AI en macOS mediante el paquete Swift `Kev` del repositorio `coreai-model-zoo`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 100,2 ms por pregunta de 94 tokens en M4 Max; no se han publicado cifras de throughput.
- Nota de plataforma: esta versión es solo para Mac; la carga de un asset AOT de iPhone de un grafo anterior en un iPhone 18 Pro falló. La variante Kev-0.8B del mismo port sí está medida en iPhone 18 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Plataforma |
|---|---|---|---|---|---|
| Kev-4B-CoreAI | 4B | 3.968 tokens por fila | Modelo de decisión (sin generación de texto) | Apache-2.0 | Mac (Core AI, Metal) |
| Kev-0.8B | 0,8B | No disponible | Modelo de decisión, mismo contrato de lectura | No disponible | Mac e iPhone 18 Pro |
| jaredpalmer/kev-4b | 4B | No disponible | Modelo de decisión original (LoRA + cabeza pointer) | Apache-2.0 | No disponible |
| Qwen3.5-4B-Base | 4B | No disponible | Modelo base de lenguaje | No disponible | No disponible |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo produce probabilidades sobre opciones predefinidas; no sirve para tareas generativas.
- Solo soporta inglés; no hay capacidades multilingües.
- El contexto máximo por fila es de 3.968 tokens, con un límite de posición del grafo de 4.095 y llamadas estáticas de 128 tokens; estados más largos no son procesables.
- El formato `.aimodel` es específico de Apple Core AI y macOS 27; no se puede desplegar en Linux ni en GPU NVIDIA con este artefacto.
- Esta versión está probada solo en Mac; el intento de cargar un asset AOT de iPhone de un grafo anterior falló en iPhone 18 Pro.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios fuera de la distribución de entrenamiento; se recomienda umbralizar y revisar los casi-empates (el fixture contiene 12 y el conjunto reservado 4).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el adaptador original deben cumplir sus propias condiciones; no se detallan restricciones adicionales en la información disponible.
- El repositorio `kev-4b` original conserva ficheros de tokenizador de la era Qwen3 (`vocab.json`, `merges.txt`, `added_tokens.json`) con ids de delimitador distintos; el cargador del autor y este port leen el tokenizador del modelo base, lo que puede causar discrepancias si se usan esos ficheros.
- La temperatura de la cabeza pointer (T = 2,406050072164233) es fija y forma parte del contrato de lectura; cambiarla altera la calibración.
- El número de descargas (14) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Kev-4B-CoreAI
- Modelo base original: https://huggingface.co/jaredpalmer/kev-4b/tree/6cfce5c2fa4b4bd64026336ab649c5ca78857d52
- Modelo Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/tree/1001bb4d826a52d1f399e183466143f4da7b741b
- Paquete Swift `Kev`: https://github.com/john-rocky/coreai-model-zoo/tree/main/apps/Kev
- Card del modelo en el zoo: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/kev-4b/README.md
- Card de Kev-0.8B (contrato de lectura): https://github.com/john-rocky/coreai-model-zoo/blob/main/models/kev-0.8b/README.md
- Fixtures de paridad: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/kev-4b/fixtures-kev-4b.json
