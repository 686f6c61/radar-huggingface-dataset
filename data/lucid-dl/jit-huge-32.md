# lucid-dl/jit-huge-32

## Resumen

JiT-H/32 es un modelo generativo de imágenes de gran tamaño (956,1 millones de parámetros) entrenado sobre ImageNet-1K a resolución 512x512. Lo desarrollan Tianhong Li y Kaiming He, y esta ficha corresponde al port oficial a la librería Lucid publicado por el usuario lucid-dl en Hugging Face. El modelo genera imágenes condicionadas por clase (un índice de las 1.000 clases de ImageNet) y también admite generación incondicional.

Su relevancia técnica radica en que JiT ("Just-in-Time") elimina por completo el autoencoder y el tokenizador: es un Transformer plano que opera directamente sobre parches de píxeles y predice la imagen limpia, en lugar de predecir el ruido como los modelos de difusión convencionales. Con un FID-50K de 1,94 e Inception Score de 309,1 sobre ImageNet 512x512, compite con los mejores modelos generativos actuales sin depender de un espacio latente comprimido.

La arquitectura es un Transformer estándar (sin variantes híbridas como SSM) con 183 GFLOPs por paso de inferencia. La longitud de contexto no es aplicable en el sentido de modelos de lenguaje: el modelo no procesa texto ni tokens, sino etiquetas de clase y ruido de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer plano sobre parches de píxeles (predicción de imagen limpia, sin autoencoder ni tokenizador) |
| Parametros totales | 956,1 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes; no procesa texto) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors float32 por defecto; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No aplica (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 3,8 GB) |

## Arquitectura y entrenamiento

JiT-H/32 es un Transformer convencional que toma parches de la imagen de entrada y, en lugar de estimar el ruido (como en DDPM o Flow Matching estándar), predice directamente la imagen limpia. No emplea autoencoder ni tokenizador visual: trabaja sobre los píxeles en bruto divididos en parches de tamaño 32 (de ahí el sufijo /32). Esta decisión arquitectónica busca "volver a lo básico" en modelos de denoising generativo, eliminando la distorsión que introduce la compresión latente en métodos tipo LDM/Stable Diffusion.

El entrenamiento se realizó sobre ImageNet-1K a 512x512, con 1.000 clases. Los pesos distribuidos corresponden al checkpoint `jit-h-32/checkpoint-last.pth`, en su versión EMA (model_ema1, los pesos promediados que usa el sampler). La conversión a Lucid renombra tensores y copia los bytes sin cambios; una pasada forward frente a la red oficial con la misma entrada difiere como máximo 6,1e-6 en CPU en float32, según el autor del port. No se documenta en la ficha disponible información sobre RLHF, DPO ni composición detallada del dataset más allá de ImageNet-1K.

## Capacidades

- Generación de imágenes condicionada por clase: acepta un índice de clase de ImageNet-1K (por ejemplo, 207 o 360) y produce imágenes de 512x512 píxeles en formato (N, 3, 512, 512) con rango aproximado [-1, 1].
- Generación incondicional: la etiqueta `unconditional-image-generation` indica soporte para muestrear sin condición de clase.
- Muestreo con Heun: por defecto usa 50 pasos Heun con classifier-free guidance de 2,3 y rango de tiempos (0,1, 1), configuración con la que se reportan los resultados de FID e IS.
- No dispone de capacidades de texto, visión descriptiva, tool calling, agentes ni razonamiento multilingüe, al ser un modelo exclusivamente generativo de imagen.
- No hay soporte de edición de imagen controlada por prompt ni de API de texto: la condición es un entero de clase ImageNet.

## Casos de uso

- Generación sintética de datos para entrenamiento: el modelo produce muestras de alta fidelidad (FID 1,94) de las 1.000 clases de ImageNet a 512x512, útiles para aumentar datasets de clasificación o entrenar clasificadores con datos sintéticos.
- Aumento de datos en pipelines de visión por computador: mediante la API en Python de Lucid (`model.generate(n, labels=...)`) se pueden generar lotes de imágenes por clase y combinarlos con datos reales en procesos de data augmentation.
- Evaluación y benchmark de modelos generativos: sirve como referencia de estado del arte en el protocolo FID-50K / IS sobre ImageNet 512x512 para comparar nuevos métodos de denoising.
- Investigación en modelos de difusión sin autoencoder: puede reutilizarse como base para estudiar la predicción de imagen limpia frente a la predicción de ruido, comparando arquitecturas sin espacio latente.
- Prototipado de aplicaciones de generación condicional: permite construir demos interactivas por clase (seleccionando un índice de 0 a 999) en entornos con capacidad de cómputo moderada, ya que los pesos ocupan 3,8 GB.
- Análisis de sesgos de ImageNet en modelos generativos: al condicionar a clases concretas se puede auditar la representación de cada categoría y detectar modos minoritarios o artefactos.
- Fine-tuning o distillation posterior: al estar bajo licencia MIT y en formato safetensors estándar, se puede adaptar a dominios específicos o destilar a modelos más pequeños.

## Benchmarks y rendimiento

Los datos publicados en la model card proceden del paper (Table 8), no de mediciones propias del port:

| Metrica | Valor | Configuracion |
|---|---|---|
| FID-50K (ImageNet 512x512) | 1,94 | 50 pasos Heun, CFG 2,3, tiempos (0,1, 1) |
| Inception Score | 309,1 | Misma configuración |
| Parametros | 956,1 M | — |
| GFLOPs | 183 | — |

No se han publicado en la información disponible resultados comparativos con otros modelos en la model card; únicamente los valores absolutos de FID e Inception Score.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 3.648,36 MB (3,56 GB); en float32 con activaciones y lotes pequeños el pico ronda los 8-12 GB. El ejemplo oficial usa el dispositivo "metal" (Apple Silicon), lo que sugiere que también puede ejecutarse en GPUs de consumo.
- GPU recomendadas: cualquier GPU con >=8 GB de VRAM, como RTX 3060 12 GB, RTX 4070, RTX 4090; en entornos de servidor, A100 o H100 para mayor throughput.
- ¿Cabe en consumer GPU? Sí, al tratarse de un modelo de ~1B de parámetros con 183 GFLOPs por paso; el repo de 3,8 GB en safetensors lo confirma.
- Opciones de despliegue: la librería Lucid (`lucid.models.jit_huge_32_gen`), con soporte de Python y dispositivo "metal"; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Al usar 50 pasos Heun por defecto, el coste de inferencia es 50 evaluaciones del Transformer por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion | FID-50K ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JiT-H/32 (este) | Transformer pixel-level, sin autoencoder | 956,1 M | 512x512 | 1,94 | MIT | safetensors en HF (port Lucid) |
| LDM / Stable Diffusion (referencia) | Difusion latente con autoencoder | ~860 M (UNet) | 512x512 | no comparable (dataset diferente) | CreativeML OpenRAIL-M | Muy extendida |
| Imagen / DiT (referencia) | Difusion transformer | No disponible | 256/512 | No disponible en la informacion | No disponible | No disponible |

No se han encontrado en la información proporcionada resultados de benchmarks de modelos directamente comparables con la misma configuración de evaluación (FID-50K sobre ImageNet 512x512), por lo que la comparativa cuantitativa queda limitada al valor propio de 1,94 reportado por el paper.

## Limitaciones y advertencias

- Sesgos de ImageNet: al estar entrenado exclusivamente con las 1.000 clases de ImageNet-1K, el modelo reproduce los sesgos y la distribución desbalanceada de esas categorías; no genera clases fuera de ese conjunto.
- Riesgo de alucinación en el sentido de artefactos visuales: aunque no hay "alucinación" textual, el modelo puede producir objetos mal formados o incoherentes en clases poco representadas o con muestreo aleatorio.
- Sin condicionamiento textual: no acepta prompts en lenguaje natural; la única condición es un índice de clase. No es adecuado para aplicaciones de text-to-image.
- Limitaciones de idioma: no aplica al no procesar texto.
- Licencia: MIT permisiva, lo que permite uso comercial sin restricciones, aunque conviene verificar el archivo `LICENSE` del repositorio original LTH14/JiT por si hubiera condiciones adicionales no reflejadas en la model card.
- Producción: el port no incluye benchmarks de latencia ni pruebas de robustez; los valores de FID/IS son los del paper, no verificados en el port. Solo hay 0 descargas y 0 likes en el momento de la ficha, lo que indica un modelo recién publicado y sin validación comunitaria.
- Requiere la librería Lucid, menos extendida que PyTorch/diffusers; la integración en herramientas estándar puede requerir conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/lucid-dl/jit-huge-32
- Paper (arXiv): https://arxiv.org/abs/2511.13720
- Repositorio original (LTH14/JiT): https://github.com/LTH14/JiT
- Librería Lucid: https://github.com/lucid-official/lucid
