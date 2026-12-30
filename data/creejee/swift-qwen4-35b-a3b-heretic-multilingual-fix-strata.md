# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix-Strata es un paquete de pesos en formato nativo Strata (`v3`) derivado de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal con 20.480.395.008 parámetros almacenados en el Hub y capacidad image-text-to-text. Lo publica el usuario CreeJee a partir de seis modelos base y LoRA de terceros (ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, strata-engine/Qwen4-35B-A3B-Strata, Baguvics langleak-fix, LPFchan Multilingual-Fix y RadixArk Dflash2), combinados en un merge en precisión FP32 a partir de BF16.

El modelo resuelve dos problemas prácticos: por un lado, aplica una ortogonalización de rechazos ("Heretic v3") sobre 44 tensores de proyección BF16 en las capas 18..39, sin tocar ninguno de los 40 expertos enrutados, lo que reduce o elimina las negativas de seguridad integradas; por otro, incorpora los parches de fuga multilingüe (langleak-fix, scale 1.0) y Multilingual-Fix v3.2 (rank 37, scale 0.80, sobre `lm_head`) para mitigar el desequilibrio entre idiomas. Se distribuye en tres niveles de cuantización nativa (`Compact-v3`, `Balanced-v3` y `Ultra` de 6.21 bits), junto con embeddings por capa (PLE) en Q4 y Q8_0, un drafter MTP y un drafter especulativo DFlash2.

Es relevante ahora porque el motor Strata `v0.2.35+` ha retirado el ejecutable independiente `strata-q4-lite` y ejecuta estos paquetes de forma nativa en el motor principal, con soporte para CUDA 12/13, AMD HIP, Intel Arc SYCL y Apple Silicon Metal. El repositorio acumula 11.346 descargas y 103,6 GB de tamaño total, lo que refleja una distribución orientada a despliegue local y experimentación, no a producción gestionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con torre de visión, transformer multimodal; etiquetas: qwen4, moe, mtp, vision |
| Parametros totales | 20.480.395.008 (metadatos del Hub); la nomenclatura del repo indica 35B-A3B |
| Parametros activos | No disponible de forma explícita; la nomenclatura "A3B" sugiere aproximadamente 3.000 millones, sin confirmar en la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Paquetes nativos Strata v3: Compact (14.21 GiB), Balanced (23.16 GiB) y Ultra 6.21-bit (26.15 GiB); PLE en Q4 (10.73 GiB) y Q8_0 (20.27 GiB); drafters Q4_0 y selector-Q4 |
| Idiomas soportados | Multilingüe (etiquetas multilingual-fix y korean); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata `.strata` v3 nativo, GGUF (PLE y mmproj), paquetes `.pack` de DFlash2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos de la familia Qwen4, con 40 expertos enrutados y una torre de visión de 27 capas (`qwen3vl_merger`, convertible a un `mmproj` GGUF de 334 tensores). Sobre esa base se han aplicado tres intervenciones principales: una ortogonalización de rechazos Heretic v3 que modifica 44 tensores de proyección BF16 en las capas 18 a 39 dejando intactos los 40 expertos enrutados; un parche langleak-fix con escala 1.0; y Multilingual-Fix v3.2 con rango 37 y escala 0.80 sobre `lm_head`. El merge se ejecutó en una sola pasada en FP32 partiendo de pesos BF16, lo que evita pérdidas por acumulación de redondeos sucesivos. El repositorio indica explícitamente "0 / 40 routed experts modified".

El repositorio incluye además componentes de aceleración de decodificación: un drafter MTP canónico de diciembre (`e45bb952`, 357,8 MiB) y dos paquetes DFlash2 `DF2P` (base Q4_0 de 386,6 MiB y selector-Q4 de 212,3 MiB) que toman taps de bloque en las capas 19, 23, 27, 31 y 35 para decodificación especulativa en CUDA, HIP y Metal. La preparación Q4S v6 emplea scripts propios (`qwen4_strata_to_gguf.py`, `iq_pack.py --compat-bf16`, `qwen4_strata_pack_fix.py --q4s --strata`, `qwen4_mtp_strata_rt.py` y `qwen4_vision_strata_to_gguf.py`). No se dispone de datos sobre volumen de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto multilingüe con parches específicos de corrección de fuga entre idiomas y soporte declarado de coreano.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante torre de visión de 27 capas.
- Razonamiento de múltiples pasos y modo de pensamiento mediante decodificación especulativa con MTP y DFlash2.
- Razonamiento sobre mezcla de expertos con activación dispersa (40 expertos enrutados).
- Comportamiento de rechazo reducido o eliminado ("Heretic v3"), orientado a escritura creativa y evaluación de alineamiento.
- Cuantización agresiva con pérdida controlada: tres niveles de precisión y embeddings por capa opcionales en RAM del sistema.
- Ejecución multiplataforma vía el motor Strata nativo: NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Experimentación en evaluación de alineamiento: el modelo sirve como sujeto de pruebas para medir el efecto de la ortogonalización de rechazos sobre 44 tensores de proyección, comparando respuestas antes y después del merge con los modelos base Heretic.
- Escritura creativa sin restricciones de contenido: el paquete Heretic elimina o atenúa rechazos integrados, adecuado para generación literaria de ficción adulta o guiones en entornos controlados.
- Investigación multilingüe: los parches langleak-fix y Multilingual-Fix v3.2 permiten evaluar la estabilidad de respuestas en coreano y otros idiomas frente a la fuga de idioma típica en merges.
- Despliegue local en estaciones de trabajo con 24 a 32 GB de VRAM: el paquete Ultra de 6.21 bits (26,15 GiB) ofrece alta precisión encajando en una GPU de gama profesional o consumer de gran memoria.
- Despliegue en equipos con poca memoria gráfica: la combinación Compact-v3 (14,21 GiB) más PLE-Q4 en RAM del sistema (10,73 GiB, 0 VRAM) permite ejecutar el modelo con 8 a 12 GB de VRAM y 16 GB de RAM.
- Ejecución en Apple Silicon: el motor Strata soporta Metal y el portfolio ofrece variantes oMLX unificadas, lo que permite inferencia local en Mac con memoria unificada.
- Aceleración de la latencia en producción: los drafters MTP (357,8 MiB) y DFlash2 (212 a 386 MiB) habilitan decodificación especulativa para reducir el tiempo por token en tareas de chat interactivo.
- Análisis de documentos con imágenes: la torre de visión convertible a mmproj de 334 tensores permite extracción de información de capturas, diagramas o documentos escaneados junto con texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8 a 12 GB con Compact-v3 (14,21 GiB) más 16 GB de RAM; 16 a 24 GB con Balanced-v3 (23,16 GiB) más 32 GB de RAM; 24 a 32+ GB con Ultra 6.21-bit (26,15 GiB) más 48 a 64 GB de RAM.
- Los paquetes PLE (Q4 de 10,73 GiB y Q8_0 de 20,27 GiB) consumen 0 GB de VRAM y residen en RAM del sistema.
- GPU recomendadas: el motor Strata cubre NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal. No se especifican modelos concretos como A100, H100 o RTX 4090 en la documentación.
- Cabe en GPU consumer de gama alta: el nivel Compact encaja en tarjetas de 12 GB o más con RAM auxiliar; el nivel Ultra requiere 24 a 32 GB de VRAM.
- Despliegue: motor Strata `0.2.35+` nativo (ruta de paquetes `.strata` v3 con preparación Q4S v6); alternativamente, importación directa de GGUF de dos shards desde el repositorio hermano Heretic-Multilingual-Fix-GGUF.
- Drafters opcionales: MTP (`33251c4b...`, 357,8 MiB) y DFlash2 (`--drafting dflash2`, 212,3 o 386,6 MiB).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata | 20.480.395.008 | No disponible | Apache 2.0 | Hub HF, 11.346 descargas | Merge Heretic + Multilingual-Fix en Strata v3 |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | No disponible | No disponible | Base del merge | Modelo base sin modificar |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | No disponible | No disponible | No disponible | Base del merge | Aporta la ortogonalización de rechazos |
| strata-engine/Qwen4-35B-A3B-Strata | No disponible | No disponible | No disponible | Base del merge | Aporta los expertos QAT de Section 4 |

## Limitaciones y advertencias

- El modelo es una derivación "uncensored" / "abliterated": los rechazos de seguridad integrados están sustancialmente reducidos o eliminados. Se distribuye "AS IS" para investigación, evaluación de alineamiento, escritura creativa y experimentación local controlada; el usuario asume toda la responsabilidad sobre las salidas.
- Riesgo de alucinación no cuantificado: no hay benchmarks públicos de fidelidad ni de factualidad en la información disponible.
- Al ser un merge de seis fuentes, es esperable degradación de capacidades no medidas; no se documenta una evaluación comparativa frente a los modelos base.
- La ventana de contexto no está declarada, lo que impide planificar cargas de trabajo con prompts largos sin verificación empírica.
- La lista de idiomas soportados no está detallada más allá de las etiquetas multilingüe y coreano; el comportamiento en castellano no está verificado.
- El formato `.strata` v3 exige el motor Strata `0.2.35+` y una preparación Q4S v6 con varios scripts; no es compatible directamente con llama.cpp, vLLM, Ollama o TGI, salvo a través de la ruta alternativa de importación GGUF.
- El tamaño del repositorio (103,6 GB) implica costes de almacenamiento y de descarga considerables.
- Las referencias a "Qwen4" y a los repositorios base no se corresponden con modelos ampliamente verificados en la información proporcionada; conviene validar la identidad y procedencia real de los pesos antes de usarlos en cualquier entorno con datos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Portfolio unificado Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Strata (Std / Heretic / Cyber): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt (Std / Heretic / Cyber): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
