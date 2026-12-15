# konpat/je-deficit

## Resumen

`konpat/je-deficit` es un repositorio de investigación publicado por el usuario konpat que agrupa checkpoints de entrenamiento empleados en el estudio "The Jacobian Energy Deficit in Generative Modeling". No es un modelo generativo listo para producción, sino un conjunto de artefactos experimentales que incluye tres familias de modelos: generadores GAT-S/2 y GAT-B/2 entrenados sobre ImageNet-1k a 256×256, modelos iMF-B/2 (meanflow) también sobre ImageNet-1k, y 26 modelos de condicionamiento SiT-S/2 que miden cómo la energía jacobiana requerida por la tarea varía según el tipo de condicionamiento.

El propósito del release es reproducir las figuras del artículo: medir la energía jacobiana que un generador aporta a lo largo del entrenamiento y analizar el efecto del condicionamiento (WordNet, permutaciones aleatorias, agrupaciones con iBOT-L, DINOv2-L y MAE). Los modelos GAT e iMF generan imágenes de 256×256 a partir de ruido y un identificador de clase de ImageNet; los modelos SiT-S/2 se usan para experimentos de condicionamiento, y también se incluyen modelos "toy" que generan puntos bidimensionales.

El repositorio ocupa 14,3 GB y contiene pesos en formato safetensors (EMA y, en algunos casos, pesos sin promediar), scripts de muestreo y manifiestos con hashes. La licencia no está declarada en la información disponible, por lo que su uso comercial queda sin definir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAT (adversarial, latente 4×32×32 + SD-VAE), iMF (meanflow, 12 bloques) y SiT-S/2 (flow matching, 20 pasos Euler) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de generación de imagen) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (generación de imagen condicionada por clase) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`ema.safetensors`, `raw.safetensors`) |

## Arquitectura y entrenamiento

El release agrupa tres familias con recetas de entrenamiento distintas. GAT-S/2 y GAT-B/2 se entrenaron sobre ImageNet-1k con batch size 512, semilla 0, learning rate 0,0002, características DINOv2-B y coeficiente de proyección unitario, siguiendo la receta adversarial de GAT. Se publican checkpoints a 10k, 20k, 30k, 40k y 50k pasos (aproximadamente 4, 8, 12, 16 y 20 épocas). El latente 4×32×32 se decodifica con SD-VAE-FT-EMA tras dividir por 0,18215.

iMF-B/2 usa 12 bloques, cabeza de velocidad promedio, objetivo de frontera guiado, semilla 42, optimizador Muon, learning rate pico 0,0005 y 25.020 actualizaciones de warmup. Se publican checkpoints a 100.000, 200.160, 300.240 y 400.320 pasos (40, 80, 120 y 160 épocas). La decodificación usa SD-VAE-FT-MSE tras restar la velocidad predicha y deshacer la normalización de canales. Solo se evaluó el esquema de un paso.

Los 26 modelos SiT-S/2 de condicionamiento fueron entrenados por Donghoon Ahn sobre ImageNet durante 400.000 actualizaciones con batch size 256, learning rate 0,0001 y decaimiento EMA 0,9999. Predicen velocidad a lo largo de la trayectoria lineal desde ruido gaussiano estándar en t=0 hasta un latente SD-VAE escalado en t=1, con 20 pasos Euler y guía 1. Incluyen un modelo incondicional compartido y cinco conjuntos de etiquetas para cada uno de los niveles 25, 115, 252, 589 y 1.000 grupos, generados mediante WordNet, permutaciones aleatorias, iBOT-L, DINOv2-L y MAE.

## Capacidades

- Generación de imágenes de 256×256 condicionada por identificador de clase de ImageNet-1k (GAT e iMF).
- Generación de puntos bidimensionales en modelos "toy" para análisis de flujos.
- Condicionamiento jerárquico y agrupado mediante etiquetas derivadas de WordNet, permutaciones aleatorias o características de iBOT-L, DINOv2-L y MAE (familia SiT-S/2).
- Muestreo de un paso (iMF) y de 20 pasos Euler (SiT-S/2).
- Búsqueda de ruido guiada por energía jacobiana (`noise_search.py`) para analizar la relación entre ruido inicial y JE.
- No dispone de tool calling, agentes, capacidades multilingües ni modos de razonamiento.

## Casos de uso

- Reproducción de resultados del artículo: los checkpoints permiten regenerar las figuras 6a, 7, 12, 28–31, 39 y 40 con los scripts `sample_checkpoint.py`, `noise_search.py` y `sample_conditioning.py`, fijando semilla y pasos para obtener resultados comparables.
- Investigación sobre energía jacobiana en modelos generativos: la serie de checkpoints a distintos pasos de entrenamiento (10k–50k en GAT, 100k–400k en iMF) permite medir cómo evoluciona la JE aportada por el generador a lo largo del entrenamiento.
- Estudio del efecto del condicionamiento: los 26 modelos SiT-S/2 con distintos esquemas de agrupación (WordNet, iBOT, DINOv2, MAE, aleatorio) permiten comparar cómo cambia la JE exigida por la tarea según la granularidad y el tipo de etiqueta.
- Análisis de ruido inicial: `noise_search.py` explora propuestas de ruido y selecciona las de mayor o menor JE, útil para estudiar la sensibilidad del muestreo al vector de partida.
- Experimentos de destilación o comparación de recetas: la disponibilidad de pesos EMA y "raw" (sin promediar) en iMF y en GAT a 20k, 40k y 50k permite comparar el efecto del promediado EMA en la calidad y en la JE.
- Referencia para desarrollo de métodos basados en meanflow: el checkpoint iMF-B/2 con objetivo de frontera guiado y optimizador Muon sirve como punto de partida para replicar o extender la receta en nuevos conjuntos de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 14,3 GB; cada checkpoint individual es sustancialmente menor, pero no se detalla el tamaño por archivo (el manifiesto `release_manifest.json` incluye tamaños y hashes).
- Los scripts de muestreo requieren Python 3.11, PyTorch 2.7.1 con torchvision compatible, timm 1.0.22, einops, diffusers 0.35.1, huggingface_hub 0.36.0, safetensors 0.7.0 y Pillow.
- `noise_search.py` requiere una máquina con CUDA; el autor estima unas 3 horas de GPU para las seis parejas a 1.000 pasos.
- No se especifica VRAM mínima ni GPU recomendada en la información disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, Ollama); el uso previsto es mediante los scripts de Python incluidos y los repositorios GAT, imeanflow y SiT fijados a commits concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| konpat/je-deficit (GAT-S/2, GAT-B/2) | Generador adversarial | 256×256 | Clase ImageNet-1k | no disponible | Hugging Face |
| konpat/je-deficit (iMF-B/2) | Meanflow | 256×256 | Clase ImageNet-1k | no disponible | Hugging Face |
| konpat/je-deficit (SiT-S/2) | Flow matching | 256×256 | Etiquetas agrupadas (WordNet, iBOT, DINOv2, MAE, aleatorio) | no disponible | Hugging Face |
| iMF-XL/2 público (`Lyy0725/iMF`) | Meanflow | no disponible | Clase ImageNet | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Son snapshots de investigación, incluidos runs tempranos de entrenamiento; la calidad de imagen varía según el paso, tal como advierte el autor.
- No se declara licencia, por lo que el uso comercial y la redistribución quedan sin definir.
- El repositorio no incluye imágenes ni latentes de entrenamiento; solo pesos, scripts y mapas de etiquetas.
- Los scripts dependen de commits concretos de repositorios externos (GAT, imeanflow, SiT); cambios en esos repositorios pueden romper la reproducibilidad.
- Las diferencias en aritmética de punto flotante pueden alterar decisiones posteriores en `noise_search.py`, según el propio autor.
- Solo se evaluó el esquema de un paso para iMF y 20 pasos Euler para SiT-S/2; no hay garantías sobre otros esquemas de muestreo.
- Los modelos están condicionados por clases de ImageNet-1k; no son modelos de propósito general ni soportan prompts en lenguaje natural.
- No hay información sobre sesgos del conjunto ImageNet ni sobre riesgos de alucinación visual más allá de los propios de un generador entrenado con datos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/konpat/je-deficit
- Repositorio GAT: https://github.com/hse1032/GAT (commit 3274a6d2a82b9ce5745a2504a388cf60581279fa)
- Repositorio imeanflow: https://github.com/Lyy-iiis/imeanflow (commit 04687983e821b3ad01f54f03dc44194a33c20c54)
- Repositorio SiT: https://github.com/willisma/SiT (commit cbde832a40b153ccc79603412409da9c9b0c568c)
- Modelo iMF-XL/2 público: https://huggingface.co/Lyy0725/iMF
- Manifiesto del release: `release_manifest.json` (en el repositorio)
- Manifiesto de condicionamiento: `conditioning/manifest.json` (en el repositorio)
- Mapas de etiquetas: `conditioning/labels` (en el repositorio)
