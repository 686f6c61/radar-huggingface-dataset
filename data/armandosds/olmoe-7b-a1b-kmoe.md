# armandosds/OLMoE-7b-a1b-kmoe

## Resumen

OLMoE-7b-a1b-kmoe es una reedición en formato `.kzm` (Kaz Model) del modelo allenai/OLMoE-1B-7B-0924-Instruct, un transformer MoE disperso de 6,9 mil millones de parámetros totales con aproximadamente 1,3 mil millones de parámetros activos por token (64 expertos, top-8 activos). La publicación la firma el usuario `armandosds` dentro del ecosistema Kaz (`kaz_ai`, neurona Neuronal y el agente Architect-Agentic), y no es un entrenamiento nuevo: los pesos derivan del checkpoint instruct de AllenAI mediante cuantización (`base_model_relation: quantized`).

El problema que resuelve es el despliegue local sin dependencias pesadas: el formato `.kzm` se carga con un binario de 1,1 MB y un runtime que habla Vulkan 1.1 (NVIDIA, AMD, Intel) y AVX2/FMA/F16C en CPU, con offload híbrido automático de capas entre VRAM y RAM. No requiere CUDA, ROCm ni Python, lo que lo hace interesante para máquinas sin stack de GPU moderno.

Su relevancia es acotada y debe evaluarse con cautela: el repositorio tiene 0 descargas, 0 likes, 0,0 GB de tamaño declarado y está creado el 27 de diciembre de 2026. No hay paper, ni evaluación propia, ni comparativa publicada frente al modelo original de AllenAI, por lo que la decisión de adopción debería apoyarse en las cifras del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer sparse Mixture-of-Experts (64 expertos, top-8 activos) |
| Parámetros totales | 6,9 mil millones (6,9B) |
| Parámetros activos | Aproximadamente 1,3 mil millones por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BF16/F16 (16-bit), KZQ4 (4-bit), KZQ37 (~3,7 bpw), KZQ4S (3,5 bpw) |
| Idiomas soportados | Inglés y portugués según metadatos del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | `.kzm` (Kaz Model) + `tokenizer.json` (HuggingFace BPE) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OLMoE-1B-7B-0924-Instruct: un transformer con capas de mezcla de expertos dispersa, con 64 expertos por capa y enrutado top-8, de modo que cada token activa aproximadamente 1,3B de los 6,9B parámetros totales. Los benchmarks publicados por el autor indican 16 capas con 64 expertos y top-8 activo en la carga de `olmoe-1b-7b-kzq4s.kzm`. La model card cifra el contexto por capas (16) y por configuración de expertos, pero no reporta la longitud máxima de secuencia.

No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni proceso de alineación (RLHF/DPO) en el repositorio; esos detalles pertenecen al modelo original de AllenAI, que aquí solo aparece como `base_model`. La aportación del autor es exclusivamente de empaquetado y cuantización: perfiles `.kzm` reempaquetados y, según la documentación, soporte de re-cuantización con `imatrix` personalizada. El runtime asociado (`kaz_ai` v1.8.0-stable) implementa GEMM por lotes en Vulkan y ofrece paridad determinista en modo greedy (`temp=0.0`) entre GPU completo, híbrido VRAM+CPU y CPU AVX2.

## Capacidades

- Generación de texto y conversación instruct multi-turno en inglés y portugués.
- Razonamiento de varios pasos y respuesta a instrucciones, heredado del ajuste instruct del modelo base.
- Generación de código y matemáticas básicas (capacidades propias del OLMoE instruct; sin benchmarks publicados en este repositorio).
- Servidor local compatible con OpenAI (`/v1/chat/completions` con SSE) mediante `kaz_ai serve`.
- Chat interactivo en terminal (`kaz_ai chat`).
- Ajuste fino nativo LoRA/QLoRA sin Python, exportando adaptadores PEFT estándar (`adapter_model.safetensors` + `adapter_config.json`).
- Offload híbrido de capas entre VRAM y RAM con límite configurable (`KAZ_VRAM_MB`, `KAZ_GPU_LAYERS`).
- Soporte descrito en la card para RAG local, búsqueda web y adjuntos de documentos e imágenes en la aplicación Architect-Agentic (no se detalla si las capacidades multimodales provienen del modelo o de la aplicación).

## Casos de uso

- Asistente local en máquinas sin CUDA: el perfil KZQ4S (3,5 bpw) ocupa unos 2,4 GB de VRAM en modo híbrido 12/16 capas sobre una GTX 1660 de 6 GB, lo que permite integrar un LLM instruct en estaciones de trabajo antiguas con Windows o Linux sin instalar Python ni drivers CUDA.
- Portátiles con GPU AMD o Intel: al usar Vulkan 1.1 como backend único, el modelo se ejecuta en hardware donde `llama.cpp` con CUDA no aplica y donde el soporte de ROCm es limitado.
- Servidor de desarrollo compatible con OpenAI: `kaz_ai serve` expone `/v1/chat/completions` con streaming SSE, de modo que clientes escritos con cualquier SDK de OpenAI pueden apuntar a `http://127.0.0.1:8080` sin reescribir código.
- Ajuste fino específico de dominio: `kaz_ai lora-train` permite entrenar adaptadores LoRA sobre los pesos congelados `.kzm` y exportarlos como PEFT estándar para cargarlos después en otros stacks.
- Evaluación de cuantizaciones MoE: el repositorio publica cuatro perfiles (16-bit, KZQ4, KZQ37 y KZQ4S) que permiten medir empíricamente la degradación de calidad frente a bpw en un modelo con enrutado top-8.
- Despliegue con presupuesto de VRAM estricto: `KAZ_VRAM_MB=1200` fuerza un reparto 6/10 capas con 1,2 GB de VRAM y 15,3 tok/s de decodificación, útil en GPUs integradas o compartidas con otras cargas.
- Prototipado de agentes en escritorio: la aplicación Architect-Agentic integra chat, RAG local y búsqueda web sobre el mismo archivo `.kzm`, sin servicios en la nube.

## Benchmarks y rendimiento

El repositorio no publica benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros). Los únicos datos empíricos son de rendimiento del runtime, medidos por el autor sobre una NVIDIA GeForce GTX 1660 (6 GB VRAM) con CPU x86-64 AVX2, usando `olmoe-1b-7b-kzq4s.kzm`:

| Modo | Configuración | Capas GPU / CPU | VRAM usada | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|---|---|
| Vulkan GPU completo (GEMM por lotes) | `KAZ_GPU=1` | 16 / 0 + cabeza en GPU | ~3,3 GB | 365,0 | ~194-208 |
| Vulkan híbrido (12/16) | `KAZ_GPU_LAYERS=12` | 12 / 4 + cabeza en CPU | ~2,4 GB | 44,7 | 36,5 |
| Vulkan híbrido (tope 1,2 GB) | `KAZ_VRAM_MB=1200` | 6 / 10 + cabeza en CPU | ~1,2 GB | 18,2 | 15,3 |

El autor declara 0 errores de validación Khronos Vulkan y paridad determinista en greedy entre los tres modos. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~3,3 GB con el perfil KZQ4S y las 16 capas en GPU; ~2,4 GB con reparto 12/4; ~1,2 GB con reparto 6/10. Para KZQ4 completo y BF16 no se publican cifras.
- GPU recomendadas: cualquiera con Vulkan 1.1 funcional (NVIDIA, AMD o Intel). El autor valida sobre una GTX 1660 de 6 GB.
- Cabe en GPU de consumo: sí, con el perfil KZQ4S en tarjetas de 4-6 GB; el perfil de 16 bits no tiene mediciones publicadas y previsiblemente excede esos márgenes.
- Alternativa CPU pura: soporte AVX2/FMA/F16C en x86-64, por lo que también funciona sin GPU (latencia no publicada).
- Opciones de despliegue: únicamente el stack del propio autor (`kaz_ai` v1.8.0-stable, instalable vía `install.sh` en Linux x86_64 o `install.ps1` en Windows x64, con paquetes `.deb`, `.rpm`, `.pkg.tar.zst`, `.exe` y `.zip`). No hay conversión publicada a GGUF ni soporte declarado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 365,0 tok/s de prefill y ~194-208 tok/s de decode en modo GPU completo sobre GTX 1660; 36,5 tok/s en híbrido 12/16; 15,3 tok/s con tope de 1,2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE-7b-a1b-kmoe (este) | 6,9B | ~1,3B | No disponible | Apache-2.0 | Solo `.kzm` vía `kaz_ai`, 0 descargas |
| allenai/OLMoE-1B-7B-0924-Instruct | 6,9B | ~1,3B | No disponible en esta ficha | Apache-2.0 | HuggingFace, ecosistema estándar (safetensors) |
| Mixtral 8x7B Instruct | ~46,7B | ~12,9B | No disponible en esta ficha | Apache-2.0 | HuggingFace, GGUF, vLLM, llama.cpp |
| Qwen2-7B-Instruct (denso) | ~7,6B | 7,6B | No disponible en esta ficha | Apache-2.0 (según versión) | HuggingFace, GGUF, vLLM, llama.cpp |

La diferencia frente a los tres alternativos no está en el modelo sino en el empaquetado: este repositorio solo ofrece `.kzm` para el runtime `kaz_ai`, mientras que el modelo base de AllenAI y los modelos comparables se distribuyen en safetensors y GGUF con soporte amplio en frameworks estándar. En parámetros activos, OLMoE se sitúa cerca de un modelo denso de 1-2B, lo que explica la alta velocidad de decodificación observada en GPU de gama de entrada.

## Limitaciones y advertencias

- Repositorio no verificado: 0 descargas, 0 likes, creado y actualizado el mismo día y con tamaño declarado de 0,0 GB, por lo que los archivos `.kzm` no parecen estar aún publicados en la versión consultada.
- No es un modelo nuevo: hereda sesgos y tasas de alucinación del checkpoint instruct de AllenAI, que no se reevalúan en este repositorio.
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval ni similares para validar si la cuantización KZQ4S degrada el rendimiento respecto al BF16.
- Idiomas declarados: inglés y portugués. El castellano no figura en la metadata; su rendimiento sería, como mínimo, no garantizado.
- Encundidad de contexto no especificada en la card; no debe asumirse ninguno de los valores del modelo original sin consultarlo.
- Ecosistema cerrado de facto: solo se puede ejecutar con `kaz_ai`; no hay conversión documentada a GGUF ni integración con vLLM, llama.cpp, Ollama o TGI, lo que dificulta el despliegue en servidores estándar.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base también es Apache-2.0 y mantiene sus condiciones originales.
- Instalación de software de terceros: las instrucciones publicadas descargan e instalan binarios mediante `curl | bash` y `irm | iex`, prácticas que deben revisarse antes de aplicarlas en entornos de producción.
- Las capacidades de adjuntos de imagen o RAG descritas pertenecen a la aplicación Architect-Agentic; no está documentado que el modelo `.kzm` sea multimodal por sí mismo.

## Enlaces

- Repositorio HuggingFace: https://huggingface.co/armandosds/OLMoE-7b-a1b-kmoe
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924-Instruct
- Sitio del ecosistema Kaz: https://kazlang.xyz
- Instalador Linux: https://raw.githubusercontent.com/kazlang/kaz/main/install.sh
- Instalador Windows: https://raw.githubusercontent.com/kazlang/kaz/main/install.ps1
- Releases v1.8.0-stable: https://github.com/kazlang/kaz/releases/tag/v1.8.0-stable
- Repositorio Kaz: https://github.com/kazlang/kaz
