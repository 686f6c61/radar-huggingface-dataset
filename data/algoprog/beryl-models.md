# algoprog/beryl-models

## Resumen

Beryl models es un paquete de redes neuronales ya convertidas y cuantizadas a 16 bits, publicado por algoprog, que constituye el motor de restauracion de vídeo del reproductor gratuito Beryl. No es un modelo entrenado por algoprog: los pesos proceden de redes de terceros (Lada, QuickSRNet, RIFE y Real-ESRGAN) que se han troceado, redondeado y empaquetado para ejecutarse en chips concretos.

El paquete cubre cuatro tareas de procesado de vídeo en tiempo real: deteccion de areas pixeladas (mosaicos) con dos detectores YOLO11 de segmentacion, restauracion de esas areas mediante una red BasicVSR++ troceada en etapas, superresolucion ×2 con QuickSRNet, interpolacion de fotogramas hasta 60 fps con RIFE 4.25 lite y un refinador de detalle fino derivado de Real-ESRGAN.

Su relevancia es de ingenieria de despliegue: ofrece dos formatos (Core ML `.mlmodelc` para Apple silicon con macOS 15 o superior, y ncnn `.param`/`.bin` sobre Vulkan para Windows, Linux y Macs Intel), con licencia AGPL-3.0 en el paquete y licencias dispares en los componentes originales. El repositorio ocupa 0,3 GB y se distribuye como archivos comprimidos, no como pesos safetensors o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes: YOLO11 segmentation (detectores), BasicVSR++ (restauracion), QuickSRNet (superresolucion), RIFE 4.25 lite (interpolacion de movimiento) y Real-ESRGAN realesr-general-x4v3 (refinado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen y vídeo; procesan varios fotogramas en secuencia para la restauracion) |
| Tipos de cuantizacion | Redondeo a 16 bits (FP16) respecto a los pesos originales |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 para el paquete; componentes bajo Apache-2.0 (diseño de la red de restauracion), BSD 3-Clause (QuickSRNet, Real-ESRGAN) y MIT (RIFE) |
| Formato de pesos | Core ML `.mlmodelc` (core-ml-2.tar.gz) y ncnn `.param`/`.bin` con Vulkan (vulkan-2.tar.gz); `dcn.bin` para pesos de convolucion deformable en Metal; `SHA256SUMS` |

## Arquitectura y entrenamiento

El paquete agrupa cinco familias de redes. Los detectores `detector_fast` y `detector_accurate` provienen del detector de mosaicos v4 de Lada, basado en segmentacion YOLO11. El restaurador se construye a partir de la restauracion de mosaicos generica v1.2 de Lada, que usa una arquitectura BasicVSR++, y se ha dividido en piezas (`encode`, `flow`, `step0` a `step3`, `upsample`) para encadenarlas fotograma a fotograma; la convolucion deformable, el warping y la mezcla entre partes son kernels Metal escritos en el motor de Beryl y sus pesos residen en `dcn.bin`. Para superresolucion se incluyen `up_small` y `up_medium` de QuickSRNet ×2. Para interpolacion temporal, `motion_0` a `motion_4` y `motion_head` proceden de RIFE 4.25 lite tal como se publica con vs-rife, orientados a 60 fotogramas por segundo. Por ultimo, `finer` deriva de `realesr-general-x4v3` de Real-ESRGAN, modificado en su ultima etapa para devolver el promedio en lugar de cuadruplicar la resolucion.

No hubo entrenamiento en este repositorio: el autor indica explicitamente que los numeros de los pesos son los de los modelos originales redondeados a 16 bits. La fidelidad de la conversion se documenta sin benchmark publico: la diferencia frente al original es de 68,6 dB en Core ML y de 57,5 a 58,8 dB en Vulkan (medido en un Apple M2 Pro a traves de MoltenVK), expresada como PSNR sobre clips de prueba neutros. Las operaciones `Warp`, `DeformSample`, `SpyIn` y `Attend` no existen en ncnn y las aporta el motor de Beryl.

## Capacidades

- Deteccion de areas pixeladas o mosaicadas en imagenes y vídeo, con dos variantes de compromiso velocidad/precision.
- Restauracion temporal de area pixelada combinando varios fotogramas consecutivos mediante flujo optico y convolucion deformable.
- Superresolucion ×2 con dos tamanos de red (small y medium).
- Interpolacion de fotogramas para convertir a 60 fps mediante estimacion de movimiento entre dos imagenes.
- Refinado de detalle fino y deblocking en imagenes comprimidas, manteniendo el tamano original.
- Ejecucion en dos backends: Core ML sobre Apple silicon (macOS 15 o superior) y ncnn sobre Vulkan en Windows, Linux y Macs Intel.
- Excluye deliberadamente (en el reproductor Beryl) los mosaicos clasificados como cara o cabeza (clase 1); no es una capacidad del modelo en sí, sino una politica del cliente.
- No dispone de capacidades de texto, razonamiento, tool calling, agentes, audio ni multilingues: es exclusivamente un modelo de image-to-image / vídeo.

## Casos de uso

- Restauracion de archivo de vídeo antiguo: el usuario reproduce material digitalizado y el motor detecta y rellena zonas pixeladas fotograma a fotograma, cogiendo informacion de fotogramas adyacentes mediante BasicVSR++.
- Limpieza de mosaicos en contenido propio: al trabajar con grabaciones del usuario, el detector localiza el rectangulo pixelado y el restaurador sintetiza detalle plausible; util en material personal o de archivo propio.
- Mejora de calidad de vídeo comprimido: `finer` redibuja lineas finas perdidas por compresion, actuando como filtro de deblocking y sharpening sin cambiar la resolucion.
- Subida de escala a 2× en material 720p a 1080p/1440p: los dos modelos QuickSRNet permiten elegir entre la variante ligera y la media segun la GPU disponible.
- Conversion de 30 a 60 fps: los modulos RIFE estiman el flujo entre pares de fotogramas y generan los intermedios, util para material deportivo o grabaciones de baja cadencia.
- Integracion en un pipeline de postproduccion: los archivos ncnn `.param`/`.bin` pueden cargarse desde una herramienta propia con Vulkan (Windows, Linux o Mac Intel) y aplicarse por lotes a una secuencia de fotogramas.
- Uso en aplicaciones macOS nativas: los `.mlmodelc` con pesos en `dcn.bin` y kernels Metal encajan en apps de escritorio para Apple silicon que necesiten procesado en tiempo real dentro del reproductor.
- Prototipado de investigación sobre restauracion de vídeo: el troceado en `encode`, `flow`, `step0..step3`, `upsample` permite sustituir etapas o medir el coste de cada una sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la fidelidad de la conversion: 68,6 dB (Core ML) y 57,5-58,8 dB (Vulkan sobre Apple M2 Pro via MoltenVK) de PSNR frente a los modelos originales en clips de prueba neutros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,3 GB y contiene pesos en 16 bits, por lo que la huella de memoria se mantiene en el rango de cientos de MB por red cargada.
- Apple silicon: modelos `.mlmodelc` compilados para Core ML, con macOS 15 o superior; los kernels Metal (`dcn.bin`) se ejecutan en la GPU integrada.
- Vulkan: cualquier GPU con soporte Vulkan en Windows, Linux y Macs con chip Intel; requiere implementar o enlazar las operaciones `Warp`, `DeformSample`, `SpyIn` y `Attend` del motor de Beryl (`engine/src/vulkan`).
- GPU recomendadas: la model card no da recomendaciones por modelo; la medicion de referencia se hizo en un Apple M2 Pro.
- Cabe en GPU de consumo: si, al tratarse de pesos de 0,3 GB en 16 bits y redes de tamano pequeno/medio; el rendimiento exacto en cada tarjeta no esta documentado.
- Despliegue: Core ML en macOS; ncnn con Vulkan en el resto; no hay disponibles formatos GGUF, safetensors, vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible de forma numerica; la interpolacion esta disenada para 60 fotogramas por segundo, lo que indica el objetivo de tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Beryl models (algoprog) | Conjunto de restauracion, superresolucion e interpolacion | no disponible | no aplica | AGPL-3.0 (paquete); componentes Apache-2.0, BSD-3-Clause y MIT | Core ML y ncnn/Vulkan |
| Lada (ladaapp/lada) | Deteccion y restauracion de mosaicos | no disponible | no aplica | no disponible | modelo base original; pesos en 16 bits aqui |
| QuickSRNet | Superresolucion ×2 | no disponible | no aplica | BSD 3-Clause | origen en aimet-model-zoo |
| RIFE 4.25 lite | Interpolacion de fotogramas | no disponible | no aplica | MIT | origen en Practical-RIFE y vs-rife |
| Real-ESRGAN (realesr-general-x4v3) | Restauracion de detalle general | no disponible | no aplica | BSD 3-Clause | origen en Real-ESRGAN |

No se dispone de datos de rendimiento comparado con estas alternativas; la comparativa se limita a origen, licencia y formato de despliegue.

## Limitaciones y advertencias

- Un area restaurada es una conjetura: la pixelacion elimina detalle de forma irreversible y la red rellena algo plausible, no lo que habia. Nunca debe usarse el resultado para identificar personas ni para leer texto.
- `finer` tambien inventa lineas: letras apenas legibles pueden convertirse en otras; Beryl aplica solo la mitad del cambio para mitigarlo.
- El paquete excluye por diseno los mosaicos sobre cara o cabeza (clase 1); el autor pide a terceros mantener la misma exclusion.
- Licencia AGPL-3.0 en el paquete: impone obligaciones de copyleft para uso en red y distribucion; los componentes individuales tienen licencias mas permisivas (Apache-2.0, BSD 3-Clause, MIT), por lo que conviene revisar la cadena completa antes de integrarlo en producto propietario.
- Riesgo de artefactos temporales y parpadeo al encadenar la restauracion fotograma a fotograma si el flujo optico falla en cortes de escena o movimiento rapido.
- Sin benchmarks publicos de calidad: las unicas medidas son de fidelidad de conversion (PSNR frente al original), no de rendimiento de restauracion.
- Los modelos Vulkan requieren cuatro operaciones no nativas de ncnn; usarlos fuera del motor de Beryl exige reimplementarlas.
- Los Core ML requieren macOS 15 o superior y Apple silicon; en Macs Intel hay que usar la ruta Vulkan.
- No hay soporte de audio, texto ni otras modalidades; su uso esta limitado a imagen y vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/algoprog/beryl-models
- Repositorio del reproductor Beryl: https://github.com/algoprog/beryl
- Documentacion de conversion de modelos: https://github.com/algoprog/beryl/blob/main/docs/building.md#the-models
- Modelo base Lada: https://huggingface.co/ladaapp/lada
- QuickSRNet (aimet-model-zoo): https://github.com/quic/aimet-model-zoo
- RIFE (Practical-RIFE): https://github.com/hzwer/Practical-RIFE
- RIFE para VapourSynth (vs-rife): https://github.com/HolyWu/vs-rife
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- ncnn: https://github.com/Tencent/ncnn
