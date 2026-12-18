# ERISLab/TGDA

## Resumen

TGDA (Teacher-Guided Data Augmentation) es una coleccion de 63 checkpoints de modelos de vision por computador para reconocimiento de imagenes de grano fino (fine-grained image recognition), desarrollada por ERISLab y asociada al articulo *Fine-Grained Image Recognition from Scratch with Teacher-Guided Data Augmentation* (arXiv:2507.12157). El metodo entrena estudiantes desde cero (ResNet-18/34/50/101 y una familia propia denominada LRNet) que aprenden de un profesor de grano fino: un ResNet-101 entrenado con counterfactual attention learning (CAL), que ademas guia la aumentacion de datos de las entradas del estudiante.

El repositorio agrupa los checkpoints en tres carpetas segun el experimento: `sota_448` (tabla principal de estado del arte, 12 ficheros), `lrnet_128` (estudiantes de baja resolucion a 128 px destilados de un profesor de 448 px, 24 ficheros) y `ablations_128` (ablaciones sobre el tipo de aumentacion, 27 ficheros). Cada fichero es un `torch.save` con configuracion, pesos, precision y epoca, sin estado del optimizador.

Es relevante porque propone una alternativa a los modelos preentrenados masivos para clasificacion de grano fino: estudiantes pequenos entrenados desde cero que alcanzan precisiones competitivas en CUB-200-2011, Stanford Cars y FGVC Aircraft gracias a la guia del profesor, con modelos que caben en GPU de consumo y a resoluciones de 128 px en la variante LRNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet (18/34/50/101) y familia LRNet (14/18/26/50); estudiantes entrenados desde cero con destilacion de un ResNet-101 con CAL |
| Parametros totales | no disponible (depende del checkpoint; el profesor de referencia es un ResNet-101) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos en precision completa, `torch.save`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `torch.save` (dict con `config`, `model`, `accuracy`, `epoch`); requiere `fgir-zoo` y `timm==0.9.12` |

## Arquitectura y entrenamiento

Los modelos son redes convolucionales de la familia ResNet y una arquitectura propia, LRNet, en configuraciones de 14, 18, 26 y 50 capas. El entrenamiento es "from scratch": los estudiantes no parten de pesos preentrenados en ImageNet, sino que se entrenan desde inicializacion aleatoria supervisados por un profesor de grano fino, un ResNet-101 entrenado con counterfactual attention learning (CAL). El profesor no solo aporta la senal de destilacion, sino que guia la aumentacion de datos dependiente de la imagen (crop, mask, mix y combinaciones de las tres, incluyendo mezcla dentro de la misma clase en la ablacion 50135).

El pipeline emplea TrivialAugment, label smoothing y stochastic depth en la configuracion principal (`sota_448`). Se publican 63 checkpoints, uno por configuracion, correspondientes a la ultima epoca de una semilla de entrenamiento; el manifiesto `manifest.csv` detalla dataset, estudiante, profesor, serial, semilla, tamano de imagen, numero de clases, precision, SHA-256 y tamano de cada fichero. La resolucion de entrada es de 448 px en `sota_448` y de 128 px en `lrnet_128` y `ablations_128`, donde el estudiante de baja resolucion aprende de un profesor de 448 px.

## Capacidades

- Clasificacion de imagenes de grano fino en tres datasets: CUB-200-2011 (aves), Stanford Cars y FGVC Aircraft.
- Clasificacion con estudiantes pequenos (ResNet-18, LRNet-14) a resolucion de 128 px, adecuados para entornos con recursos limitados.
- Destilacion de conocimiento desde un profesor ResNet-101 con CAL hacia estudiantes de distinta profundidad.
- Aumentacion de datos guiada por el profesor (crop, mask, mix y mezcla intra-clase).
- Inferencia estandar con `torch.no_grad()` y salida de logits por clase; no incluye tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Clasificacion de especies de aves en aplicaciones de observacion ornitologica: los checkpoints de CUB-200-2011 (hasta 89,25 % top-1 con ResNet-101) permiten identificar 200 especies a partir de una fotografia, con variantes ligeras para dispositivos con poca memoria.
- Catalogacion de vehiculos en inventarios y tasaciones: los modelos entrenados en Stanford Cars alcanzan hasta 95,19 % top-1, utiles para identificar marca, modelo y ano en fotos de concesionarios o aseguradoras.
- Identificacion de aeronaves en plataformas de seguimiento de vuelos o archivos fotograficos: FGVC Aircraft con hasta 94,81 % top-1 permite clasificar variantes de modelos de avion.
- Despliegue en dispositivos de borde con LRNet a 128 px: los estudiantes de baja resolucion (LRNet-14 con 80,48 % en CUB, LRNet-50 con 84,12 %) reducen el coste computacional frente a modelos de 448 px y son adecuados para camaras con NPU o GPU integrada.
- Investigacion en destilacion y aumentacion de datos: los 63 checkpoints y el manifiesto con semillas y configuraciones permiten reproducir y comparar variantes de aumentacion (crop, mask, mix, mezcla intra-clase) en un entorno controlado.
- Linea base para nuevos datasets de grano fino: el codigo de `fgir-zoo` y las configuraciones almacenadas en cada checkpoint facilitan reentrenar estudiantes desde cero sobre dominios nuevos con un profesor CAL.
- Integracion en pipelines de vision clasica: al ser modelos PyTorch/timm, se pueden exportar y servir con TorchServe, ONNX Runtime o Triton para clasificacion por lotes en produccion.

## Benchmarks y rendimiento

Precision top-1 (%) en el split de test al final del entrenamiento, un valor por semilla (los agregados del articulo pueden diferir ligeramente).

`sota_448` (entrada 448 px, profesor ResNet-101):

| Estudiante | Serial | Aircraft | Cars | CUB |
|---|---|---|---|---|
| ResNet-101 | 50204 | 94,81 | 95,19 | 89,25 |
| ResNet-18 | 50201 | 93,73 | 94,86 | 87,49 |
| ResNet-34 | 50202 | 94,24 | 95,04 | 88,40 |
| ResNet-50 | 50203 | 94,78 | 95,16 | 88,95 |

`lrnet_128` (entrada 128 px, profesor de 448 px):

| Estudiante | Serial | Aircraft | Cars | CUB |
|---|---|---|---|---|
| LRNet-14 | 50001 | 89,02 | 92,74 | 80,48 |
| LRNet-18 | 50002 | 90,67 | 93,21 | 82,48 |
| LRNet-26 | 50003 | 91,30 | 93,57 | 82,65 |
| LRNet-50 | 50004 | 91,81 | 93,74 | 84,12 |
| ResNet-18 | 50001 | 86,95 | 91,18 | 77,68 |
| ResNet-50 | 50003 | 90,19 | 92,96 | 82,74 |

`ablations_128` (seleccion; entrada 128 px):

| Estudiante | Serial | Aircraft | Cars | CUB |
|---|---|---|---|---|
| LRNet-14 | 50031 | 87,43 | 91,31 | 77,29 |
| LRNet-14 | 50034 | 90,13 | 93,12 | 81,24 |
| ResNet-18 | 50131 | 77,50 | 87,10 | 69,23 |
| ResNet-18 | 50134 | 86,38 | 90,72 | 75,73 |
| ResNet-18 | 50135 | 82,03 | 88,22 | 75,34 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los estudiantes ResNet-18/34/50 y LRNet-14/18/26/50 a 128 px caben holgadamente en GPU de consumo (menos de 4-8 GB en precision completa, estimacion no confirmada por el autor).
- GPU recomendadas: cualquier GPU NVIDIA con soporte PyTorch 2.5.1; para los estudiantes de 448 px se recomienda al menos 8-12 GB de VRAM (estimacion).
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060/4090 para los estudiantes pequenos; el ResNet-101 a 448 px requiere mas memoria.
- Opciones de despliegue: PyTorch nativo con `fgir-zoo` (que fija `timm==0.9.12`); exportacion a ONNX/TorchScript no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna, el propio repositorio compara estudiantes de distinta profundidad y resolucion (ResNet-18/34/50/101 y LRNet-14/18/26/50) bajo el mismo profesor ResNet-101 con CAL; los resultados de `sota_448` muestran que ResNet-18 a 448 px (93,73 / 94,86 / 87,49) se acerca a ResNet-101 (94,81 / 95,19 / 89,25) con menor coste.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre CUB-200-2011, Stanford Cars y FGVC Aircraft, hereda los sesgos de esos datasets (distribucion de clases, condiciones de captura, geografia).
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en imagenes fuera de dominio o con oclusion; no se reportan metricas de calibracion ni de deteccion de fuera de distribucion.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; solo clasifica imagenes de las clases de los tres datasets entrenados (200 aves, 196 coches, 100 aeronaves, segun los datasets estandar).
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial; conviene consultar al autor antes de desplegar en produccion.
- Caveats de produccion: los checkpoints son de una unica semilla por configuracion (no hay ensamblados ni medias), requieren `timm==0.9.12` y `fgir-zoo`, y el formato `torch.save` no es directamente compatible con servidores de inferencia sin conversion previa.
- El repositorio ocupa 11,0 GB y contiene 63 ficheros; no se proporcionan pesos cuantizados ni versiones ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/ERISLab/TGDA
- Coleccion en Hugging Face: https://huggingface.co/collections/ERISLab/tgda-fgir-from-scratch-with-teacher-guided-augmentation-6ab32cd151f4fc1063b55f64
- Articulo (arXiv): https://arxiv.org/abs/2507.12157
- DOI: https://doi.org/10.48550/arXiv.2507.12157
- Codigo TGDA: https://github.com/arkel23/TGDA
- Libreria fgir-zoo: https://github.com/arkel23/fgir-zoo
