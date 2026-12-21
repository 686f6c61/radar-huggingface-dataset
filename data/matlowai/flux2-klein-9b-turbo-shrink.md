# MATLOWAI/flux2-klein-9b-turbo-shrink

## Resumen

FLUX.2-Klein-9B Turbo Shrink es una colección de adaptadores LoRA de bajo rango (entre 481 KiB y 4,78 MiB) diseñados para el modelo base de generación de imágenes FLUX.2-Klein, una arquitectura DiT (Diffusion Transformer) de 9.000 millones de parámetros con 8 bloques double-stream y 24 bloques single-stream. El autor, MATLOWAI, publica estos adaptadores como parte de su colección Turbo Shrink, orientada a reducir el coste computacional y mejorar el control de la generación mediante técnicas de "Zero-Hook DeTangle Basins" y atlas espaciales 2D.

El problema que aborda es el control fino de la generación sin necesidad de hooks personalizados en el grafo de ComfyUI: los LoRA de "Zero-Hook DeTangle Basins" se aplican con el nodo estándar `LoraLoaderModelOnly` y, según la model card, superan a los hooks explícitos `MAIDialBasinRack Single` entre 1,6× y 6,6× en métricas de fidelidad (DINO, luminancia) sobre semillas bloqueadas. Además, los atlas espaciales double-stream y single-stream permiten controlar encuadre global, orientación y zoom, con resultados reportados de DINO 22,07 a 2K.

El conjunto es relevante para usuarios de ComfyUI que trabajan con FLUX.2-Klein y buscan adaptadores ligeros (menos de 5 MiB) para corregir tipografía, controlar la composición espacial y reducir pasos de muestreo sin modificar el modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre DiT FLUX.2-Klein de 9B (8 bloques double-stream + 24 bloques single-stream) |
| Parametros totales | No disponible (el modelo base es de 9B; los adaptadores pesan entre 481 KiB y 4,78 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible (pesos en fp32 para los LoRA; el modelo base no se distribuye en este repo) |
| Idiomas soportados | No disponible |
| Licencia | other (hereda la licencia del modelo base upstream y del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango bajo entrenados sobre FLUX.2-Klein, un Diffusion Transformer de 9.000 millones de parámetros con una topología híbrida de 8 bloques double-stream y 24 bloques single-stream. La técnica propietaria del autor, "Zero-Hook DeTangle Basins", consiste en destilar el efecto de hooks de control explícitos (denominados `MAIDialBasinRack Single`) dentro de deltas LoRA que se aplican con el cargador estándar de LoRA, eliminando la necesidad de hooks personalizados en el grafo. Según la model card, estos LoRA alcanzan un R² de 0,999 en la reconstrucción del comportamiento de los hooks.

El entrenamiento se realizó sobre semillas bloqueadas y se evaluó con métricas DINO, CLIP, luminancia (LumD) y patrón (PatD). Los atlas espaciales (`double_spatial` y `single_spatial`) son LoRA de 4,78 MiB que codifican una rejilla 4×4 de "basins" espaciales para controlar encuadre, orientación y zoom; se apilan para formar rejillas 2D híbridas. No se dispone de información sobre el número de tokens, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de imágenes text-to-image sobre el modelo base FLUX.2-Klein (9B).
- Control espacial fino mediante atlas 4×4 (double-stream y single-stream) para encuadre, orientación y zoom.
- Corrección de tipografía en la generación (según la model card, corrige el error "BOLLANGERIE" a "BOULANGERIE 1924").
- Aplicación sin hooks personalizados: los LoRA de Zero-Hook se cargan con `LoraLoaderModelOnly` estándar de ComfyUI.
- Escalado a resolución 2K con métricas reportadas de DINO 22,07, PatD 53,19 y LumD 62,15.
- Compatibilidad con ComfyUI mediante los grafos JSON incluidos y el nodo `MAIDialBasinRack` para los atlas espaciales.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento (es un modelo de difusión, no un LLM).

## Casos de uso

- Generación de imágenes en ComfyUI con FLUX.2-Klein: los LoRA de 481 KiB se cargan con `LoraLoaderModelOnly` y permiten aplicar control de "basins" sin modificar el grafo, lo que simplifica los flujos de trabajo en producción.
- Corrección de tipografía en carteles y rótulos: el atlas espacial double-stream corrige errores de texto en la generación (por ejemplo, "BOLLANGERIE" a "BOULANGERIE 1924"), útil para diseño gráfico y señalética.
- Control de composición y encuadre: los atlas 4×4 double-stream y single-stream permiten fijar orientación (por ejemplo, invertir izquierda-derecha en un paisaje costero) y zoom sin reentrenar el modelo base.
- Generación a 2K con menos pasos: los adaptadores Turbo Shrink reducen el coste de muestreo manteniendo métricas de fidelidad (DINO 22,07 a 2K), adecuado para pipelines de producción que requieren alta resolución.
- Prototipado rápido de variantes estilísticas: al pesar menos de 5 MiB, los LoRA se pueden intercambiar y combinar en un mismo grafo para explorar variaciones sin recargar el modelo base de 9B.
- Investigación en control de difusión: el código de investigación DeTangle y los paneles OOD interactivos permiten reproducir y comparar el efecto de los basins frente a hooks explícitos en semillas bloqueadas.
- Integración en flujos de CI/CD de generación de imágenes: los grafos JSON listos para ComfyUI y los adaptadores ligeros facilitan versionar y desplegar configuraciones de generación reproducibles.

## Benchmarks y rendimiento

| Metrica | Resultado reportado | Comparativa |
|---|---|---|
| Zero-Hook DeTangle vs hooks explícitos (semillas bloqueadas) | R² 0,999; supera 1,6×–6,6× | `MAIDialBasinRack Single` hooks |
| DINO (clockmaker, semillas bloqueadas) | 6,10 vs 2,00 | Hooks explícitos |
| LumD (semillas bloqueadas) | 2,06 vs 0,31 | Hooks explícitos |
| CLIP OOD (20 prompts no vistos) | 29,83 (TOP OOD CLIP) | Cuarta familia consecutiva donde 0-Hook lidera CLIP |
| DINO a 2K (con 2D Spatial g=3) | 22,07 | — |
| PatD a 2K | 53,19 | — |
| LumD a 2K | 62,15 | — |
| Recortes 1:1 (lap) | 25,20 vs Base 21,67 | 20/20 recortes sin defectos |

Los datos provienen de la model card del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base FLUX.2-Klein de 9B, no incluido en este repositorio.
- GPU recomendadas: no disponible. El modelo base de 9B requiere GPU de gama alta; los adaptadores LoRA añaden una sobrecarga mínima (menos de 5 MiB).
- Cabe en consumer GPU: no disponible; depende de la cuantización del modelo base.
- Opciones de despliegue: ComfyUI (con los grafos JSON incluidos y el nodo `ComfyUI-Dials`), y el nodo `MAIDialBasinRack` para los atlas espaciales. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-Klein-9B Turbo Shrink (este repo) | LoRA de 481 KiB–4,78 MiB sobre base 9B | No aplica | DINO 22,07 a 2K; CLIP OOD 29,83 | other (hereda upstream) | Hugging Face, 0 descargas |
| FLUX.2-Klein base | 9B | No aplica | Base de referencia (DINO 21,67 en recortes 1:1) | No disponible | No disponible en este repo |
| Qwen-Image 2.1 Turbo Shrink | LoRA de 385 KiB sobre base 32 bloques | No aplica | CLIP OOD 29,81; supera hooks 1,4×–6,0× | other | Hugging Face (MATLOWAI) |
| Z-Image Turbo Shrink | LoRA de 331 KiB sobre base 6,15B | No aplica | CLIP 29,39; 1,19 s vs 2,43 s | other | Hugging Face (MATLOWAI) |

La comparativa se limita a los modelos de la misma colección Turbo Shrink del autor; no se dispone de datos de benchmarks independientes frente a otros adaptadores LoRA de la comunidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la generación de texto en imagen puede producir errores tipográficos; la model card reporta corrección de "BOLLANGERIE" a "BOULANGERIE 1924", lo que sugiere que el modelo base tiene errores de este tipo.
- Limitaciones de contexto o idioma: no aplica (modelo text-to-image); no se documentan idiomas soportados.
- Restricciones de licencia: licencia "other" que hereda las condiciones del modelo base upstream y del adaptador; es necesario revisar la licencia de FLUX.2-Klein antes de uso comercial.
- Los benchmarks y métricas son autoinformados por el autor en la model card y no se han verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en producción.
- Los atlas espaciales requieren el nodo `MAIDialBasinRack` de `ComfyUI-Dials`, lo que añade una dependencia externa.
- El tamaño del repo es de 0,0 GB según la información de Hugging Face, lo que puede indicar que los archivos no están correctamente indexados o que el repo está vacío en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Panel OOD Exp 55B: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=flux2_exp55b_ood20
- Zero-Hook DeTangle 8-Corners Exp 54C: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=flux2_exp54c_detangle_0hook
- Recortes 16:9 y 2K Exp 55C: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=flux2_exp55c_16x9_2k
- Rejilla 2D híbrida Exp 54B2: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=flux2_exp54b2_2d_grid
