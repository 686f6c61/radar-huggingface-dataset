# harshav/Cyber-Frost-35B-Basalt

## Resumen

Cyber-Frost-35B-Basalt es una conversión no oficial del modelo Cyber-Frost-35B-NVFP4 de Blackfrost AI (a su vez un fine-tune de Qwen4) empaquetada para el motor de inferencia Basalt sobre GPU NVIDIA Blackwell. El autor, harshav, ha repackado el checkpoint ModelOpt original y su drafter DFlash 2 en un único fichero `.basalt` de 34.384.262.145 bytes (aproximadamente 34,4 GB) que incluye tokenizer, proyector de visión y pesos del drafter para decodificación especulativa.

El modelo es un Mixture-of-Experts (MoE) multimodal con pipeline `image-text-to-text`, cuantizado en NVFP4 para los expertos enrutados y con distintas precisiones para el resto de componentes (INT8 por filas para proyecciones densas y cabeza de salida, IQ4_NL para la tabla de embeddings, Q8_0 para embeddings de token y FP8 para hiper-conexiones). La relevancia de esta release es de nicho: se trata de un formato propietario del runtime Basalt, orientado exclusivamente a despliegue en hardware Blackwell, sin benchmarks reproducibles publicados y con cero descargas en el momento de la ficha.

El modelo base es Qwen4, por lo que hereda la arquitectura MoE y las capacidades multimodales de esa familia, aunque los datos concretos de entrenamiento del fine-tune de Blackfrost AI no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basada en Qwen4, según tags `qwen4` y `moe`) |
| Parametros totales | 35B nominales (según nombre del modelo); recuento exacto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), INT8 row-wise con escalas FP32 (proyecciones densas y output head), IQ4_NL (tabla de embeddings por capa), Q8_0 (embeddings de token), FP8 (hiper-conexiones) |
| Idiomas soportados | Inglés y multilingüe (tag `multilingual` sin desglose) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt, 34,4 GB) |
| Pipeline | image-text-to-text |
| Librería | basalt |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B-NVFP4 |
| Hardware objetivo | NVIDIA Blackwell (NVFP4) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo sigue una arquitectura MoE basada en Qwen4 (tags `qwen4`, `moe`), con expertos enrutados cuantizados en NVFP4 y componentes densos en INT8/FP8/Q8_0/IQ4_NL. El paquete incluye además un drafter DFlash 2 para decodificación especulativa y pesos MTP (multi-token prediction), lo que sugiere soporte de decodificación especulativa nativa en el runtime Basalt. También incluye proyector de visión, lo que confirma su naturaleza multimodal (image-text-to-text).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el fine-tune de Blackfrost AI empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detalla la arquitectura interna más allá de la etiqueta MoE: no hay información sobre número de capas, dimensión de atención, número de expertos ni ratio de activación. La conversión realizada por harshav únicamente modifica el formato de almacenamiento y la precisión (repackaging de NVFP4 a NVFP4 para expertos, INT8 para densas, etc.), sin cambios en la arquitectura ni en los pesos originales más allá de la recuantización descrita.

## Capacidades

- Generación de texto multimodal: el pipeline `image-text-to-text` y la inclusión de proyector de visión confirman soporte de entrada de imágenes junto con texto.
- Razonamiento y generación de texto en inglés y multilingüe (según tags `en` y `multilingual`).
- Decodificación especulativa mediante drafter DFlash 2 y pesos MTP, que aceleran la inferencia en el runtime Basalt.
- Capacidades de código, matemáticas y tool calling: no confirmadas explícitamente en la información disponible, aunque plausibles por herencia de Qwen4.
- Modo thinking: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado en la información disponible.

## Casos de uso

- Inferencia multimodal en Blackwell: despliegue de un modelo image-text-to-text cuantizado en NVFP4 sobre GPU NVIDIA Blackwell usando el runtime Basalt, aprovechando la aceleración nativa de FP4 de esa arquitectura para reducir el footprint de memoria frente a un checkpoint en BF16.
- Decodificación especulativa de baja latencia: el paquete incluye el drafter DFlash 2 y pesos MTP, por lo que es adecuado para escenarios donde se necesita reducir la latencia por token mediante `--spec 8` en Basalt, por ejemplo en asistentes interactivos con entrada de imagen.
- Evaluación de formatos de cuantización: útil para investigadores que quieran comparar el impacto de NVFP4 en expertos frente a INT8 en proyecciones densas, dado que el autor documenta explícitamente el esquema de precisión por componente.
- Prototipado de pipelines visión-lenguaje: al incluir tokenizer y proyector de visión en un único fichero `.basalt`, simplifica el despliegue de tareas de descripción de imágenes o VQA en entornos controlados con GPU Blackwell.
- Reproducción de conversiones comunitarias: sirve como referencia para validar el proceso `tools/convert/convert.py` de Basalt sobre checkpoints ModelOpt de Blackfrost AI.
- Integración en entornos de investigación con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación, siempre que se respete la atribución a Qwen, Blackfrost AI y los contribuidores de DFlash 2 y Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que "the upstream checkpoint's benchmark results do not establish quality or speed for this conversion" y que "no reproducible speed or quality run is included in this release". Por tanto, no hay datos de MMLU, HumanEval, GSM8K ni métricas de throughput o latencia verificables para esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 34,4 GB; a ello hay que sumar la caché KV, cuyo tamaño depende de la longitud de contexto y del número de expertos activos. No se proporciona una cifra exacta de VRAM total.
- GPU recomendadas: NVIDIA Blackwell (requisito implícito por el uso de NVFP4 y el tag `blackwell`). No se especifican modelos concretos (B100, B200, RTX 50xx) en la información disponible.
- Compatibilidad con GPU consumer: no confirmada; NVFP4 requiere hardware Blackwell, por lo que no es desplegable en generaciones anteriores (Ampere, Ada) sin reconversión.
- Opciones de despliegue: exclusivamente el runtime Basalt (`bin/basalt serve Cyber-Frost-35B-NVFP4.basalt --drafter dflash2 --spec 8`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card advierte que no se incluye ninguna ejecución reproducible de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-Basalt | 35B (MoE) | No disponible | NVFP4 + INT8 + IQ4_NL + Q8_0 + FP8 | Apache 2.0 | Solo runtime Basalt, GPU Blackwell |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 (base) | 35B (MoE) | No disponible | NVFP4 (ModelOpt) | Apache 2.0 (según licencia heredada) | Checkpoint ModelOpt original |
| Qwen4 (modelo base) | No disponible | No disponible | No disponible | No disponible en la información | No disponible en la información |

La comparativa con alternativas de la misma categoría (otros MoE multimodales de ~35B) no está disponible en la información proporcionada. Los únicos modelos relacionados documentados son el checkpoint base de Blackfrost AI y el Qwen4 original, ambos referenciados en la model card.

## Limitaciones y advertencias

- Conversión no oficial: la model card la describe como "independent community release" y "unofficial conversion"; no hay garantía de calidad ni de equivalencia funcional con el checkpoint original.
- Sin benchmarks ni validación de calidad: el autor advierte explícitamente que los resultados del checkpoint upstream no establecen la calidad ni la velocidad de esta conversión.
- Dependencia de hardware: NVFP4 exige GPU NVIDIA Blackwell; no es portable a otras arquitecturas sin reconversión.
- Dependencia de software: formato `.basalt` propietario y requiere una build de Basalt con soporte Qwen4; no hay interoperabilidad con ecosistemas estándar (safetensors, GGUF).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un fine-tune de Qwen4 sin datos de alineación publicados, no se puede evaluar su comportamiento en dominios sensibles.
- Idiomas: el tag `multilingual` no se desglosa; no se especifica qué idiomas están realmente cubiertos ni su calidad.
- Contexto: no se documenta la longitud máxima de contexto, lo que impide planificar despliegues con ventanas largas.
- Verificación de integridad: el autor recomienda comprobar el SHA-256 con `SHA256SUMS` antes de cargar el paquete; no hacerlo expone a ficheros corruptos o manipulados.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la atribución a Qwen, Blackfrost AI y los contribuidores de DFlash 2 y Basalt es obligatoria.

## Enlaces

- Hugging Face: https://huggingface.co/harshav/Cyber-Frost-35B-Basalt
- Modelo base (Blackfrost AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4/tree/ac05ffb98b7739e07a477893383fea4606ca9280
- Runtime Basalt: https://github.com/jesdga95/basalt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
