# lucid-dl/jit-base-32

## Resumen

JiT-B/32 es un modelo generativo de imágenes de tipo transformer puro que opera directamente sobre parches de píxeles, sin autoencoder ni tokenizador intermedio. Lo desarrollan Tianhong Li y Kaiming He (MIT) y esta ficha corresponde al port oficial a la librería Lucid, publicado por el usuario lucid-dl. El modelo está entrenado de forma condicional a clases sobre ImageNet-1K y genera imágenes de 512x512 píxeles a partir de un índice de clase.

La relevancia de JiT radica en su enfoque minimalista: demuestra que un transformer estándar aplicado a parches de píxeles puede predecir directamente la imagen limpia en el proceso de denoising, sin la complejidad de un espacio latente comprimido. Con 133,2 millones de parámetros y 26 GFLOPs por paso, el checkpoint alcanza un FID-50K de 4,02 y un Inception Score de 271,0 según las cifras del paper original.

El modelo se distribuye en formato safetensors con licencia MIT y un tamaño de repositorio de 0,5 GB, lo que facilita su despliegue en hardware moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer puro sobre parches de píxeles (JiT, sin autoencoder ni tokenizador) |
| Parametros totales | 133,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Resolucion de salida | 512x512 |
| GFLOPs por paso | 26 |
| Dataset de entrenamiento | ImageNet-1K |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

JiT (Just-in-Time) es un transformer plano que recibe parches de píxeles como entrada y predice la imagen limpia directamente, prescindiendo de autoencoder, VAE o tokenizador. El checkpoint corresponde a la variante B/32, con 133,2 millones de parámetros y 26 GFLOPs por paso de inferencia. El modelo es condicional a clase: se le pasa un índice de clase de ImageNet-1K y genera una imagen de 512x512.

El entrenamiento se realizó sobre ImageNet-1K. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a ImageNet-1K, y no menciona si hubo RLHF o DPO (poco habitual en modelos generativos de imagen). La conversión a Lucid se hizo desde `jit-b-32/checkpoint-last.pth, model_ema1` (los pesos promediados que usa el sampler), renombrando tensores y copiando sus bytes sin cambios; una pasada forward contra la red oficial con la misma entrada difiere como máximo en 4,5e-6 (CPU, float32).

Las métricas reportadas (FID-50K de 4,02 e Inception Score de 271,0) proceden de la Tabla 8 del paper y se obtuvieron con 50 pasos de Heun y classifier-free guidance de 3,0 sobre tiempos en (0,1, 1), que son los valores por defecto del modelo.

## Capacidades

- Generación de imágenes condicional a clase sobre ImageNet-1K (1000 clases), a resolución 512x512.
- Generación incondicional de imágenes (el pipeline declarado es `unconditional-image-generation`, aunque el modelo admite etiquetas de clase).
- Muestreo con classifier-free guidance configurable (valor por defecto 3,0).
- Muestreo con scheduler de Heun (50 pasos por defecto).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión de entrada ni audio.

## Casos de uso

- Generación de imágenes sintéticas de ImageNet para aumento de datos: el modelo produce muestras condicionales a clase de 512x512 que pueden usarse para ampliar datasets de entrenamiento de clasificadores, aprovechando su FID-50K de 4,02.
- Investigación en modelos generativos sin tokenizador: sirve como referencia reproducible para estudiar el paradigma de predicción directa de píxeles frente a enfoques latentes (difusión en espacio latente, VQ-VAE).
- Evaluación comparativa de samplers: al ser un transformer plano con scheduler de Heun y CFG configurables, permite medir el efecto de distintos números de pasos y valores de guidance sobre la calidad de muestra.
- Prototipado rápido en hardware de consumo: con 133,2 M de parámetros y 0,5 GB de pesos, cabe en GPU de gama media y permite experimentar con generación condicional sin infraestructura de gran escala.
- Benchmark de fidelidad de ports: la conversión verificada (diferencia máxima de 4,5e-6 en float32) lo convierte en un caso de prueba para validar implementaciones de la librería Lucid frente a la red oficial.
- Educación y demostraciones: su arquitectura minimalista (transformer sobre parches, sin autoencoder) lo hace adecuado para explicar el funcionamiento de modelos generativos de difusión en cursos y talleres.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| FID-50K | 4,02 | 50 pasos de Heun, CFG 3,0, tiempos en (0,1, 1) |
| Inception Score | 271,0 | 50 pasos de Heun, CFG 3,0, tiempos en (0,1, 1) |

Los valores proceden de la Tabla 8 del paper (arXiv:2511.13720) y no se han medido de nuevo en este port. No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos en precisión de 32 bits; el pico de memoria depende del tamaño de lote y de los buffers de activación, no disponible con precisión.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: sí, dado que los pesos ocupan unos 508,85 MB; el ejemplo de la model card usa el dispositivo `metal` (Apple Silicon).
- Opciones de despliegue: librería Lucid (ejemplo oficial con `lucid.models.jit_base_32_gen`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, el propio paper reporta FID-50K de 4,02 e Inception Score de 271,0 para esta variante B/32, pero no se incluyen cifras de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1K, hereda los sesgos de representación y etiquetado de ese dataset; no se detallan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de texto, pero las imágenes generadas pueden no corresponder fielmente a la clase solicitada; no hay datos de tasas de error por clase.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); la resolución está fijada a 512x512 y las clases a las 1000 de ImageNet-1K.
- Restricciones de licencia: MIT, permisiva para uso comercial; se recomienda revisar el archivo `LICENSE` del repositorio.
- Caveats para producción: las métricas FID e Inception Score son cifras del paper y no se han verificado en este port; no se especifican requisitos de hardware ni latencias; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lucid-dl/jit-base-32
- Paper: https://arxiv.org/abs/2511.13720
- Repositorio original (LTH14/JiT): https://github.com/LTH14/JiT
- Librería Lucid: https://github.com/lucid-official/lucid
