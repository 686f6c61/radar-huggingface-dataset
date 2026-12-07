# canvit/probe-ade20k-40k-dv3s-160px

## Resumen

`canvit/probe-ade20k-40k-dv3s-160px` es una sonda lineal (linear probe) de segmentación semántica sobre el dataset ADE20K, construida sobre características congeladas de DINOv3 ViT-S/16 a una resolución de 160 px. No es un modelo generativo ni un transformer completo entrenado de cero: es un cabezal ligero de segmentación (dropout, BatchNorm y una convolución 1 × 1) que se entrena sobre los parches de features que emite DINOv3, con el backbone completamente congelado.

Lo desarrolla el equipo de CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna) como referencia de "visión pasiva" dentro de su línea de investigación sobre modelos fundacionales de visión activa. CanViT, el Canvas Vision Transformer, procesa una escena mediante una secuencia de vistazos (glimpses) y la reconstruye en un lienzo global; para medir su rendimiento necesita una línea base pasiva sólida, y esta sonda cumple ese papel.

El interés práctico es doble: por un lado sirve como referencia reproducible de segmentación semántica con un backbone DINOv3 congelado; por otro, demuestra lo poco que hay que entrenar (40.000 pasos, batch 16) para obtener un segmentador funcional sobre features preentrenadas. El checkpoint publicado corresponde al paso 39.500, seleccionado por mIoU en validación de ADE20K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre features congeladas de DINOv3 ViT-S/16 (dropout + BatchNorm + convolucion 1 × 1) |
| Parametros totales | 59.286 (solo la sonda; el backbone DINOv3 ViT-S/16 no se incluye en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 160 × 160 px, parches de 16 px, rejilla 10 × 10) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | MIT (la sonda); DINOv3 ViT-S/16 subyacente bajo DINOv3 License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda toma como entrada los parches de features de DINOv3 ViT-S/16 para imágenes de 160 px, que se reorganizan en una rejilla de 10 × 10 con dimensión de embedding 384. Sobre esa representación aplica dropout (0,1), BatchNorm y una convolución 1 × 1 que proyecta a 150 clases (las categorías de ADE20K), produciendo un mapa de logits de forma [1, 150, 10, 10]. El backbone DINOv3 permanece congelado durante todo el entrenamiento.

El entrenamiento sigue el protocolo de probing del paper de CanViT: 40.000 pasos con batch de 16, optimizador AdamW con learning rate máximo de 0,0003 y weight decay de 0,001, calentamiento lineal de 1.500 pasos seguido de decaimiento coseno, y autocast en bfloat16. La aumentación replica las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clases, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. El checkpoint liberado es el paso 39.500, elegido por mIoU en validación.

## Capacidades

- Segmentación semántica densa en 150 clases de ADE20K a resolución efectiva de 10 × 10 parches (160 px de entrada).
- Extracción de mapas de logits por parche, no por píxel: la salida es de baja resolución espacial y requiere post-procesado para obtener una máscara a resolución completa.
- Funciona como referencia pasiva para comparar con modelos de visión activa como CanViT.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un cabezal de visión puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá de la segmentación.
- Depende de la librería `canvit-pytorch` (>= 0.2) y de `transformers` para cargar el backbone DINOv3.

## Casos de uso

- Referencia de segmentación pasiva en investigación: sirve para comparar el rendimiento de CanViT y otros modelos de visión activa contra una línea base estándar sobre ADE20K, con un protocolo reproducible y un checkpoint público.
- Prototipado rápido de segmentación semántica: al ser una sonda ligera sobre features congeladas, permite obtener máscaras de 150 clases sin entrenar un backbone, útil para validar pipelines de datos o preprocesado.
- Evaluación de la calidad de features de DINOv3: la mIoU de la sonda es un indicador directo de cuánta información semántica contienen los parches de ViT-S/16 a 160 px, útil para decidir si merece la pena cambiar de backbone.
- Docencia y experimentación con linear probing: el reducido número de parámetros (59.286) y el protocolo documentado lo convierten en un ejemplo manejable para aprender a montar sondas sobre modelos fundacionales congelados.
- Generación de pseudo-etiquetas para datasets de escenas interiores y exteriores: las máscaras de ADE20K pueden usarse como etiquetas débiles para preentrenar otros segmentadores, con la cautela de la baja resolución espacial.
- Ablación de resolución y aumentación: al estar fijada la entrada a 160 px y documentarse las transformaciones, es una base controlada para estudiar el efecto de cambios en el preprocesado sobre la calidad de segmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint se seleccionó por mIoU en validación de ADE20K, pero no incluye la cifra concreta ni comparaciones con otras sondas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. La sonda en sí ocupa menos de 1 MB en safetensors; el consumo real lo domina el backbone DINOv3 ViT-S/16 (unos 21 millones de parámetros), que en fp32 ronda los 85 MB de pesos y en bfloat16 unos 42 MB, más activaciones para una imagen de 160 × 160 px.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama de entrada funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para inferencia puntual, como muestra el ejemplo de la model card con `torch.device("cpu")`.
- Opciones de despliegue: el paquete `canvit-pytorch` junto con `transformers` para cargar DINOv3; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Al ser un backbone ViT-S a 160 px, la latencia por imagen debería ser de milisegundos en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| probe-ade20k-40k-dv3s-160px | 59.286 (sonda) + DINOv3 ViT-S/16 | 160 × 160 px | Segmentacion semantica ADE20K (150 clases) | MIT (sonda) / DINOv3 License (backbone) | Hugging Face, 66 descargas |
| Sondas lineales ADE20K sobre otros backbones (p. ej. ViT-B/16, Swin) | Variable | Depende del backbone | Segmentacion semantica ADE20K | Depende del backbone | Multiples repositorios |
| Segmentadores supervisados completos (p. ej. UPerNet + backbone) | Decenas de millones | Resolucion completa | Segmentacion semantica densa | Depende del backbone | Multiples repositorios |

No se dispone de datos de rendimiento comparativo publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Resolución espacial muy baja: la salida es de 10 × 10 parches para una imagen de 160 px, por lo que los contornos finos y objetos pequeños se pierden; no es adecuada para aplicaciones que requieran máscaras de alta fidelidad.
- Dependencia del backbone: la sonda solo funciona con las features exactas de DINOv3 ViT-S/16 a 160 px; cambiar de backbone, de resolución o de preprocesado invalida los pesos.
- Sesgos del dataset: ADE20K está sesgado hacia escenas interiores y exteriores de ciertas culturas y entornos; las clases raras o poco representadas tendrán un rendimiento notablemente peor.
- Riesgo de alucinación de clases: como cualquier segmentador, puede asignar clases plausibles pero incorrectas en regiones ambiguas; no hay mecanismo de abstención.
- Licencia del backbone: aunque la sonda es MIT, DINOv3 ViT-S/16 se distribuye bajo la DINOv3 License, que impone condiciones adicionales; para uso comercial hay que revisar esa licencia por separado.
- Sin datos de benchmarks publicados: no se puede afirmar su calidad absoluta ni compararla numéricamente con alternativas sin ejecutar la evaluación por cuenta propia.
- Ecosistema limitado: depende de `canvit-pytorch`, una librería específica del proyecto; la compatibilidad con `canvit-pytorch` 0.1 requiere pasar `revision="canvit-pytorch-0.1"` a `from_pretrained`.
- Sin soporte de texto ni de agentes: no es un modelo de lenguaje y no debe usarse en pipelines conversacionales o de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-dv3s-160px
- Modelo base DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Codigo: https://github.com/m2b3/CanViT
- Pagina del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints de CanViT: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
