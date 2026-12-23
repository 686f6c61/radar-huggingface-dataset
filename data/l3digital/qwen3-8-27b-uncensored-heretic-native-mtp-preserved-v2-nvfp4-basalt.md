# L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt es un paquete de inferencia (pack) en formato Basalt, cuantizado a NVFP4, del modelo Qwen3.8-27B en su variante "uncensored" (abliterated) editada por llmfan46. El pack lo convierte y valida L3Digital y agrupa en un único fichero de 21,15 GB los pesos cuantizados, el bloque de predicción multi-token (MTP), la torre de visión y un drafter DFlash 2 para decodificación especulativa.

El modelo base es un transformer denso de 27.000 millones de parámetros y 64 capas, con una arquitectura híbrida que combina 48 capas gated-DeltaNet (atención lineal) con 16 capas de atención clásica, y una ventana de contexto nativa de 262.144 tokens. La edición "Heretic" elimina los mecanismos de rechazo (refusal ablation) y mantiene el modo de razonamiento (thinking) activado por defecto. El pack está pensado para el motor Basalt sobre GPU NVIDIA Blackwell, que es el único hardware que soporta NVFP4 de forma nativa.

Su relevancia actual radica en que permite ejecutar un modelo de 27B con contexto de 256K y visión en una sola GPU Blackwell de 96 GB con unos 20,5 GiB de VRAM tras la carga, gracias a la cuantización de solo pesos a 4 bits (NVFP4A16) y a la decodificación especulativa integrada en el propio pack.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso: 64 capas, 48 gated-DeltaNet (atención lineal) + 16 capas de atención clásica; torre de visión incluida |
| Parámetros totales | 27B (24,3B cuantizados a NVFP4 + 3,45B en BF16) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; prompt más largo probado: 133.120 tokens |
| Tipos de cuantización | NVFP4A16 (solo pesos): códigos E2M1 de 4 bits, escala E4M3 por cada 16 valores y escala FP32 por tensor; resto de componentes en BF16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas; hereda los del Qwen3.8-27B base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (`.basalt`, 21.149.508.198 bytes, SHA-256 `c608e44dbcdc810a861a265d2274a70763206f4955ff92ffdf7ae5d6f51f0051`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de 64 capas con una mezcla de capas de atención lineal gated-DeltaNet (48 capas) y capas de atención estándar (16 capas), lo que reduce el coste de atención en contextos largos manteniendo la ventana nativa de 262.144 tokens. La edición de llmfan46 aplica ablación de rechazo ("Heretic") sobre los pesos BF16 originales y conserva el bloque MTP nativo, el modo thinking por defecto y la torre de visión del modelo original. No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

La conversión realizada por L3Digital consta de dos pasos. Primero, cuantización de solo pesos con `llm-compressor 0.15.0` (`model_free_ptq`, esquema NVFP4A16, sin datos de calibración) usando el observador `nvfp4_expanded_mse`, que busca el rango de cada grupo entre 1,8 y 0,8 veces su valor máximo para minimizar el error cuadrático. Se cuantizaron 400 tensores (24,3B parámetros): proyecciones gate, up y down del MLP de las 64 capas, `in_proj_qkv`, `in_proj_z` y `out_proj` de las 48 capas DeltaNet, y las proyecciones q, k, v y o de las 16 capas de atención. Los 799 tensores restantes (3,45B parámetros: torre de visión, embeddings, cabeza de salida, normas, convolución DeltaNet, proyecciones `a` y `b` de 48 filas y el bloque MTP completo) se mantienen en BF16. Segundo, empaquetado con `convert.py` de Basalt 0.10.0 sin modificar, que copia los códigos y escalas NVFP4 tal cual y añade el drafter DFlash 2 para decodificación especulativa sin necesidad de un segundo fichero.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (etiquetas think).
- Capacidad de visión: el pack incluye la torre de visión; se validó con una única petición con una imagen pequeña de un solo color, respondida correctamente, sin benchmark de imagen.
- Tool calling / function calling: media de 96,7 sobre 100 en `tool-eval-bench` en tres ejecuciones con el muestreo de Qwen, igual que el pack stock.
- Razonamiento matemático: 97,5% en los primeros 200 problemas de test de GSM8K.
- Generación de código: 96,3% en HumanEval.
- Conocimiento científico: 84,8% en GPQA Diamond (168 de 198).
- Contexto largo: ventana nativa de 262.144 tokens; probado con prompts de hasta 133.120 tokens.
- Decodificación especulativa integrada mediante drafter DFlash 2, activada por defecto.
- Edición sin censura (refusal-ablated): reduce los rechazos del modelo original (cuantificados en la model card mediante conteo por palabras clave y por un modelo juez).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens) gracias a la ventana nativa y a las 48 capas DeltaNet, que abaratan la atención sobre prompts extensos; encaja en despliegues con GPU Blackwell donde se quiera mantener el historial completo sin resumir.
- Generación de código en producción: con 96,3% en HumanEval y soporte de tool calling (96,7/100 en tool-eval-bench), puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas y ejecutan pasos de razonamiento encadenados.
- Análisis de documentos con imágenes: al incluir torre de visión y contexto de 256K, sirve para extraer información de documentos escaneados o capturas junto con texto largo, aunque la validación de visión es mínima y debería verificarse en el caso concreto.
- Investigación sobre alineación y seguridad: la variante sin censura permite estudiar el comportamiento del modelo ante peticiones que el original rechazaría, comparando tasas de rechazo con el modelo stock.
- Asistentes de agentes multi-paso: el modo thinking por defecto y el soporte de function calling lo hacen adecuado para tareas de planificación y ejecución de herramientas en entornos controlados.
- Evaluación de cuantización NVFP4: el pack es un caso de referencia para medir la fidelidad de NVFP4A16 frente a BF16 (KLD medio de 0,0315 y 91,94% de mismo top-1) en un modelo de 27B con arquitectura híbrida.
- Procesamiento de contexto largo en una sola GPU: con 20.492 MiB de VRAM tras la carga en una RTX PRO 6000 Blackwell (96 GB), permite servir prompts de más de 130.000 tokens sin sharding.

## Benchmarks y rendimiento

| Benchmark | Este pack (NVFP4) | Pack stock (referencia) | Notas |
|---|---|---|---|
| GPQA Diamond | 84,8% (168/198) | 87,9% (174/198) | Diferencia dentro del ruido, según el autor |
| GSM8K (primeros 200 problemas de test) | 97,5% | No disponible | Ejecución única |
| HumanEval | 96,3% | No disponible | Ejecución única |
| tool-eval-bench | 96,7/100 (media de 3 ejecuciones) | Igual que el pack stock | Muestreo de Qwen |
| Fidelidad vs BF16: KLD medio | 0,0315 | No aplica | Mismo top-1: 91,94% |
| Error relativo de redondeo (muestra de 40 tensores) | 8,2% medio (máx. 8,25%) | No aplica | La variante `memoryless_mse` dio 8,9% |

Memoria medida en RTX PRO 6000 Blackwell (96 GB): 20.492 MiB de VRAM tras la carga y 54.986 MiB al final de las pruebas de velocidad con prompts de 133.120 tokens; la RAM del host no se midió.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria: NVFP4 requiere soporte nativo de FP4 (RTX 50xx, RTX PRO 6000 Blackwell, B200, etc.).
- VRAM estimada: 20.492 MiB tras la carga del pack de 21,15 GB; hasta 54.986 MiB con prompts de 133.120 tokens en la prueba del autor.
- No cabe en GPUs consumer anteriores a Blackwell (RTX 30xx/40xx, A100, H100) porque no soportan NVFP4.
- Motor de inferencia: Basalt compilado con la familia de modelos `qwen35` (probado en 0.10.0; `BASALT_MODELS` debe incluir `qwen35` o `all`, valor por defecto en el Dockerfile de Basalt).
- No se indican opciones alternativas (vLLM, llama.cpp, Ollama, TGI) para este formato `.basalt`.
- Latencia y throughput: no se publican cifras concretas en la información disponible; la decodificación especulativa con drafter DFlash 2 está activada por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (L3Digital, Qwen3.8-27B uncensored NVFP4 Basalt) | 27B denso | 262.144 | NVFP4A16, pack Basalt | Apache 2.0 | Hugging Face, requiere Basalt + Blackwell |
| `jesdga/Qwen3.8-27B-Basalt` (pack stock del autor de Basalt) | 27B denso | 262.144 | Pack Basalt (stock) | Apache 2.0 | Hugging Face |
| `llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2` (modelo base del pack) | 27B denso | 262.144 | BF16 (checkpoint) | Apache 2.0 | Hugging Face |

El pack de L3Digital se distingue del stock por la edición sin censura y por la cuantización NVFP4; frente al checkpoint BF16 de llmfan46, reduce el tamaño a 21,15 GB a cambio de un error de redondeo medio del 8,2% en los tensores cuantizados y una caída de GPQA Diamond de 84,8% frente a 87,9% del stock.

## Limitaciones y advertencias

- La edición "uncensored" (refusal-ablated) elimina mecanismos de rechazo: el modelo puede generar contenido que el original bloquearía; debe evaluarse el riesgo antes de usarlo en producción.
- La cuantización NVFP4 introduce error de redondeo (8,2% medio en la muestra de 40 tensores) y una ligera pérdida de precisión (KLD 0,0315, mismo top-1 91,94%).
- La validación de visión es mínima (una sola petición con una imagen de un solo color); no hay benchmark de imagen.
- Los resultados de GPQA, GSM8K y HumanEval son ejecuciones únicas, salvo tool calling (tres ejecuciones); la diferencia de GPQA respecto al stock está dentro del ruido según el autor.
- Requiere hardware NVIDIA Blackwell y el motor Basalt; no hay variante de 8 bits ni formatos alternativos publicados.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- La conversión es independiente y no está respaldada por Qwen/Alibaba, llmfan46, z-lab ni el autor de Basalt.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del modelo Qwen3.8-27B original antes de uso comercial.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Pack stock de Basalt: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del autor: https://huggingface.co/L3Digital
