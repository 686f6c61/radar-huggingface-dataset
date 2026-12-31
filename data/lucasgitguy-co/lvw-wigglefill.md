# Lucasgitguy-co/LvW-WiggleFill

## Resumen

LvW-WiggleFill es una red neuronal pequena (0,74 millones de pesos, 3 MB) desarrollada por Lucasgitguy-co que corrige las tiras pintadas detras de los bordes de profundidad cuando se convierte una foto en un wigglegram (imagen animada con efecto de paralaje). El modelo no rellena huecos por si mismo: la aplicacion Flashnack pinta primero la tira con el color y grano del fondo, y la red modifica esa pintura. Fuera de la tira no cambia nada.

Se distribuye como modelo ONNX (`fill.onnx`) con pipeline `image-to-image`, pensado para ejecutarse en el navegador dentro de Flashnack en las exportaciones. Su relevancia es acotada: es una herramienta de mejora incremental (ganancia pequena en LPIPS) para un caso de uso muy especifico de sintesis de vistas novedosas, no un modelo generalista.

Se entrena desde cero sobre 756 fotos de dominio publico o CC0 del dataset PD12M, con una arquitectura no detallada en la informacion disponible, entrada de 6 canales y salida de 3 canales en sRGB. La licencia es GPL-3.0, igual que Flashnack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional no detallada en la informacion disponible (0,74 millones de pesos) |
| Parametros totales | 0,74 millones (aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX float32 |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`fill.onnx`); tambien `fill.pt` (PyTorch) en el repositorio |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red. Se sabe que es una red pequena de 0,74 millones de pesos y 3 MB, con entrada `x` de forma `[1, 6, H, W]` en float32 (H y W multiplos de 8) y salida `y` de forma `[1, 3, H, W]` en sRGB. Los 6 canales de entrada son: 0-2 imagen pintada en sRGB (0 a 1); canal 3 mascara de la tira (1 donde esta la tira); canal 4 mascara del objeto frontal y pixeles adyacentes al borde (1, ignorados); canal 5 profundidad de la capa de fondo (0 lejos, 1 cerca). El modelo debe ejecutarse al tamano original de la foto; a media resolucion se pierde casi toda la ganancia.

El entrenamiento se realizo desde cero en un M4 MacBook Air, durante 8.000 pasos con 8 recortes de 192 px por paso (unos 50 minutos). Se usaron 756 fotos de dominio publico o CC0 del dataset PD12M (licencia CDLA-Permissive-2.0), listadas en `training/sources.jsonl`. Cada muestra superpone un objeto frontal de una foto sobre otra foto, de modo que la tira oculta tiene una respuesta verdadera. Se variaron la exposicion y el color, hasta casi negro. La funcion de perdida es L1 mas LPIPS con VGG; la evaluacion usa LPIPS con AlexNet. El script `make.mjs` genera las muestras y requiere una copia de Flashnack al lado; `fill.pt` contiene los pesos PyTorch para `net.py`. No se mencionan RLHF ni DPO (no aplica a un modelo de imagen).

## Capacidades

- Correccion de la tira pintada detras de bordes de profundidad en la generacion de wigglegrams.
- Continuacion de colores y texturas simples; no inventa objetos.
- Entrada multimodal por canales: imagen pintada, mascara de tira, mascara de objeto frontal y mapa de profundidad del fondo.
- Salida de imagen corregida en sRGB al tamano original.
- Ejecucion en navegador mediante ONNX dentro de Flashnack (solo en exportaciones).
- No realiza relleno de huecos por si mismo; depende de la pintura previa de Flashnack.
- No difiere de la pintura original fuera de la tira.

## Casos de uso

- Generacion de wigglegrams en el navegador: integrado en Flashnack, el modelo refina la tira de fondo pintada tras el objeto frontal para reducir artefactos visibles en el paralaje al mover la camara virtual.
- Exportaciones de Flashnack: al exportar una animacion, el modelo mejora las zonas ocultas que quedan al descubierto al desplazarse la vista, con una ganancia medida de -0,0107 en LPIPS en zonas no cubiertas.
- Aplicaciones de sintesis de vistas novedosas: como paso de postprocesado de un pipeline que ya separa capas con `splitLayers`, pinta con `paintPlate` y genera la entrada con `fillInput`.
- Procesado por lotes de fotos propias: con `fill.pt` y `net.py` se puede ejecutar en local sobre imagenes de 960-1280 px donde la ganancia es medible.
- Prototipado de investigacion en inpainting restringido a bordes: sirve como red ligera de referencia (0,74 M de pesos, 3 MB) para comparar con modelos como LaMa.
- Mejora de tiras en contenido estatico exportado: al no depender de GPU dedicada, puede embeberse en flujos web o de escritorio sin infraestructura de inferencia compleja.

## Benchmarks y rendimiento

Evaluacion sobre 29 escenas renderizadas de 12 mapas del Stereo Dataset (CC BY 4.0), prediciendo la imagen de una camara vecina a 960 px, con la escala de profundidad ajustada a la verdadera:

| Pintura tras los bordes | LPIPS, total | LPIPS, no cubierto | PSNR, total | PSNR, no cubierto |
|---|---|---|---|---|
| Pintura de Flashnack sola | 0,0860 | 0,1971 | 26,30 | 18,32 |
| LaMa a 512 px | 0,0842 | 0,1908 | 26,16 | 17,88 |
| Pintura de Flashnack + esta red | 0,0833 | 0,1864 | 26,32 | 18,37 |

Otros resultados indicados:

- Diferencia frente a la pintura sola en zonas no cubiertas: -0,0107 (intervalo bootstrap al 95 %: -0,0155 a -0,0064).
- A 1280 px: -0,0087 (de 0,2333 a 0,2246) en zonas no cubiertas.
- En 240 recortes reservados hechos con fotos reales: LPIPS de 0,1777 a 0,1631.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo, dado que el modelo pesa 3 MB en ONNX float32; cabe en memoria de casi cualquier dispositivo.
- GPU recomendadas: no se requiere GPU dedicada; el entrenamiento se hizo en un M4 MacBook Air y la inferencia corre en navegador.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: ONNX Runtime en navegador (via Flashnack) o en servidor; PyTorch con `fill.pt` y `net.py` en local.
- Latencia y throughput: no disponibles. El entrenamiento completo (8.000 pasos, 8 recortes de 192 px) tardo unos 50 minutos en un M4 MacBook Air.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento (LPIPS no cubierto, 960 px) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-WiggleFill | 0,74 M | Ejecucion al tamano original (evaluado a 960 y 1280 px) | 0,1864 | GPL-3.0 | ONNX, en el repositorio |
| LaMa | No disponible | Evaluado a 512 px | 0,1908 | No disponible en la informacion | Referencia externa |
| Pintura de Flashnack (sin red) | No aplica | 960 px | 0,1971 | GPL-3.0 (Flashnack) | Integrado en Flashnack |

La comparativa se limita a los datos publicados en la model card; no hay informacion sobre otros modelos ligeros de novel-view synthesis o inpainting de bordes.

## Limitaciones y advertencias

- La ganancia es pequena: en dos fotos ordinarias revisadas visualmente no se aprecio diferencia.
- Las 29 escenas de evaluacion ya se usaron para puntuar una primera version que fallo (0,2096 en zonas no cubiertas) por pintar un brillo palido en imagenes oscuras y de colores fuertes; las correcciones se eligieron con 36 escenas adicionales, pero las 29 no eran completamente ineditas para esta version.
- No se evaluo a 1600-2160 px, los tamanos habituales de la aplicacion.
- Solo continua colores y texturas simples; no inventa objetos.
- A media resolucion se pierde casi toda la ganancia; debe ejecutarse al tamano original de la foto.
- Requiere H y W multiplos de 8 en la entrada ONNX.
- No funciona de forma autonoma: necesita la pintura previa de Flashnack y las mascaras de tira, objeto frontal y profundidad.
- Licencia GPL-3.0: cualquier uso o distribucion vinculada obliga a las condiciones de copyleft de GPL, igual que Flashnack.
- No se han documentado sesgos; la ausencia de datos sobre el modelo no permite descartarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-WiggleFill
- Flashnack (repositorio): https://github.com/Gitguy268/flashnack
- Dataset PD12M: https://huggingface.co/datasets/Spawning/PD12M
- Stereo Dataset: https://huggingface.co/datasets/stereo-dataset/stereo-dataset
