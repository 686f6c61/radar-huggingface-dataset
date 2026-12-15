# MATLOWAI/flux2-klein-9b-turbo-shrink

## Resumen

FLUX.2-Klein-9B — Turbo Shrink es una colección de adaptadores LoRA y "basins" de espacio latente de 481 KiB a 4,78 MiB desarrollados por MATLOWAI para el modelo base FLUX.2-Klein de 9B parámetros (arquitectura DiT de doble y simple stream, 8 bloques double + 24 single). El propósito declarado es sustituir hooks explícitos de control de atención y dials externos por adaptadores LoRA entrenados con el método DeTangle, reduciendo el tamaño de los artefactos en varios órdenes de magnitud frente a checkpoints completos.

El autor afirma que sus LoRA "Zero-Hook DeTangle" superan a los hooks explícitos `MAIDialBasinRack Single` por un factor de 1,6×–6,6× en métricas DINO y alcanzan el mejor CLIP OOD de su colección (29,83) en 20 prompts no vistos, además de corregir errores tipográficos del modelo base y escalar a resolución 2K con el atlas espacial 2D híbrido (DINO 22,07). Todos los resultados son autoinformados por el autor y verificados únicamente mediante inspección visual en un Space interactivo; no hay evaluación independiente.

Es relevante ahora porque propone una alternativa de bajo coste (481 KiB frente a checkpoints de decenas de GB) para control de generación de imagen en ComfyUI, pero el repositorio tiene 0 descargas y 0 likes, y la licencia remite a la del modelo base y del adaptador sin especificar términos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA / basins de espacio latente sobre FLUX.2-Klein (DiT, 8 bloques double-stream + 24 single-stream) |
| Parametros totales | No disponible (los artefactos son LoRA/basins de 481 KiB–4,78 MiB; el modelo base declarado es de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen en fp32) |
| Idiomas soportados | No disponibles (modelo text-to-image; el prompt textual se gestiona en el modelo base) |
| Licencia | other — `inherits-upstream-base-and-adapter-license` (hereda la licencia del modelo base y del adaptador upstream, no especificada) |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

Los artefactos son adaptadores de bajo rango (LoRA) y "basins" de espacio latente entrenados sobre el backbone DiT de FLUX.2-Klein, que combina 8 bloques double-stream y 24 bloques single-stream. El método denominado DeTangle produce tres basins "Zero-Hook" de 481 KiB cada uno (`basin_1`, `basin_2`, `basin_3`, fp32, `R² 0.999` en el ajuste declarado) que se aplican con el nodo estándar `LoraLoaderModelOnly` en un rango de fuerza de -1,5 a +1,5, sin necesidad de hooks personalizados. Adicionalmente se incluyen dos atlas espaciales 4×4 de 4,78 MiB (`double_spatial` y `single_spatial`) que se aplican mediante `MAIDialBasinRack` con `space=spatial`, `strength=1.5` y `gate_steps=3`, y que permiten controlar encuadre global, giro de la imagen y zoom.

El autor no publica el número de tokens, la composición del dataset ni si hubo RLHF/DPO o fine-tuning supervisado sobre el modelo base; el entrenamiento se describe como ajuste de adaptadores sobre FLUX.2-Klein con el código de investigación DeTangle. Las innovaciones declaradas son el uso de basins de bajo rango como sustituto de hooks explícitos de atención, el atlas espacial 2D híbrido (double + single stream apilados) y la corrección de tipografía del modelo base mediante la componente espacial.

## Capacidades

- Generación de imagen texto-a-imagen sobre el modelo base FLUX.2-Klein (el adaptador no añade capacidades nuevas, modula el comportamiento del base).
- Control de generación mediante LoRA aplicables con nodos estándar de ComfyUI (`LoraLoaderModelOnly`), sin hooks personalizados.
- Control espacial 2D: encuadre global, giro horizontal (pier flip) y zoom mediante los atlas `double_spatial` y `single_spatial`.
- Corrección de tipografía del modelo base (el autor reporta la corrección de `BOLLANGERIE` a `BOULANGERIE 1924`).
- Escalado a resolución 2K con el atlas espacial híbrido (métricas declaradas: DINO 22,07, PatD 53,19, LumD 62,15).
- Compatibilidad con flujos de ComfyUI mediante grafos JSON listos para arrastrar (requiere `ComfyUI-Dials`).
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni multimodalidad de audio o vídeo.

## Casos de uso

- Ajuste fino de tipografía en carteles y packaging: aplicar los basins Zero-Hook con `LoraLoaderModelOnly` a fuerza moderada para corregir errores de texto del modelo base en rótulos y marcas, evitando reentrenar el checkpoint completo.
- Control de encuadre y composición en ilustración editorial: usar el atlas `double_spatial` con `MAIDialBasinRack` (`strength=1.5`, `gate_steps=3`) para fijar el encuadre global y el zoom sin cambiar el prompt.
- Volteo controlado de escenas (pier flip): emplear el atlas espacial para invertir la orientación de elementos de paisaje (muelles, acantilados) de forma consistente, según el autor con 20/20 recortes 1:1 sin artefactos.
- Generación a 2K en pipelines de producción gráfica: aplicar el atlas híbrido double + single para mantener detalle a 2K con métricas DINO/PatD/LumD superiores al base según el autor.
- Prototipado rápido en ComfyUI con requisitos de disco mínimos: los artefactos ocupan 481 KiB–4,78 MiB, lo que permite distribuir variantes de estilo o control en flujos de trabajo sin duplicar checkpoints de decenas de GB.
- Investigación reproducible sobre control de atención: utilizar los basins como referencia de bajo rango frente a hooks explícitos, comparando con el código DeTangle y el Space interactivo A/B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor reporta métricas propias de evaluación visual, no verificadas de forma independiente:

| Metrica (autoinformada) | Valor declarado |
|---|---|
| CLIP OOD (20 prompts no vistos) | 29,83 (el más alto de su colección) |
| DINO a 2K | 22,07 |
| PatD a 2K | 53,19 |
| LumD a 2K | 62,15 |
| Factor frente a hooks explícitos `MAIDialBasinRack Single` | 1,6×–6,6× (p. ej. clockmaker DINO 6,10 vs 2,00; LumD 2,06 vs 0,31) |
| Ajuste de los basins | R² 0,999 |
| Recortes 1:1 sin artefactos (Exp 55C) | 20/20 (lap 25,20 vs base 21,67) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende íntegramente del modelo base FLUX.2-Klein de 9B, no de los adaptadores de 481 KiB–4,78 MiB, cuyo coste en memoria es despreciable.
- GPU recomendadas: no especificadas por el autor; para un DiT de 9B en fp32/fp16 se requiere hardware de gama alta, pero no hay datos confirmados en la información proporcionada.
- Cabe en GPU de consumo: no disponible (no se indica cuantización ni requisitos de VRAM del base).
- Opciones de despliegue: ComfyUI con el plugin `ComfyUI-Dials` (nodos `LoraLoaderModelOnly` y `MAIDialBasinRack`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del artefacto | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-Klein-9B Turbo Shrink (este repo) | LoRA + basins sobre DiT 9B | 481 KiB–4,78 MiB | 2K declarado | other (hereda upstream) | HF, 0 descargas |
| Qwen-Image 2.1 Turbo Shrink (MATLOWAI) | Basins Zero-Hook sobre 32 bloques pre-norm | 385 KiB | 1K, 16:9 y 2K | other (hereda upstream) | HF |
| Z-Image Turbo Shrink (MATLOWAI) | Turbo + 2D spatial + basins | 331 KiB | no disponible | other (hereda upstream) | HF |
| Krea 2 Turbo Shrink (MATLOWAI) | Delta LoRA + basins Zero-Hook | 529 KiB–31 MB | no disponible | other (hereda upstream) | HF |

La comparativa se limita a la propia colección del autor; no se dispone de datos de adaptadores equivalentes de terceros para FLUX.2-Klein en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados (CLIP, DINO, PatD, LumD, corrección de tipografía) son autoinformados por el autor y verificados solo mediante inspección visual en un Space; no hay evaluación independiente ni benchmarks estandarizados.
- Licencia `other` con herencia de la licencia del modelo base y del adaptador upstream sin especificar: el uso comercial queda condicionado a los términos de FLUX.2-Klein y del adaptador original, que no se detallan en la model card.
- El repositorio presenta 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB pese a listar cinco ficheros de pesos; conviene verificar la integridad de los artefactos antes de usarlos en producción.
- Los adaptadores no son autónomos: requieren el modelo base FLUX.2-Klein de 9B y el plugin `ComfyUI-Dials` para los atlas espaciales; los basins Zero-Hook funcionan con nodos estándar, pero los atlas no.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos; al ser un adaptador de imagen, los riesgos heredan los del modelo base.
- Las afirmaciones de "corrección de tipografía" y "20/20 recortes sin artefactos" corresponden a experimentos concretos del autor y no garantizan el mismo comportamiento en otros prompts o resoluciones.
- No hay información sobre cuantización, VRAM mínima ni latencia, lo que dificulta planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
- Space interactivo Turbo Shrink (A/B, vídeo y metodología): https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Plugin ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Repos de la colección: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink, https://huggingface.co/MATLOWAI/z-image-turbo-shrink, https://huggingface.co/MATLOWAI/krea-2-turbo-shrink, https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink, https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink, https://huggingface.co/MATLOWAI/moss-image-turbo-shrink, https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
