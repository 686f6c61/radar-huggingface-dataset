# fastforks/mobile-sam

## Resumen

MobileSAM es un modelo de segmentación de imágenes con prompts (promptable segmentation) desarrollado originalmente por Zhang et al. en la Universidad de Kyung Hee. Sustituye el codificador de imagen ViT-H de SAM (Segment Anything Model) por un TinyViT de aproximadamente 5 millones de parámetros, destilado del ViT-H original, manteniendo intactos el codificador de prompts y el decodificador de máscaras de SAM. El resultado es un modelo mucho más ligero que conserva la interfaz de SAM: acepta puntos, cajas o prompts de texto y devuelve máscaras con puntuaciones de calidad.

Esta ficha corresponde al repositorio `fastforks/mobile-sam`, que no aloja pesos: es una model card que documenta cómo descargar los pesos de los autores y verificarlos mediante SHA-256. El paquete `fastforks` proporciona implementaciones portables y optimizadas (backend `kernels`, torch.compile, TensorRT) para ejecutar el modelo con latencia reducida.

Es relevante para desarrolladores que necesitan segmentación interactiva de imágenes en hardware modesto (GPU de consumo), donde SAM completo resulta demasiado pesado. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT (codificador de imagen) + codificador de prompts y decodificador de máscaras de SAM |
| Parametros totales | codificador de imagen TinyViT de ~5 M; total no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen redimensionada a 1024x1024) |
| Tipos de cuantizacion | fp32 y fp16 documentados; otras cuantizaciones no disponibles |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes) |
| Licencia | Apache-2.0 (código Apache-2.0 AND MIT; pesos Apache-2.0) |
| Formato de pesos | `.pt` (PyTorch), descargados de los enlaces de los autores |

## Arquitectura y entrenamiento

MobileSAM reemplaza el codificador de imagen ViT-H de SAM por un TinyViT-5M compuesto por una etapa MBConv seguida de atención por ventanas con convoluciones depthwise. El codificador de imagen se destila del ViT-H de SAM sobre aproximadamente el 1 % de SA-1B (unas 100 000 imágenes). El codificador de prompts y el decodificador de máscaras son los originales de SAM, entrenados sobre SA-1B completo (11 millones de imágenes con licencia y 1100 millones de máscaras generadas automáticamente).

La entrada admite cualquier tamaño H x W >= 1, redimensionándose internamente a 1024x1024 (tamaño de exportación por defecto). El modelo produce `pred_masks` e `iou_scores`. El paquete `fastforks` ofrece dos backends (`portable` y `kernels`) y permite compilación con torch.compile y TensorRT. La paridad con el código original se verifica con una diferencia máxima de 0,0013 en CPU float32.

## Capacidades

- Segmentación de imágenes con prompts: acepta puntos, cajas y prompts de texto, devolviendo máscaras con puntuaciones de calidad.
- Generación de máscaras (pipeline `mask-generation`).
- Salida de múltiples máscaras por prompt (se evalúa la mejor de tres).
- Ejecución en GPU de consumo gracias al reducido tamaño del codificador.
- Backends `portable` y `kernels`, con soporte de fp16, torch.compile y TensorRT.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico ni tool calling.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic en un punto y el modelo devuelve la máscara del objeto, con latencias de 7-10 ms por prompt en GPU de consumo.
- Anotación semiautomática de datasets: generar máscaras preliminares a partir de puntos interiores para acelerar el etiquetado humano, con una mIoU de referencia de ~51 % en COCO val2017.
- Recorte y eliminación de fondo en aplicaciones móviles o de escritorio: el reducido consumo de memoria (171 MiB en portable) permite integrarlo en dispositivos con recursos limitados.
- Preprocesado en pipelines de visión por computador: aislar regiones de interés antes de tareas de clasificación o detección posteriores.
- Segmentación asistida en imágenes médicas o de satélite (con validación adicional), usando cajas o puntos como prompts.
- Prototipado rápido en investigación: sustituir SAM completo por MobileSAM cuando la latencia o la VRAM sean restrictivas, manteniendo la misma interfaz de prompts.

## Benchmarks y rendimiento

Rendimiento en segmentación con prompts (sintético, 1024x1024, RTX 5060 Ti 16 GB):

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| mobile-sam | 30,3 | 23,5 | 10,5 | 7,22 | 3,3x | 171 / 190 |

Precisión en COCO val2017 (mIoU %, mejor de 3 / máscara única):

| Variante | Original fp32 | Original fp16 | Portable | Kernels |
|---|---|---|---|---|
| mobile-sam | 51,53 / 49,90 | 51,48 / 49,91 | 51,53 / 49,91 | 51,53 / 49,91 |

Con un único punto, portable alcanza 59,13 / 51,47 de mIoU. Con torch.compile el tiempo baja a 6,22 ms y con TensorRT (solo codificador de imagen, fp16) a 4,99 ms.

## Requisitos de hardware

- VRAM estimada: ~171 MiB en backend portable (fp16) para entrada 1024x1024; probado hasta 1080x1920 con 0,2 GiB de pico.
- GPU recomendadas: cualquier GPU con soporte CUDA; probado en RTX 5060 Ti 16 GB (sm_120).
- Cabe holgadamente en GPU de consumo, incluidas gamas medias y bajas con suficiente memoria.
- Opciones de despliegue: paquete `fastforks` (backends portable y kernels), torch.compile, TensorRT (exportación ONNX + engine).
- Latencia: 7-10 ms por prompt en GPU de consumo; carga del modelo de 0,21-0,82 s según backend; primera llamada de 0,31-1,01 s.

## Comparativa con modelos similares

| Modelo | Parámetros (codificador) | Contexto/entrada | mIoU COCO (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileSAM | TinyViT ~5 M | imagen 1024x1024 | ~51,5 (mejor de 3) | Apache-2.0 | pesos en repo de autores |
| SAM (ViT-H) | ViT-H (~632 M) | imagen 1024x1024 | superior a MobileSAM (no disponible en esta ficha) | Apache-2.0 | pesos públicos |
| SAM (ViT-B) | ViT-B (~91 M) | imagen 1024x1024 | no disponible | Apache-2.0 | pesos públicos |

Los datos de SAM ViT-H y ViT-B no se detallan en la información proporcionada; la comparación cuantitativa de precisión frente a ellos no está disponible en esta ficha.

## Limitaciones y advertencias

- Es un modelo de segmentación, no de lenguaje: no soporta generación de texto ni razonamiento.
- La precisión es inferior a la de SAM completo con ViT-H; la mIoU ronda el 51 % en COCO val2017 con el protocolo descrito.
- El repositorio no aloja pesos: depende de enlaces externos y de la verificación SHA-256.
- El dataset SA-1B está bajo licencia de investigación; conviene revisar los términos antes de usos distintos.
- El código original se distribuye como paquete de uso de investigación (Apache-2.0 AND MIT); verificar las cadenas de licencia antes de producción.
- Riesgo de máscaras imprecisas en objetos pequeños, oclusiones o imágenes de baja calidad.
- No se documentan sesgos específicos ni cobertura multilingüe (no aplica).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/mobile-sam
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original de MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Pesos: https://github.com/ChaoningZhang/MobileSAM/raw/f706ad9c4eb7f219c00d9050e46328518ffb65d2/weights/mobile_sam.pt
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia TinyViT: https://github.com/microsoft/Cream/blob/4a13c4091e78f9abd2160e7e01c02e48c1cf8fb9/LICENSE
