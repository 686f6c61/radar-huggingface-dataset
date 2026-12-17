# 22ppw/manga-reader-coreml-models

## Resumen

`22ppw/manga-reader-coreml-models` es un repositorio de pesos derivados en formato Core ML (FP16) que agrupa seis modelos de superresolucion de imagen orientados a manga e ilustracion, optimizados para ejecucion en iOS sobre Apple Neural Engine. No es un modelo de lenguaje: son redes de vision (familia MangaJaNai, IllustrationJaNai y waifu2x) convertidas desde PyTorch/`spandrel` a `.mlpackage.zip` con entradas fijas y diseno de inferencia por mosaicos (tiling).

El repositorio lo publica el autor `22ppw` como componente del visor de manga MangaReader para iOS, y su proposito es escalar paginas de manga y arte de ilustracion en el dispositivo sin depender de servicios en la nube. Los modelos incluidos cubren factores de escala 2x y 4x, con tamanos de peso que van de 2,28 MB a 29,47 MB, lo que permite cargarlos en memoria de forma selectiva segun el tipo de imagen.

Su relevancia practica radica en que demuestra un flujo de conversion reproducible (PyTorch a Core ML con `coremltools`, precision FP16 y formas fijas) para modelos de superresolucion de codigo abierto, aunque con una restriccion importante: los pesos originales de MangaJaNai e IllustrationJaNai tienen licencias no comerciales, por lo que el repositorio no puede usarse en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de superresolucion de imagen (familias MangaJaNai, IllustrationJaNai FDAT y waifu2x Swin-UNet/CUNet); arquitectura detallada por modelo no disponible |
| Parametros totales | No disponible (se informa del tamano en disco de cada `.mlpackage.zip`, entre 2,28 MB y 29,47 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision con entrada de imagen fija: 128x128 o 192x192) |
| Tipos de cuantizacion | FP16 (unica precision ofrecida) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | Mixta con atribucion obligatoria: MangaJaNai V1 CC BY-NC 4.0; IllustrationJaNai CC BY-NC-SA 4.0; waifu2x/nunif MIT (verificar con el autor original) |
| Formato de pesos | Core ML `.mlpackage.zip` (FP16, formas de entrada fijas, compatible con tiling) |

Detalle de los seis modelos incluidos:

| Modelo | Entrada | Salida | Escala | Tamano |
|---|---|---|---|---|
| `MangaJaNai-V1-2x-1600p` | 192x192 | 384x384 | 2x | 29,47 MB |
| `MangaJaNai-V1-2x-1400p` | 192x192 | 384x384 | 2x | 29,47 MB |
| `IllustrationJaNai-V3-2x-FDAT-M` | 128x128 | 256x256 | 2x | 7,14 MB |
| `Waifu2x-SwinUNet-ArtScan-4x` | 192x192 | 768x768 | 4x | 7,73 MB |
| `Waifu2x-SwinUNet-Art-2x` | 192x192 | 384x384 | 2x | 6,76 MB |
| `Waifu2x-CUNet-Art-2x` | 128x128 | 256x256 | 2x | 2,28 MB |

## Arquitectura y entrenamiento

Los modelos son conversiones derivadas: las arquitecturas y el entrenamiento pertenecen a sus autores originales (the-database para MangaJaNai, la familia IllustrationJaNai y nagadomi/nunif para waifu2x). El repositorio solo aporta la conversion a Core ML, realizada con el script `scripts/convert-coreml-models.py` del repositorio MangaReader mediante el flujo PyTorch/`spandrel` a `torch.jit.trace` a `coremltools`, con precision FP16, formas de entrada fijas y relleno seguro para tiling.

La innovacion tecnica del paquete es de despliegue, no de modelado: las entradas se fijan a 192x192 o 128x128 pixeles para que la inferencia por mosaicos quepa en los limites de memoria del Apple Neural Engine, y las salidas se generan a 2x o 4x segun el modelo. No se dispone de datos sobre el numero de tokens, composicion del dataset de entrenamiento ni si hubo tecnicas de ajuste como RLHF o DPO, ya que no es un modelo de lenguaje y la model card no los detalla.

## Capacidades

- Superresolucion de imagen con factores de escala 2x y 4x.
- Escalado especializado en manga (MangaJaNai) e ilustracion/arte de tipo scan (IllustrationJaNai, waifu2x).
- Inferencia en el dispositivo en iOS mediante Core ML y Apple Neural Engine.
- Procesamiento por mosaicos de tamano fijo (192x192 o 128x128) para imagenes de mayor resolucion.
- Precision FP16 para reducir huella de memoria.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Visor de manga en iOS: integracion directa en la aplicacion MangaReader para escalar paginas de baja resolucion en el dispositivo, usando mosaicos de 192x192 con MangaJaNai 2x y evitando enviar imagenes a servidores externos.
- Mejora de scans de manga para lectura personal: aplicar `Waifu2x-SwinUNet-ArtScan-4x` a paginas escaneadas de 192x192 por mosaico para obtener salida 768x768 y mejorar trazos y tramas.
- Restauracion de ilustracion digital: usar `IllustrationJaNai-V3-2x-FDAT-M` sobre recortes de 128x128 para duplicar la resolucion de arte con detalle fino.
- Prototipado de pipelines de vision en iOS: emplear `Waifu2x-CUNet-Art-2x` (2,28 MB) como modelo ligero de referencia para validar el flujo Core ML antes de desplegar modelos mayores.
- Investigacion y evaluacion de superresolucion: comparar en igualdad de condiciones las seis variantes (MangaJaNai frente a IllustrationJaNai frente a waifu2x) sobre un mismo conjunto de imagenes de prueba.
- Procesamiento por lotes en macOS/iOS: ejecutar la conversion de bibliotecas de imagenes mediante inferencia por mosaicos, aprovechando las formas fijas para predecir el consumo de memoria del ANE.
- Aplicaciones de archivo personal no comercial: mejorar digitalizaciones de colecciones privadas de manga o ilustracion, respetando las licencias no comerciales de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se proporcionan cifras de VRAM; el diseno de mosaicos de 128x128 y 192x192 busca mantenerse dentro de los limites de memoria del Apple Neural Engine.
- GPU recomendadas: Apple Neural Engine en dispositivos iOS (iPhone/iPad con chip A-series o M-series); no se especifican modelos concretos.
- Cabe en hardware de consumo: si, en dispositivos Apple compatibles con Core ML; el peso de los modelos (2,28 MB a 29,47 MB) es reducido.
- Opciones de despliegue: Core ML en iOS/macOS; el flujo de conversion usa PyTorch, `spandrel` y `coremltools`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento para comparar con alternativas; se ofrece una comparativa estructural basada en la informacion del repositorio.

| Modelo | Tipo | Escala | Entrada | Tamano | Licencia | Uso comercial |
|---|---|---|---|---|---|---|
| MangaJaNai V1 (via este repo) | Superresolucion manga | 2x | 192x192 | 29,47 MB | CC BY-NC 4.0 | No |
| IllustrationJaNai V3 FDAT (via este repo) | Superresolucion ilustracion | 2x | 128x128 | 7,14 MB | CC BY-NC-SA 4.0 | No |
| waifu2x Swin-UNet / CUNet (via este repo) | Superresolucion arte | 2x / 4x | 192x192 / 128x128 | 2,28-7,73 MB | MIT (verificar) | Segun upstream |
| MangaJaNai original (the-database) | Superresolucion manga | Variable | No disponible | No disponible | CC BY-NC 4.0 | No |
| waifu2x original (nagadomi) | Superresolucion arte | Variable | No disponible | No disponible | MIT | Segun upstream |

## Limitaciones y advertencias

- Los pesos de MangaJaNai e IllustrationJaNai tienen licencias no comerciales (CC BY-NC 4.0 y CC BY-NC-SA 4.0); no pueden usarse en productos comerciales ni redistribuirse bajo licencias permisivas como Apache-2.0.
- La licencia MIT de waifu2x/nunif debe verificarse con el autor original antes de una redistribucion comercial.
- Se exige atribucion explicita a los tres proyectos upstream si se usan o redistribuyen los pesos convertidos.
- Las entradas tienen formas fijas (128x128 o 192x192), por lo que las imagenes deben procesarse por mosaicos; no se admite entrada de resolucion arbitraria.
- Solo se ofrece precision FP16; no hay variantes cuantizadas a INT8 ni FP32.
- El repositorio no esta afiliado ni respaldado por los autores originales y se distribuye "as-is" sin garantia.
- Riesgo de artefactos propios de la superresolucion en imagenes con ruido, texto pequeno o tramas densas; no se documentan evaluaciones de calidad.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera del dominio manga/ilustracion.
- Uso previsto limitado a iOS, investigacion y evaluacion personal; cualquier otro uso queda fuera del alcance declarado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/22ppw/manga-reader-coreml-models
- MangaJaNai (the-database): https://github.com/the-database/MangaJaNai
- Listado de IllustrationJaNai en OpenModelDB: https://openmodeldb.info/models/4x-IllustrationJaNai-V1-ESRGAN
- waifu2x / nunif (nagadomi): https://github.com/nagadomi/nunif
- waifu2x original (nagadomi): https://github.com/nagadomi/waifu2x
- Licencias del repositorio: https://huggingface.co/22ppw/manga-reader-coreml-models/blob/main/LICENSES
- Seccion de licencias y atribucion en el README: https://huggingface.co/22ppw/manga-reader-coreml-models/blob/main/README.md#licenses--attribution
