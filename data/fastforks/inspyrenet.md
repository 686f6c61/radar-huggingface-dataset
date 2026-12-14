# fastforks/inspyrenet

## Resumen

InSPyReNet es un modelo de segmentación de objetos salientes y matting (extracción de alfa) presentado por Kim et al. en ACCV 2022. El repositorio `fastforks/inspyrenet` no aloja pesos propios: es una model card de integración que distribuye y verifica los checkpoints originales del proyecto `transparent-background` para su uso dentro del ecosistema fastforks y de los nodos de ComfyUI. El modelo resuelve la separación de primer plano y fondo en imágenes RGB arbitrarias, devolviendo una máscara alfa de un solo canal.

La arquitectura combina un codificador Swin-B preentrenado en ImageNet-22k, módulos de atención piramidal de contexto (pyramid attention context) y una atención de contexto invariante a escala que reconstruye el mapa de saliencia a partir de un mapa grueso más residuos laplacianos. Se ofrecen dos variantes: `inspyrenet` (base, resolución de trabajo 1024 x 1024) e `inspyrenet-fast` (384 x 384), ambas entrenadas sobre el conjunto Plus Ultra de los autores.

Su relevancia actual radica en que es una de las implementaciones de referencia para eliminación de fondo de alta calidad en pipelines de generación de imagen, con licencia MIT tanto en código como en pesos, y con backends optimizados (`portable` y `kernels`) que reducen el tiempo de inferencia hasta 2,3x y 4,5x respecto al código original en una RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido CNN: codificador Swin-B con pyramid attention context y scale-invariant context attention, reconstrucción con residuos laplacianos |
| Parametros totales | no disponible (backbone Swin-B; el número exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp16 y fp32 en los backends portable y kernels; TensorRT en fp16; no se documentan GGUF ni INT8 |
| Idiomas soportados | no aplica (procesamiento de imagen, sin componente textual) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | checkpoints `.pth` de PyTorch (`ckpt_base.pth`, `ckpt_fast.pth`), descargados desde los releases del autor original |

## Arquitectura y entrenamiento

InSPyReNet parte de un codificador Swin-B inicializado con pesos de ImageNet-22k y ajustado en ImageNet-1k. Sobre él se aplican módulos de atención piramidal de contexto y una atención de contexto invariante a escala que reconstruye el mapa de saliencia final combinando un mapa grueso con residuos laplacianos, lo que permite preservar bordes finos en el matting. La salida es una máscara alfa `[H, W]` en el rango [0, 1] al tamaño de entrada.

El entrenamiento utiliza el conjunto Plus Ultra de los autores, compuesto por DUTS (TR/TE), HRSOD (TR/TE), UHRSD (TR/TE), DIS5K (DIS-TR, DIS-VD y DIS-TE1-4), DUT-OMRON, ECSSD, HKU-IS, PASCAL-S, DAVIS-S, FSS-1000 y MSRA-10K. La model card advierte que los conjuntos de test están incluidos en el entrenamiento, por lo que las métricas sobre ellos no son estrictamente held-out. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación, algo esperable en un modelo de visión.

## Capacidades

- Segmentación de objetos salientes y eliminación de fondo: genera una máscara alfa binaria o suave a partir de una imagen RGB.
- Matting de alta resolución: probado hasta 3000x4000 píxeles en fp16 con 2,0 GiB de pico en la variante base y 0,9 GiB en la rápida.
- Entrada de tamaño flexible: cualquier H x W mayor o igual a 32, con padding automático a múltiplo de 32.
- Soporte de trimap en los modelos guiados por trimap (fondo / desconocido / primer plano), según la descripción de la tarea.
- Dos variantes con distinto compromiso velocidad/calidad: base (1024 x 1024) y fast (384 x 384).
- Backends de ejecución `portable` y `kernels`, con soporte de `torch.compile` y TensorRT.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo thinking: es un modelo puramente visual.

## Casos de uso

- Eliminación de fondo en pipelines de generación de imagen: integrado en ComfyUI mediante los nodos de InSPyReNet para recortar sujetos antes de componer escenas o aplicar estilos; la variante fast a 384 x 384 permite previsualizaciones rápidas.
- Preparación de assets para comercio electrónico: generación de imágenes de producto con fondo transparente a resolución completa (hasta 3000x4000) usando la variante base, con MAE de 0,0129 sobre DIS-VD.
- Rotoscopia y postproducción de vídeo: aplicación fotograma a fotograma con la variante fast, que procesa 1080x1920 en 15,8 ms con el backend kernels en una RTX 5060 Ti, lo que permite tasas cercanas a tiempo real en GPUs consumer.
- Segmentación para datasets de visión artificial: generación automática de máscaras de primer plano para anotación o aumento de datos, aprovechando la salida alfa continua.
- Composición en tiempo real en aplicaciones de videollamada o streaming: la variante fast con TensorRT alcanza 6,99 ms por fotograma a 1080x1920, adecuada para fondos virtuales en directo.
- Extracción de sujetos para impresión y diseño gráfico: la variante base preserva bordes finos (pelo, transparencias) gracias a la reconstrucción con residuos laplacianos, útil para material de impresión de alta resolución.
- Preprocesado en pipelines de difusión: integración como nodo previo o posterior para enmascarar regiones y aplicar inpainting selectivo con control preciso del alfa.

## Benchmarks y rendimiento

Precisión sobre DIS5K validation (DIS-VD, cada segunda imagen, 235 imágenes), MAE / max F-beta con beta^2 = 0,3 sobre 256 umbrales:

| Variante | original fp32 | portable | portable fp32 | kernels |
|---|---|---|---|---|
| `inspyrenet` | 0,0129 / 0,9699 | 0,0129 / 0,9699 | 0,0129 / 0,9699 | 0,0129 / 0,9699 |
| `inspyrenet-fast` | 0,0420 / 0,8952 | 0,0420 / 0,8952 | 0,0420 / 0,8952 | 0,0420 / 0,8953 |

Latencia y memoria en matting sintético a 1080x1920 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original | Tiempo portable | Tiempo kernels | Aceleración kernels vs original | Pico memoria portable (MiB) |
|---|---|---|---|---|---|
| `inspyrenet` | 241 ms | 107 ms | 107 ms | 2,3x | 1153 / 1468 |
| `inspyrenet-fast` | 71,1 ms | 45,4 ms | 15,8 ms | 4,5x | 363 / 448 |

Con `torch.compile` y TensorRT: `inspyrenet` baja a 85,8 ms (compile) y 51,1 ms (TensorRT fp16); `inspyrenet-fast` a 17,7 ms y 6,99 ms respectivamente. La compilación en frío supone unos 70-77 s y la construcción de ONNX más engine de TensorRT entre 133 y 138 s.

## Requisitos de hardware

- VRAM estimada: la variante base consume 1153 MiB de pico asignado a 1080x1920 en fp16 (1468 MiB reservados); la variante fast, 363 MiB (448 MiB reservados). A 3000x4000, la base alcanza 2,0 GiB asignados y la fast 0,9 GiB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las resoluciones habituales; los benchmarks se realizaron en una RTX 5060 Ti 16 GB. Para lotes grandes o resoluciones extremas, A100 o H100 aportan margen adicional.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o RTX 5060 Ti, incluso a resoluciones de 3000x4000 con la variante fast.
- Opciones de despliegue: backends `portable` y `kernels` de fastforks, exportación a ONNX y TensorRT, integración en ComfyUI mediante los nodos de InSPyReNet y uso directo con PyTorch.
- Latencia y throughput: 107 ms por imagen 1080x1920 con la base y 15,8 ms con la fast usando el backend kernels; con TensorRT, 51,1 ms y 6,99 ms respectivamente. El arranque del modelo baja de 6,68 s (original) a 0,78 s (portable) en la variante base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InSPyReNet (este repo) | Swin-B (no disponible el total) | Imagen de cualquier tamaño >= 32, múltiplo de 32 | MAE 0,0129 / F-beta 0,9699 en DIS-VD (base) | MIT | Pesos en releases de transparent-background, card en HF |
| BiRefNet | no disponible en la información | no disponible en la información | Protocolo de evaluación de referencia citado por la card; cifras no disponibles | no disponible en la información | no disponible en la información |
| transparent-background (original) | Swin-B | Igual que InSPyReNet | Mismas métricas; 241 ms vs 107 ms con portable | MIT | GitHub y releases del autor |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de matting como MODNet o U2-Net.

## Limitaciones y advertencias

- Los conjuntos de test de DUTS, HRSOD, UHRSD, DIS5K, DUT-OMRON, ECSSD, HKU-IS, PASCAL-S, DAVIS-S, FSS-1000 y MSRA-10K están incluidos en el entrenamiento, por lo que las métricas sobre ellos no son held-out y pueden sobreestimar la generalización.
- La variante fast presenta una precisión notablemente inferior a la base (MAE 0,0420 frente a 0,0129 en DIS-VD); no es adecuada para aplicaciones que requieran bordes muy finos.
- El repositorio no contiene pesos: depende de la descarga desde los releases de GitHub del autor original, con verificación por SHA-256. Un cambio o retirada de esos enlaces rompería la reproducibilidad.
- La model card califica el modelo como de "tier experimental" y advierte de que el paquete original es de uso de investigación; aunque la licencia declarada es MIT, conviene revisar los ficheros de licencia antes de un uso comercial.
- Riesgo de alucinación de máscaras en escenas con fondos complejos, objetos translúcidos o sujetos poco contrastados; no se documentan sesgos específicos por demografía o tipo de imagen.
- No procesa texto ni audio, por lo que no aplican limitaciones de idioma, pero tampoco puede combinarse con instrucciones en lenguaje natural sin un orquestador externo.
- El rendimiento medido corresponde a una única GPU (RTX 5060 Ti, sm_120, torch 2.14.1+cu130); los tiempos pueden variar en otras arquitecturas.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/inspyrenet
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original transparent-background: https://github.com/plemeri/transparent-background (commit f0fa91701a98)
- Repositorio original InSPyReNet: https://github.com/plemeri/InSPyReNet
- Documentación del model zoo original: https://github.com/plemeri/InSPyReNet/blob/692ad8a5774cf95ef615a730d5070aad18f6b160/docs/model_zoo.md
- Pesos base: https://github.com/plemeri/transparent-background/releases/download/1.2.12/ckpt_base.pth
- Pesos fast: https://github.com/plemeri/transparent-background/releases/download/1.2.12/ckpt_fast.pth
- Release 1.2.12: https://github.com/plemeri/transparent-background/releases/tag/1.2.12
- Licencia original: https://github.com/plemeri/transparent-background/blob/f0fa91701a98cfc8e955c554e84522f365ec6da3/LICENSE
- Benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml con hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matting/models/inspyrenet/card.toml
