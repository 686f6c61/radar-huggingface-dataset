# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS es una redistribución cuantizada y modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario BobClawblaw. El checkpoint está empaquetado específicamente para ejecución local totalmente offline sobre Apple Silicon con Metal 4 y la API Neural Accelerators (NAX), apuntando a dispositivos móviles como el iPad Pro con M5 (16 GB) y el iPhone 17 Pro Max (12 GB). La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de tipo qwen4_moe, con atención híbrida que combina capas GDN, HC y QSA, y una torre de visión para entrada image-text-to-text.

El paquete reduce el modelo base mediante una mezcla agresiva de cuantizaciones: el backbone de texto en MLX Affine Q4 (grupo de 64) con tensores BF16/F32 para capas sensibles, los expertos enrutados en EXL3 a 2,5 bits por peso con calibración Hessiana LDLQ, la tabla de embeddings por capa (PLE) en FP8 E4M3 y la torre de visión en BF16. El resultado ocupa 31,66 GiB en disco repartidos en 57 ficheros, con un consumo de RAM GPU mucho menor gracias a la carga bajo demanda mediante mmap y pread de VA cero.

La relevancia de esta ficha es doble: por un lado documenta un caso real de despliegue de un MoE de gran tamaño en hardware de consumo móvil con cifras medidas de prefill y decodificación; por otro, ilustra las técnicas de "abliteration" (eliminación de rechazos) aplicadas sobre el modelo base, con las implicaciones de seguridad que ello conlleva. El autor reporta velocidades de 21,3 tok/s de decodificación en iPad Pro M5 y 13,3 tok/s en iPhone 17 Pro Max, con ventanas de contexto gestionadas a 64K en la cualificación de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida GDN/HC/QSA y torre de visión ViT |
| Parametros totales | 26.930.821.011 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 64K en la cualificación del motor (BF16 KV); no se detalla el máximo del modelo base |
| Tipos de cuantizacion | MLX Affine Q4 g64 (backbone), EXL3 2,5 bpw (expertos MoE), FP8 E4M3 (tabla PLE), BF16 (embeddings y visión) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con ficheros separados por componente |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que activa aproximadamente 3B parámetros por token sobre un total nominal de 35B. La arquitectura incorpora capas de atención lineal de tipo GDN (Gated Delta Network), capas HC y QSA, junto con expertos compartidos y enrutados. La variante aquí publicada conserva esa estructura pero redistribuye los pesos en múltiples formatos de cuantización para minimizar el uso de memoria en dispositivos Apple: el backbone de texto se guarda en MLX Affine Q4 con grupo de 64 sobre 485 matrices más 408 tensores en BF16/F32; los 40 layers de expertos enrutados (256 expertos por capa) se comprimen a EXL3 de 2,5 bpw con calibración Hessiana LDLQ (SNR de aproximadamente 13,2 dB en gate/up y 12,6 dB en down); la tabla PLE de embeddings por capa se almacena en FP8 E4M3 y se lee bajo demanda; y la torre de visión (333 tensores) permanece en BF16 con streaming por bloques.

No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de alineación (RLHF/DPO). La modificación "Abliterated" implica la eliminación de comportamientos de rechazo mediante intervención sobre las direcciones de activación, práctica que altera el comportamiento de seguridad sin reentrenamiento completo. El paquete incluye innovaciones de despliegue notables: ejecución Metal 4 NAX con buffers residentes, carga LRU automática de expertos en GPU con pread NVMe solapado de 3 vías y 10 workers, decodificación GEMV a 2,5 bpw, y un esquema de memoria de VA cero para embeddings que mantiene fuera de la GPU la mayor parte de la tabla PLE (19,07 GiB en disco, ~2 KB por token leídos). También se menciona soporte de decodificación especulativa MTP en el modelo base, aunque este paquete excluye explícitamente los tensores MTP.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento lógico y matemático, con modo "thinking" (etiquetas think) activable; el autor reporta 9/10 en pruebas de lógica con thinking desactivado.
- Comprensión de imágenes (image-text-to-text) mediante torre ViT con M-RoPE 3D, incluyendo prefill de fotografías.
- Tool calling y function calling: el harness reporta 5/5 en pruebas de herramientas.
- Salida estructurada: 18/18 en pruebas de formato estructurado (grammar-constrained decoding).
- Muestreo sembrado y reproducible: 9/9 en pruebas de seeded sampling.
- Ejecución 100% offline en dispositivo, sin llamadas a red.
- Capacidad multimodal con entrada de imagen y texto combinados.
- No se documentan capacidades de audio ni de vídeo.

## Casos de uso

- Asistente personal offline en iPad o iPhone: el modelo cabe en los límites de RAM de un equipo Personal Team de Apple (4,99 GiB en iPad Pro M5, 3,29 GiB en iPhone 17 Pro Max) y responde a 21,3 y 13,3 tok/s de decodificación respectivamente, suficiente para consultas conversacionales sin conexión.
- Análisis de fotografías en movilidad: con 76,0 tok/s de prefill de imagen en iPad Pro M5, se puede describir, etiquetar o extraer información de fotos capturadas en el dispositivo sin subirlas a la nube, útil en entornos con requisitos de privacidad.
- Automatización de tareas con herramientas en el dispositivo: el soporte de tool calling (5/5 en el harness) permite encadenar llamadas a APIs locales o atajos del sistema para flujos de productividad.
- Generación de código asistida en local: el modelo puede integrarse en editores sobre Mac con Apple Silicon mediante el motor TensorFold, aprovechando el prefill de 4.409,5 tok/s a 32K en M5 Ultra para contextos de repositorio.
- Procesamiento de documentos largos: con contexto de 64K en la cualificación del motor, es adecuado para resumir contratos, artículos o transcripciones extensas en un portátil o tablet.
- Prototipado de agentes multi-paso: la combinación de razonamiento con thinking, salida estructurada y tool calling permite construir agentes que planifican y ejecutan pasos en local, sin dependencia de servicios externos.
- Investigación sobre alineación y seguridad: la variante "abliterated" sirve como caso de estudio de los efectos de eliminar rechazos en un modelo multimodal, útil para equipos que evalúan robustez de salvaguardas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (cualificación con TensorFold 8957066113 sobre M5 Ultra y baseline físico en dispositivos iOS/iPadOS). No se dispone de resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Prueba | Resultado | Notas |
|---|---|---|
| Lógica 10 preguntas (thinking off) | 9/10 (90,0%) | 119,7 tok/s medios |
| Lógica 10 preguntas (thinking on) | 9/10 (90,0%) | 125,2 tok/s medios |
| Visión | 6/6 (100%) | 91,0 tok/s |
| Salida estructurada | 18/18 | grammar-constrained |
| Tool calling | 5/5 | — |
| Muestreo sembrado | 9/9 | — |
| Decodificación ruler | 143,4 tok/s | M5 Ultra |
| Prefill frío 32K | 4.409,5 tok/s | M5 Ultra |

| Dispositivo | Carga | Prefill | Decode | Memoria Metal |
|---|---|---:|---:|---:|
| iPad Pro M5 13" | Texto (189 prompt / 260 gen) | 72,1 tok/s | 21,3 tok/s | 4,04 GiB |
| iPad Pro M5 13" | Foto (139 prompt / 38 gen) | 76,0 tok/s | 18,7 tok/s | 4,05 GiB |
| iPhone 17 Pro Max | Texto (189 prompt / 115 gen) | 44,6 tok/s | 13,3 tok/s | 2,59 GiB |
| iPhone 17 Pro Max | Texto largo (27 prompt / 442 gen) | 28,2 tok/s | 12,7 tok/s | 2,60 GiB |
| iPhone 17 Pro Max | Foto (136 prompt / 123 gen) | 52,2 tok/s | 12,0 tok/s | 2,61 GiB |

## Requisitos de hardware

- VRAM/RAM GPU estimada: 4,04-4,05 GiB en iPad Pro M5 y 2,59-2,61 GiB en iPhone 17 Pro Max, gracias a la carga bajo demanda de expertos y embeddings.
- Espacio en disco: 31,66 GiB (57 ficheros); el repo de Hugging Face ocupa 34,0 GB.
- GPU recomendadas: Apple M5 (iPad Pro 13", iPad17,4), A19 Pro (iPhone 17 Pro Max, iPhone18,2), M5 Ultra para cualificación de escritorio. No se documenta soporte en GPU NVIDIA o AMD.
- Cabe en GPU de consumo Apple Silicon con 12 GB o más de memoria unificada; el límite práctico lo impone el techo de RAM de Personal Team de Apple (3,29 GiB en iPhone, 4,99 GiB en iPad).
- Opciones de despliegue: motor propietario TensorFold (repositorio tensorfold-qwen4-ios v0.3.0 y rama feat/qwen4-ios-metal4), con app iOS/iPadOS de descarga en un toque. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decodificación de 12-21 tok/s en móvil y 119-143 tok/s en M5 Ultra; prefill de 4.409,5 tok/s a 32K en M5 Ultra.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificables de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Qwen4-35B-A3B (Apache 2.0, MoE de 35B con 3B activos, multimodal) es la alternativa directa sin cuantizar; esta variante se distingue por su empaquetado para iOS/iPadOS y por la modificación abliterated. Otras alternativas de la misma categoría (MoE multimodal de tamaño medio para despliegue local) no están documentadas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Este checkpoint (EXL3 2,5 bpw iOS) | 26,9B en safetensors | 64K (motor) | Apache 2.0 | Hugging Face, app TensorFold |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La modificación "abliterated" elimina los comportamientos de rechazo del modelo base, lo que puede producir respuestas a solicitudes dañinas o sensibles sin las salvaguardas originales; no es apto para producción orientada al público sin capas de moderación adicionales.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Soporte lingüístico limitado a inglés y chino; el rendimiento en castellano no está evaluado.
- La licencia Apache 2.0 del modelo base se mantiene, pero el uso comercial debe verificar las condiciones del modelo original y de las herramientas de cuantización empleadas (EXL3, MLX).
- El despliegue está atado al motor TensorFold y a hardware Apple Silicon con Metal 4; no hay rutas documentadas para GPU NVIDIA, AMD ni para servidores convencionales.
- El techo de memoria de Personal Team de Apple (3,29-4,99 GiB) limita el contexto efectivo y el tamaño de lote en dispositivo; el rendimiento decae con respuestas largas (28,2 tok/s de prefill en iPhone con 442 tokens generados).
- El paquete excluye los tensores MTP, por lo que no se beneficia de decodificación especulativa en esta distribución.
- La tabla PLE en FP8 y los expertos a 2,5 bpw introducen pérdida de precisión; el autor reporta SNR de 12,6-13,2 dB, pero no se han publicado evaluaciones de calidad frente al modelo sin cuantizar.
- No se documentan sesgos específicos del modelo base ni del proceso de abliteration en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- App iOS/iPadOS: https://github.com/BobClawblaw/tensorfold-qwen4-ios
- Motor TensorFold (rama qwen4-ios-metal4): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-ios-metal4
- Dossier de cualificación rápida: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-144801-quick/
- Trazas de lógica: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/
- Prueba de prefill 32K: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-145126-prefill-32k/
