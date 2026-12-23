# konpat/je-deficit

## Resumen

`konpat/je-deficit` es un repositorio de investigación publicado por el usuario konpat que agrupa checkpoints de modelos generativos de imágenes condicionados por clase sobre ImageNet-1k, entrenados a 256 × 256 píxeles. El material acompaña al trabajo "The Jacobian Energy Deficit in Generative Modeling", que estudia cuánta "energía Jacobiana" (JE) aporta un generador durante el entrenamiento y cómo la condicionalidad (etiquetas de clase, agrupaciones de clases) afecta a esa demanda.

El repositorio no contiene un único modelo, sino varias familias: flujos bidimensionales para distribuciones sintéticas, checkpoints GAT-S/2 y GAT-B/2 (familia adversarial con latentes 4 × 32 × 32 decodificados con SD-VAE-FT-EMA), modelos iMF-B/2 (mean flow, 12 bloques con cabeza de velocidad media) y 26 modelos SiT-S/2 entrenados con distintos esquemas de condicionamiento (WordNet, permutaciones aleatorias, agrupaciones con iBOT-L, DINOv2-L y MAE).

Es relevante como material reproducible de investigación sobre dinámicas de entrenamiento en modelos de difusión y flow matching, no como modelo listo para producción: los checkpoints incluyen ejecuciones tempranas, la calidad varía según el paso de entrenamiento y la documentación asume un entorno Python 3.11 + PyTorch 2.7.1 con revisiones concretas de repositorios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujos generativos condicionados por clase: GAT (adversarial, latente 4 × 32 × 32), iMF (mean flow, 12 bloques) y SiT-S/2 (flow matching tipo transformer). Decodificador SD-VAE-FT-EMA o SD-VAE-FT-MSE |
| Parametros totales | No disponible de forma explícita; los sufijos S/2 y B/2 indican escalas small y base de la familia SiT/GAT. Tamaño del repo: 14,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (generación de imágenes; entrada = ruido + etiqueta de clase) |
| Tipos de cuantizacion | No disponible; pesos en `safetensors` (EMA y, en algunos casos, `raw.safetensors`) |
| Idiomas soportados | No disponible (modelo de imagen; etiquetas de clase de ImageNet-1k) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (`ema.safetensors`, `raw.safetensors`), scripts Python y manifiestos JSON |

## Arquitectura y entrenamiento

El repositorio mezcla tres líneas de modelos. La primera son flujos bidimensionales entrenados para muestrear una distribución con forma de árbol y otras 18 distribuciones (figuras 6a y 28 del trabajo). La segunda son los modelos GAT-S/2 y GAT-B/2, entrenados con la receta adversarial de GAT sobre ImageNet-1k, batch 512, semilla 0, learning rate 0,0002, características DINOv2-B y coeficiente de proyección unitario; su latente 4 × 32 × 32 se decodifica con SD-VAE-FT-EMA tras dividir por 0,18215. Se publican checkpoints a 10k, 20k, 30k, 40k y 50k pasos (aproximadamente 4, 8, 12, 16 y 20 épocas), con 64 valores normales estándar como ruido y evaluación a una sola llamada al generador, guidance 1 y truncation 0.

La tercera línea son los modelos iMF-B/2, con 12 bloques, cabeza de velocidad media, objetivo de frontera guiado, semilla 42, optimizador Muon, learning rate pico 0,0005 y 25.020 actualizaciones de warmup; se publican a 100.000, 200.160, 300.240 y 400.320 pasos (40, 80, 120 y 160 épocas) con ruido de forma 4 × 32 × 32 y evaluación de un paso de 1 a 0 con guidance 1 u 8 e intervalo [0,40, 0,65]. Los SiT-S/2 de condicionamiento fueron entrenados por Donghoon Ahn sobre ImageNet durante 400.000 actualizaciones, batch 256, learning rate 0,0001 y EMA 0,9999, prediciendo la velocidad a lo largo de la trayectoria lineal desde ruido gaussiano en t=0 hasta un latente SD-VAE escalado en t=1; se muestrean con 20 pasos Euler a guidance 1.

## Capacidades

- Generación de imágenes condicionada por clase de ImageNet-1k a 256 × 256 píxeles a partir de ruido gaussiano y un identificador de clase.
- Muestreo en un solo paso (iMF) o en 20 pasos Euler (SiT-S/2) según la familia.
- Generación condicionada por agrupaciones de clases: etiquetas WordNet, permutaciones aleatorias y grupos derivados de características iBOT-L, DINOv2-L o MAE, con 25, 115, 252, 589 y 1.000 grupos.
- Búsqueda desde ruido para localizar muestras con mayor o menor energía Jacobiana (script `noise_search.py`, con 8 propuestas por paso y 1.000 pasos opcionales).
- Muestreo de distribuciones sintéticas bidimensionales (flujos 2D) para análisis de dinámica de entrenamiento.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento: es un modelo de imagen puro.

## Casos de uso

- Estudio de dinámicas de entrenamiento en modelos generativos: usar los checkpoints a distintos pasos (10k a 50k en GAT, 100k a 400k en iMF) para medir cómo evoluciona la energía Jacobiana y comparar trayectorias de entrenamiento entre familias.
- Investigación sobre condicionamiento por etiquetas: los 26 modelos SiT-S/2 permiten cuantificar cómo el número y el tipo de grupos (WordNet, iBOT, DINOv2, MAE, aleatorio) cambian la demanda de JE, útil para diseñar esquemas de etiquetado más eficientes.
- Reproducción de experimentos del trabajo: los manifiestos con hashes SHA-256 y revisiones de Git permiten reproducir exactamente las muestras y las figuras 7, 12, 36 y 37.
- Análisis de búsqueda en el espacio de ruido: `noise_search.py` explora propuestas de ruido para maximizar o minimizar JE, aplicable a estudios de robustez y de sensibilidad del generador a la semilla inicial.
- Generación condicionada de bajo coste en un paso: los modelos iMF-B/2 con schedule de un paso permiten experimentar con generación rápida de imágenes 256 × 256 en un entorno de investigación con GPU CUDA.
- Docencia y formación en flow matching: el repositorio incluye scripts autocontenidos (`sample_checkpoint.py`, `sample_conditioning.py`) con dependencias fijadas, adecuados para ilustrar la diferencia entre modelos adversariales, mean flow y flow matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones cualitativas y de energía Jacobiana en las figuras del trabajo, pero no incluye tablas con FID, IS ni métricas comparativas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo ocupa 14,3 GB, pero cada checkpoint individual (EMA y, en su caso, raw) es mucho menor; los modelos S/2 y B/2 a 256 × 256 con decodificador SD-VAE son manejables en GPU de consumo, aunque no se publica un cálculo de VRAM.
- GPU recomendadas: la model card exige una máquina CUDA para `noise_search.py`. No se especifican modelos concretos (A100, H100, RTX 4090).
- GPU de consumo: no se confirma ni descarta; por el tamaño de las variantes S/2 y B/2 es plausible su ejecución en GPU de consumo con VRAM suficiente, pero el dato no está publicado.
- Opciones de despliegue: scripts propios de PyTorch 2.7.1 con `diffusers==0.35.1`, `timm==1.0.22`, `einops`, `huggingface_hub==0.36.0`, `safetensors==0.7.0` y `Pillow`, más repositorios externos fijados por commit (GAT, imeanflow, SiT). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles. La model card indica que la búsqueda completa de seis pares de ruido a 1.000 pasos requiere aproximadamente tres horas de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| konpat/je-deficit (GAT-S/2, GAT-B/2, iMF-B/2, SiT-S/2) | No disponible (escalas S/2 y B/2) | No aplica (imagen 256 × 256) | Sin métricas publicadas | No disponible | Hugging Face, repo de 14,3 GB |
| SiT (willisma/SiT) | Escalas S/2, B/2 y superiores | No aplica | No disponible en esta ficha | No disponible | GitHub, commit fijado |
| iMF (Lyy0725/iMF, iMF-XL/2) | Escala XL/2 | No aplica | No disponible en esta ficha | No disponible | Hugging Face |
| GAT (hse1032/GAT) | Escalas S/2 y B/2 | No aplica | No disponible en esta ficha | No disponible | GitHub, commit fijado |

Los tres modelos de comparación son, de hecho, las arquitecturas base sobre las que se construyen los checkpoints de este repositorio; no se dispone de datos de rendimiento ni de licencia de ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints son instantáneas de investigación, incluidas ejecuciones tempranas de entrenamiento; la calidad de imagen varía según el paso y no están pensados para producción.
- La licencia no está declarada: no puede asumirse uso comercial sin consultar al autor.
- No hay métricas cuantitativas publicadas (FID, IS u otras), por lo que no es posible evaluar el rendimiento frente a alternativas.
- La reproducibilidad depende de revisiones concretas de Git y de versiones fijadas de Python (3.11), PyTorch (2.7.1), timm, diffusers y safetensors; cambios en esas dependencias pueden alterar las muestras.
- La model card advierte de que diferencias en aritmética de coma flotante pueden cambiar decisiones posteriores en la búsqueda de ruido.
- El alcance es limitado a ImageNet-1k a 256 × 256 y a distribuciones sintéticas 2D; no hay soporte multilingüe, de texto ni de otras resoluciones.
- Algunos pesos solo están disponibles como EMA (el caso de iBOT en SiT-S/2); los pesos raw solo se conservan en determinados checkpoints.
- Los modelos SiT-S/2 de "FID Lottery" aún no estaban publicados en el momento de la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/konpat/je-deficit
- Arquitectura GAT: https://github.com/hse1032/GAT (commit 3274a6d2a82b9ce5745a2504a388cf60581279fa)
- Arquitectura iMF (imeanflow): https://github.com/Lyy-iiis/imeanflow (commit 04687983e821b3ad01f54f03dc44194a33c20c54)
- Arquitectura SiT: https://github.com/willisma/SiT (commit cbde832a40b153ccc79603412409da9c9b0c568c)
- Modelo iMF-XL/2 público: https://huggingface.co/Lyy0725/iMF
- Scripts y manifiestos incluidos en el repo: `sample_checkpoint.py`, `sample_conditioning.py`, `noise_search.py`, `release_manifest.json`, `conditioning/manifest.json`
