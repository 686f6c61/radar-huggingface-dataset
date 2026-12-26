# algoprog/beryl-models

## Resumen
Beryl models es un paquete de redes neuronales convertidas a Core ML por algoprog para su reproductor de video libre Beryl, orientado a restauracion de video en tiempo real en Apple silicon. No se entrena ningun modelo nuevo: el repositorio agrupa pesos derivados de Lada (deteccion de mosaico y restauracion BasicVSR++), QuickSRNet (superresolucion x2) y RIFE 4.25 lite (interpolacion de fotogramas), redondeados a 16 bits.

El paquete cubre tres tareas encadenadas: deteccion de zonas pixeladas con segmentacion YOLO11, reconstruccion plausible de esas zonas a partir de varios fotogramas consecutivos y mejora de resolucion y fluidez hasta 60 fps. Su interes radica en que es una implementacion de extremo a extremo lista para macOS 15 o superior, con el convolucional deformable, el warping y la mezcla implementados como kernels Metal.

El tamano del repositorio es de 0,1 GB y la distribucion es un archivo Core ML compilado para Mac con Apple silicon. La licencia combinada es AGPL-3.0, con componentes Apache-2.0, BSD 3-Clause y MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: segmentacion YOLO11, restauracion BasicVSR++ por partes, superresolucion QuickSRNet y estimacion de flujo RIFE 4.25 lite |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesamiento de imagen y video) |
| Tipos de cuantizacion | pesos redondeados a 16 bits; modelos empaquetados como Core ML (.mlmodelc) |
| Idiomas soportados | no disponible (modelo de imagen/video, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (con componentes Apache-2.0, BSD 3-Clause y MIT) |
| Formato de pesos | .mlmodelc dentro de core-ml-1.tar.gz; dcn.bin para pesos del convolucional deformable |

## Arquitectura y entrenamiento
El repositorio no entrena ningun modelo: contiene conversiones a Core ML de cuatro familias ya publicadas. La deteccion de mosaico usa Lada mosaic detection v4 en dos variantes (fast y accurate), basadas en segmentacion YOLO11. La restauracion emplea Lada mosaic restoration generic v1.2, basada en BasicVSR++, troceada en encode, flow, step0 a step3, upsample y dcn.bin; la reconstruccion se apoya en varios fotogramas consecutivos y delega el convolucional deformable, el warping y la mezcla a kernels Metal del motor de Beryl.

La superresolucion la aportan QuickSRNet x2 en variantes small y medium (up_small, up_medium), y la interpolacion de movimiento RIFE 4.25 lite (motion_0 a motion_4 y motion_head), tomada de la version publicada con vs-rife. Todas las redes fueron redondeadas a 16 bits; no se documentan datos de entrenamiento ni procesos de RLHF o DPO, ya que se parte de los modelos originales.

## Capacidades
- Deteccion de zonas pixeladas o con mosaico en imagenes y fotogramas de video (dos variantes: rapida y precisa).
- Restauracion de esas zonas mediante reconstruccion plausible a partir de fotogramas consecutivos.
- Superresolucion x2 con dos niveles de calidad (small y medium).
- Interpolacion de fotogramas para interpolar movimiento y alcanzar 60 imagenes por segundo.
- Conversiones de video en pipelines de procesamiento de imagen.
- Ejecucion acelerada en Apple silicon mediante Core ML y kernels Metal.

## Casos de uso
- Reproduccion de video con restauracion en tiempo real: Beryl aplica deteccion y restauracion mientras se reproduce el contenido, gracias a que las redes estan compiladas para Core ML y los pasos costosos corren como kernels Metal.
- Mejora de archivos de video antiguos: el pipeline de deteccion mas restauracion mas superresolucion permite recuperar apariencia visual de material pixelado antes de archivarlo o compartirlo.
- Conversores de video: el reproductor integra conversion de formato, usando las mismas redes para reescalado e interpolacion a 60 fps durante el proceso.
- Postproduccion en estaciones Mac con Apple silicon: un editor puede aplicar superresolucion x2 e interpolacion de fotogramas a clips puntuales sin depender de GPU dedicadas.
- Investigacion en restauracion de video: el repositorio sirve para estudiar el rendimiento de BasicVSR++, QuickSRNet y RIFE 4.25 lite desplegados en Core ML, con la advertencia de que no se han medido en benchmarks publicos.
- Integracion en aplicaciones propias: `engine/deps.sh` descarga y verifica las sumas de los modelos, de modo que un desarrollador puede incorporar las redes a su propia herramienta sin pasar por el reproductor completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es que la red de restauracion, troceada y redondeada, reproduce las imagenes del original con una diferencia de 68,6 dB de PSNR en clips de prueba neutros.

## Requisitos de hardware
- Plataforma: Mac con Apple silicon y macOS 15 o posterior (el paquete incluye modelos Core ML compilados `.mlmodelc`).
- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, lo que indica un peso de pesos y artefactos reducido, pero no se documenta el consumo en ejecucion.
- GPU recomendadas: chips Apple silicon (M1 o posteriores); no se documenta compatibilidad con GPU de otras marcas.
- Despliegue: Core ML como libreria; la carga de dependencias y verificacion de sumas se hace mediante `engine/deps.sh` del proyecto Beryl.
- Latencia y throughput: no disponibles; el modelo RIFE 4.25 lite se usa para interpolar hasta 60 imagenes por segundo, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| algoprog/beryl-models | Paquete Core ML (deteccion, restauracion, superresolucion, interpolacion) | no disponible | no aplica | no disponible en benchmarks publicos | AGPL-3.0 (mixta) | Hugging Face y GitHub de Beryl |
| ladaapp/lada | Restauracion y deteccion de mosaico | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| quickSRNet (quic/aimet-model-zoo) | Superresolucion | no disponible | no aplica | no disponible | BSD 3-Clause | GitHub |
| RIFE (Practical-RIFE / vs-rife) | Interpolacion de fotogramas | no disponible | no aplica | no disponible | MIT | GitHub |

La diferencia principal frente a los modelos originales es la conversion a Core ML y la integracion en un motor con kernels Metal; como contrapartida, el paquete esta restringido a macOS 15 o superior con Apple silicon.

## Limitaciones y advertencias
- Una zona restaurada es una reconstruccion plausible: la pixelacion elimina detalle de forma irreversible y el modelo no recupera lo que habia. No debe usarse el resultado para identificar personas ni para leer texto.
- Beryl deja intactas las regiones que el detector clasifica como mosaico sobre rostro o cabeza (clase 1); conviene mantener ese comportamiento.
- No hay resultados de benchmarks publicos de estos modelos en el repositorio; el unico dato es el PSNR de 68,6 dB frente al original en clips de prueba neutros.
- Dependencia de plataforma: los modelos compilados son para Mac con Apple silicon y macOS 15 o superior.
- Licencia AGPL-3.0 con componentes Apache-2.0, BSD 3-Clause y MIT; el uso distribucion de derivados debe cumplir las condiciones de cada componente.
- No hay informacion sobre sesgos, idiomas ni contexto, al tratarse de modelos de imagen y video.

## Enlaces
- https://huggingface.co/algoprog/beryl-models
- https://github.com/algoprog/beryl
- https://github.com/algoprog/beryl/blob/main/docs/building.md#the-models
- https://huggingface.co/ladaapp/lada
- https://github.com/quic/aimet-model-zoo
- https://github.com/hzwer/Practical-RIFE
- https://github.com/HolyWu/vs-rife
- Licencias citadas en el repositorio: licenses/Apache-2.0.txt, licenses/QuickSRNet.txt, licenses/RIFE.txt
