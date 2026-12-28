# foliokestrel/haarlem-1675-line-ocr

## Resumen

foliokestrel/haarlem-1675-line-ocr es un modelo de OCR de líneas especializado en el periodico historico *Oprechte Haerlemsche courant* de 1675. Lo publica el usuario foliokestrel sobre el modelo base foliokestrel/folio-dutch-newspaper-ocr, una adaptacion centrada en neerlandes de un lector de lineas de periodico. Su tarea es concreta: recibe una linea horizontal recortada de un escaneo y devuelve la transcripcion, preservando la ortografia historica, mayusculas y puntuacion, y normalizando la s larga y las ligaduras habituales para facilitar la busqueda.

El modelo es pequeno: los metadatos del Hub indican 1.315.513 parametros en los pesos completos y un repositorio de aproximadamente 0,1 GB. Se distribuye en ONNX y safetensors, pensado para ejecutarse en CPU sin conexion con onnxruntime. Incluye scripts de inferencia para leer lineas recortadas (read_line.py) y paginas con cajas ALTO existentes (read_alto.py), junto con una variante cuantizada a int8 en el directorio cpu-int8.

Su relevancia practica esta en la digitalizacion de prensa del siglo XVII: permite transcribir lineas individuales de forma offline, automatizar el procesamiento de cajas ALTO de archivos como los de la Koninklijke Bibliotheek, y apoyar tareas de correccion y busqueda visual en escaneos donde el OCR convencional falla por tipografia y ortografia antiguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de transcripcion de lineas de imagen a texto; no se detalla en la informacion) |
| Parametros totales | 1.315.513 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | linea impresa; ventana de caracteres no disponible |
| Tipos de cuantizacion | ONNX int8 (directorio cpu-int8); pesos originales en safetensors/ONNX |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC BY-SA 4.0 (el repositorio incluye LICENSE-CODE y avisos adicionales) |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo ni el numero de capas, atencion o componentes del codificador visual. Lo que si se conoce es el flujo de trabajo: trabaja sobre recortes de linea horizontal y devuelve texto; admite lectura de lineas sueltas y de paginas completas cuando se le proporcionan las cajas de linea en formato ALTO XML de una pagina.

Sobre datos y entrenamiento: el modelo se deriva de foliokestrel/folio-dutch-newspaper-ocr (referenciado tambien como cuantizado en los tags como base_model:quantized) y esta asociado al dataset foliokestrel/haarlem-1675-newspaper-ocr. La evaluacion publicada usa 4.757 lineas elegibles de 14 numeros de 1675 separados por numero (held-out por issue), con 293.187 caracteres de referencia, y da igual peso a cada numero en el promedio de error de caracter por Issue. No se especifica numero de tokens de entrenamiento, composicion del dataset, ni si se uso RLHF, DPO o alguna fase de ajuste por preferencias; estos datos son no disponibles.

## Capacidades

- Transcripcion de lineas horizontales recortadas de escaneos de periodico historico en neerlandes.
- Preservacion de ortografia historica, mayusculas y puntuacion.
- Normalizacion de la s larga y de ligaduras habituales para hacer el texto buscable.
- Lectura por lotes de lineas recortadas en orden de lectura en un mismo proceso.
- Lectura de paginas completas con cajas de linea ALTO XML, devolviendo un registro JSON por linea con ID original, rectangulo, texto de archivo y nueva prediccion.
- Gestion de rectangulos rotados o invalidos: se omiten y se informa de su estado en la salida.
- Extension de cajas ALTO cortas (--extend-short-lines) estimando el borde derecho a partir de lineas vecinas y devolviendo ambos rectangulos.
- Ejecucion offline en CPU mediante onnxruntime.
- Utilidades complementarias en el repositorio: busqueda visual de palabras, busqueda de palabra exacta completa, busqueda de palabras divididas entre dos lineas y busqueda de citas de tres palabras.
- Edicion y correccion en hoja de revisión offline para comparar recortes impresos con dos lecturas de CPU.

## Casos de uso

- Digitalizacion de prensa historica: procesar las cajas ALTO de un numero completo (por ejemplo, las 152 cajas de la primera pagina del numero del 8 de febrero de 1674 de The National Archives, Kew) y generar un JSONL con una prediccion por linea para volcar a un buscador o a un sistema de catalogo.
- Transcripcion offline en entornos sin GPU ni red: el lector de CPU funciona con onnxruntime y un paquete de 5,34 MB de ficheros de repositorio, adecuado para investigacion documental en portatiles o puestos de archivo.
- Recuperacion de palabras que el OCR fallo: usar los scripts de busqueda visual sobre el escaneo y sus cajas ALTO; en el ejemplo V ennip del numero del 31 de mayo de 1672, la busqueda visual situa la linea fuente en el puesto 5 de 319, frente al puesto 141 en busqueda por palabra aproximada sobre el texto OCR.
- Revision de calidad por muestreo: abrir la hoja de correccion offline y comparar dos lecturas de CPU; en la evaluacion, revisar 957 de 4.757 lineas permitio encontrar 177 de las 610 lineas con al menos 20 % de error de caracter, frente a unas 118 que se esperarian con un muestreo aleatorio.
- Reconstruccion de lineas mal encuadradas: en un lote de 4.757 lineas de 1675, --extend-short-lines corrigio 143 cajas y redujo el error medio por numero del 10,49 % al 9,24 %, con solo cuatro lineas empeoradas.
- Busqueda de palabras divididas por salto de linea: localizar conjuntamente el final y el principio de una palabra (ejemplo con och- y tend en lineas sucesivas) para enlazar las dos mitades en un indice.
- Busqueda de citas concretas: localizar una cita de tres palabras en una linea impresa ejecutando la consulta contra el lector neerlandes general y la adaptacion de Haarlem, con enlace al escaneo, rectangulo de linea y ambas lecturas.

## Benchmarks y rendimiento

Los datos publicados se refieren al error de caracter por numero en el conjunto de prueba de 4.757 lineas de 14 numeros de 1675 (293.187 caracteres de referencia). No se reportan valores de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

| Experimento | Metrica | Resultado |
|---|---|---|
| Lote completo de 1675, cajas ALTO originales | Error de caracter medio por numero | 10,49 % |
| Lote completo de 1675, con --extend-short-lines | Error de caracter medio por numero | 9,24 % |
| Lote completo de 1675, con --extend-short-lines | Lineas con cajas modificadas | 143 de 4.757 (4 lineas con mas errores) |
| Revision de 957 lineas | Lineas con >= 20 % de error encontradas | 177 de 610 |

## Requisitos de hardware

- CPU suficiente: el modelo esta disenado para inferencia offline en CPU con onnxruntime; no requiere GPU.
- VRAM estimada: no aplica para la ejecucion CPU; no se proporcionan requisitos de VRAM para despliegue en GPU.
- GPU recomendadas: no disponible (no se documenta uso de GPU para este modelo).
- Consumer GPU: el modelo cabe en cualquier equipo, incluso sin GPU, dado su tamano de 1,3 millones de parametros.
- Opciones de despliegue: onnxruntime (variable cpu-int8 para la version cuantizada int8), scripts read_line.py y read_alto.py sobre ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un OCR de este tipo.
- Latencia y throughput: se mencionan tiempos de CPU en evaluation/cpu-int8/README.md, pero sus valores no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La comparativa relevante en el propio repositorio se limita al lector general neerlandes y a esta adaptacion de Haarlem, que leen las mismas 4.757 lineas y se evaluan con el mismo criterio de error de caracter por numero; las cifras concretas de cada uno no estan disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| foliokestrel/haarlem-1675-line-ocr | 1.315.513 | linea impresa (ventana en caracteres no disponible) | CC BY-SA 4.0 | Hugging Face |
| foliokestrel/folio-dutch-newspaper-ocr (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros OCR de prensa historica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que, para trabajos que dependan de un nombre, un numero o una cita, la transcripcion debe verificarse contra el escaneo.
- Error de caracter medio por numero de alrededor del 9,24 % tras la extension de cajas; existe riesgo real de errores de caracter y de palabra, y en la revision manual se encontraron 610 lineas con al menos 20 % de error entre 4.757.
- La caja ALTO original puede cortar el texto (ejemplo documentado con la palabra *Armee*); hay que usar la opcion de extension o revisar manualmente en esos casos.
- Sesgo y cobertura limitados al dominio: neerlandes de 1675, una publicacion concreta y tipografia de la epoca; no hay datos sobre su generalizacion a otros periodicos, siglos o idiomas.
- Riesgo de alucinacion de texto plausible en tipografia degradada o lineas incompletas: la evaluacion indica que la mejor lectura puede fallar aunque el modelo devuelva una transcripcion fluida.
- Licencia CC BY-SA 4.0: la reatribucion y la puesta a disposicion bajo la misma licencia son condiciones a tener en cuenta en produccion; el repositorio incluye avisos adicionales (NOTICE.md, INITIALIZER-NOTICE.md, DUTCH-INITIALIZER-NOTICE.md) que deben revisarse antes del uso comercial.
- El repositorio contiene codigo (LICENSE-CODE) con una licencia distinta de la del modelo; conviene separar ambas condiciones.
- Determinadas funciones requieren dependencias adicionales: la entrada JPEG 2000 necesita Pillow compilado con soporte OpenJPEG.
- No se documentan limitaciones especificas sobre el numero de lineas por proceso, memoria maxima ni requisitos minimos de CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Dataset de escaneos y cajas de linea: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Lector compacto ONNX en CPU: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/cpu-int8/README.md
- Evaluacion CPU int8: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/cpu-int8/README.md
- Evaluacion de anchura de linea: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/line-width/README.md
- Hoja de correccion offline: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/proofreading/README.md
- Busqueda de palabras: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/word-search/README.md
- Busqueda de palabra completa: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/whole-word/README.md
- Busqueda de palabras divididas: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/split-word-search/README.md
- Busqueda de citas: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/quotation-search/README.md
- Pasajes devueltos en primer lugar: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/quotation-search/returned-passages/README.md
- Resultado de busqueda de octubre de 1675: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/haarlem-1675/index.html#q=versch&month=1675-10&body=1&haarlem=1&line=010927556%2F1%2FP1_TL00140
- Ejemplo de linea de febrero en el navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?reader=haarlem&example=1675
- Busqueda de V ennip en el numero de 1672: https://foliokestrel-folio-find.static.hf.space/word-search/haarlem-1672/index.html?q=Vennip
