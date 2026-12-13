# manateelazycat/Hy-MT2-Runtime

## Resumen

Hy-MT2-Runtime es un repositorio de artefactos de despliegue, no un modelo de lenguaje en sentido estricto. Lo publica el usuario manateelazycat bajo licencia Apache 2.0 y contiene archivos Docker sin pesos de modelo ("model-weight-free Docker load archives") verificados para las plataformas NVIDIA Jetson AGX Orin y AGX Thor, en precisiones BF16 y FP8. Su funcion es servir como capa de ejecucion para el instalador Hy-MT2 AI Pod v0.1.16.

El repositorio esta etiquetado con `hy-mt2`, `jetson` y `runtime`, lo que lo vincula al ecosistema Hy-MT2 de Tencent: los pesos del modelo se descargan por separado desde los repositorios upstream de Tencent y este paquete solo aporta las imagenes de contenedor y las librerias necesarias para ejecutarlos en hardware Jetson. Las bibliotecas CUDA no se empaquetan, sino que se montan desde el host Jetson.

Su relevancia es operativa: con 15,1 GB de tamano de repositorio, ofrece un mecanismo reproducible (con hashes SHA-256 e identidades de imagen documentadas en `runtimes.json`) para desplegar inferencia del modelo Hy-MT2 en dispositivos de borde NVIDIA. No se dispone de informacion publica sobre la arquitectura, el tamano ni el contexto del modelo subyacente en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene runtimes, no pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 (variantes de runtime para AGX Orin y AGX Thor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (archivos Docker de carga sin pesos; los pesos se descargan aparte desde repositorios de Tencent) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo Hy-MT2 subyacente en los datos disponibles. Este repositorio no entrena ni distribuye pesos: publica imagenes Docker verificadas para dos plataformas Jetson. La variante para AGX Orin se ofrece en BF16, mientras que AGX Thor dispone de BF16 y FP8. Los runtimes dependen de las bibliotecas CUDA montadas desde el host, de modo que la imagen no incluye el stack CUDA completo.

El repositorio incluye un archivo `runtimes.json` con tamanos de archivo, hashes SHA-256 e identidades de imagen, lo que permite verificar la integridad de cada artefacto antes de cargarlo. No hay datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo original.

## Capacidades

- Despliegue de inferencia del modelo Hy-MT2 en NVIDIA Jetson AGX Orin (BF16) y AGX Thor (BF16 y FP8).
- Integracion con el instalador Hy-MT2 AI Pod v0.1.16.
- Verificacion de integridad mediante SHA-256 e identidades de imagen en `runtimes.json`.
- Aprovechamiento de las bibliotecas CUDA del host Jetson en lugar de empaquetarlas en la imagen.
- Separacion entre runtime y pesos: los pesos se descargan de forma independiente desde los repositorios upstream de Tencent.
- No se documentan capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Despliegue en borde con Jetson AGX Orin: cargar el archivo Docker BF16 en un dispositivo AGX Orin para ejecutar Hy-MT2 en local, sin depender de conectividad a la nube, usando las bibliotecas CUDA del propio host.
- Despliegue de alta eficiencia en AGX Thor: emplear la variante FP8 en AGX Thor para reducir el consumo de memoria y aumentar el throughput alli donde la precision FP8 sea aceptable.
- Instalacion automatizada mediante Hy-MT2 AI Pod: el instalador v0.1.16 consume estos artefactos para aprovisionar el runtime de forma reproducible en flotas de dispositivos Jetson.
- Verificacion de cadena de suministro: validar los hashes SHA-256 e identidades de imagen de `runtimes.json` antes de cargar los contenedores en entornos regulados.
- Laboratorios de investigacion en robótica o vision embebida: ejecutar el modelo en el mismo dispositivo que sensores y actuadores, evitando el coste de latencia de enviar datos a un servidor.
- Reproducibilidad de entornos: fijar una version concreta del runtime para garantizar que las pruebas de evaluacion del modelo Hy-MT2 se ejecutan sobre el mismo stack en distintos equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataformas soportadas: NVIDIA Jetson AGX Orin (BF16) y NVIDIA Jetson AGX Thor (BF16 y FP8).
- VRAM estimada: no disponible; depende del modelo Hy-MT2 subyacente, cuyos pesos no se incluyen en este repositorio.
- GPU de escritorio o de centro de datos (A100, H100, RTX 4090): no soportadas de forma explicita por estos runtimes, disenados para Jetson.
- Requisito de host: bibliotecas CUDA proporcionadas por el propio dispositivo Jetson, no incluidas en la imagen.
- Opciones de despliegue: carga de archivos Docker (`docker load`) e instalador Hy-MT2 AI Pod v0.1.16; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Hy-MT2-Runtime | Runtime generico de llama.cpp | Contenedor NGC de NVIDIA |
|---|---|---|---|
| Tipo de artefacto | Imagenes Docker sin pesos para Jetson | Binario y codigo fuente | Imagenes de contenedor con stack CUDA |
| Plataformas | AGX Orin y AGX Thor | CPU, GPU y multiples aceleradores | GPU de centro de datos y Jetson |
| Precisiones documentadas | BF16 y FP8 | Multiples cuantizaciones GGUF | FP16, BF16, FP8, INT8 |
| Verificacion de integridad | SHA-256 en `runtimes.json` | No estandarizada | Firmas de contenedor |
| Licencia | Apache 2.0 | MIT | Terminos de NVIDIA |
| Pesos incluidos | No | No | Segun contenedor |

La comparacion es estructural, ya que no hay datos de rendimiento del modelo Hy-MT2 que permitan contrastar calidad.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni permite inferencia por si solo; requiere descargar Hy-MT2 desde los repositorios de Tencent.
- Dependencia estricta del host Jetson: sin las bibliotecas CUDA montadas desde el dispositivo, los contenedores no funcionan.
- Compatibilidad limitada a AGX Orin y AGX Thor; no se documenta soporte para otras GPU.
- Sin datos publicados sobre sesgos, alucinacion, idiomas o calidad del modelo subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos de los pesos de Tencent descargados por separado, que pueden diferir.
- La fecha de creacion registrada (2026-10-01) es posterior a la de esta ficha; verificar la vigencia de los artefactos antes de desplegarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/Hy-MT2-Runtime
- Repositorios upstream de Tencent para los pesos de Hy-MT2: no disponible (no se proporciona URL concreta)
- Documentacion del instalador Hy-MT2 AI Pod v0.1.16: no disponible
- Paper, blog o demo oficiales: no disponible
