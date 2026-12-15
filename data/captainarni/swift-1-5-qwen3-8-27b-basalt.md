# CaptainArni/Swift-1.5-Qwen3.8-27B-Basalt

## Resumen

Swift-1.5-Qwen3.8-27B-Basalt es un fichero de modelo único en formato `.basalt` (versión 2) del modelo ukisai/Swift-1.5-Qwen3.8-27b-NVFP4, un fine-tune de razonamiento eficiente de Qwen3.8-27B desarrollado por UkisAI. El paquete lo publica CaptainArni y está pensado para el motor de inferencia Basalt, que funciona sobre tarjetas NVIDIA Blackwell (sm_120). El fichero incluye el modelo de texto, la capa MTP, el drafter DFlash 2 de z-lab, la torre de visión, el tokenizador y la plantilla de chat.

La relevancia de esta publicación es de ingeniería: demuestra que una conversión entre motores puede preservar los pesos cuantizados sin recuantizar. Los 64 MLP y la cabeza de salida van en NVFP4, las 144 proyecciones GDN y 64 de atención completa en FP8 E4M3 con escalas por tensor de ModelOpt, y el resto en BF16/F32, con solo dos redondeos Q8_0. El resultado es un fichero de 22,1 GiB que, según las mediciones del autor, ofrece el mismo comportamiento que el original en otro motor (NInfer) pero con prefill hasta 2× más rápido en contextos de 172k.

El modelo es multimodal (image-text-to-text), soporta contexto de hasta 262.144 tokens y está orientado a tareas de razonamiento con "thinking" eficiente y uso de herramientas en bucles de agente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GDN (atención lineal) y atención completa; incluye capa MTP y drafter DFlash 2 |
| Parámetros totales | no disponible (modelo derivado de Qwen3.8-27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (245.760 y 224.000 verificados en RTX 5090 con escritorio activo) |
| Tipos de cuantización | NVFP4 (MLP y cabeza de salida), FP8 E4M3 (proyecciones GDN y atención), BF16 (embeddings y proyecciones del drafter), F32 (normas), Q8_0 (proyecciones BF16 del MTP y drafter) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | `.basalt` (versión 2), fichero único de 23.749.973.287 bytes (22,1 GiB); torre de visión en GGUF clip de llama.cpp |
| Librería / motor | Basalt 0.5.6+ (commit 8667cc8a) |
| Hardware requerido | NVIDIA Blackwell (sm_120) |
| Modelo base | ukisai/Swift-1.5-Qwen3.8-27b-NVFP4 |
| SHA256 | 57c9c11598f393bce013a6e4806c6d83c67dc8ce313629efb18f435235055d0e |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer híbrido de Qwen3.8-27B con 144 proyecciones GDN y 64 proyecciones de atención completa, más 64 capas MLP. Sobre esa base, UkisAI aplicó un fine-tune de razonamiento eficiente (segundo de su serie Swift 1.5) y cuantizó con NVIDIA ModelOpt en NVFP4/FP8. El paquete Basalt añade la capa MTP (multi-token prediction) y el drafter de bloques DFlash 2 de z-lab para decodificación especulativa, activada por defecto.

La conversión la realiza el propio convertidor de Basalt leyendo directamente checkpoints de ModelOpt, sin recuantizar ningún peso: los códigos y escalas se conservan tal como los publicó UkisAI. Solo hay dos redondeos Q8_0 en las proyecciones BF16 del MTP y del drafter; todo lo demás es bit a bit idéntico. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" eficiente (etiquetas think gestionadas por la plantilla de chat).
- Comprensión de imágenes y texto (pipeline image-text-to-text, torre de visión incluida).
- Soporte de tool calling y function calling, verificado en bucles de agente multi-turno con lectura de skills y escritura de respuestas JSON.
- Decodificación especulativa mediante drafter DFlash 2 (activa por defecto).
- Contexto largo de hasta 262.144 tokens.
- API compatible con OpenAI y Anthropic servida por Basalt en el puerto 8080.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de código con herramientas: el modelo puede ejecutar bucles multi-turno (leer una skill, seleccionar fichas de referencia de un índice, escribir una respuesta JSON). En las pruebas del autor completó 24 de 24 bucles de forma autónoma en 9-20 s.
- Procesamiento de documentos extensos: con 224.000-262.144 tokens de contexto y prefill de 10.336 tok/s a 43,6k y 5.926 tok/s a 172,3k, es adecuado para analizar repositorios completos o expedientes largos en una sola pasada.
- Asistentes con razonamiento eficiente: el fine-tune reduce el gasto de tokens (0,56× frente al Qwen3.8-27B base en el conjunto de eficiencia) manteniendo la precisión, útil para entornos donde el coste por consulta importa.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno con capturas o documentos adjuntos y contexto largo.
- Despliegue en estación de trabajo con una sola GPU: cabe en una RTX 5090 de 32 GB con KV int8 y contexto de 245.760 tokens, lo que permite servir localmente sin clúster.
- Evaluación comparativa de motores de inferencia: al ser bit a bit equivalente al checkpoint NVFP4 original, sirve como referencia para validar conversiones y medir rendimiento entre motores (Basalt frente a NInfer).
- Generación de código asistida con contexto de repositorio: la ventana de 262k y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para revisión o generación de parches.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5090 (Windows, Basalt 0.5.6, un slot, KV int8, contexto 245.760, drafting activado) frente a los mismos pesos en NInfer (contexto 262.144, KV nvfp4, DFlash 2 K=7):

| Métrica | NInfer | Basalt | Ratio |
|---|---:|---:|---:|
| Prefill 10,8k (tok/s) | 9.860 | 13.078 | 1,33× |
| Prefill 43,6k (tok/s) | 7.150 | 10.336 | 1,45× |
| Prefill 172,3k (tok/s) | 2.910 | 5.926 | 2,04× |
| Tiempo hasta primer token a 172k | 59,3 s | 29,1 s | — |
| Decode greedy, cuatro temas (tok/s) | 157-187 | 164-196 | — |
| Pasos de modelo por segundo | 57,7-63,5 | 64,8-65,9 | 1,03-1,12× |
| Tareas calificadas | 12/12 | 12/12 | — |
| Prompts abiertos terminados a 6.000 tokens | 15/18 | 15/18 | — |

Conjunto de eficiencia (14 tareas × 4 semillas, tope de 32.768 tokens, temperatura 1,0, top_p 0,95, top_k 20):

| Métrica | NInfer | Basalt |
|---|---:|---:|
| Tareas calificadas | 43/44 | 43/44 |
| Tokens de salida (56 ejecuciones) | 110.147 | 108.426 |
| Ejecuciones que alcanzaron el tope | 0 | 0 |
| Decode muestreado ponderado por tokens | 274 tok/s | 264 tok/s |
| Tiempo de pared de la fase | 406 s | 416 s |

Frente al paquete QUASAR de Basalt con el Qwen3.8-27B base (mismo motor y ajustes), Swift 1.5 gasta 0,56× los tokens y completa el conjunto en aproximadamente la mitad de tiempo (416 s frente a 804 s).

Bucle de agente (carga real multi-turno con herramientas, 12 ejecuciones por agente de código, thinking desactivado, configuración de 224.000):

| | Agente A | Agente B | Total |
|---|---|---|---|
| Swift 1.5 en Basalt | 9/12, 3 sobre-lecturas | 9/12, 3 sobre-lecturas | 18/24 |
| Swift 1.5 en NInfer (mismo día) | 11/12, 1 sobre-lectura | 7/12, 4 sobre-lecturas, 1 descontrol | 18/24 |

Los fallos son del mismo tipo en ambos motores: el modelo abre una cuarta ficha de referencia o más cuando el prompt limita a tres. Los 24 bucles de Basalt terminaron solos en 9-20 s con 1,3-3,5k tokens de salida. El autor advierte que el conjunto de calidad es una prueba de humo para detectar daños, no para clasificar modelos.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria; Basalt no funciona en arquitecturas anteriores.
- 18,4 GiB en tarjeta más 2,4 GiB de embedding BF16 en RAM paginada.
- En una RTX 5090 de 32 GB que además mueve escritorio (unos 1,6 GB), un slot a 262.144 tokens es rechazado por 216 MiB con KV int8 y reserva de 1 GiB; 245.760 y 224.000 arrancan. Una tarjeta sin escritorio o con reserva menor debería soportar los 262.144 completos.
- Opciones de despliegue: servidor `basalt serve` (APIs compatibles con OpenAI y Anthropic en el puerto 8080). No hay soporte indicado para vLLM, llama.cpp ni Ollama con este formato.
- Rendimiento medido: prefill de 13.078 tok/s a 10,8k, 10.336 tok/s a 43,6k y 5.926 tok/s a 172,3k; decode greedy de 164-196 tok/s y muestreado de 264 tok/s.
- La torre de visión se carga como GGUF clip de llama.cpp con `--vision dynamic`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-Basalt (este) | derivado de 27B | 262.144 | Prefill 5.926 tok/s a 172k en RTX 5090 | swift-open-license-1.0 | HF, formato `.basalt` |
| CaptainArni/Swift-1.5-Qwen3.8-27B-NInfer | derivado de 27B | 262.144 | Prefill 2.910 tok/s a 172k; mismos resultados de calidad | no disponible | HF, formato NInfer |
| ukisai/Swift-1.5-Qwen3.8-27b-NVFP4 | derivado de 27B | no disponible | no disponible | no disponible | HF, checkpoint NVFP4/FP8 |
| Paquete QUASAR de Basalt (Qwen3.8-27B base) | 27B | no disponible | 2× tiempo de pared y 1,8× tokens en el conjunto de eficiencia frente a Swift 1.5 | no disponible | Basalt |

Los dos motores (Basalt y NInfer) y el checkpoint original comparten pesos; la diferencia está en el formato y el rendimiento del motor. No se dispone de comparación con modelos de terceros.

## Limitaciones y advertencias

- Requiere hardware Blackwell (sm_120); no es ejecutable en GPUs Ampere, Ada ni Hopper con este motor.
- El formato `.basalt` versión 2 solo lo soporta el motor Basalt, que debe compilarse desde código fuente con CUDA 13.3 y el modelo `qwen35`.
- La licencia swift-open-license-1.0 está etiquetada como "other"; no se detallan en la información disponible las condiciones para uso comercial.
- En el bucle de agente el modelo sobre-lee fichas de referencia (abre más de las tres permitidas) en 6 de 24 ejecuciones; puede repetirlo de forma insistente.
- El autor advierte que el conjunto de calidad es una prueba de humo, no una evaluación de ranking; los datos de decode son una pasada greedy por tema y las ejecuciones de NInfer son de un día anterior.
- Los idiomas soportados no están documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada.
- El contexto máximo práctico depende de la VRAM libre: en una tarjeta con escritorio activo puede quedar limitado a 245.760 o 224.000 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptainArni/Swift-1.5-Qwen3.8-27B-Basalt
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b-NVFP4
- Variante para NInfer: https://huggingface.co/CaptainArni/Swift-1.5-Qwen3.8-27B-NInfer
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Guía de compilación de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/building.md
