# l-lt/LoRATv3-L378

## Resumen

LoRATv3-L378 es un modelo de seguimiento visual de objetos (visual object tracking) desarrollado por el autor l-lt (Liting Lin y colaboradores), construido sobre el backbone DINOv2 ViT-L/14 de timm. No es un modelo de lenguaje, sino un tracker visual frame-wise que resuelve el problema de localizar y seguir un objeto a lo largo de una secuencia de vídeo, combinando una plantilla de 196 × 196 píxeles con una región de búsqueda de 378 × 378 píxeles.

El modelo se presenta junto al artículo "LoRATv3: Foveated Search and Low-Cost Relocation in Frame-Wise Causal Trackers" (arXiv:2612.00520) y al repositorio de código LitingLin/LoRATv3. Su relevancia radica en la incorporación de una estrategia de búsqueda "foveada" y de reubicación de bajo coste dentro de trackers causales frame-wise, lo que mejora la robustez ante oclusiones y pérdidas de objetivo sin un coste computacional desproporcionado.

El checkpoint publicado contiene 165.040.149 parámetros entrenados (los pesos de DINOv2 congelados se descargan aparte del repositorio de timm) y se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 0,7 GB. Es un modelo especializado, no un modelo generativo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (DINOv2) como backbone con cabezal de seguimiento; tracker causal frame-wise |
| Parámetros totales | 165.040.149 (parámetros entrenados en el checkpoint) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); plantilla 196 × 196 y región de búsqueda 378 × 378 píxeles |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors); pesos DINOv2 congelados descargados de timm/vit_large_patch14_dinov2.lvd142m |

## Arquitectura y entrenamiento

LoRATv3-L378 emplea un backbone Vision Transformer DINOv2 ViT-L/14 (variante lvd142m de timm) congelado, sobre el que se entrena un cabezal de seguimiento. El modelo opera de forma causal frame a frame: recibe una imagen y un bounding box inicial, y en cada frame posterior devuelve la nueva posición del objeto. La configuración "L-378" hace referencia a la resolución de la región de búsqueda (378 × 378), combinada con plantillas de 196 × 196.

La innovación principal descrita en el artículo es la "búsqueda foveada" (foveated search) junto con un mecanismo de reubicación de bajo coste, orientado a recuperar el objetivo tras pérdidas u oclusiones en trackers causales. La variante LoRATv3-L378+ incorpora explícitamente la reubicación tal como se implementa en la clase `Tracker`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO (no aplicable a un tracker visual).

## Capacidades

- Seguimiento visual de objetos en vídeo frame a frame, dado un bounding box inicial.
- Inicialización con plantilla y búsqueda sobre una región de 378 × 378 píxeles.
- Reubicación del objetivo tras pérdidas u oclusiones (variante "+" con relocation).
- Extracción de características visuales mediante DINOv2 ViT-L/14.
- Ejecución en GPU CUDA (por defecto) y en Apple Silicon vía MPS (`device='mps'`).
- Integración programática mediante la clase `Tracker` del repositorio de código.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Seguimiento de objetos en vídeo de vigilancia: el modelo mantiene el bounding box de un objetivo a lo largo de secuencias, con reubicación tras oclusiones gracias al mecanismo de relocation.
- Análisis deportivo automatizado: seguimiento de jugadores o del balón en retransmisiones, usando la región de búsqueda de 378 × 378 para objetivos de tamaño moderado.
- Robótica y vehículos autónomos: seguimiento de un objeto de interés seleccionado manualmente en la primera frame, con inferencia causal adecuada para pipelines en tiempo real.
- Edición y postproducción de vídeo: rotoscopia asistida o seguimiento de elementos para aplicar efectos o censura a lo largo de un clip.
- Investigación en visión por computador: modelo de referencia para experimentos de tracking sobre LaSOT, VastTrack y LaSOT_ext, con resultados publicados en el artículo.
- Sistemas de conteo y monitorización: seguimiento de individuos u objetos en secuencias de cámara para analítica de aforo o tráfico.
- Evaluación comparativa de trackers: al estar bajo Apache 2.0 y con código disponible, sirve como baseline reproducible en benchmarks de seguimiento visual.

## Benchmarks y rendimiento

Resultados publicados en la model card (métricas SUC / P_norm / P):

| Tracker | LaSOT (SUC / P_norm / P) | VastTrack (SUC / P_norm / P) | LaSOT_ext (SUC / P_norm / P) |
|---|---|---|---|
| LoRATv3-L378 | 76,9 / 85,8 / 84,2 | 48,7 / 53,5 / 52,6 | 56,0 / 67,9 / 64,0 |
| LoRATv3-L378+ (con relocation) | 78,1 / 87,3 / 85,6 | 49,2 / 54,1 / 53,1 | 56,8 / 69,0 / 65,1 |

No se han publicado en la información disponible resultados de benchmarks frente a otros modelos concretos (solo las dos variantes del propio modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint entrenado ocupa 0,7 GB y el backbone DINOv2 ViT-L/14 añade peso adicional, por lo que se recomienda al menos 8-16 GB de VRAM para ejecución en GPU.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del backbone ViT-L, son adecuadas GPU con al menos 8 GB de VRAM (por ejemplo, RTX 3070/4080/4090, A100, H100).
- Compatibilidad con GPU de consumo: probable dado el tamaño del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: la clase `Tracker` del repositorio LitingLin/LoRATv3, con soporte para CUDA y MPS (Mac). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros trackers comparables (parámetros, contexto, rendimiento, licencia). La model card solo compara las dos variantes del propio modelo (L378 y L378+). Por tanto, la comparativa con alternativas externas se indica como no disponible.

## Limitaciones y advertencias

- Modelo especializado en seguimiento visual: no genera texto ni procesa lenguaje, por lo que no debe evaluarse como un LLM.
- Dependencia de un bounding box inicial correcto; un inicio erróneo degrada el seguimiento.
- Riesgo de deriva y pérdida del objetivo en secuencias largas u oclusiones prolongadas, mitigado parcialmente por el mecanismo de relocation de la variante "+".
- Los pesos DINOv2 congelados no se incluyen en el checkpoint y deben descargarse de timm en el primer uso, lo que requiere conectividad.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los pesos base de DINOv2 (timm) por separado.
- Sin descargas ni likes en el momento de la consulta: ecosistema y validación comunitaria aún inexistentes.
- No se especifican limitaciones de resolución más allá de la configuración 196/378 píxeles.

## Enlaces

- Hugging Face: https://huggingface.co/l-lt/LoRATv3-L378
- Artículo: https://arxiv.org/abs/2612.00520
- Código: https://github.com/LitingLin/LoRATv3
- Modelo base: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
