# johnlockejrr/Inkling-2-Mini-DSFlash-GGUF

## Resumen

Inkling-2-Mini-DSFlash-GGUF es una cuantización comunitaria en formato GGUF del modelo Jackrong/Inkling-2-Mini-DSFlash, un finetune orientado a cadena de pensamiento (CoT) sobre el modelo base Inkling-2-Mini. La publica el usuario johnlockejrr bajo licencia Apache 2.0, con el objetivo de ofrecer pesos de texto alineados con el formato "Loom" (nombres de tensores de bucle y escalas por experto) junto con un proyector de visión compartido en FP16. El paquete está pensado para ejecutarse en entornos de inferencia local basados en llama.cpp, en particular sobre hardware Strix Halo.

El modelo subyacente es un transformer con mezcla de expertos (MoE) y capacidades multimodales (visión), con 26.070.390.272 parámetros totales según los pesos en safetensors del modelo base. El repositorio GGUF ocupa 18,3 GB e incluye dos ficheros: los pesos de texto cuantizados en UD-Q4_K_XL y el proyector `mmproj-F16.gguf`. La información pública no detalla el número de parámetros activos ni la longitud de contexto.

Su relevancia práctica radica en que permite desplegar un modelo MoE multimodal de aproximadamente 26 000 millones de parámetros en configuraciones de memoria moderada gracias a la cuantización Q4, aunque con la advertencia de que estos cuantizados no son intercambiables con el IR de Loom publicado ni con los cuantizados estándar Q4_K_M/Q6_K del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y soporte multimodal (visión); etiquetado `inkling2_loop` |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y proyector `mmproj-F16.gguf`) |
| Modelo base | Jackrong/Inkling-2-Mini-DSFlash |
| Tamano del repositorio | 18,3 GB |
| Descargas | 2032 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y capacidades de visión, según las etiquetas del repositorio (`moe`, `vision`, `multimodal`). El tag `inkling2_loop` sugiere una variante arquitectónica con tensores de bucle ("loop tensor names") que el autor del GGUF ha tenido que alinear específicamente mediante el script `align_ud_for_loom.py`. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación en el finetune DSFlash.

El proceso de conversión documentado es: safetensors NVFP4 de Hugging Face → `convert_hf_to_gguf` en BF16 sobre Strix → `llama-quantize` con mapa de tipos UD → alineación para Loom. El finetune DSFlash (Jackrong) se presenta como un ajuste orientado a CoT sobre Inkling-2-Mini. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto conversacional y razonamiento con cadena de pensamiento (CoT), según la naturaleza del finetune DSFlash.
- Procesamiento multimodal de imágenes mediante el proyector `mmproj-F16.gguf`.
- Soporte de arquitectura MoE, lo que en teoría permite activar solo una fracción de los expertos por token (el número exacto de parámetros activos no está disponible).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere integración con servidores de inferencia tipo API.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el enfoque CoT es compatible, pero no hay documentación al respecto.

## Casos de uso

- Inferencia local en hardware Strix Halo: el cuantizado UD-Q4_K_XL está específicamente alineado para el runtime Loom sobre esta plataforma, lo que permite ejecutar un MoE de ~26 000 millones de parámetros en un equipo de escritorio con memoria unificada.
- Asistente conversacional multimodal: gracias al proyector de visión, se puede usar para responder preguntas sobre imágenes en un chat local, manteniendo la conversación en el propio equipo sin depender de la nube.
- Razonamiento con cadena de pensamiento: el finetune DSFlash está orientado a CoT, por lo que resulta adecuado para tareas de razonamiento paso a paso donde interese inspeccionar el proceso de pensamiento del modelo.
- Prototipado de pipelines de inferencia con llama.cpp: al ser GGUF, se integra directamente en `llama.cpp` y en servidores compatibles con endpoints, lo que facilita montar demos y pruebas de concepto.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran comparar el rendimiento de un Q4_K_XL alineado para Loom frente a los cuantizados estándar Q4_K_M/Q6_K del autor original.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente, permite procesar texto e imágenes sensibles sin enviarlos a servicios externos, siempre que se cumplan los requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 18,3 GB; el fichero de texto UD-Q4_K_XL más el proyector F16 requieren en torno a esa cifra de memoria, más overhead del runtime y de la caché KV (no cuantificada en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada. El autor orienta el cuantizado a hardware Strix Halo (memoria unificada), no a GPU discretas concretas.
- ¿Cabe en GPU de consumo? Con ~18 GB de pesos, encajaría en GPUs con 24 GB o más de VRAM (por ejemplo, RTX 3090/4090) si el runtime lo soporta, aunque esto no está confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), runtimes compatibles con endpoints; el autor menciona el runtime Loom para esta alineación concreta. Ollama, vLLM o TGI no están confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-DSFlash-GGUF (este) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF UD-Q4_K_XL + mmproj F16 | Alineado para Loom; incluye visión |
| Jackrong/Inkling-2-Mini-DSFlash-GGUF | mismo modelo base | no disponible | Apache 2.0 (presumible) | GGUF Q4_K_M / Q6_K | Cuantizados estándar del autor original; no compatibles con el IR de Loom |
| johnlockejrr/Inkling-2-Mini-DSFlash-vision-loom | mismo modelo base | no disponible | Apache 2.0 (presumible) | tarjeta de visión Loom | Tarjeta complementaria de visión del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Los cuantizados de este repositorio no son intercambiables con el IR de Loom publicado ni con los cuantizados estándar Q4_K_M/Q6_K de Jackrong; mezclarlos puede provocar fallos de carga o resultados incorrectos.
- El número de parámetros activos y la longitud de contexto no están documentados, lo que dificulta planificar el despliegue y estimar costes de memoria de la caché KV.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de calidad del finetune DSFlash; se recomienda validación propia antes de producción.
- El soporte de idiomas no está declarado; no se puede asumir un rendimiento multilingüe equilibrado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del finetune original antes de un uso comercial.
- El proyecto es una cuantización comunitaria de un solo mantenedor; la continuidad y el soporte no están garantizados.
- El rendimiento real depende fuertemente del runtime (Loom frente a llama.cpp estándar) y del hardware; no hay cifras publicadas de latencia ni throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-DSFlash-GGUF
- Modelo base: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Cuantizados estándar del autor original: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash-GGUF
- Tarjeta de visión Loom complementaria: https://huggingface.co/johnlockejrr/Inkling-2-Mini-DSFlash-vision-loom
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
