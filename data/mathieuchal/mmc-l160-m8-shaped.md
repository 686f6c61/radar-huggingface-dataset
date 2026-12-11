# Mathieuchal/mmc-l160-m8-shaped

## Resumen

MMC-L-160 (m=8, shaped source) es un generador de imágenes clase-condicional para ImageNet 256×256 que opera en un solo paso y en espacio de píxeles. Lo publica Mathieuchal como fine-tuning del checkpoint de preentrenamiento Priming-L-160 (jaykim1102/priming) y se asocia al artículo *Generative Couplings via Majorization–Minimization* (Chalvidal y Vanden-Eijnden, 2026). El modelo resuelve la generación de imágenes sin VAE, sin guía por clasificador y con una única pasada hacia delante de un transformer de 405 millones de parámetros.

La relevancia técnica está en el método de post-entrenamiento: frente a las divergencias de Sinkhorn sobre 97 mapas de características congelados que usa Priming, MMC sustituye los planes entrópicos por asignaciones exactas con corrección de sesgo, emparejando cada átomo de ruido con m = 8 imágenes reales por mapa. Además, la entrada no es ruido blanco sino una *fuente conformada*: una gaussiana fija ajustada a las imágenes ruidosas que Priming vio en preentrenamiento (nivel de ruido s = 0.8).

El resultado declarado es un FID-50k de 1.028 y un FDr⁵ de 6.722, medias sobre tres semillas de muestreo, sin guía y con una sola evaluación de red. El repositorio ocupa 1.6 GB, los pesos están en safetensors y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer OST-L, 32 bloques, anchura 1024, parches de 16×16 píxeles, espacio de píxeles (sin VAE) |
| Parametros totales | 405.045.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: generación de imágenes) |
| Tipos de cuantizacion | no disponible; el autor recomienda pesos FP32 con autocast BF16 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo es un transformer de 32 bloques y anchura 1024 que procesa parches de 16×16 píxeles directamente, sin codificador VAE intermedio. Se inicializa desde el checkpoint de preentrenamiento Priming-L-160 y se post-entrena con el recetario de Priming: 25.000 actualizaciones de 1.024 imágenes, con pesos EMA 0.999 para evaluación. La única diferencia respecto a la receta original es la función de pérdida, que pasa de divergencias de Sinkhorn en 97 mapas de características congelados a MMC (Majorization–Minimization Couplings) con asignaciones exactas y m = 8.

La innovación adicional es la fuente conformada: en lugar de ruido blanco, la entrada es una gaussiana cuya media es la banda DCT de baja frecuencia de la imagen media de la clase y cuya covarianza es una covarianza de color 3×3 por frecuencia DCT, ajustada a las entradas de preentrenamiento de Priming en s = 0.8. Es un mapa afín fijo calculado una sola vez sobre el conjunto de entrenamiento (5 MB) e implementado en el componente `source/`. El pipeline aplica esta transformación a los latentes de ruido blanco que recibe.

## Capacidades

- Generación de imágenes clase-condicional en ImageNet 256×256 en un solo paso y sin guía por clasificador.
- Generación incondicional mediante la etiqueta nula (id 1000).
- Generación en espacio de píxeles, sin VAE, lo que evita artefactos de reconstrucción del decodificador.
- Control fino de la semilla de muestreo para reproducibilidad.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking ni de razonamiento multi-paso.
- No dispone de capacidades multilingües ni de texto: es exclusivamente un modelo de imagen.
- No dispone de visión de entrada ni de audio.

## Casos de uso

- Investigación en modelos generativos de un paso: sirve como referencia reproducible para comparar pérdidas de post-entrenamiento (Sinkhorn frente a MMC) sobre el mismo checkpoint, misma arquitectura y mismos 25.000 updates.
- Generación sintética de ImageNet para aumento de datos: permite producir lotes de 50.000 imágenes por clase con una sola evaluación de red, lo que abarata experimentos de clasificación con datos sintéticos.
- Evaluación de métricas generativas: al declarar FID-50k y FDr⁵ con el evaluador oficial de Priming, se puede usar como baseline fijo en estudios de métricas de fidelidad y diversidad.
- Estudio de transporte óptimo en generación: el par de asignaciones exactas con m = 8 y la fuente conformada son componentes aislables para experimentos sobre acoplamientos generativos.
- Reproducción de resultados académicos: el repositorio incluye `validation.json` y `conversion.json` con el hash del checkpoint, la exportación y las puntuaciones oficiales, lo que facilita replicar el pipeline con `trust_remote_code=True`.
- Demostraciones de generación condicional sin guía: útil para mostrar en entornos docentes cómo un transformer de 405 M parámetros genera imágenes de una clase concreta en una sola pasada.
- Prototipado de pipelines diffusers personalizados: el repositorio aporta `pipeline.py`, `transformer/transformer_priming.py`, `scheduler/scheduling_priming.py` y `source/source_shaping.py` como ejemplo de integración de componentes propios en diffusers 0.37.1.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), ImageNet 256×256, un paso, sin guía, 50.000 imágenes por semilla, media ± desviación típica sobre las semillas 1, 2 y 3:

| Modelo | Pérdida de post-entrenamiento | FID ↓ | FDr⁵ ↓ |
|---|---|---|---|
| Priming-L-160, publicado | Sinkhorn | 1.187 | 7.105 |
| Priming-L-160, rerun del autor | Sinkhorn | 1.191 ± .009 | 7.586 ± .035 |
| MMC-L-160, m = 8 | MMC | 1.047 ± .012 | 6.802 ± .023 |
| MMC-L-160, m = 8, fuente conformada (este modelo) | MMC | 1.028 ± .007 | 6.722 ± .024 |

Evaluación en entrenamiento de este modelo (una semilla de 50.000 imágenes): Inception Score 283.8, precision 0.776, recall 0.664.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 405 M parámetros en FP32 los pesos ocupan aproximadamente 1,6 GB, y en BF16 aproximadamente 0,8 GB, a lo que hay que sumar activaciones y el mapa afín de la fuente (5 MB).
- GPU recomendadas: no disponible; el autor solo indica ejecución en CUDA con autocast BF16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: `DiffusionPipeline` de diffusers 0.37.1 con `trust_remote_code=True` y PyTorch 2.6; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | FID (ImageNet 256) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMC-L-160 (m=8, shaped source) | 405 M | 256×256, un paso | 1.028 | Apache 2.0 | Hugging Face (diffusers) |
| Priming-L-160 | no disponible | 256×256, un paso | 1.187 | no disponible | Hugging Face (jaykim1102/priming) |
| Priming-L-160 (rerun del autor) | no disponible | 256×256, un paso | 1.191 | no disponible | no disponible |

No se dispone de datos de otros generadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: no procesa texto, audio ni código, y no soporta tool calling ni agentes.
- Entrenado solo en ImageNet-1k (1.000 clases): no generaliza a dominios fuera de esas clases ni a resoluciones distintas de 256×256.
- Requiere `guidance_scale = 1`; no implementa guía por clasificador, por lo que no se puede ajustar fidelidad/diversidad por esa vía.
- Depende de la fuente conformada: usar ruido blanco sin aplicar `source/` degrada el resultado, porque el modelo fue post-entrenado con esa entrada.
- `trust_remote_code=True` ejecuta código Python del repositorio (`pipeline.py`, `transformer/transformer_priming.py`, `scheduler/scheduling_priming.py`, `source/source_shaping.py`); conviene revisarlo y fijar una revisión concreta.
- Cargar con `torch_dtype=torch.bfloat16` castea los pesos y cambia el modo numérico respecto a la evaluación (pesos FP32 con autocast BF16), lo que puede alterar las métricas.
- Los resultados de FID y FDr⁵ están declarados por el autor y no verificados de forma independiente; la comprobación de exportación es de conversión, no una nueva evaluación de 50.000 muestras.
- Riesgo de sesgos heredados de ImageNet-1k en la representación de clases y atributos.
- Sin datos publicados sobre alucinación, sesgos demográficos o robustez fuera de la distribución de ImageNet.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Mathieuchal/mmc-l160-m8-shaped
- Paper: https://arxiv.org/abs/2612.10032
- Paper secundario citado en tags: https://arxiv.org/abs/2610.20331
- Página del proyecto: https://mathieuchal.github.io/generative-couplings/
- Código: https://github.com/mathieuchal/majorization-minimization-couplings
- Modelo base (Priming): https://huggingface.co/jaykim1102/priming
