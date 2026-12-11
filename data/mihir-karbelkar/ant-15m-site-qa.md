# Mihir-Karbelkar/ant-15m-site-qa

## Resumen

Ant 15M site QA es un modelo de lenguaje decoder de aproximadamente 15 millones de parámetros, desarrollado por Mihir-Karbelkar como experimento de investigación, diseñado específicamente para responder preguntas de visitantes a partir de pasajes recuperados de un sitio web. El modelo se distribuye como un único fichero ONNX cuantizado a int8 (19,4 MB) que se ejecuta íntegramente en el navegador mediante el backend WASM de onnxruntime-web, sin necesidad de WebGPU ni de infraestructura de servidor.

La arquitectura es híbrida: combina capas de atención con capas Mamba2 (SSD) en una disposición concreta de 28 capas (6 de atención y 22 de Mamba2), con dimensión oculta d = 192, embeddings BPE a nivel de byte de 16.384 entradas compartidas y longitud máxima de 2.048 tokens. Surge de una búsqueda de arquitecturas de 15M de parámetros en la que se compararon variantes de solo atención, atención intercalada con GRU, Mamba2, Gated DeltaNet y RWKV-7.

El modelo es relevante como banco de pruebas de arquitecturas híbridas de muy bajo coste y de despliegue in-browser para RAG, pero el propio autor lo califica explícitamente como experimento de investigación y no como asistente de producción: responde correctamente alrededor de una cuarta parte de las preguntas con respuesta en el conjunto de evaluación, y el chat en producción para el que se construyó está desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido decoder: 28 capas, 6 de atención + 22 Mamba2 (SSD), pre-norm RMSNorm, RoPE |
| Parametros totales | 15.084.172 (11,94M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int8 (fichero ONNX de 19,4 MB); no se documentan otras |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime / onnxruntime-web WASM); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El fichero principal (`decoder.int8.onnx`) corresponde a la variante G28: 28 capas finas con atención dispersa y ancha intercalada con Mamba2. La dimensión es d = 192, con embedding BPE a nivel de byte de 16.384 entradas compartidas (tied), RoPE, longitud máxima 2.048 y pre-norm RMSNorm. Las 6 capas de atención tienen 8 cabezas de consulta de 64 dimensiones (512 en total, 2,7× d), 4 cabezas KV con GQA 2:1 y QK-norm; los huecos entre capas de atención son de 6, 6, 6, 5, 4, más densos al final. Las 22 capas Mamba2 usan expand 2 (interna 384), 6 cabezas de 64, estado 64 y convolución 4. Hay 11 MLP SwiGLU de 192 → 736 → 192, tras cada capa de atención y tras la capa Mamba2 inmediatamente anterior a cada atención. El reparto de parámetros es: embedding 3,15M, atención 1,77M, Mamba2 5,50M y MLP 4,66M.

El preentrenamiento usó solo 0,5B tokens de FineWeb-Edu (60%) y FineWeb (40%, sesgado hacia páginas estructuradas), con secuencia 1.024, 262K tokens por paso, AdamW con lr 3e-3 y decaimiento coseno, sobre una RTX 3060 de portátil en unas 4 horas; la pérdida de validación fue 3,634. El ajuste fino empleó los mismos ~171K ejemplos "evidence-first" que la ronda 3 de Tiny 30M, generados con Qwen3-8B (Apache-2.0) sobre páginas de FineWeb y verificados. Después hubo un ajuste fino de sitio guiado por profesor (los pesos `ant-g28/`, que memorizaron su benchmark y no deben usarse) y una etapa final con "modelsmith", en la que un modelo profesor (un Qwen 3.8-Flash cuantizado) actúa solo mediante herramientas en sandbox (generar datos, entrenar, editar pesos, ejecutar Python), sin red ni acceso a datos reservados, y puede solicitar puntuaciones de examen sobre checkpoints. En la búsqueda de arquitecturas, las capas de atención se encargaban de seleccionar el pasaje que contiene la respuesta y copiar de él, mientras que las Mamba2 llevaban la decisión de si los pasajes responden o no. A igualdad de datos (0,5B tokens), la profundidad no aportó ventaja: G28 empató con el modelo de 8 capas alternante `AMAMAMAM` (mejor algo en extracción, peor en selección de fuente y rechazo; AUROC de rechazo 0,980 frente a 0,984, F1 de respuesta 0,26 frente a 0,25), entrenó a la mitad de velocidad y decodifica unas 2,4× más lento por token en CPU (≈5,4 frente a ≈2,3 ms).

## Capacidades

- Respuesta a preguntas extractiva sobre pasajes: genera la respuesta con la evidencia primero, citando la fuente y copiando un span exacto, seguida de una o dos frases llanas.
- Rechazo explícito: emite `Source: none` y `Answer: The context does not say.` cuando los pasajes no contienen la respuesta.
- Conversación trivial acotada: responde a small talk con la etiqueta `Chat: …` sin afirmar hechos.
- Selección de fuente entre varios pasajes numerados (SOURCE 1, SOURCE 2, …).
- Inferencia en navegador mediante onnxruntime-web con backend WASM, sin WebGPU.
- Gestión de estado incremental: 50 tensores de estado (6 cachés KV, 22 ventanas de convolución y 22 estados SSM) que permiten leer el prompt por trozos de ~256 tokens.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- RAG in-browser para documentación de producto: el modelo recibe los pasajes recuperados por el propio sitio y devuelve una respuesta citada sin enviar datos a un servidor, lo que encaja en despliegues con requisitos de privacidad o sin backend.
- Widget de preguntas frecuentes en sitios estáticos: con 19,4 MB de pesos int8 y ejecución WASM, puede cargarse como un activo más de la página y responder sobre contenido ya publicado.
- Filtro de abstención en pipelines RAG: la puntuación de probabilidad de `Source: none` (umbral recomendado de 0,3) sirve como señal barata de "el contexto no responde" antes de invocar un modelo mayor.
- Verificación de citas: la comprobación de que la cita generada aparece realmente en la fuente citada permite descartar respuestas y mostrar los pasajes en su lugar, un patrón reutilizable en sistemas de respuesta con atribución.
- Docencia e investigación en arquitecturas híbridas: el modelo y su búsqueda de arquitecturas de 15M permiten reproducir experimentos de atención frente a SSM en hardware de consumo (una RTX 3060 bastó para el preentrenamiento).
- Pruebas de concepto de asistentes de sitio con presupuesto mínimo: útil para validar la experiencia de usuario de un chat sobre contenido web antes de invertir en un modelo mayor, asumiendo la baja tasa de acierto.
- Evaluación de despliegue ONNX/WASM: sirve como caso de referencia para medir latencia y gestión de estados en el navegador con un grafo único que procesa prompt y tokens nuevos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son comparativas internas entre variantes del propio modelo, no frente a modelos de referencia externos:

| Metrica | G28 (28 capas) | AMAMAMAM (8 capas) |
|---|---|---|
| Pérdida de validación (0,5B tokens) | 3,634 | 3,626 |
| AUROC de rechazo | 0,980 | 0,984 |
| F1 de respuesta | 0,26 | 0,25 |
| Velocidad de decodificación en CPU | ≈5,4 ms/token | ≈2,3 ms/token |

El autor indica que, en preguntas reservadas, acierta aproximadamente una cuarta parte de las preguntas que tienen respuesta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero int8 ocupa 19,4 MB; la inferencia en navegador no requiere GPU dedicada y el estado (cachés KV, ventanas de convolución y estados SSM) es de tamaño fijo y reducido.
- GPU recomendadas: ninguna en particular; el autor entrenó el preentrenamiento en una RTX 3060 de portátil en ~4 horas y el despliegue previsto es CPU vía WASM.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se documentan requisitos de VRAM para entrenamiento más allá de la RTX 3060 citada.
- Opciones de despliegue: onnxruntime-web (WASM) en navegador, onnxruntime en servidor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato ONNX con estados personalizados dificulta su uso en esos motores.
- Latencia y throughput: ≈5,4 ms por token en CPU para G28 en el arnés del autor (≈2,3 ms para la variante de 8 capas); el prompt puede procesarse en una llamada o en trozos de ~256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ant 15M site QA (G28) | 15,08M | 2.048 | Híbrido atención + Mamba2, ONNX int8 in-browser | Apache-2.0 | Hugging Face (repo de 0,1 GB) |
| Ant 15M variante 8 capas (`AMAMAMAM`) | ~15M (no detallado) | 2.048 | Híbrido atención + Mamba2 | Apache-2.0 | Revisión `a10600a` del mismo repo |
| Ant 15M `ant-10b/` | ~15M (no detallado) | no disponible | 8 capas `AMAMAMAM` continuado a 9,9B tokens | Apache-2.0 | Carpeta del mismo repo, experimental |

No se dispone en la información proporcionada de comparaciones con modelos externos de tamaño o tarea similares.

## Limitaciones y advertencias

- Es un experimento de investigación, no un asistente de producción; el chat para el que se construyó está desactivado.
- Solo acierta aproximadamente una cuarta parte de las preguntas con respuesta en el conjunto reservado.
- Los pesos `ant-g28/` memorizaron su benchmark y el autor pide explícitamente no usarlos.
- El modelo principal está entrenado con solo 0,5B tokens, menos que la versión anterior de 8 capas (2,9B tokens), por lo que está menos entrenado.
- Solo inglés; no hay soporte multilingüe.
- Ventana de contexto de 2.048 tokens, con un tamaño óptimo de pasajes de ~2.000 caracteres.
- Riesgo de alucinación mitigado solo parcialmente: se recomienda comprobar que la cita aparece en la fuente y mostrar los pasajes si no es así.
- Requiere seguir un protocolo de prompt y decodificación concreto (ids especiales, umbral de rechazo 0,3, penalización de repetición 1,1, prohibición de `:` tras el primer token `Source`) para funcionar como se describe.
- La licencia Apache-2.0 permite uso comercial, pero el autor no recomienda su uso en producción dada la calidad medida.
- No se documentan sesgos específicos más allá de los derivados de FineWeb y FineWeb-Edu.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihir-Karbelkar/ant-15m-site-qa
- Revisión del modelo original de 8 capas: https://huggingface.co/Mihir-Karbelkar/ant-15m-site-qa/tree/a10600a32c0f5ee1e60ff7db8198b3c81d6eba76
- Modelo profesor Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
