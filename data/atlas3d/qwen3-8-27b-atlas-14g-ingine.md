# Atlas3D/Qwen3.8-27B-atlas-14g-ingine

## Resumen
Qwen3.8-27B-atlas-14g-ingine es un checkpoint cuantizado de forma mixta (elástica) del modelo Qwen3.8-27B de Qwen, derivado a su vez del checkpoint NVFP4 publicado por NVIDIA, y empaquetado por Atlas3D para su motor de inferencia `atlas-ingine`. No es un modelo nuevo: es una redistribución de pesos con una asignación de precisión por capas pensada para reducir el espacio ocupado en disco y en VRAM hasta unos 12,75 GiB, de modo que un modelo de 27.000 millones de parámetros pueda ejecutarse en GPUs NVIDIA de 16 a 24 GB.

La propuesta técnica es una cuantización elástica con cuatro niveles de precisión: atención en FP8 en las cuatro primeras y cuatro últimas capas, atención en NVFP4 en el núcleo, feed-forward en NVFP4 en los bordes y en formato ATLAS3 (aproximadamente 3,5 bits por peso) en el núcleo, más embeddings y cabeza de salida en NVFP4. El autor reporta una reducción de 6,02 GiB frente al checkpoint NVFP4 original de 18,77 GiB y un pico de 12,64 GiB de VRAM a 4K de contexto sobre una RTX PRO 6000 Blackwell.

Su relevancia es acotada y muy específica: solo es utilizable con el motor `atlas-ingine` (rama `main`), no con vLLM, llama.cpp ni Ollama, y las mediciones publicadas son verificaciones de resumen del autor, sin logs brutos ni comparación sistemática contra los pesos BF16 originales. Es, por tanto, un artefacto de ingeniería para entornos controlados con ese runtime, no un checkpoint de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), con pesos en precisión mixta por capas; el repositorio no detalla la arquitectura interna más allá de la asignación de precisión |
| Parametros totales | El nombre indica 27B; el recuento no está verificado en la información disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens configurados; la ejecución reportada se hizo a 4K y el autor advierte que el límite configurado no garantiza contexto usable en una GPU concreta |
| Tipos de cuantizacion | Mixta: FP8 (atención en capas 0-3 y 60-63), NVFP4 (atención en capas 4-59, MLP en bordes, embeddings y lm_head), ATLAS3 a ~3,5 bits por peso (MLP en capas 4-59); etiquetada como 8-bit y elastic-quantization |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.8-27B, no listados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, 4 shards, 13.689.792.172 bytes (12,75 GiB); índice en `model.safetensors.index.json` y configuración de precisión en `hf_quant_config.json` |

## Arquitectura y entrenamiento
El checkpoint no añade entrenamiento: es una recuantización del checkpoint NVFP4 de NVIDIA (`nvidia/Qwen3.8-27B-NVFP4`), que a su vez deriva de `Qwen/Qwen3.8-27B`. La herramienta declarada es `tools/quantize_elastic_qwen38.py`, y la asignación de precisión se distribuye por bloques de capas: los bordes (capas 0-3 y 60-63) conservan atención en FP8 y MLP en NVFP4, mientras que el núcleo (capas 4-59) baja la atención a NVFP4 y el MLP a ATLAS3. Los embeddings y la cabeza de salida se mantienen en NVFP4.

El checkpoint es solo de texto: los tensores de visión (`visual`) y de predicción multi-token (`mtp`) se excluyen de los shards, aunque el `config.json` heredado conserve `vision_config` y metadatos de ModelOpt. La verificación publicada es una comparación de siguiente token sobre un prompt de 139 tokens: el pack y la fuente de NVIDIA coinciden en 26 de 32 posiciones. No se aportan logs brutos, ni comparación con los pesos BF16 originales, ni resultados de tareas de contexto largo. No se documenta en la información disponible ningún dato sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades
- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3.8-27B.
- Razonamiento, código y matemáticas: capacidades propias de la familia Qwen3.8, aunque el repositorio no publica evaluaciones que las cuantifiquen tras la cuantización.
- Sin capacidades de visión: los tensores visuales se han eliminado explícitamente.
- Sin predicción multi-token: los tensores `mtp` también se excluyen.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no documentado en la model card; depende del modelo base y del motor.
- Modo de razonamiento con etiquetas think: no documentado en la información disponible.
- Ejecución con verificación de integridad: el motor `atlas-ingine` aplica comprobaciones `PinnedVerified` sobre configuración, tokenizador, plantilla de chat y shards de pesos.

## Casos de uso
- Despliegue en GPU de 16 a 24 GB: el caso de uso declarado por el autor. Con 12,75 GiB de pesos, el checkpoint deja margen para caché KV y activaciones en tarjetas como RTX 4090, RTX 5090 o A5000, siempre que se use `atlas-ingine` y se parta de 4K de contexto medido.
- Servidor local compatible con OpenAI: `ingine-serve` expone un endpoint en `127.0.0.1:8003` que permite integrar el modelo en aplicaciones existentes que hablen el protocolo de OpenAI, sin reescribir clientes.
- Prototipado de asistentes conversacionales en estación de trabajo: para equipos que ya tienen una RTX PRO 6000 o similar y quieren evaluar la familia Qwen3.8 en local antes de pasar a un despliegue mayor.
- Evaluación de técnicas de cuantización elástica: el repositorio sirve como referencia reproducible para estudiar el impacto de asignar FP8, NVFP4 y ATLAS3 por bloques de capas, con verificación SHA-256 de los 18 ficheros esperados.
- Pipelines de generación de texto por lotes en un único GPU: el motor `ingine-bench` incluido permite medir throughput y latencia antes de comprometerse con un contexto mayor.
- Entornos con requisitos de integridad de artefactos: el flujo de descarga con `SHA256SUMS` y las comprobaciones `PinnedVerified` del motor encajan en despliegues donde se exige trazabilidad del binario de pesos.
- Validación de contextos intermedios: el autor sugiere empezar en 4K y subir gradualmente registrando el pico de VRAM; es un caso de uso de ingeniería para calibrar el límite real de contexto en cada tarjeta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es una comparación de siguiente token entre el pack y el checkpoint NVFP4 de NVIDIA: coincidencia en 26 de 32 posiciones sobre un prompt de 139 tokens con los mismos tokens precedentes en cada paso. No hay MMLU, HumanEval, GSM8K ni evaluaciones de contexto largo.

Datos medidos declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Hardware de medida | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (`sm_120a`, ruta de cómputo BF16) |
| Contexto de medida | 4K tokens |
| Peso en disco | 12,75 GiB (13.689.792.172 bytes, 4 shards) |
| Pico de VRAM reportado | 12,64 GiB |
| Reducción frente a NVFP4 de NVIDIA | 6,02 GiB (base de 18,77 GiB) |
| Coincidencia de siguiente token | 26 de 32 posiciones |

## Requisitos de hardware
- VRAM estimada: 12,75 GiB de pesos en disco; el autor reporta 12,64 GiB de pico a 4K de contexto en RTX PRO 6000 Blackwell. El propio repositorio señala que no explica por qué el pico reportado es inferior al tamaño de los ficheros.
- GPU objetivo declarada: NVIDIA de 16 a 24 GB. El caso medido es una RTX PRO 6000 Blackwell Workstation Edition (`sm_120a`).
- Arquitecturas soportadas en la compilación de ejemplo: Ampere, Ada, Hopper y Blackwell (`-DCMAKE_CUDA_ARCHITECTURES="86;89;120a"`), es decir, RTX 30/40/50, A100, H100 y PRO 6000.
- Volta V100 (`sm_70`): requiere el preset `legacy-fp16` con CUDA 12.9.
- Cabe en GPU de consumo: el objetivo son tarjetas de 16-24 GB, pero el autor advierte explícitamente que encajar en una tarjeta de 16-24 GB "sigue sin verificarse"; la única ejecución reportada es en RTX PRO 6000.
- Opciones de despliegue: exclusivamente `atlas-ingine` (rama `main` con soporte ATLAS3 y comprobaciones `PinnedVerified`), compilado con CMake, Ninja y toolchain CUDA. Los binarios son `ingine-serve` e `ingine-bench`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entorno: Bash, `hf`, GNU `sha256sum`, `grep`, Git, CMake, Ninja y CUDA. No se especifica sistema operativo ni versión.
- Latencia y throughput: no disponibles. El repositorio no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-atlas-14g-ingine | 27B (nombre, sin verificar) | 262.144 configurados; 4K medidos | Mixta FP8 / NVFP4 / ATLAS3, 12,75 GiB | Apache-2.0 | Solo `atlas-ingine` | Hugging Face, 297 descargas |
| nvidia/Qwen3.8-27B-NVFP4 | 27B (nombre) | No disponible | NVFP4, 18,77 GiB | No disponible en esta ficha | ModelOpt / TensorRT-LLM (no confirmado aquí) | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (nombre) | No disponible | BF16 original | No disponible en esta ficha | Cualquiera compatible con Qwen3.8 | Hugging Face |

La comparación relevante es de tamaño de pesos: el pack de Atlas3D ocupa 12,75 GiB frente a los 18,77 GiB del NVFP4 de NVIDIA, una reducción de 6,02 GiB. Frente al BF16 original, que no se incluye en la información disponible, la reducción sería mayor, pero no hay datos para cuantificarla ni para comparar calidad. No se dispone de benchmarks que permitan comparar rendimiento en tareas.

## Limitaciones y advertencias
- Dependencia total de un runtime propio: sin `atlas-ingine` (rama `main` con soporte ATLAS3) el checkpoint no es utilizable. No hay conversión documentada a GGUF ni soporte en vLLM, llama.cpp u Ollama.
- Verificación incompleta: las mediciones publicadas son resúmenes del autor; no se aportan logs brutos ni artefactos del harness de evaluación.
- Sin comparación con los pesos BF16 originales: no hay evidencia publicada del impacto de la cuantización en calidad más allá de la coincidencia de 26/32 tokens en un único prompt de 139 tokens.
- Contexto real no establecido: el límite configurado es de 262.144 tokens, pero la única ejecución medida fue a 4K y el autor advierte que el límite configurado no garantiza contexto usable en una GPU dada.
- Encaje en 16-24 GB sin verificar: el propio autor indica que "fit on a 16-24 GB card remains unverified".
- Inconsistencia de memoria: el pico reportado (12,64 GiB) es inferior al tamaño de los pesos en disco (12,75 GiB) y el repositorio no lo explica.
- Metadatos heredados engañosos: `config.json` conserva `vision_config` y metadatos de ModelOpt aunque los tensores de visión y de predicción multi-token se han eliminado; no debe asumirse capacidad multimodal.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte explícitamente que no se infiera el tamaño de pesos ni la VRAM a partir del recuento de parámetros.
- `SHA256SUMS` desactualizado para `README.md`: la verificación debe omitir esa entrada; se esperan 18 ficheros en estado `OK`.
- Revisión del motor sin fijar: las mediciones carecen de una revisión concreta de `atlas-ingine`, por lo que la reproducibilidad exacta no está garantizada.
- Sesgos y alucinaciones: no hay información específica publicada para este checkpoint; los sesgos heredados del modelo base Qwen3.8-27B no se documentan en la model card.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingüe tras la cuantización.
- Licencia Apache-2.0: permite uso comercial, pero las obligaciones de atribución y las condiciones del modelo base y del checkpoint NVFP4 de NVIDIA deben revisarse por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
