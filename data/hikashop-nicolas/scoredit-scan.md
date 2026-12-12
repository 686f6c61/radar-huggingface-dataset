# hikashop-nicolas/scoredit-scan

## Resumen

scoredit-scan es un conjunto de modelos ONNX para reconocimiento óptico de partituras (OMR, optical music recognition) pensado para ejecutarse integramente en el navegador del usuario mediante onnxruntime-web. Lo publica el desarrollador hikashop-nicolas como parte de su proyecto scoredit, una libreria JavaScript de lectura de partituras escaneadas o fotografiadas, integrada a su vez en la aplicacion Omnitext. No es un modelo de lenguaje: es un pipeline de vision por computador especializado en segmentar simbolos musicales (cabezas de nota, plicas, silencios, claves, armaduras) sobre imagenes de paginas de partitura.

El repositorio contiene dos familias de modelos. Por un lado, los checkpoints originales del proyecto oemer de BreezeWhite (red de segmentacion de simbolos seg_net y cuatro clasificadores SVM), convertidos a ONNX e int8 sin reentrenamiento. Por otro, una red pequena propia de 1,75 millones de parametros, destilada a partir de la salida de seg_net, disponible en version base y en version v2 que anade puntos de aumento y numeros de tresillo. Los pesos ocupan entre 1,8 MB y 38,4 MB segun la variante, lo que permite inferencia local en moviles y portatiles sin GPU.

La relevancia actual del modelo reside en su enfoque de privacidad y despliegue en el borde: los modelos se descargan tras consentimiento explicito y se ejecutan en el dispositivo, sin enviar imagenes de partituras a servidores. La red pequena es entre 15 y 25 veces mas rapida que seg_net y lee al menos igual de bien, lo que la hace practica para aplicaciones web interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de segmentacion de simbolos (seg_net de oemer) y red pequena destilada de 1,75 M de parametros; clasificadores SVM exportados a JSON |
| Parametros totales | 1,75 M en scoredit-symbols-small; no disponible para oemer-symbols (seg_net) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto); entrada de tamano libre en la red pequena, tiles en modo "strips" |
| Tipos de cuantizacion | float32 (ONNX original) e int8 (cuantizado con herramientas de onnxruntime) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime-web); clasificadores en JSON |

## Arquitectura y entrenamiento

El componente principal heredado de oemer es seg_net, una red convolucional de segmentacion que produce mapas de simbolos para plicas y silencios, cabezas de nota, claves y armaduras. Se distribuye en float32 (38,4 MB) y en int8 (10,3 MB). Los cuatro clasificadores SVM de oemer (claves, silencios, silencios sobre corchea, y sostenido/bemol/becuadro) se exportan a JSON (5,9 MB) y complementan la salida de la red. No hay reentrenamiento: son los checkpoints publicados por BreezeWhite convertidos a onnxruntime-web. La red de pentagramas de oemer (unet_big) no se incluye porque se entreno con CVC-MUSCIMA, un dataset con licencia solo para investigacion no comercial; las lineas de pentagrama las detecta el propio procesamiento de imagen de scoredit.

La red pequena (scoredit-symbols-small) se destilo de seg_net: se entreno usando la propia salida de seg_net como etiqueta, sin anotacion manual, sobre paginas renderizadas con MuseScore 4 en cinco fuentes musicales y con dano de escaneo simulado (rotacion, perspectiva, desenfoque, ruido, JPEG, iluminacion desigual, transparencia, umbralizado). Las paginas provienen de 24 partituras: 15 del corpus OpenScore (Lieder y cuartetos de cuerda, CC0), 6 archivos de prueba de OpenSheetMusicDisplay (BSD-3) y 3 partituras de guitarra publicadas por usuarios en musescore.com. La version v2 parte de la red pequena y anade dos salidas: puntos de aumento y numeros de tresillo (6 clases en total). Para etiquetarlas se renderizaron de nuevo las mismas 24 partituras con MuseScore dibujando los puntos de aumento en rojo y los numeros y corchetes de tresillo en azul; esos colores son las etiquetas de las dos clases nuevas, mientras que las otras cuatro usan las etiquetas de seg_net, y la primera red pequena supervisa esas cuatro durante el entrenamiento para evitar deriva. Los scripts estan en `scripts/scan-student/` del repositorio scoredit.

## Capacidades

- Segmentacion de simbolos musicales en imagenes de partituras escaneadas o fotografiadas: cabezas de nota, plicas, silencios, claves y armaduras.
- Clasificacion de simbolos mediante SVM: claves, silencios, silencios sobre corchea y alteraciones (sostenido, bemol, becuadro).
- Deteccion de puntos de aumento y numeros de tresillo en la variante v2.
- Entrada de tamano libre en la red pequena mediante modo `tiles: "strips"`.
- Ejecucion en navegador con onnxruntime-web, incluyendo WebAssembly de un solo hilo y dispositivos moviles.
- Cuantizacion int8 con precision equivalente a float32 segun el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision especializado en notacion musical.

## Casos de uso

- Digitalizacion de partituras en el navegador: el usuario sube una foto o escaneo y el modelo segmenta los simbolos localmente, sin enviar la imagen a un servidor, lo que es adecuado para partituras con derechos de autor o datos privados.
- Aplicaciones web de edicion musical (tipo scoredit u Omnitext): la red pequena en int8 (1,8 MB) permite inferencia interactiva en un portatil de 2019 con un solo hilo WebAssembly, con unos 10 segundos por pagina.
- Uso en moviles y navegadores sin GPU: la variante int8 de 1,8 MB y la de 10,3 MB de seg_net caben en memoria de telefonos y ejecutan en WebAssembly puro.
- Preprocesado para pipelines de transcripcion musical: la salida de segmentacion y clasificacion sirve como paso previo a la reconstruccion de la partitura en formato simbolico (MusicXML u otro), que el usuario corrige despues.
- Investigacion en OMR: el repositorio ofrece una linea base reproducible (oemer seg_net) y una alternativa destilada mas rapida para experimentos de reconocimiento de simbolos.
- Prototipado de herramientas educativas de lectura musical: la deteccion de puntos de aumento y tresillos de la v2 permite ejercicios de teoria musical sobre partituras escaneadas.
- Archivado y catalogacion de fondos musicales: procesar lotes de escaneos para extraer simbolos y facilitar la indexacion, con la salvedad de que el resultado es un borrador a corregir.

## Benchmarks y rendimiento

Los datos de precision y velocidad provienen del README de scoredit citado en la model card, sobre un banco de pruebas de 14 paginas (24 pentagramas, la mitad escaneos simulados):

| Modelo | Pitches correctos | Pitch y duracion correctos | Velocidad |
|---|---|---|---|
| oemer seg_net | ~80 % | ~72 % | Referencia |
| scoredit-symbols-small | 83 % | 74 % | ~10 s por pagina en un hilo WebAssembly de un portatil de 2019; 15-25x mas rapida que seg_net |
| scoredit-symbols-small (lector actual de scoredit) | 82,1 % | 70,3 % | Igual que la anterior |
| scoredit-symbols-small-v2 | 83,3 % | 73,0 % | Igual que la anterior; detecta casi todos los puntos de aumento y la mayoria de tresillos impresos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de OMR.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU mediante WebAssembly u onnxruntime-web, sin requisito de GPU.
- Huella de memoria: entre 1,8 MB (red pequena int8) y 38,4 MB (seg_net float32) de pesos, mas el espacio de activaciones segun el tamano de la imagen.
- GPU recomendadas: no disponible; el diseno apunta a CPU y WebAssembly, no a aceleracion por GPU.
- Cabe en cualquier dispositivo con navegador moderno, incluidos moviles y portatiles de gama baja; el autor cita un portatil de 2019 como referencia.
- Opciones de despliegue: onnxruntime-web (navegador), con `threads: 1` para WebAssembly de un solo hilo; los archivos ONNX son compatibles con otros runtimes de ONNX, aunque la documentacion solo cubre el navegador.
- Latencia y throughput: unos 10 segundos por pagina con la red pequena en un hilo WebAssembly de un portatil de 2019; seg_net es entre 15 y 25 veces mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Precision (pitch / pitch+duracion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scoredit-symbols-small-v2 | 1,75 M | CNN destilada, ONNX | 83,3 % / 73,0 % | MIT | Hugging Face |
| oemer seg_net (incluido en este repo) | No disponible | CNN de segmentacion, ONNX | ~80 % / ~72 % | MIT | Hugging Face y GitHub |
| oemer original (BreezeWhite) | No disponible | Pipeline completo con unet_big | No disponible en la informacion | MIT | GitHub |
| Modelos OMR comerciales (Audiveris, PhotoScore) | No disponible | Pipeline completo de escritorio | No disponible | Propietaria | Comercial |

No se dispone de datos de benchmarks comparables de otros modelos OMR en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado es un borrador a corregir: la precision de pitch y duracion ronda el 70-74 %, insuficiente para transcripcion automatica sin revision humana.
- La red de pentagramas de oemer (unet_big) no se incluye por la licencia no comercial de CVC-MUSCIMA; la deteccion de pentagramas depende del procesamiento de imagen de scoredit.
- La red pequena se entreno con paginas renderizadas y dano simulado, no con escaneos reales diversos; puede degradarse con fuentes musicales no vistas o condiciones de escaneo atipicas.
- La destilacion usa la salida de seg_net como etiqueta, por lo que hereda sus sesgos y errores sistematicos.
- La v2 detecta "casi todos" los puntos de aumento y "la mayoria" de los tresillos impresos, segun el autor: no hay garantia de exhaustividad.
- Los clasificadores SVM exportados a JSON no se han reentrenado; su comportamiento en dominios distintos a DeepScoresV2 no esta documentado.
- No hay datos de sesgo demografico ni linguistico porque el modelo no procesa texto ni personas; el sesgo relevante es el de la notacion musical representada en el corpus de entrenamiento (predominio de Lieder, cuartetos y guitarra).
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las licencias de los datasets de origen (OpenScore CC0, OpenSheetMusicDisplay BSD-3, DeepScoresV2 CC BY 4.0) si se redistribuyen datos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hikashop-nicolas/scoredit-scan
- Repositorio scoredit: https://github.com/hikashop-nicolas/scoredit
- Repositorio Omnitext: https://github.com/hikashop-nicolas/omnitext
- oemer (BreezeWhite): https://github.com/BreezeWhite/oemer
- OpenScore: https://openscore.org/
- DeepScoresV2: https://zenodo.org/record/4012193
