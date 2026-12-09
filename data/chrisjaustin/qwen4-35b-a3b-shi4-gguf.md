# chrisjaustin/Qwen4-35B-A3B-SHI4-GGUF

## Resumen

Qwen4-35B-A3B-SHI4-GGUF es una cuantización comunitaria del modelo Qwen4-35B-A3B del equipo Qwen, publicada por el usuario chrisjaustin. No se trata de un modelo nuevo, sino de un checkpoint GGUF reempaquetado con los formatos propietarios de cuantización Shifter (SHI4 y SQ6), diseñado específicamente para inferencia en GPUs integradas AMD RDNA3 (Radeon 780M, gfx1103) mediante el motor Vulkan shifter-780m. El modelo base es un transformer híbrido de tipo MoE con 40 capas que combina atención block-sparse QSA con un Lightning Indexer, capas GDN sigmoideas, Hyper-Connections de 4 flujos, una tabla PLE de n-gramas en capa 1 y un drafter MTP integrado para decodificación especulativa.

El interés de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de gran tamaño (el repo ocupa 43,1 GB y el archivo principal pesa 20,06 GiB) en hardware de consumo de gama integrada, algo poco habitual. El modelo base declara 21.526.572.937 parámetros reales según safetensors, aunque la nomenclatura comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token. La discrepancia entre ambas cifras no queda aclarada en la información disponible.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, siempre que se respete la atribución. El checkpoint se actualizó por última vez el 8 de diciembre de 2026 e incluye el drafter MTP actualizado a fecha del 7 de diciembre. Es importante señalar que este archivo no es compatible con llama.cpp estándar: requiere el runtime shifter-780m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas con GDN sigmoideo, atención block-sparse QSA con Lightning Indexer, Hyper-Connections de 4 flujos, tabla PLE de n-gramas en capa 1 y drafter MTP integrado |
| Parametros totales | 21.526.572.937 (según safetensors del modelo base); la nomenclatura comercial indica ~35B, discrepancia no aclarada |
| Parametros activos | 8 expertos activos de 256 por capa (según model card); cifra exacta de parámetros activos no disponible |
| Longitud de contexto | Hasta 8K verificado en benchmarks; soporte de 65K mencionado en la config del MTP shortlist; límite máximo no confirmado |
| Tipos de cuantizacion | SHI4-G8 (4,5 bpw, expertos routed), SQ6-G8A1S1 (cabecera de salida), int8-channel (proyecciones densas), BF16/F32 (routers, normas, convs); tabla PLE externa en Q8_0, Q5_1, IQ4_NL o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con formatos propietarios Shifter (shi4-g8, sq6-g8-a1s1, int8-channel); no compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida poco convencional. Combina capas GDN (probablemente Gated Delta Network) con activación sigmoidea, atención block-sparse QSA (Query-Sparse Attention) asistida por un Lightning Indexer que selecciona los top-512 tokens relevantes, Hyper-Connections de 4 flujos para el enrutamiento de información entre capas, y una tabla PLE (Per-Layer n-gram Embedding) de 160 millones de filas ubicada en la capa 1. El componente MoE consta de 256 expertos por capa con 8 activos. Además, incorpora un drafter MTP (Multi-Token Prediction) en la capa mtp.layers.0 que permite decodificación especulativa sin pérdida.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del checkpoint cuantizado se centra exclusivamente en el proceso de conversión y en los resultados de rendimiento en hardware AMD, no en el entrenamiento del modelo original. La innovación técnica destacable de esta versión es el uso de rotaciones de Hadamard normalizadas (H512) sobre los pesos antes de la cuantización, lo que reduce el error de reconstrucción: la cabecera de salida SQ6 alcanza un error relativo de 0,0212 y una perplejidad en WikiText-2 de 5,5749 frente a 5,5209 del cabezal INT8. Las puertas de verificación reportan cos = 0,9984, KL = 6,84e-03 y coincidencia exacta de argmax, con determinismo bit-exacto (max_abs = 0,0) en 1K, 4K y 8K.

## Capacidades

- Generación de texto conversacional y completado de instrucciones, con plantilla de chat embebida y compatibilidad con endpoints OpenAI.
- Razonamiento multi-paso y modo thinking opcional (parámetro `enable_thinking` en la API).
- Generación de código: el ejemplo de la model card incluye una petición de búsqueda binaria en Python.
- Decodificación especulativa sin pérdida mediante el drafter MTP integrado (K=3), con tasas de aceptación del 74-80% en el primer paso.
- Soporte de contexto largo verificado hasta 8K tokens en los benchmarks, con arquitectura QSA que escala linealmente más allá de 2K.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no documentado explícitamente en la model card, aunque el servidor es compatible con la API de OpenAI.
- Capacidades de agente: no documentadas en la información disponible.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles con GPU integrada AMD: el modelo está optimizado para Radeon 780M con Vulkan, permitiendo ejecutar un MoE de gran tamaño en un portátil de consumo sin GPU dedicada, con 22-40 tok/s en decodificación según el uso de MTP.
- Asistente de programación en el editor: la generación de código y el modo thinking permiten integrarlo en flujos de autocompletado y revisión, con latencia de prefill de 1,3-1,7 s para 1.000 tokens en hardware integrado.
- Procesamiento de documentos largos: la ventana verificada de 8K tokens y la atención QSA con top-512 permiten resumir o extraer información de contratos, informes o artículos sin degradación severa del throughput (940-993 tok/s de prefill en caliente).
- Servidor de chat autoalojado: el script `serve-qwen4.sh` expone una API compatible con OpenAI, lo que facilita desplegar un endpoint de conversación en una máquina de sobremesa o mini-PC con Ryzen 7 8745HS.
- Experimentación con cuantización extrema: investigadores interesados en formatos Shifter, rotaciones de Hadamard y decodificación especulativa pueden usar este checkpoint como referencia reproducible con puertas de verificación documentadas.
- Educación y divulgación: permite demostrar en hardware asequible cómo funcionan arquitecturas MoE híbridas con atención dispersa y drafters MTP, sin necesidad de clústeres GPU.
- Prototipado de agentes conversacionales con contexto medio: la ventana de 8K y el modo thinking son suficientes para tareas de varios turnos con historial moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia en AMD Radeon 780M (Ryzen 7 8745HS, DDR5-5600, RADV):

| Carga de trabajo | Engram frío (NVMe) | Engram caliente |
|---|---:|---:|
| Prefill 1.000 tokens | 600-651 tok/s (1,54-1,67 s) | 760 tok/s (1,32 s) |
| Prefill 4.000 tokens | 799-808 tok/s (4,95-5,01 s) | 935-984 tok/s (4,06-4,28 s) |
| Prefill 8.000 tokens | 807 tok/s (9,91 s) | 940-993 tok/s (8,06-8,52 s) |
| Decode 1,5K/4K/8K (1 token) | — | 22,1-22,5 tok/s (42,3-43,5 ms) |
| Decode + MTP K=3, 1K/4K | — | 39,3/40,4 tok/s (76,7%/74,3% aceptación) |
| Decode + MTP K=3, 1,5K/8K | — | 31,7/33,4 tok/s (51,6%/61,8% aceptación) |

## Requisitos de hardware

- VRAM/residencia: aproximadamente 22,86 GiB residentes en Vulkan con MTP a 65K, más 21,76 GB del archivo engram Q8_0 en SSD (o variantes Q5_1, IQ4_NL, BF16).
- GPU objetivo: AMD Radeon 780M (RDNA3, gfx1103) integrada en Ryzen 7 8745HS; el motor shifter-780m está construido para Vulkan puro en esta arquitectura.
- GPU dedicadas: no se documenta soporte para NVIDIA (A100, H100, RTX 4090) ni para otras GPU AMD; el runtime es específico para RDNA3 integrada.
- Cabe en GPU de consumo: sí, en el sentido de que usa memoria unificada de la APU, pero requiere un sistema con al menos 23 GiB disponibles para el modelo más el archivo engram en SSD.
- Opciones de despliegue: exclusivamente shifter-780m (servidor compatible con OpenAI); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; destacan 22 tok/s en decodificación simple y hasta 40 tok/s con MTP en contextos de 1K-4K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SHI4-GGUF (este) | ~21,5B reales (nominal 35B-A3B) | 8K verificado, 65K MTP | Apache 2.0 | GGUF Shifter, solo shifter-780m | Optimizado para Radeon 780M |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Pesos originales | Referencia sin cuantizar |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B | no disponible | Apache 2.0 | GGUF estándar (llama.cpp) | Incluye archivos engram; compatible con ecosistema convencional |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento cognitivo frente a alternativas de la misma categoría. La comparativa se limita a parámetros, licencia y compatibilidad de despliegue.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp: los formatos shi4-g8, sq6-g8-a1s1 e int8-channel son propietarios y solo funcionan con shifter-780m; esto limita gravemente la portabilidad.
- Dependencia de hardware específico: el motor está construido para Vulkan en RDNA3 integrada (gfx1103); no hay garantía de funcionamiento en otras GPU.
- Requiere un archivo externo (engram PLE) de 21,76 GB en SSD, lo que duplica aproximadamente el espacio necesario y añade latencia en frío (600-651 tok/s frente a 760-993 tok/s en caliente).
- Discrepancia de parámetros: la cifra de safetensors (21,5B) no coincide con la nomenclatura comercial (35B); conviene verificar el tamaño real antes de planificar despliegues.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos: no documentados en la información disponible.
- Tool calling y capacidades de agente no confirmadas explícitamente, aunque la API sea compatible con OpenAI.
- Licencia Apache 2.0 permite uso comercial, pero la atribución a Qwen Team, Unsloth, Yufeng Huang y chrisjaustin debe mantenerse.
- Modelo comunitario con 1 like y 2.228 descargas: soporte y mantenimiento limitados; la fecha de actualización es diciembre de 2026 y no hay garantía de continuidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/chrisjaustin/Qwen4-35B-A3B-SHI4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia de Unsloth (incluye engram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor de inferencia shifter-780m: https://github.com/busterwood/shifter-780m
- Repositorio de Shifter y formatos SQ/SHI: https://github.com/yufenghuang/shifter
- Paper de Shifter: https://arxiv.org/abs/2611.33080
- Perfil del autor de Shifter: https://huggingface.co/hif1000
