# AegonInfer/Gemma-4-E4B-M-aegon

## Resumen
Gemma-4-E4B-M-aegon es un empaquetado cuantizado del modelo google/gemma-4-E4B-it publicado por AegonInfer dentro del ecosistema Aegon, un motor de inferencia on-device sin SDK para Android. Se distribuye como archivo `.aegon` v1 de tipo Tier M con cuantización Dense FITQ 2.0 de 2,50 bits por peso (bpw), lo que reduce el tamaño a 3,58 GB frente a los 4,55 GB de la variante Q4 Tier L, un 21 % menos. El paquete es zero-copy, conserva el encoder de visión embebido (659 tensores) y los Per-Layer Embeddings (PLE) mapeados por el host, y está orientado a ejecución en NPU Qualcomm Hexagon (v68, v69, v73, v75), GPU Adreno vía Vulkan y CPU. Es relevante para desarrolladores que necesitan desplegar un modelo multimodal e instruct con 2,5 bits efectivos en dispositivos móviles Android de gama media, ampliando las arquitecturas NPU soportadas al reducir el espacio de memoria necesario. Los parámetros totales no se detallan en la información disponible más allá de la nomenclatura E4B del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo heredado de google/gemma-4-E4B-it; empaquetado Dense FITQ 2.0 con vision encoder y Per-Layer Embeddings) |
| Parametros totales | no disponible (nomenclatura del base: E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dense FITQ 2.0 a 2,50 bpw (Tier M); el Tier L usa Q4 a 4 bits |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo único zero-copy); pesos origen BF16 safetensors del modelo base |

## Arquitectura y entrenamiento
El modelo base es google/gemma-4-E4B-it, del cual hereda la arquitectura subyacente (no detallada en la información disponible). AegonInfer no reentrena el modelo: empaqueta los pesos BF16 safetensors oficiales mediante cuantización Dense FITQ 2.0 "healed" a 2,50 bpw. El archivo resultante incluye el encoder de visión completo (659 tensores) embebido y los Per-Layer Embeddings (PLE) mapeados por el host, lo que permite ejecución zero-copy en Android mediante el motor Aegon v0.3.1 o superior. No hay datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que el proceso de creación es puramente de cuantización y empaquetado. La innovación principal es el formato Dense FITQ 2.0 que mantiene pesos densos (no sparse) y reduce tamaño y uso de memoria para habilitar NPUs Hexagon v68/v69 anteriormente excluidas por capacidad.

## Capacidades
- Generación de texto condicionada a instrucciones (modelo `-it` del modelo base).
- Procesamiento multimodal visual heredado del encoder de visión embebido (659 tensores).
- Ejecución en Android en NPU Qualcomm Hexagon (v68/v69/v73/v75), GPU Adreno (Vulkan) y CPU.
- Empaquetado zero-copy con Per-Layer Embeddings mapeados por el host para reducir copias de memoria.
- Compatibilidad con Tier L (`AegonInfer/Gemma-4-E4B-L-aegon`) como variante de 4 bits con drafter compañero.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües detalladas: no disponible (no figuran en la información proporcionada).

## Casos de uso
- Asistentes conversacionales en móvil Android: el empaquetado de 2,50 bpw (3,58 GB) permite cargar el modelo en dispositivos con alrededor de 6-8 GB de RAM y NPU Hexagon v68/v69, habilitando chat local sin conexión con encoder de visión embebido para consultas con imagen.
- Análisis de imágenes en campo (logística, inspección): los 659 tensores de visión se ejecutan en el mismo paquete `.aegon`, de modo que una app captura la foto y el modelo describe o clasifica el contenido localmente, sin subir datos a la nube.
- Privacidad en sanidad o banca móvil: la inferencia local con licencia Apache 2.0 evita enviar información sensible a servidores externos; el motor Aegon sin SDK simplifica la integración en apps existentes.
- Automatización de tareas en segundo plano con NPU: al reducir un 21 % el tamaño, el modelo deja más headroom en Hexagon v75, permitiendo ejecutar el LLM mientras el sistema mantiene otras cargas de NPU (cámara, audio) con menor riesgo de thottling.
- Prototipado de pipeline multimodal en mesa de desarrollo: antes de portar a dispositivos, se puede usar el mismo `.aegon` en host con backend CPU o Vulkan (si se dispone de GPU Adreno) para depurar prompts y flujos.
- Distribución de apps con garantía de memoria: el archivo es un único `.aegon` de 3,58 GB con SHA-256 publicado (`0cea853...`), lo que simplifica la verificación de integridad y el empaquetado en APKs o despliegues de sistema.
- Evaluación comparativa frente a Tier L: el Tier L con drafter permite decodificación especulativa en 4 bits; el Tier M sin drafter sirve como referencia de menor huella para medir degradación de calidad frente a bpw.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor referencia benchmarks completos en aegoninfer.dev, pero no están transcritos en la model card.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: archivo de 3,58 GB (3,33 GiB); con PLE y KV cache se estima uso adicional no especificado en la información disponible.
- NPU: Qualcomm Hexagon v68, v69, v73 y v75 (soporte nativo del motor Aegon).
- GPU: Adreno con backend Vulkan.
- CPU: ejecución de respaldo disponible.
- ¿Cabe en consumer GPU/SoC?: sí en móviles Android de gama media con Hexagon v68+ y 6-8 GB de RAM; no hay datos para GPUs de escritorio.
- Opciones de despliegue: motor Aegon v0.3.1 o superior (requerido para Gemma 4 Dense FITQ 2.0). No se soportan vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.aegon` es propietario del ecosistema Aegon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamaño | Cuantización | Backends | Licencia | Contexto |
|---|---|---|---|---|---|
| AegonInfer/Gemma-4-E4B-M-aegon | 3,58 GB | Dense FITQ 2.0, 2,50 bpw | Hexagon, Adreno Vulkan, CPU | Apache 2.0 | no disponible |
| AegonInfer/Gemma-4-E4B-L-aegon | 4,55 GB | Q4 + drafter compañero | Hexagon, Adreno Vulkan, CPU | Apache 2.0 | no disponible |
| google/gemma-4-E4B-it (base BF16) | no especificado (BF16) | sin cuantizar | frameworks generales | Apache 2.0 (según licencia upstream declarada) | no disponible |

El Tier M reduce un 21 % el tamaño frente a Tier L y elimina el drafter, a cambio de posibles diferencias de calidad no documentadas.

## Limitaciones y advertencias
- La cuantización a 2,50 bpw es agresiva; la degradación de calidad frente a BF16 o Q4 no está cuantificada en la información disponible.
- El formato `.aegon` solo es consumible por el motor Aegon v0.3.1+, lo que bloquea el uso con vLLM, llama.cpp, Ollama, TensorRT u otros motores.
- Restringido a Android como plataforma objetivo; no hay paquetes para Linux/Windows/macOS descritos.
- No se detallan sesgos, idiomas soportados ni comportamiento de tool calling; deben validarse por cuenta propia.
- Riesgo de alucinación inherente a un modelo de 4B efectivos y cuantizado, agravado en tareas de razonamiento profundo.
- Repositorio recién publicado (0 descargas, 0 likes) sin validación de terceros; aunque la licencia declarada es Apache 2.0, conviene verificar el cumplimiento de los términos del modelo base Gemma (la licencia de Gemma suele requerir aceptación separada).
- Requisito estricto de Aegon v0.3.1 (o superior) para Soporte Dense FITQ 2.0; versiones anteriores fallarán al cargar.
- El paquete incluye PLE mapeados por el host, lo que puede incrementar el pico de memoria durante la carga en dispositivos con poca RAM.

## Enlaces
- Hugging Face: https://huggingface.co/AegonInfer/Gemma-4-E4B-M-aegon
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante Tier L: https://huggingface.co/AegonInfer/Gemma-4-E4B-L-aegon
- Web oficial: https://aeginfer.dev (correcto: https://aegoninfer.dev)
- Repositorio GitHub: https://github.com/azaeldrm/aegon
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
