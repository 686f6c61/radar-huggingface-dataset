# fastforks/inspyrenet

## Resumen

InSPyReNet (Inverse Saliency Pyramid Reconstruction Network) es un modelo de segmentación de objetos salientes y matting de imagen desarrollado originalmente por Kim et al. (ACCV 2022). La variante aquí descrita es un empaquetado de terceros publicado por el usuario `fastforks` en Hugging Face, que no aloja los pesos sino que los descarga desde los enlaces oficiales del autor original (`plemeri/transparent-background`) y verifica su integridad mediante SHA-256. El repositorio actúa únicamente como model card y metadatos de integración.

El modelo resuelve el problema de la eliminación de fondo y la generación de máscaras alfa (matting) a partir de una única imagen RGB, produciendo una máscara `[H, W]` en el rango [0, 1] donde 1 indica primer plano. Se ofrecen dos variantes: `inspyrenet` (base, entrenada a 1024 x 1024) e `inspyrenet-fast` (384 x 384), ambas con pesos bajo licencia MIT y uso comercial permitido.

Su relevancia práctica radica en la integración con el ecosistema ComfyUI (nodos de InSPyReNet de `transparent-background`) y en las optimizaciones de rendimiento documentadas por el empaquetador: backends `portable` y `kernels` con aceleraciones de hasta 13,2x frente al código original, además de soporte para `torch.compile` y TensorRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin-B encoder con pyramid attention context modules y scale-invariant context attention (reconstrucción de mapa de saliencia desde mapa grueso + residuos laplacianos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen H x W >= 32, rellena a múltiplo de 32) |
| Tipos de cuantizacion | fp16 y fp32 (según documentación de precisión del empaquetador); no se documentan cuantizaciones de menor precisión |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | `.pth` (checkpoints PyTorch originales de `transparent-background`); no se alojan en este repositorio |

## Arquitectura y entrenamiento

InSPyReNet emplea un backbone Swin-B preentrenado en ImageNet-22k y ajustado a 1k, combinado con módulos de atención piramidal de contexto y una estrategia de reconstrucción inversa de la pirámide de saliencia: el modelo predice primero un mapa de saliencia grueso y lo refina mediante residuos laplacianos a escalas crecientes. Esta formulación permite obtener máscaras de alta resolución con un coste computacional menor que un decoder denso equivalente.

El entrenamiento se realizó sobre el conjunto "Plus Ultra" del autor original, que incluye DUTS-TR/TE, HRSOD-TR/TE, UHRSD-TR/TE, DIS-TR/VD/TE1-4, DUT-OMRON, ECSSD, HKU-IS, PASCAL-S, DAVIS-S, FSS-1000 y MSRA-10K. La model card advierte explícitamente de que todos los conjuntos de test están incluidos en el entrenamiento, por lo que las métricas publicadas sobre esos datasets no son estrictamente held-out. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

## Capacidades

- Segmentación de objetos salientes (salient object detection) y segmentación dicotómica de imagen.
- Matting de imagen: generación de máscara alfa `[H, W]` en [0, 1] a partir de una imagen RGB.
- Eliminación de fondo (background removal) en imágenes de resolución arbitraria (H x W >= 32, rellena a múltiplo de 32).
- Soporte de entrada con trimap en los modelos guiados por trimap (background / unknown / foreground).
- Procesamiento de imágenes de alta resolución: probado hasta 3000 x 4000 píxeles (12 MP) en GPU de 16 GB.
- Dos variantes de compromiso calidad/velocidad: `inspyrenet` (base, 1024 x 1024) e `inspyrenet-fast` (384 x 384).
- Backends de ejecución `portable` y `kernels`, con soporte de `torch.compile` y TensorRT.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo (no aplican a un modelo de visión).

## Casos de uso

- Eliminación de fondo en producción para e-commerce: el modelo genera una máscara alfa limpia a partir de una foto de producto en resolución completa (hasta 12 MP), permitiendo componer el producto sobre fondos neutros o transparentes sin intervención manual.
- Integración en pipelines de ComfyUI: los nodos de InSPyReNet de `transparent-background` permiten insertar el matting como paso intermedio en flujos de generación de imagen, por ejemplo para recomponer sujetos generados sobre nuevos fondos.
- Procesado por lotes de vídeo o secuencias de imágenes: con `inspyrenet-fast` y el backend `kernels` (5,38 ms por frame a 1080x1920 en RTX 5060 Ti), es viable procesar vídeo a 30 fps o más en tiempo real para rotoscopia o chroma key asistido.
- Edición fotográfica automatizada: generación de máscaras alfa para recortes de retrato o sujeto, utilizables como entrada en herramientas de retoque, cambio de fondo o composición.
- Segmentación dicotómica en datasets de investigación: el modelo está entrenado específicamente sobre DIS5K (dichotomous image segmentation), por lo que es adecuado para experimentos de segmentación de alta precisión en dominios con objetos complejos.
- Preprocesado para modelos generativos: usar la máscara alfa como condicionamiento (inpainting, control de composición) en pipelines de difusión, aprovechando la resolución nativa de la máscara.
- Automatización de catalogación de imágenes: extracción de sujeto para clasificación posterior o generación de miniaturas sobre fondo uniforme en sistemas de gestión de activos digitales.

## Benchmarks y rendimiento

La model card incluye datos de velocidad y memoria medidos en una RTX 5060 Ti 16 GB (sm_120) con entrada sintética de 1080x1920:

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|
| `inspyrenet` | 241 | 107 | 33,6 | 7,2x | 1041 / 1190 |
| `inspyrenet-fast` | 71,1 | 15,5 | 5,38 | 13,2x | 361 / 414 |

| Modelo | Carga portable (s) | Primera llamada portable (s) | Carga kernels (s) | Primera llamada kernels (s) |
|---|---|---|---|---|
| `inspyrenet` | 0,60 | 0,42 | 0,64 | 0,26 |
| `inspyrenet-fast` | 0,61 | 0,58 | 0,64 | 0,45 |

| Modelo | Entrada | Portable | torch.compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|---|
| `inspyrenet` | 1080x1920 | 107 ms | 85,8 ms | 51,1 ms | 33,6 ms |
| `inspyrenet-fast` | 1080x1920 | 15,5 ms | 17,7 ms | 6,99 ms | 5,38 ms |

En cuanto a precisión, la model card incluye una tabla de MAE y max F-beta sobre DIS-VD (DIS5K validation), pero el contenido de la tabla está truncado en la información disponible, por lo que no se pueden reproducir los valores numéricos. La card advierte además de que los conjuntos de test están incluidos en el entrenamiento, por lo que esas métricas no son estrictamente held-out.

## Requisitos de hardware

- VRAM estimada: `inspyrenet` en 1080x1920 requiere aproximadamente 1,0-1,2 GiB en backend `kernels` (1,1-1,5 GiB en `portable`); `inspyrenet-fast` requiere aproximadamente 0,36-0,42 GiB en `kernels` (0,4-0,5 GiB en `portable`).
- Resolución máxima probada: 3000x4000 (12 MP) con 2,0 GiB pico en `inspyrenet` y 0,9 GiB en `inspyrenet-fast` (backend portable, fp16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para resoluciones estándar; los benchmarks se realizaron en una RTX 5060 Ti 16 GB. No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con >= 4 GB, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: backends `portable` y `kernels` del paquete `fastforks`; soporte de `torch.compile` y exportación a ONNX + TensorRT; integración con ComfyUI mediante `transparent-background`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 5,38 ms por imagen 1080x1920 con `inspyrenet-fast` + `kernels` (aproximadamente 185 imágenes por segundo); 33,6 ms con `inspyrenet` base + `kernels` (aproximadamente 30 imágenes por segundo). Preparación de TensorRT: 133-138 s de build inicial.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución nativa | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| InSPyReNet (este repo) | Salient object detection / matting | 1024x1024 (base), 384x384 (fast) | MIT | Pesos en `transparent-background` (GitHub releases) | Empaquetado por fastforks; backends portable y kernels |
| BiRefNet | Segmentación dicotómica de alta resolución | no disponible en la información | no disponible | no disponible | Referenciado en la card como protocolo de evaluación (max F-beta, beta^2=0,3) |
| `transparent-background` original | Matting / background removal | 1024x1024 | MIT | GitHub `plemeri/transparent-background` | Código original del que este repo es un envoltorio |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a alternativas concretas en la información proporcionada; la comparativa se limita a señalar la relación con el código original y la referencia metodológica a BiRefNet en la evaluación.

## Limitaciones y advertencias

- Los conjuntos de test (DUTS-TE, HRSOD-TE, UHRSD-TE, DIS-TE1-4, DUT-OMRON, ECSSD, HKU-IS, PASCAL-S, DAVIS-S, FSS-1000, MSRA-10K) están incluidos en el entrenamiento, por lo que las métricas publicadas sobre ellos no son held-out y pueden sobreestimar el rendimiento real.
- Este repositorio no aloja pesos: depende de enlaces externos de GitHub para descargarlos. Si esos enlaces cambian o desaparecen, el modelo deja de ser reproducible.
- La licencia MIT del código no garantiza automáticamente que el uso de los pesos originales esté exento de restricciones adicionales; la card indica "research-use package" y recomienda revisar las cadenas de licencia antes de otros usos.
- El modelo está entrenado para segmentación de objetos salientes y matting; no es un modelo de segmentación semántica general ni de instancias múltiples.
- No se documentan sesgos específicos, pero al ser un modelo de visión entrenado sobre datasets de saliencia, puede fallar en escenas con múltiples objetos ambiguos o fondos complejos.
- El contenido de la tabla de precisión (MAE / max F-beta) está truncado en la información disponible, impidiendo verificar el rendimiento cuantitativo en DIS-VD.
- La preparación de TensorRT requiere entre 133 y 138 s de build inicial, lo que puede no ser adecuado para despliegues efímeros.
- No se documenta soporte de trimap en las variantes listadas (solo se menciona que "los modelos guiados por trimap" lo soportan, sin especificar cuáles).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/inspyrenet
- Código del empaquetador fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original transparent-background: https://github.com/plemeri/transparent-background (commit `f0fa91701a98`)
- Pesos `ckpt_base.pth`: https://github.com/plemeri/transparent-background/releases/download/1.2.12/ckpt_base.pth
- Pesos `ckpt_fast.pth`: https://github.com/plemeri/transparent-background/releases/download/1.2.12/ckpt_fast.pth
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia original: https://github.com/plemeri/transparent-background/blob/f0fa91701a98cfc8e955c554e84522f365ec6da3/LICENSE
- Model zoo de InSPyReNet: https://github.com/plemeri/InSPyReNet/blob/692ad8a5774cf95ef615a730d5070aad18f6b160/docs/model_zoo.md
- Release 1.2.12: https://github.com/plemeri/transparent-background/releases/tag/1.2.12
