# generalsubhra/dinov3-vitl16-edited-document-detector

## Resumen

El modelo `generalsubhra/dinov3-vitl16-edited-document-detector` es un adaptador LoRA sobre el backbone de visión `facebook/dinov3-vitl16-pretrain-lvd1689m` (DINOv3 ViT-L/16) diseñado para detectar y localizar ediciones en imágenes de documentos escaneados o fotografiados. A diferencia de un clasificador binario de página completa, produce un logit por cada parche de 16x16 píxeles, lo que permite generar un mapa de calor que señala qué zonas concretas de la página han sido manipuladas.

El adaptador se entrenó con datos de tres conjuntos: AIForge-Doc v1 (inpainting de campos con máscaras), un dataset de recibos coreanos con ediciones scriptadas y redibujados por un modelo de imagen, y un conjunto de ediciones hechas a mano sobre recibos. La salida del modelo es una puntuación calibrada por página que la clasifica como "probablemente genuina", "incierta" o "probablemente editada", acompañada de la localización por parches.

Es relevante porque aborda un problema práctico de verificación documental (fraude en recibos, facturas y formularios) con un modelo ligero que cabe en una GPU de 12 GB en entrenamiento (pico de 2,3 GB), aunque sus resultados son muy dependientes del tipo de edición: funciona muy bien con inpainting por IA y ediciones generadas por modelos de imagen, pero falla en gran medida con ediciones manuales de copiar-pegar o reescritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (DINOv3) con adaptador LoRA (rank 16 sobre `q_proj` y `v_proj`) y cabeza lineal por parche |
| Parametros totales | No disponible (el repo contiene solo el adaptador LoRA y la cabeza; los pesos del backbone no se incluyen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; procesa la página en teselas de 512x512 a resolución nativa) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones específicas; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible (modelo de imagen; el entrenamiento incluye documentos en inglés y coreano según los datasets) |
| Licencia | DINOv3 License (Meta), con restricciones de uso; los datasets de entrenamiento son no comerciales o solo investigación |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de DINOv3 ViT-L/16, un transformer de visión con parches de 16x16 píxeles. Sobre él se aplica un adaptador LoRA de rango 16, alpha 32 y dropout 0,1 en las proyecciones `q_proj` y `v_proj`, más una cabeza lineal que emite un logit por parche (dos clases: editado o genuino). La inferencia divide la página en teselas de 512x512 a resolución nativa, sin redimensionar previamente. La puntuación de página es la media de los cuatro logits de parche más altos, y la probabilidad de edición se obtiene con una sigmoide calibrada: `P(edited) = sigmoid(0.8132 x score - 5.2700)`, ajustada sobre páginas de validación. Los umbrales son 0,0314 (por debajo: probablemente genuina) y 0,6422 (por encima: probablemente editada).

El entrenamiento usó teselas de 512x512 a resolución nativa con reescalado aleatorio (x0,4 a x2,5), aumento en escala de grises y JPEG, y ediciones sintéticas de copiar-pegar y reescritura en una cuarta parte de las teselas. Se entrenó durante 5 épocas con precisión mixta, semilla 42, en una única GPU de 12 GB (pico de 2,3 GB). Las páginas que muestran el mismo documento se agruparon y nunca se separaron entre entrenamiento, validación y test. Los datos provienen de AIForge-Doc v1 (inpainting de campos individuales con máscaras), recibos coreanos (ediciones scriptadas con máscaras y páginas redibujadas con una edición por GPT-Image-2, donde la página completa cuenta como editada) y recibos con ediciones hechas a mano.

## Capacidades

- Detección de edición a nivel de página: clasifica cada página como probablemente genuina, incierta o probablemente editada mediante una puntuación calibrada.
- Localización de manipulación a nivel de parche: genera un mapa de calor (`PAGE_heatmap.png`) que marca qué parches de 16x16 superan los umbrales `t_low` y `t_high`.
- Segmentación de imagen (`pipeline: image-segmentation`): salida por parche con dos clases (editado/genuino).
- Procesamiento de documentos escaneados o fotografiados a resolución nativa en teselas de 512x512.
- Detección especialmente eficaz frente a inpainting por IA y páginas redibujadas por modelos de imagen.
- No identifica el tipo de edición ni la herramienta que la produjo.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto (es un modelo puramente visual).

## Casos de uso

- Verificación de recibos y facturas en flujos de reembolso: el modelo puntúa la página y marca las zonas sospechosas, permitiendo a un revisor humano priorizar los documentos con mayor probabilidad de edición antes de aprobar un pago.
- Detección de fraude documental en banca y seguros: integrado como filtro previo en pipelines de admisión de documentos, señala páginas con campos alterados por inpainting antes de pasar a validación manual.
- Control de integridad en plataformas de gestión de gastos: al subir una imagen de recibo, el modelo genera un mapa de calor que se muestra al usuario o al auditor para resaltar regiones manipuladas.
- Auditoría de documentos en procesos KYC: complementa la verificación de identidad señalando posibles alteraciones en documentos escaneados, aunque requiere validación adicional por sus limitaciones con ediciones manuales.
- Investigación en forense digital: como línea base reproducible para estudiar la detección de manipulaciones generadas por IA en documentos, con métricas publicadas por tipo de edición y conjunto de test.
- Filtrado en mercados o plataformas de compraventa: detección automática de recibos o comprobantes manipulados antes de aceptarlos como prueba de transacción.
- Análisis de documentos redibujados por modelos de imagen: el modelo alcanza un 100 % de detección en páginas redibujadas por un modelo de imagen en los conjuntos de test, lo que lo hace adecuado para detectar documentos completamente regenerados por IA.

## Benchmarks y rendimiento

Resultados en validación (páginas en color; la calibración se ajustó sobre estas mismas páginas):

| Tipo de edición | Páginas editadas / genuinas | Page AUC | Patch AP | Editadas marcadas como editadas | Genuinas marcadas como editadas |
|---|---|---|---|---|---|
| Inpainting de campo por IA (AIForge v1) | 422 / 422 | 0,9890 | 0,9554 | 94,5 % | 1,4 % |
| Página redibujada con edición por modelo de imagen (recibos coreanos) | 36 / 22 | 1,0000 | 0,9996 | 100,0 % | 4,5 % |
| Ediciones scriptadas (recibos coreanos) | 26 / 22 | 0,9362 | 0,9102 | 76,9 % | 4,5 % |
| Ediciones hechas a mano (Find it again) | 32 / 158 | 0,6044 | 0,1272 | 21,9 % | 1,9 % |

Resultados en test retenido (evaluado una sola vez, sin ajuste sobre él):

| Grupo de test | Páginas editadas / genuinas | Page AUC | Patch AP | Editadas marcadas como editadas | Genuinas marcadas como editadas |
|---|---|---|---|---|---|
| AIForge v1 | 819 / 819 | 0,9835 | 0,9510 | 91,2 % | 2,6 % |
| AIForge v2 (GPT-Image-2, herramienta no vista en entrenamiento) | 620 / 819 | 0,8780 | 0,7133 | 61,0 % | 2,6 % |
| Recibos coreanos, ediciones scriptadas | 548 / 230 | 0,8747 | 0,8824 | 64,6 % | 2,2 % |
| Recibos coreanos, redibujados por modelo de imagen | 44 / 230 | 1,0000 | 0,9950 | 100,0 % | 2,2 % |
| Recibos coreanos, completamente generados | 200 / 230 | 1,0000 | 0,9953 | 100,0 % | 2,2 % |
| Find it again | 37 / 187 | 0,7054 | 0,0532 | 18,9 % | 3,7 % |
| TamperFlow (ninguna página de este conjunto en entrenamiento) | 2.124 / 1.050 | 0,6373 | 0,2133 | 43,0 % | 28,8 % |

## Requisitos de hardware

- Entrenamiento: una única GPU de 12 GB, con pico de 2,3 GB (según la model card). Cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores.
- Inferencia: no se documenta el consumo exacto, pero al tratarse de un ViT-L/16 con un adaptador LoRA de rango 16 y procesar teselas de 512x512, cabe holgadamente en cualquier GPU consumer con 8 GB o más; el backbone ViT-L/16 ronda los 300 millones de parámetros.
- GPU recomendadas: no disponibles de forma explícita en la documentación; por tamaño del backbone, una RTX 3090/4090 o una A100/H100 son opciones sobradas, y una RTX 3060 12 GB es suficiente para inferencia y entrenamiento.
- Opciones de despliegue: la model card proporciona `example.py` con `torch`, `transformers`, `peft`, `safetensors`, `pillow` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. La búsqueda web solo devolvió la página de Wikipedia, sin resultados sobre detectores de edición documental alternativos. No disponible.

## Limitaciones y advertencias

- Las ediciones hechas a mano (copiar-pegar, reescritura) se detectan mal: solo el 21,9 % en validación y el 18,9 % en test se marcan como editadas.
- Los documentos distintos a los conjuntos de entrenamiento no se juzgan de forma fiable: en TamperFlow, el 28,8 % de las páginas genuinas se marcan como probablemente editadas y el Page AUC cae a 0,6373.
- Las páginas generadas por ordenador (un PDF exportado por software y renderizado a imagen) quedan fuera de los datos de entrenamiento; en esas páginas el modelo tiende a poner marcas débiles sobre los números.
- "Incierta" es la calificación habitual para páginas genuinas (entre el 43 % y el 82 % según el grupo), por lo que no debe interpretarse como indicio de edición.
- `P(edited)` asume la mezcla de validación (46 % de páginas editadas); debe leerse como una puntuación, no como la probabilidad real de que un documento concreto esté editado.
- Las páginas grandes generan más falsos positivos, y los recibos coreanos genuinos reducidos a la mitad de tamaño reciben muchas marcas.
- Un documento falso creado desde cero no contiene ninguna edición y no puede ser detectado por este modelo.
- Licencia: el adaptador deriva de DINOv3 y queda sujeto a la DINOv3 License de Meta; los conjuntos de entrenamiento son no comerciales o solo para investigación (AIForge-Doc CC BY-NC-SA 4.0, Find it again no comercial, recibos coreanos solo investigación). Debe revisarse antes de cualquier uso más allá de la investigación.
- El repositorio no incluye los pesos del modelo base; es necesario aceptar la licencia de `facebook/dinov3-vitl16-pretrain-lvd1689m` en Hugging Face y autenticarse con `hf auth login`.
- El modelo no indica qué tipo de edición se ha hecho ni qué herramienta la produjo.

## Enlaces

- Hugging Face: https://huggingface.co/generalsubhra/dinov3-vitl16-edited-document-detector
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Dataset AIForge-Doc v1: https://huggingface.co/datasets/Scam-AI/AIForge-Doc-v1
- Dataset CIT Hackathon PS13 doctamper: https://huggingface.co/datasets/Tarakeshwaran/CIT_Hackathon_PS13_doctamper
- Dataset receipt forgery: https://huggingface.co/datasets/tls8012/receipt_forgery_dataset
- Wikipedia (único resultado de la búsqueda web, no relacionado con el modelo): https://www.wikipedia.org/
