# ahrazzle/SiliNanbeige-4.3-3B-v2

## Resumen

SiliNanbeige-4.3-3B-v2 es un checkpoint de generación de texto derivado de Nanbeige4.3-3B, un transformer de 3B parámetros con arquitectura de bucles (looped transformer) en el que los mismos 22 bloques físicos del decodificador se reutilizan en dos pasadas secuenciales. Lo desarrolla ahrazzle bajo las etiquetas Moissanite Labs y Foundation-0, y su aportación no es un reentrenamiento, sino una intervención de estabilización sobre un checkpoint ya cuantizado a 4 bits.

El problema que aborda es específico: en un transformer con recurrencia, las direcciones de representación que quedan fuera del soporte de calibración pueden amplificarse entre pasadas en lugar de amortiguarse, algo que la cuantización a 4 bits agrava. La versión v1 ya resolvía parte del problema cuantizando contra el Hessiano conjunto de ambos bucles (PC-WSC + DRQ); v2 mantiene los 154 tensores empaquetados de v1 bit a bit idénticos y añade dos defensas ortogonales: un proyector de entrada REM factorizado y ortogonal al Hessiano, y un guardián de runtime sin parámetros (SchmittMultiBandLoopGuard) que actúa en la frontera de recurrencia.

El resultado medido es una mejora modesta pero verificada en perplejidad y KLD sobre WikiText-2 respecto a v1, junto con reducciones notables en métricas de amplificación de modos no soportados. Es un modelo de nicho, orientado a investigación sobre cuantización y estabilidad de arquitecturas recurrentes, no un modelo de propósito general listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con bucles (looped transformer, `num_loops = 2`), 22 bloques físicos reutilizados en dos pasadas; capas lineales cuantizadas `SymInt4Linear` con kernels Triton |
| Parámetros totales | 2.652.404.736 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits en pesos empaquetados (post-training quantization con PC-WSC + DRQ); buffers REM en FP16; tags del repo mencionan también 8-bit |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code`); tamaño del repo 3.8 GB, `model.safetensors` 3.7304 GB / 3.4742 GiB |

## Arquitectura y entrenamiento

La base es Nanbeige4.3-3B, un transformer decodificador de 3B parámetros configurado como looped transformer: los mismos 22 bloques se ejecutan dos veces en secuencia, de modo que la profundidad efectiva de cómputo duplica la profundidad física. Sobre esa base, el autor aplica una cadena de intervenciones de cuantización y estabilización. v1 cuantiza a 4 bits contra el Hessiano conjunto de Loop-1 y Loop-2 (PC-WSC + DRQ) en lugar de contra Loop-1 solo, y v2 no recuantiza: congela los 154 tensores `qweight` y `scales` de v1 y añade dos mecanismos.

El primero es REM (`eps=0.30`, `k=64`), un proyector de entrada factorizado y ortogonal al Hessiano aplicado en los 88 puntos de entrada lineal del decodificador, con la forma `x ↦ x - 0.30 (x V) Vᵀ`, implementado como 88 buffers `REMInputProjector` compartidos en FP16 (+64,88 MB). El segundo es SchmittMultiBandLoopGuard, un guardián de runtime sin parámetros que monitoriza cuatro bandas de holonomía direccional en la frontera Loop-1/Loop-2 y activa amortiguamiento contractivo en Loop-2 solo cuando las representaciones salen de la envolvente limpia. El autor documenta que la suavización WT-NREM previa a la cuantización se omitió deliberadamente porque una ablación previa la falsificó (+0,1149 de regresión en KLD) al solaparse espectralmente con PC-WSC + DRQ. No se dispone de información sobre el dataset de entrenamiento original de Nanbeige4.3-3B ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Nanbeige4.3-3B.
- Razonamiento y generación de código en la medida en que lo soporte el modelo base (no se documentan evaluaciones específicas en esta ficha).
- Ejecución con pesos de 4 bits empaquetados y kernels Triton personalizados para las capas `SymInt4Linear`.
- Proyector REM de entrada aplicado en runtime sobre los 88 puntos lineales del decodificador.
- Guardián dinámico de estabilidad (SchmittMultiBandLoopGuard) que amortigua la segunda pasada del bucle cuando detecta desviaciones de la envolvente calibrada.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Investigación sobre cuantización de arquitecturas recurrentes: el checkpoint sirve como referencia reproducible para estudiar cómo se propaga el error de cuantización a través de pasadas repetidas de los mismos bloques, con métricas de KLD y perplejidad ya publicadas frente al profesor BF16.
- Evaluación de técnicas de proyección ortogonal al Hessiano: REM puede compararse contra su control nulo emparejado (`V_rand_REM` en el mismo complemento ortogonal), lo que permite aislar el efecto de la dirección elegida del de la mera perturbación de pesos.
- Estudio de guardianes de runtime sin parámetros: el SchmittMultiBandLoopGuard es un mecanismo activable y desactivable que no altera los pesos, útil para medir el coste y el beneficio de la amortiguación condicional en inferencia.
- Reproducción de pipelines de cuantización post-training: el autor documenta dos rutas (A y B) con criterios de desempate preregistrados, lo que facilita replicar la metodología en otros modelos con recurrencia.
- Despliegue en hardware de gama media para pruebas de concepto: con 3,73 GB de pesos en 4 bits, el modelo cabe en GPUs de consumo con suficiente VRAM, lo que permite experimentar con la arquitectura de bucles sin acceso a clústeres.
- Análisis de estabilidad en texto limpio frente a inyecciones fuera de variedad: el autor reporta 0/76 falsos positivos en texto limpio y supresión del 93,75% de oscilaciones de conmutación, datos útiles para validar detectores de deriva en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en una NVIDIA L4 (`l4x1`) contra el profesor BF16 y el checkpoint v1. WT2 = WikiText-2, C4 = dataset C4, KLD = divergencia KL.

| Modelo | Tamaño | WT2 PPL (32x512) | WT2 KLD vs BF16 (Δ vs v1) | WT2 Top-1 | C4 PPL (16x512) | C4 KLD vs BF16 (Δ vs v1) | DreamAmp (Δ vs v1) | AdvPost post-norm (Δ vs v1) | AdvGain (Δ vs v1) | 16 prompts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nanbeige4.3-3B (BF16 profesor) | 8,34 GB | 31,7334 | 0,000000 | 1,0000 | 50,4528 | 0,000000 | 0,571383 | 3,6634 | 241,24 | 9/16 |
| v1 (padre, `71b4ecaa68`) | 3,6655 GB | 31,8153 | 0,193105 (0,000000) | 0,8181 | 48,1813 | 0,238163 (0,000000) | 0,581505 (0,00%) | 3,9592 (0,00%) | 332,06 (0,00%) | 9/16 |
| v2 (Route B + Schmitt, recarga en frío) | 3,7304 GB | 31,1992 | 0,190704 (-0,002401) | 0,8186 | 49,1356 | 0,238639 (+0,000476) | 0,526112 (-9,53%) | 3,7477 (-5,34%) | 275,05 (-17,17%) | 8/16 |
| Control nulo emparejado (`V_rand_REM`, k=64) | 3,7304 GB | 31,3767 | 0,193452 (+0,000347) | 0,8194 | 48,1875 | 0,238705 (+0,000542) | 0,594434 (+2,22%) | 4,0314 (+1,82%) | 284,88 (-14,xx%) | no disponible |

El autor reporta además, para el guardián Schmitt, 0/76 falsos positivos en texto limpio, 0,00000000 de deriva de KLD sobre texto limpio, 93,75% de supresión de oscilaciones de conmutación y -38,74% de contracción adicional de holonomía tras el guardián en inyecciones gaussianas fuera de variedad. No hay benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4 GB solo para pesos (3,4742 GiB) más overhead de activaciones, caché KV y buffers REM (64,88 MB adicionales). Con contexto largo la VRAM crece de forma no determinada en la documentación.
- GPU recomendadas: el autor valida en NVIDIA L4 (`l4x1`); por tamaño, cabría en RTX 3090, RTX 4090, A10, L4 y A100/H100 con margen amplio.
- GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; el modelo está diseñado para ejecutarse en 4 bits y no requiere hardware de datacenter.
- Opciones de despliegue: la librería es `transformers` con `custom_code`, por lo que requiere `trust_remote_code=True`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; los kernels Triton personalizados y el guardián de runtime probablemente exigen el código propio del repo.
- Latencia y throughput: no disponibles. El guardián Schmitt añade cómputo condicional en la frontera de recurrencia, y las capas `SymInt4Linear` dependen de kernels Triton cuyo rendimiento no se cuantifica en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliNanbeige-4.3-3B-v2 | 2,65B | no disponible | 4 bits PTQ (PC-WSC + DRQ) | Apache 2.0 | Hugging Face, 0 descargas |
| Nanbeige/Nanbeige4.3-3B (base BF16) | 3B aprox. | no disponible | BF16 | Apache 2.0 | Hugging Face, modelo upstream |
| Nanbeige4.3-3B-INT4 (QAT upstream) | 3B aprox. | no disponible | 4 bits QAT | Apache 2.0 | Hugging Face, 3,73 GiB |
| ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit (v1) | 2,65B | no disponible | 4 bits PTQ | Apache 2.0 | Hugging Face, checkpoint padre |

La comparación relevante es interna a la familia: v2 mejora a v1 en KLD y perplejidad de WikiText-2 (-0,002401 de KLD, PPL 31,1992 frente a 31,8153) y reduce DreamAmp un 9,53% y AdvGain un 17,17%, con un coste de +64,88 MB de tamaño. Frente al modelo QAT upstream, v2 queda prácticamente igual en tamaño (3,7304 GB frente a 3,73 GiB) pero no se publican comparaciones directas de calidad con él.

## Limitaciones y advertencias

- Modelo de nicho y muy reciente: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de los resultados reportados por el autor.
- Solo inglés: los metadatos declaran únicamente `en`; no hay evidencia de calidad multilingüe.
- Longitud de contexto no documentada, lo que impide planificar despliegues que dependan de ventanas largas.
- Requiere `trust_remote_code=True` y código personalizado (kernels Triton, `SymInt4Linear`, `REMInputProjector`, SchmittMultiBandLoopGuard), lo que aumenta la superficie de riesgo en producción y complica la integración con servidores de inferencia estándar.
- Riesgo de alucinación no evaluado: no se publican benchmarks de veracidad ni de tareas abiertas.
- Las métricas de estabilidad (DreamAmp, AdvPost, AdvGain, holonomía) son definiciones propias del autor; su correlación con calidad percibida en uso real no está establecida.
- El control nulo emparejado muestra que parte de la mejora podría atribuirse a la perturbación genérica más que a la dirección ortogonal elegida: el control también reduce AdvGain (-14,xx%) aunque empeora DreamAmp y AdvPost.
- Licencia Apache 2.0 heredada, lo que permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B y de los componentes de código incluidos (SiliQuant, bi0, Aletheia) antes de desplegar.
- El autor documenta que la ablación de WT-NREM falló (+0,1149 de KLD), lo que sugiere que la combinación de técnicas es sensible al orden y no necesariamente transferible a otros modelos sin recalibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliNanbeige-4.3-3B-v2
- Checkpoint padre v1: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit
- Colección del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Repositorio bi0: https://github.com/Foundation-0/bi0
- Repositorio Aletheia: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/SiliNanbeige-4.3-3B-v2/blob/main/LICENSE
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
