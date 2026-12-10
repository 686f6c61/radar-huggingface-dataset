# fastforks/repvit

## Resumen

RepViT (fastforks) es una ficha de modelo de clasificación de imágenes que reproduce la arquitectura RepViT propuesta por Wang et al. (2024), una CNN móvil que adopta la disposición de bloques de un Vision Transformer: un mezclador de tokens depthwise 3x3 seguido de un mezclador de canales 1x1, re-parametrizado a convoluciones planas en el momento de la carga. El repositorio, publicado por el usuario fastforks, no aloja pesos: actúa únicamente como model card que apunta a los pesos originales del autor en repositorios `timm` y verifica su integridad mediante hashes SHA-256.

El modelo resuelve clasificación de imágenes sobre ImageNet-1k (ILSVRC 2012) y devuelve logits sobre las 1.000 clases. Se distribuye en cinco variantes de tamaño (m0_9, m1_0, m1_1, m1_5 y m2_3), cada una con dos presupuestos de entrenamiento (300 o 450 épocas) y destilación desde un profesor RegNetY-16GF. La entrada es fija de 224x224 píxeles, con redimensionado del lado corto a 235 y recorte central.

La relevancia actual reside en su perfil de eficiencia: la variante más pequeña reporta 8,45 ms en fp32 con el código original y 0,776 ms con los kernels optimizados, con un pico de memoria asignada de 65 MiB en el original y 45 MiB en la ruta portable. Está pensada para despliegue en dispositivos con recursos limitados y se ofrece bajo licencia Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN móvil con disposición de bloques tipo ViT (depthwise 3x3 + pointwise 1x1), re-parametrizada a convoluciones planas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión; entrada fija 224x224) |
| Tipos de cuantizacion | no disponible (probado en fp16 en la model card) |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors |
| Tarea | Clasificación de imágenes (ImageNet-1k, 1.000 clases) |
| Entrada | 1 imagen RGB, 224x224 fija (resize lado corto 235 + center crop) |
| Salida | logits de 1.000 clases |
| Variantes | m0_9, m1_0, m1_1, m1_5, m2_3 (cada una en 300e y 450e) |
| Backends | portable, kernels |
| Nivel | experimental |

## Arquitectura y entrenamiento

RepViT combina la eficiencia de una CNN móvil con la organización de bloques de un Vision Transformer. Cada bloque emplea un mezclador de tokens depthwise 3x3 y un mezclador de canales 1x1, una estructura que en tiempo de carga se re-parametriza a convoluciones planas para reducir la sobrecarga en inferencia. Esta re-parametrización es la que explica la diferencia de latencia entre el código original y las rutas optimizadas reportadas en la model card.

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012) con destilación desde un profesor RegNetY-16GF, en dos presupuestos de épocas (300 y 450). No se detalla en la información disponible el número de tokens ni la composición exacta del dataset más allá de ImageNet-1k, ni si hubo etapas de ajuste adicionales. La ficha no incluye datos sobre innovaciones como decodificación especulativa o atención lineal, propias de modelos de lenguaje y no aplicables a esta tarea.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k, devolviendo logits por clase.
- Inferencia sobre entrada RGB fija de 224x224 píxeles.
- Despliegue en dos backends: `portable` y `kernels`.
- Verificación de integridad de pesos mediante SHA-256 declarado en la model card.
- No soporta tool calling ni function calling (no es un modelo generativo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No incluye modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en el borde: las variantes m0_9 y m1_0, con picos de memoria de 45 MiB en la ruta portable, permiten ejecutar inferencia en dispositivos con RAM limitada sin GPU dedicada.
- Etiquetado automático de catálogos de producto: el modelo asigna una de las 1.000 clases ImageNet a cada imagen, útil para preclasificar inventarios antes de una revisión humana.
- Filtrado y moderación de contenido visual: la clasificación en categorías amplias permite descartar imágenes no deseadas en pipelines de subida de contenido.
- Preprocesamiento en sistemas de visión por computador: los logits sirven como señal auxiliar o como extractor de características en etapas previas de un pipeline mayor.
- Prototipado rápido en investigación: la verificación por SHA-256 y la separación entre model card y pesos facilitan la reproducibilidad de experimentos de clasificación.
- Despliegue en servicios de bajo coste: la latencia de 0,776 ms por imagen en la variante más pequeña con kernels optimizados permite atender peticiones de clasificación con requisitos de tiempo real.
- Benchmarking de kernels: las métricas de velocidad y memoria por variante permiten comparar implementaciones portable frente a kernels en hardware concreto.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1, top-5) sobre ImageNet-1k. Sí incluye datos de velocidad y memoria para clasificación sintética con la variante m0_9:

| Modelo | Entrada | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración vs original | Aceleración vs portable | Memoria pico original (MiB) | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| repvit_m0_9.dist_300e_in1k | 224x224 | 8,45 | 12,7 | 5,35 | 0,776 | 10,9x | 6,9x | 65 / 84 | 45 / 76 |

No se han publicado resultados de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GiB para todas las variantes en fp16; la model card reporta picos de 0,0 a 0,1 GiB asignados en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; probado en RTX 5060 Ti 16 GB. Para producción a gran escala, GPU de datacenter como A100 o H100 aportan margen de throughput.
- Cabe en GPU consumer: sí, en todas las variantes y en tarjetas de gama baja con al menos 1 GiB de memoria.
- Opciones de despliegue: backends `portable` y `kernels` del paquete fastforks; los pesos proceden de repositorios `timm`, por lo que también son utilizables con timm/PyTorch.
- Latencia: 0,776 ms por imagen en m0_9 con kernels (224x224); 5,35 ms en portable; 8,45 ms en el código original fp32.
- Throughput: no disponible de forma explícita; puede derivarse de la latencia por imagen en función del lote y del hardware.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de precisión ni de especificaciones de modelos alternativos comparables (por ejemplo, otras CNN móviles de la familia RepViT o arquitecturas tipo MobileNet/EfficientNet) que permitan una comparación rigurosa. Por tanto, la comparativa se limita a las variantes internas del propio modelo:

| Variante | Épocas | Memoria pico portable (GiB) | Licencia | Uso comercial |
|---|---|---|---|---|
| repvit_m0_9 | 300 / 450 | 0,0 | Apache-2.0 | Sí |
| repvit_m1_0 | 300 / 450 | 0,0 | Apache-2.0 | Sí |
| repvit_m1_1 | 300 / 450 | 0,0 / 0,1 | Apache-2.0 | Sí |
| repvit_m1_5 | 300 / 450 | 0,1 | Apache-2.0 | Sí |
| repvit_m2_3 | 300 / 450 | 0,1 | Apache-2.0 | Sí |

Comparativa con modelos de la misma categoría: no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card que enlaza a los repositorios del autor; sin acceso a esos enlaces no hay inferencia posible.
- Nivel experimental: la propia ficha etiqueta el modelo como experimental, lo que desaconseja su uso en producción sin validación adicional.
- Entrada fija de 224x224: no admite resoluciones variables sin reentrenamiento o ajuste.
- Solo clasificación ImageNet-1k: no es un modelo generativo ni admite preguntas abiertas, tool calling ni razonamiento.
- Sin datos de precisión publicados: no se puede evaluar la calidad de clasificación a partir de la información disponible.
- Riesgo de sesgo heredado de ImageNet-1k: las 1.000 clases y la distribución del dataset introducen sesgos conocidos en la literatura.
- Riesgo de clasificación errónea en dominios fuera de distribución: al estar entrenado solo con ImageNet-1k, el rendimiento puede degradarse en imágenes de otros dominios.
- Licencia Apache-2.0 para código y pesos, con uso comercial permitido; conviene verificar las cadenas de licencia originales antes de otros usos, tal como advierte la model card.
- Sin soporte multilingüe ni de texto: no aplica a tareas de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/repvit
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original (timm): https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Pesos repvit_m0_9.dist_300e_in1k: https://huggingface.co/timm/repvit_m0_9.dist_300e_in1k
- Pesos repvit_m0_9.dist_450e_in1k: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k
- Pesos repvit_m1_0.dist_300e_in1k: https://huggingface.co/timm/repvit_m1_0.dist_300e_in1k
- Pesos repvit_m1_0.dist_450e_in1k: https://huggingface.co/timm/repvit_m1_0.dist_450e_in1k
- Pesos repvit_m1_1.dist_300e_in1k: https://huggingface.co/timm/repvit_m1_1.dist_300e_in1k
- Pesos repvit_m1_1.dist_450e_in1k: https://huggingface.co/timm/repvit_m1_1.dist_450e_in1k
- Pesos repvit_m1_5.dist_300e_in1k: https://huggingface.co/timm/repvit_m1_5.dist_300e_in1k
- Pesos repvit_m1_5.dist_450e_in1k: https://huggingface.co/timm/repvit_m1_5.dist_450e_in1k
- Pesos repvit_m2_3.dist_300e_in1k: https://huggingface.co/timm/repvit_m2_3.dist_300e_in1k
- Pesos repvit_m2_3.dist_450e_in1k: https://huggingface.co/timm/repvit_m2_3.dist_450e_in1k
- Evidencia de licencia: https://huggingface.co/timm/repvit_m1_1.dist_450e_in1k/blob/ff441038a42982fff1c8c75be7c794f9ba76db72/README.md
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/repvit/card.toml
