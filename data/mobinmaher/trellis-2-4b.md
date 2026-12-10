# mobinmaher/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo generativo de imagen a 3D desarrollado por investigadores de Microsoft (Jianfeng Xiang, Xiaoxue Chen, Sicheng Xu y colaboradores). Resuelve el problema de la reconstruccion y generacion de activos 3D con topologias arbitrarias —superficies abiertas, geometria no manifold y estructuras cerradas— superando las limitaciones de los metodos basados en campos de isosuperficie (SDF, Flexicubes), que pierden fidelidad en esos casos.

El modelo combina un transformer de flow-matching de 4.000 millones de parametros con un VAE 3D disperso que opera sobre una representacion propia denominada O-Voxel, capaz de codificar geometria y apariencia (incluidos atributos PBR y transparencia) de forma conjunta. Genera mallas texturizadas a resoluciones de vóxeles de entre 512³ y 1536³, con una compresion espacial de 16x que reduce un activo de 1024³ a unos 9.600 tokens latentes.

Es relevante ahora porque ofrece inferencia muy rapida (unos 3 segundos a 512³ y unos 60 segundos a 1536³ en una H100), licencia MIT y pesos abiertos, lo que lo sitúa como una alternativa practica para pipelines de generacion de assets 3D en produccion, sin necesidad de optimizacion por activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching con VAE 3D disperso basado en O-Voxel |
| Parametros totales | 4.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 16,2 GB; exportacion de salida a GLB) |

## Arquitectura y entrenamiento

TRELLIS.2 emplea un transformer de flow-matching a gran escala (4B parametros) que opera sobre latentes estructurados y compactos producidos por un VAE 3D disperso. La innovacion central es la representacion O-Voxel ("omni-voxel"), una estructura de vóxeles dispersos "field-free" que codifica simultaneamente geometria y apariencia, incluidos atributos PBR como la opacidad para superficies translucidas. A diferencia de los enfoques basados en isosuperficies, O-Voxel soporta topologias arbitrarias sin conversion con perdida y permite conversion bidireccional entre mallas y O-Voxels en milisegundos o segundos, sin optimizacion.

El VAE aplica un downsampling espacial de 16x, de modo que un activo de 1024³ se comprime a aproximadamente 9.600 tokens latentes con degradacion perceptiva despreciable. El modelo se entrena para generar assets completamente texturizados a resoluciones de hasta 1536³. Segun la model card, es un modelo fundacional preentrenado que no ha sido alineado con preferencias humanas (sin RLHF) ni ajustado a estandares esteticos concretos. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de activos 3D completos a partir de una unica imagen de entrada, con malla y materiales PBR.
- Reconstruccion de topologias arbitrarias: superficies abiertas, geometria no manifold y estructuras totalmente cerradas.
- Captura de apariencia rica, incluidos atributos PBR y opacidad para superficies translucidas.
- Generacion de texturas condicionada por forma: texturiza mallas 3D de entrada junto con imagenes de referencia.
- Generacion a alta resolucion, hasta 1536³ de resolucion de rejilla de vóxeles.
- Conversion eficiente entre mallas y O-Voxels sin optimizacion (de milisegundos a segundos).
- Exportacion a GLB con texturas de hasta 4096 y decimacion configurable.
- Renderizado de video PBR con mapas de entorno (utilidades incluidas en la libreria).

## Casos de uso

- Creacion de assets para videojuegos: a partir de un concepto 2D se genera una malla texturizada con materiales PBR exportable a GLB, lista para importar en motores como Unity o Unreal, gracias a la generacion a 1024³ en unos 17 segundos.
- Prototipado rapido de producto: convertir bocetos o renders en modelos 3D con topologia compleja (superficies abiertas, piezas huecas) para revisiones de diseno tempranas.
- Escaneo y reconstruccion 3D: reconstruir activos con geometria no manifold que los metodos basados en SDF no capturan bien, usando la representacion O-Voxel.
- Texturizado automatico de mallas existentes: aplicar generacion de textura condicionada por forma sobre mallas ya modeladas, reduciendo el trabajo manual de UV y materiales.
- Generacion de contenido para comercio electronico: producir modelos 3D de productos con materiales translucidos (cristal, liquidos) para visores web o configuradores.
- Investigacion en generacion 3D: servir como modelo fundacional preentrenado para experimentos de flow-matching, latentes estructurados y evaluacion de representaciones de vóxeles.
- Creacion de contenido para impresion 3D: generar geometria y aplicar los scripts de postprocesado (relleno de agujeros) incluidos para obtener mallas estancas.

## Benchmarks y rendimiento

La informacion disponible incluye datos de velocidad de inferencia, pero no resultados de benchmarks de calidad (como MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo). Se presenta la tabla de tiempos publicada:

| Resolucion | Tiempo de inferencia (NVIDIA H100) |
|---|---|
| 512³ | ~3 segundos |
| 1024³ | ~17 segundos |
| 1536³ | ~60 segundos |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: se requiere una GPU NVIDIA con al menos 24 GB de memoria.
- GPU verificadas: NVIDIA A100 y H100 segun la model card.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el requisito minimo de 24 GB apunta a modelos como la RTX 4090 (24 GB) como candidata, aunque no esta verificada oficialmente.
- Sistema operativo: probado unicamente en Linux.
- Software: CUDA Toolkit 12.4 recomendado, Python 3.8 o superior, Conda recomendado para gestion de dependencias.
- Despliegue: mediante la libreria `trellis2` (pipeline `Trellis2ImageTo3DPipeline`) y el repositorio oficial de GitHub; no se mencionan integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: aproximadamente 3 s a 512³, 17 s a 1024³ y 60 s a 1536³ en H100.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento, licencia o disponibilidad) para establecer una comparativa fiable. No disponible.

## Limitaciones y advertencias

- Artefactos geometricos: las mallas generadas pueden contener pequenos agujeros o discontinuidades topologicas menores; para aplicaciones que exigen geometria estanca (por ejemplo, impresion 3D) se ofrecen scripts de postprocesado como relleno de agujeros.
- Modelo base sin alineacion: no ha sido alineado con preferencias humanas (sin RLHF) ni ajustado a estandares esteticos; los resultados reflejan la distribucion de los datos de entrenamiento y pueden variar de estilo.
- Idioma: la model card declara soporte unicamente de ingles.
- Plataforma: probado solo en Linux, lo que limita su uso en otros sistemas operativos.
- Requisito de hardware elevado: minimo 24 GB de VRAM, lo que excluye muchas GPUs de consumo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la calidad o idoneidad de las salidas generadas.
- Riesgo de alucinacion geometrica: al ser un modelo generativo, puede producir geometria o texturas inconsistentes con la imagen de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/mobinmaher/TRELLIS.2-4B
- Paper: https://arxiv.org/abs/2512.14692
- Repositorio GitHub: https://github.com/microsoft/TRELLIS.2
- Pagina del proyecto: https://microsoft.github.io/TRELLIS.2
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit-archive
- Miniconda: https://docs.anaconda.com/miniconda/install/#quick-command-line-install
