# apertixai/cerno-vl-0.8b-v1.0

## Resumen

Cerno-VL-0.8B-v1.0 es un modelo de decisión multimodal (imagen y texto de entrada, probabilidades calibradas de salida) desarrollado por apertixai y construido sobre Qwen3.5-0.8B. A diferencia de un VLM conversacional, no genera texto libre: recibe una o varias imágenes, un estado textual opcional y preguntas de opción múltiple con criterios explícitos (de 2 a 255 opciones) y devuelve, en un único forward pass, probabilidades calibradas para cada opción de cada pregunta.

Con 0,85B de parámetros totales, está diseñado para inferencia en dispositivo (on-device): los pesos se distribuyen en una rejilla cuantizada con consciente de cuantización (QAT), con todas las capas lineales del LM en Q4_0 (bloque 32) y las 50 capas lineales de visión en W8 (grupo 64). Se publica tanto como checkpoint de Transformers con `readout.safetensors` (cabeza de decisión de 255 vías sin atar) como par GGUF de 526,3 MiB combinados, lo que lo hace relevante para despliegues de clasificación y verificación visual con presupuesto de memoria muy reducido.

La familia Cerno-VL se completa con versiones de 2,21B y 4,54B, con índices públicos de visión de 66,05 y 73,39 respectivamente frente al 61,59 de esta variante de 0,8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B) con cabeza de decisión de 255 vías (`readout.safetensors`, `[255, 1024]`), atención bidireccional configurada en `decider_config.json` |
| Parametros totales | 0,85B (modelo de 0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Prompts de hasta 65.536 tokens; los que superan ese límite se declaran no soportados en lugar de truncarse |
| Tipos de cuantizacion | QAT con rejilla exacta: LM en Q4_0 (bloque 32), visión en W8 (grupo 64); GGUF Q4_0 para LM y Q8_0 para el proyector multimodal |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (rejilla Q4_0/W8 almacenada en bf16), GGUF Q4_0 + GGUF Q8_0 (mmproj) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y añade una cabeza de lectura de decisión no atada de 255 salidas, de modo que la salida no es texto sino una distribución de probabilidad sobre opciones. El motor de referencia (`CernoVLEngine`, del paquete `cerno-inference`, rama `vl-v1.0`) aplica las claves de `decider_config.json`: atención bidireccional y temperaturas calibradas por bucket de 1,55 / 1,09 / 1,06. Las pilas genéricas de generación de texto no reproducen estos resultados.

El entrenamiento es consciente de cuantización: las 186 capas lineales del LM se sitúan exactamente sobre la rejilla `Q4_0` de bloque 32 y las 50 capas lineales de visión sobre la rejilla `W8` de grupo 64. El repo incluye el checkpoint de Transformers (`model.safetensors`, `readout.safetensors`, `decider_config.json` y tokenizer/processor de Qwen3.5-0.8B) y una pareja GGUF para dispositivo con el LM `Q4_0` plegado y "tied" (sin `output.weight`, con las 255 filas de lectura plegadas en `token_embd.weight`) de 415,7 MiB, más el proyector y codificador visual `Q8_0` de 110,6 MiB (526,3 MiB en total), con `SHA256SUMS` para verificación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas visuales (visual question answering) mediante elección múltiple con criterios explícitos, de 2 a 255 opciones.
- Salida de probabilidades calibradas para todas las opciones de todas las preguntas en un único forward pass, sin generación de texto.
- Entrada multimodal: imágenes (probado con hasta cuatro por petición, cada una limitada a 1,6 MP / 1.638.400 píxeles) más un estado textual opcional; las peticiones sin imágenes también están soportadas.
- Preguntas de sí/no tratadas como elección de dos opciones.
- Decisión tipada y calibrada ("typed decisions", "calibrated-probabilities") como modo de funcionamiento por defecto.
- Visión aplicada a tareas concretas cubiertas en la suite de evaluación: grounding y relaciones espaciales (CV-Bench), percepción multimodal (BLINK), mundo real (RealWorldQA), gráficas científicas (CharXiv), infografías (InfographicVQA), navegación web (Mind2Web), comprensión imagen-texto (Winoground), extracción de documentos (KIE), moderación y razonamiento visual.
- No incluye generación de texto libre, descripción de imágenes, tool calling ni razonamiento agéntico multi-paso: la model card lo enmarca explícitamente como modelo de decisión "System One".

## Casos de uso

- Clasificación de documentos escaneados (KIE): con 95,3% de precisión en CORD+FUNSD, el modelo decide entre campos y valores candidatos extraídos por un pipeline OCR previo, devolviendo probabilidades por opción en lugar de texto libre.
- Moderación de contenido visual: selección entre categorías de política (por ejemplo, permitido / revisar / bloquear) con umbrales ajustables sobre las probabilidades calibradas; el rendimiento de moderación de esta variante es modesto (62,8% de precisión, 25,6 de skill), por lo que encaja mejor como segunda etapa de una cascada.
- Verificación de relaciones espaciales y conteo en escenas: elección entre opciones cerradas de CV-Bench (80,9% de precisión) para agentes de robótica o inspección visual que necesitan una respuesta discreta y confiable, no una descripción.
- Lectura de gráficas e infografías en informes: CharXiv (70,1%) e InfographicVQA (86,9%) permiten responder preguntas de opción múltiple sobre paneles y tablas en un único paso, útil para informes financieros o científicos donde hay que elegir entre valores candidatos.
- Navegación web visual: Mind2Web con 87,3% de precisión permite puntuar entre acciones o elementos candidatos de la página (por ejemplo, entre 2 y 30 elementos preseleccionados) antes de ejecutar un clic.
- Despliegue en dispositivo y edge: la pareja GGUF de 526,3 MiB (Q4_0 LM + Q8_0 visión) permite ejecutar el modelo en hardware con menos de 1 GiB de memoria, con latencia por petición al no requerir generación autoregresiva.
- Filtrado previo a un VLM grande: usar Cerno-VL-0.8B para descartar o priorizar peticiones con opciones explícitas y reservar un modelo generativo (como Cerno-VL-4B o un VLM general) solo para los casos con confianza baja.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (suite pública de visión de Decision Index: 11 benchmarks, 12.210 peticiones, imágenes limitadas a 1.638.400 píxeles, ejecución completa con LM Q4_0 y visión W8, `verified: false`):

| Benchmark | Peso | Peticiones | Azar | Skill 0.8B v1.0 | Exactitud 0.8B v1.0 | Skill 2B BF16 | Skill 4B BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| CV-Bench | 1 | 2.038 | 39,4% | 68,5 | 80,9% | 74,5 | 78,4 |
| BLINK | 1 | 961 | 35,4% | 57,6 | 72,6% | 66,3 | 68,6 |
| RealWorldQA | 1 | 589 | 38,8% | 48,4 | 68,4% | 60,0 | 66,7 |
| CharXiv | 1 | 532 | 25,0% | 60,2 | 70,1% | 66,2 | 71,9 |
| InfographicVQA | 1 | 244 | 25,0% | 82,5 | 86,9% | 86,9 | 94,5 |
| Mind2Web | 1 | 973 | 25,0% | 83,0 | 87,3% | 82,0 | 90,0 |
| Winoground | 1 | 800 | 50,0% | 61,3 | 80,6% | 75,5 | 80,0 |
| KIE (CORD+FUNSD) | 1 | 2.465 | 39,3% | 92,3 | 95,3% | 83,1 | 89,8 |
| Moderation | 1 | 1.213 | 50,0% | 25,6 | 62,8% | 27,5 | 44,3 |
| R-Bench-M | 0,5 | 665 | 16,7% | 39,0 | 49,2% | 35,2 | 46,9 |
| MMMU-Pro vision | 0,25 | 1.730 | 12,8% | 6,4 | 18,4% | 17,6 | 31,4 |
| **Índice público de visión** | — | **12.210** | — | **61,59** | — | **66,05** | **73,39** |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. Todos los valores del índice anterior proceden del autor y no están verificados de forma independiente.

## Requisitos de hardware

- Memoria de pesos: checkpoint Transformers en `safetensors` con la rejilla Q4_0/W8 almacenada en bf16 (el repo ocupa 9,4 GB, incluyendo `safetensors` y GGUF); la pareja GGUF de dispositivo suma 526,3 MiB (415,7 MiB LM Q4_0 + 110,6 MiB visión Q8_0).
- VRAM estimada para inferencia: no publicada por el autor. Por el tamaño de los pesos GGUF (526,3 MiB), el modelo está pensado para caber en menos de 1 GiB de memoria, incluyendo activaciones, aunque el valor exacto no está disponible.
- Cabe en GPU de consumo: sí, cualquier GPU con más de ~1 GiB libre debería ser suficiente; no se especifican modelos concretos.
- GPU de centro de datos recomendadas (A100, H100, L40S, etc.): no disponibles; el diseño apunta a inferencia en edge y CPU/GPU integrada.
- Opciones de despliegue: `CernoVLEngine` del repositorio `apertixsk/cerno-inference` (rama `vl-v1.0`), con `PYTHONPATH` apuntando a `third_party/decider`; el checkpoint de Transformers requiere esa pila porque aplica `decider_config.json` y `readout.safetensors`. El par GGUF está orientado a ejecución en dispositivo. La model card advierte que las pilas genéricas de generación de texto no reproducen los resultados. No se detalla compatibilidad con vLLM, TGI o llama.cpp en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Pesos GGUF | Índice público de visión | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Cerno-VL-0.8B-v1.0 | 0,85B | 415,7 MiB Q4_0 + 110,6 MiB Q8_0 | 61,59 | Apache 2.0 | Hugging Face `apertixai/cerno-vl-0.8b-v1.0` |
| Cerno-VL-2B-v1.0 | 2,21B | no disponible | 66,05 | no disponible en la información proporcionada | Hugging Face `apertixai/cerno-vl-2b-v1.0` |
| Cerno-VL-4B-v1.0 | 4,54B | no disponible | 73,39 | no disponible en la información proporcionada | Hugging Face `apertixai/cerno-vl-4b-v1.0` |

No se dispone de datos de modelos comparables de otros autores (mismo tamaño o misma tarea) en la información proporcionada. Nótese que los 2B y 4B de la tabla se evalúan en BF16, mientras que el 0,8B se evalúa en su rejilla cuantizada Q4_0/W8.

## Limitaciones y advertencias

- Es un modelo de decisión, no un VLM generativo: no describe imágenes ni produce texto libre; solo devuelve probabilidades sobre opciones explícitas. Cualquier uso conversacional exige reinterpretarlo como clasificación.
- Rendimiento bajo en razonamiento visual complejo: MMMU-Pro vision queda en 18,4% de exactitud (skill 6,4) y R-Bench-M en 49,2% (skill 39,0).
- Moderación con rendimiento limitado: 62,8% de exactitud y 25,6 de skill, muy cerca del azar (50%). No es adecuado como único filtro de moderación.
- Límites de entrada: probado hasta cuatro imágenes por petición y 1,6 MP por imagen; los prompts de más de 65.536 tokens se rechazan en lugar de truncarse.
- Dependencia del motor de referencia: los resultados solo se reproducen con `CernoVLEngine`, atención bidireccional, `readout.safetensors` y las temperaturas calibradas 1,55 / 1,09 / 1,06; otras pilas no dan las mismas cifras.
- Recomendación de umbral y calibración: las probabilidades se presentan como calibradas, pero no se documenta el método de calibración ni su validación externa.
- Idiomas soportados no disponibles; no se especifica cobertura multilingüe.
- Benchmarks declarados por el autor con `verified: false`: no hay evaluación independiente publicada.
- Sesgos conocidos no documentados en la información disponible; como todo modelo entrenado sobre datos web, debe auditarse antes de uso en producción.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones estándar de atribución y aviso.

## Enlaces

- Hugging Face: https://huggingface.co/apertixai/cerno-vl-0.8b-v1.0
- Cerno-VL-4B-v1.0: https://huggingface.co/apertixai/cerno-vl-4b-v1.0
- Cerno-VL-2B-v1.0: https://huggingface.co/apertixai/cerno-vl-2b-v1.0
- Cerno 2B v1.0: https://huggingface.co/apertixai/cerno-2b-v1.0
- Código de inferencia (rama `vl-v1.0`): https://github.com/apertixsk/cerno-inference/tree/vl-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
