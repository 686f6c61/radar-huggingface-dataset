# burrowdweller/spinfield-d4

## Resumen

`spinfield-d4` es una arquitectura de razonamiento espacial 2D sin coordenadas, desarrollada por el usuario `burrowdweller` y publicada en Hugging Face bajo licencia MIT. El modelo combina dos ideas: una geometría espacial exacta de peso cero (ray-casting ocluido en 8 direcciones implementado en Triton, intercambio isotrópico de vecinos y un kernel no local de Green) y una dinámica de atractores en $SO(3)$ mediante parametrización de Rodrigues-Gilbert, donde cada celda evoluciona un espín unitario 3D hacia un equilibrio contractivo.

La característica más destacable es su equivarianza exacta al grupo diedral $D_4$ (error máximo del orden de $10^{-7}$): no tiene embeddings posicionales aprendidos ni filtros espaciales asimétricos, por lo que generaliza de forma nativa a tamaños de rejilla arbitrarios no vistos durante el entrenamiento. Con apenas 122K–193K parámetros, el modelo supera a ViT-2D (468K) y ResNet-2D (519K) en tareas de física espacial estilo ARC y obtiene 4/60 en evaluación oficial de ARC-AGI-1 en modo 3-shot por puzzle.

Es relevante porque demuestra que el sesgo inductivo geométrico (equivarianza exacta) puede compensar órdenes de magnitud de capacidad paramétrica en razonamiento espacial, además de habilitar escalado de cómputo en test-time mediante el número de ticks de la dinámica de atractores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de atractores espinoriales $SO(3)$ equivariante a $D_4$, con geometría 2D de peso cero y kernel Triton de ray-casting ocluido |
| Parametros totales | 122.5K (`spinfield_d4` ARC) a 193K (`SpinFieldD4AttractorNet`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre rejillas 2D de tamaño variable $H \times W$; evaluado hasta 24×24) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de razonamiento espacial, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (librería `pytorch`; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura se compone de dos piezas diferenciadas. Por un lado, una capa de geometría 2D sin parámetros entrenables: ray-casting ocluido en 8 direcciones implementado como kernel Triton fusionado (`triton_occluded_rays_8`, un único lanzamiento para forward y backward), intercambio isotrópico entre vecinos 4/8, indicador de borde de peso cero, topología de objetos del mismo color y un kernel de Green no local isotrópico $1/\sqrt{1+r^2}$. Por otro lado, una dinámica de atractores $SO(3)$ de Rodrigues-Gilbert: cada celda mantiene un espín unitario en la esfera $S^2$ que evoluciona iterativamente (ticks) hacia un equilibrio contractivo. El número de ticks es configurable en inferencia (`n_ticks`), lo que permite escalar cómputo en test-time de manera monótona (por ejemplo, de T=8 a T=48).

El entrenamiento descrito en la model card es de tipo in-distribution sobre rejillas `10×10` restringidas a la zona superior izquierda, y la evaluación es zero-shot a `16×16` y `24×24`, además de a transformaciones $D_4$. No se menciona RLHF, DPO ni un corpus masivo: se trata de un ensemble pequeño y muy especializado en tareas de física espacial. También se ofrece un modelo orientado a ARC-AGI de 10 colores (`SpinFieldARCNet`) entrenado con test-time training 3-shot por puzzle sin preentrenamiento.

## Capacidades

- Razonamiento espacial 2D sobre rejillas de colores o celdas con etiquetas múltiples (hasta 10 colores en la variante ARC).
- Equivarianza exacta a las 8 simetrías del grupo $D_4$ (rotaciones de 90 grados y reflexiones), con error máximo aproximado de $10^{-7}$.
- Generalización a tamaños de rejilla arbitrarios no vistos ($H \times W$), gracias a la ausencia de embeddings posicionales aprendidos.
- Razonamiento físico 2D evaluado en cuatro tareas: `LaserGrid`, `EnclosedCavity`, `FloodMaze` y `ShortestPath`.
- Escalado de cómputo en test-time mediante el parámetro `n_ticks`, con curvas no necesariamente monótonas según la tarea.
- Soporte de backward (gradiente) a través del kernel Triton con paridad de gradiente $\le 8.58 \times 10^{-6}$.
- Tarea ARC-AGI-1 evaluada con test-time training 3-shot por puzzle.
- Sin capacidades de lenguaje, visión natural, audio ni tool calling: no es un modelo multimodal en el sentido convencional.

## Casos de uso

- **Resolución de tareas de física 2D embebidas**: como `LaserGrid` (trazado con oclusión) o `EnclosedCavity` (regiones cerradas), el modelo obtiene 100% en `10×10` y 87–99% en `24×24` zero-shot, adecuado para simuladores de física discreta o puzzles generados proceduralmente.
- **Prototipos de razonamiento espacial para ARC-AGI**: la variante `spinfield_d4` obtiene 4/60 exact en ARC-AGI-1 con 3-shots por puzzle y sin preentrenamiento, útil como línea base ligera para investigación de generalización abstracta.
- **Navegación en rejillas y laberintos**: tareas de tipo `FloodMaze` (73–81% en ventanas de 16–24) permiten prototipar agentes que calculan propagación de inundación o relleno de cavidades sin necesidad de un modelo grande.
- **Aceleración de kernels geométricos en GPU**: el kernel `triton_occluded_rays_8` da un speedup de 28.6× sobre una implementación Hillis-Steele en PyTorch puro (0.404 ms frente a 11.556 ms por iteración en `B=4, 16×16, C=32` en bf16), reutilizable como primitiva en pipelines de visión o simuladores propios.
- **Evaluación de sesgo inductivo en investigación**: útil para comparar $D_4$-equivarianza exacta frente a modelos sin simetría (ViT-2D, ResNet-2D) y medir el impacto sobre generalización OOD a tamaños mayores.
- **Sistemas empotrados con memoria muy restringida**: con 122K–193K parámetros y operación sobre rejillas pequeñas, el modelo puede incorporarse en entornos con presupuesto de memoria extremadamente bajo si se dispone de GPU con soporte Triton.
- **Generación procedural de tareas de razonamiento**: puede usarse como generador o predictor de salida para rejillas aleatorias y servir como referencia para construir datasets de entrenamiento o eval de modelos mayores.

## Benchmarks y rendimiento

### Kernel Triton de oclusión en 8 direcciones (`B=4, 16×16, C=32`, bf16)

| Implementacion | Tiempo por iteracion |
|---|---:|
| Hillis-Steele 8-Ray en PyTorch puro | 11.556 ms |
| `triton_occluded_rays_8` (1-launch fusionado en SRAM) | 0.404 ms (28.6× más rápido) |

### Tareas espaciales 2D (entrenado solo en `10×10` restringido, zero-shot a `16×16` y `24×24`)

| Tarea | Modelo | `10×10 ID` | `10×10 OOD-D4` | `16×16` | `24×24` | Escalado test-time `24×24` (T=8→48) |
|---|---|---:|---:|---:|---:|---|
| `LaserGrid` | ViT-2D (468K) / ResNet-2D (519K) | 100 / 100% | 16.4 / 25.8% | 0.0 / 7.8% | 0.0 / 3.1% | fijo |
| `LaserGrid` | **SpinField-D4-Attr (193K)** | 100.0% | 100.0% | 100.0% | 87.5% (99.7% celda) | 81.2 → 82.8 → 85.9 → 87.5 → 87.5% |
| `EnclosedCavity` | ViT-2D / ResNet-2D | 99.2 / 100% | 96.1 / 100% | 7.0 / 91.4% | 4.7 / 17.2% | fijo |
| `EnclosedCavity` | **SpinField-D4-Attr (193K)** | 100.0% | 100.0% | 99.2% | 64.1% (96.6% celda) | 57.8 → 64.1 → 64.1 → 64.1 → 64.1% |
| `FloodMaze` | ViT-2D / ResNet-2D | 37.5 / 82.8% | 33.6 / 62.5% | 37.5 / 66.4% | 43.8 / 56.2% | fijo |
| `FloodMaze` | **SpinField-D4-Attr (193K)** | 70.3% | 70.3% | 81.2% | 73.4% (pico 81.2%) | 73.4 → 81.2 → 73.4 → 73.4 → 73.4% |
| `ShortestPath` | ViT-2D / ResNet-2D | 14.1 / 91.4% | 10.2 / 85.9% | 0.0 / 21.1% | 0.0 / 0.0% | fijo |
| `ShortestPath` | **SpinField-D4-Attr (193K)** | 73.4% | 73.4% | 32.8% | 4.7% | 0.0 → 0.0 → 0.0 → 4.7 → 4.7% |

### ARC-AGI-1 (60 puzzles misma forma, 3-shot TTT por puzzle, sin preentrenamiento)

| Modelo | Parametros | Pass@1 (exacto /60) | Pass@2 (exacto /60) | Precision media celda test | Precision píxeles cambiados |
|---|---:|---:|---:|---:|---:|
| `vit_2d` (transformer 2D, 2 semillas) | 168.4K | 1/60 (1.7%) | 1/60 (1.7%) | 75.9% | 27.7% |
| `resnet_2d` (ResNet 2D, 2 semillas) | 167.8K | 1/60 (1.7%) | 1/60 (1.7%) | 81.2% | 39.0% |
| `spinfield_dir` (direccional 8-Ray $SO(3)$) | 144.0K | 3/60 (5.0%) | — | 82.7% | 39.9% |
| **`spinfield_d4` ($D_4$ exacto $SO(3)$ Attractor)** | **122.5K** | **4/60 (6.7%)** | **4/60 (6.7%)** | **83.8%** | **41.4%** |

## Requisitos de hardware

- **VRAM para inferencia**: con 122K–193K parámetros, los pesos son del orden de cientos de KiB en float32; la VRAM dominante es la de los tensores activos de las rejillas. En los ejemplos de la model card se usan lotes de tamaño 4 sobre rejillas de hasta `24×24`, lo que supone buffers en el orden de megabytes, no gigabytes.
- **GPU recomendadas**: el kernel Triton de ray-casting ocluido requiere CUDA/Triton (en la model card se ejecuta con `.cuda()`). Funciona en GPU NVIDIA de cualquier generación reciente; dada la escala del modelo no se necesita A100 ni H100, pero también correría en ellas.
- **Cabe en consumer GPU**: sí, con toda probabilidad en cualquier GPU NVIDIA con CUDA (RTX 3090/4090, incluso tarjetas de gama media). El código de la model card ejecuta las operaciones en CUDA y el caso de ejemplo es de tamaño muy reducido.
- **Opciones de despliegue**: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). Se usa directamente como módulo PyTorch (`SpinFieldD4AttractorNet`, `SpinFieldARCNet`) acompañado de `verify_d4.py` para verificación y microbenchmarks.
- **Latencia y throughput**: no se reportan medidas de latencia de extremo a extremo; solo el microbenchmark del kernel: 0.404 ms/iter para `triton_occluded_rays_8` frente a 11.556 ms/iter en PyTorch puro (bf16, `B=4, 16×16, C=32`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Formato | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| **`spinfield-d4` (SpinField-D4-Attr)** | 193K (ARC: 122.5K) | Rejillas arbitrarias $H \times W$; evaluado hasta 24×24 | ARC-AGI-1: 4/60; gana todos los splits zero-shot de 16×16 y 24×24 | MIT | Hugging Face `burrowdweller/spinfield-d4` |
| `vit_2d` | 468K (espacial) / 168.4K (ARC) | Rejillas 2D (con embeddings posicionales) | ARC-AGI-1: 1/60; 0–37% zero-shot en 16×16 y 24×24 | No disponible (referencia comparativa) | No disponible |
| `resnet_2d` | 519K (espacial) / 167.8K (ARC) | Rejillas 2D (convolución) | ARC-AGI-1: 1/60; hasta 91.4% en `EnclosedCavity` 16×16, pero 17.2% en 24×24 | No disponible | No disponible |
| `spinfield_dir` | 144.0K | Igual que `spinfield-d4` pero sin $D_4$ exacto | ARC-AGI-1: 3/60 (84.0% celda media) | MIT (derivado del mismo autor) | Incluido en el repositorio del modelo |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos. El modelo no opera sobre lenguaje ni datos personales, por lo que el riesgo de sesgo social es distinto al de un LLM; el sesgo relevante es de dominio (rejillas de hasta 10 colores, física 2D discreta).
- **Riesgo de alucinación**: no aplica en el sentido habitual de LLM; sin embargo, en `ShortestPath` el modelo colapsa a 4.7% en `24×24` y `EnclosedCavity` cae a 64.1%, lo que indica fallos de generalización a tamaños grandes.
- **Escalado test-time no monótono**: en `EnclosedCavity` el rendimiento sube y luego se estanca, y en `FloodMaze` oscila entre 73.4 y 81.2%; no hay garantía de mejora al aumentar `n_ticks`.
- **Limitaciones de contexto**: no es un modelo de lenguaje; no hay soporte de texto, audio ni imagen natural. El tamaño de rejilla máximo verificado es `24×24` (aunque la arquitectura es agnóstica al tamaño).
- **Restricciones de licencia**: licencia MIT, permite uso comercial con atribución mínima y sin restricciones específicas de campo de uso según el texto de la model card.
- **Caveats de producción**: la model card no especifica formatos alternativos de pesos (safetensors/GGUF), ni hay pipeline en Hugging Face (`pipeline: no disponible`), ni ejemplos de serving. El kernel Triton requiere CUDA y podría no ejecutarse en Apple Silicon, AMD u otros backends sin portar las primitivas. Además, la precisión reportada se limita a `10×10`, `16×16` y `24×24`; no hay evidencia de generalización a rejillas más grandes ni a otras distribuciones.
- **Disponibilidad**: 0 descargas y 0 likes al momento de crear la ficha, lo que sugiere un modelo recién publicado y sin validación externa de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/burrowdweller/spinfield-d4
- Script de verificación mencionado en la model card: `verify_d4.py` (incluido en el repositorio del modelo)
- No se han encontrado enlaces adicionales (papers, blogs, demos, repositorios) en la información disponible.
