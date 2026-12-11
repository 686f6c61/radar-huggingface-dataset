# fastforks/davit

## Resumen

DaViT (Ding et al. 2022) es una arquitectura de transformer de visión jerárquica que alterna atención de ventana (espacial) y atención por grupos de canales. El repositorio `fastforks/davit` no contiene pesos propios: es una model card que actúa como índice de las variantes oficiales publicadas por el equipo de timm (Microsoft, `msft_in1k`), que fastforks descarga desde sus repositorios de autor y verifica contra un hash SHA-256 registrado en la propia card.

El modelo resuelve clasificación de imágenes sobre ImageNet-1k (ILSVRC 2012), devolviendo logits sobre las 1000 clases. Se distribuye en tres variantes (tiny, small y base) con pesos bajo licencia Apache-2.0, lo que permite uso comercial. La relevancia actual del repo radica en su integración con la librería `fastforks`, que ofrece dos backends (`portable` y `kernels`) con aceleraciones medidas frente al código original.

La información disponible es exclusivamente de rendimiento, precisión y despliegue; no se documentan parámetros totales, longitud de contexto ni composición del dataset más allá de ImageNet-1k. Todos los datos numéricos de esta ficha proceden de la model card y de los benchmarks publicados por el autor del repo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión jerárquica DaViT (atención de ventana espacial alternada con atención por grupos de canales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 224x224) |
| Tipos de cuantizacion | fp32 y fp16 documentados; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos; uso comercial permitido) |
| Formato de pesos | safetensors (pesos alojados en repos de timm, no en este repo) |

Variantes disponibles:

| Variante | Pesos (enlace de autor) | SHA-256 (12 hex) | Licencia de pesos | Uso comercial |
|---|---|---|---|---|
| `davit_base.msft_in1k@1` | davit_base.msft_in1k.safetensors | `cd12f8bd194e` | Apache-2.0 | sí |
| `davit_small.msft_in1k@1` | davit_small.msft_in1k.safetensors | `cef0f04c7349` | Apache-2.0 | sí |
| `davit_tiny.msft_in1k@1` | davit_tiny.msft_in1k.safetensors | `085937207d2e` | Apache-2.0 | sí |

## Arquitectura y entrenamiento

DaViT es un transformer de visión jerárquico que combina dos tipos de atención en bloques alternos: atención de ventana (spatial attention), que restringe el cálculo a ventanas locales para capturar detalle espacial, y atención por grupos de canales (channel-group attention), que reparte los canales en grupos para capturar dependencias globales con coste reducido. Esta alternancia produce representaciones multiescala propias de las arquitecturas jerárquicas tipo ConvNet, manteniendo el mecanismo de atención del transformer.

Los pesos publicados por timm (`msft_in1k`) están entrenados sobre ImageNet-1k (ILSVRC 2012, clasificación). No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron etapas de RLHF/DPO (no aplicables a una tarea de clasificación). La innovación destacable del repo `fastforks/davit` no está en la arquitectura sino en la infraestructura de ejecución: dos backends (`portable` y `kernels`) con kernels optimizados, y verificación de integridad de los pesos mediante SHA-256.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1k: devuelve logits sobre 1000 clases a partir de una única imagen RGB.
- Entrada de tamaño fijo 224x224: la imagen se redimensiona (lado corto 235) y se recorta al centro.
- Tres variantes de capacidad: tiny, small y base, con precisión creciente (top-1 de 83,94 % a 85,66 % en la validación medida).
- Ejecución en GPU con backends `portable` (fp16/fp32) y `kernels` (kernels optimizados).
- Compatibilidad con `torch.compile` y exportación a ONNX + TensorRT.
- Verificación de integridad de pesos mediante SHA-256 contra el hash registrado en la card.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes en las 1000 categorías de ImageNet para filtrar contenido no deseado en plataformas, usando la variante tiny por su bajo coste (6,33 ms por imagen en backend portable).
- Etiquetado automático de catálogos de producto: asignar categorías visuales a imágenes de inventario antes de un etiquetado humano, con la variante base para maximizar precisión (85,66 % top-1).
- Preprocesado en pipelines de visión: usar los logits como features o como filtro previo en sistemas de detección y segmentación, aprovechando la naturaleza jerárquica del modelo.
- Clasificación en dispositivos con GPU de consumo: la variante tiny ocupa 96 MiB de memoria pico en backend portable, lo que permite desplegarla en GPUs modestas o en entornos de borde con GPU.
- Servicio de inferencia de baja latencia: con TensorRT en fp16, la variante base alcanza 2,28 ms por imagen, adecuada para APIs de clasificación en tiempo real.
- Validación de integridad en producción: el mecanismo de verificación SHA-256 permite garantizar que los pesos desplegados son exactamente los publicados por el autor, útil en entornos regulados.
- Benchmarking de infraestructura: comparar backends (`portable` frente a `kernels` frente a TensorRT) sobre un modelo de referencia conocido para calibrar el rendimiento de un nuevo hardware.

## Benchmarks y rendimiento

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `davit_tiny.msft_in1k` | 83,94 / 96,50 | 83,92 / 96,50 | 83,94 / 96,56 | 83,92 / 96,60 | 83,92 / 96,58 |
| `davit_small.msft_in1k` | 85,18 / 97,20 | 85,16 / 97,20 | 85,24 / 97,18 | 85,22 / 97,20 | 85,22 / 97,20 |
| `davit_base.msft_in1k` | 85,58 / 97,10 | 85,58 / 97,10 | 85,66 / 97,12 | 85,70 / 97,12 | 85,64 / 97,12 |

Latencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Variante | Tiempo original fp32 (ms) | original (ms) | portable (ms) | kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `davit_base.msft_in1k` | 13,4 | 20,0 | 11,7 | 2,09 | 6,4x | 212 / 224 |
| `davit_small.msft_in1k` | 13,0 | 18,8 | 12,8 | 1,88 | 6,9x | 136 / 150 |
| `davit_tiny.msft_in1k` | 6,93 | 9,88 | 6,33 | 1,17 | 5,9x | 96 / 116 |

`torch.compile` y TensorRT (fp16):

| Variante | portable (ms) | compile (ms) | TensorRT (ms) | kernels (ms) | Compilación en frío (s) | Build ONNX+engine (s) |
|---|---|---|---|---|---|---|
| `davit_base.msft_in1k` | 11,7 | 5,48 | 2,28 | 2,09 | 21,8 | 71,1 |
| `davit_small.msft_in1k` | 12,8 | 5,54 | 1,92 | 1,88 | 21,8 | 66,4 |
| `davit_tiny.msft_in1k` | 6,33 | 3,10 | 1,03 | 1,17 | 15,5 | 53,8 |

Arranque y primera llamada:

| Variante | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `davit_base.msft_in1k` | 0,99 | 1,84 | 3,74 | 0,56 | 0,27 | 0,08 |
| `davit_small.msft_in1k` | 0,53 | 1,60 | 2,91 | 0,02 | 0,23 | 0,08 |
| `davit_tiny.msft_in1k` | 0,39 | 1,47 | 2,35 | 0,85 | 0,25 | 0,12 |

## Requisitos de hardware

- VRAM estimada para inferencia: 93-244 MiB de memoria pico asignada según variante y backend (tiny: 93-134 MiB; small: 134-168 MiB; base: 209-244 MiB).
- GPU recomendadas: cualquier GPU con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120). Para TensorRT se recomienda GPU con soporte de kernels fp16.
- Cabe en cualquier GPU de consumo con al menos 1 GiB de VRAM libre; no requiere GPU de datacenter.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; exportación a ONNX + TensorRT; `torch.compile`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables a este clasificador).
- Latencia: 1,03-2,28 ms por imagen con TensorRT fp16; 1,17-2,09 ms con backend `kernels`; 6,33-11,7 ms con backend `portable`.
- Throughput: no disponible de forma explícita; se puede estimar a partir de la latencia por imagen (~470-970 imágenes/s con TensorRT según variante).

## Comparativa con modelos similares

No se dispone de datos de otros clasificadores de visión en la información proporcionada, por lo que la comparativa con alternativas (por ejemplo, otros transformers de visión de timm como ViT, Swin o ConvNeXt) no está disponible. Los únicos puntos de comparación documentados son las tres variantes del propio DaViT entre sí:

| Variante | Top-1 (portable) | Latencia kernels (ms) | Memoria pico (MiB) | Licencia |
|---|---|---|---|---|
| `davit_tiny.msft_in1k` | 83,94 % | 1,17 | 93-134 | Apache-2.0 |
| `davit_small.msft_in1k` | 85,24 % | 1,88 | 134-168 | Apache-2.0 |
| `davit_base.msft_in1k` | 85,66 % | 2,09 | 209-244 | Apache-2.0 |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una model card que apunta a los repositorios de timm. Si esos repositorios cambian o se eliminan, el paquete deja de funcionar.
- La entrada es de tamaño fijo 224x224; no admite resoluciones variables sin un preprocesado específico.
- El modelo solo clasifica en las 1000 clases de ImageNet-1k; no es un modelo generativo ni un detector de objetos.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica a clasificación), pero los sesgos del dataset ImageNet-1k (desequilibrio de clases, sesgos culturales y geográficos) se heredan.
- La licencia Apache-2.0 permite uso comercial, pero la card advierte que es un paquete de investigación y recomienda revisar las condiciones antes de cualquier otro uso.
- El backend `kernels` tiene mayor tiempo de carga (2,35-3,74 s) que el original (0,39-0,99 s), lo que penaliza despliegues con arranques frecuentes.
- La compilación con `torch.compile` (15,5-21,8 s) y la construcción de TensorRT (53,8-71,1 s) añaden latencia de preparación significativa.
- Los benchmarks se realizaron en una única GPU (RTX 5060 Ti, sm_120) y con versiones concretas de torch (2.14.1+cu130) y fastforks (7ba7307f); el rendimiento puede variar en otro hardware.
- No hay información sobre robustez ante imágenes fuera de distribución, adversarias o de dominios distintos a ImageNet.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/davit
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (timm): https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Pesos davit_base: https://huggingface.co/timm/davit_base.msft_in1k
- Pesos davit_small: https://huggingface.co/timm/davit_small.msft_in1k
- Pesos davit_tiny: https://huggingface.co/timm/davit_tiny.msft_in1k
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card de referencia de licencia (davit_tiny): https://huggingface.co/timm/davit_tiny.msft_in1k/blob/982f32c73d98f9966df4a7178b32b820bed3c1b1/README.md
- Paper original de DaViT (Ding et al. 2022): no disponible en la información proporcionada.
