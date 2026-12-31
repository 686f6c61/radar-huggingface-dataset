# made23/Blip

## Resumen

Blip es un paquete de redaccion de datos personales (PII) para capturas de pantalla y retransmisiones en directo, publicado por el usuario made23 bajo licencia Apache-2.0. Se distribuye como cinco modelos ONNX en FP16 junto con vocabularios, diccionarios y un manifiesto, con un total de 49.138.082 bytes (49,14 MB) y 24,15 millones de parametros ONNX. El objetivo es detectar regiones sensibles en fotogramas de video y devolver cajas delimitadoras para que la aplicacion anfitriona las enmascare antes de guardar o enviar el fotograma, sin depender de la nube ni de CUDA.

La relevancia del proyecto radica en su enfoque de inferencia totalmente local: funciona con ONNX Runtime sobre DirectML (Windows) y CoreML, y se integra en grabadores y pipelines de video (OBS, ffmpeg, exportadores). El autor reporta resultados en el benchmark StreamBench 1.1 con 94,34 en Classic, 90,03 en Street y un 100,00% de limpieza en el conjunto Clean de 100 clips, con latencias de alrededor de 1 ms p50 en un portatil con RTX 4060.

Aunque el pipeline declarado en Hugging Face es image-segmentation, la salida descrita en la model card son cajas rectangulares (x, y, width, height) y no mascaras, y el paquete combina deteccion visual con un modulo textual independiente de puntuacion de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detectores ONNX empaquetados; se mencionan OmniDet db_prob y UniDetV4-Lite; el nombre "Blip" no corresponde al BLIP multimodal de Hugging Face) |
| Parametros totales | 24,15 millones de parametros ONNX en el paquete; el tamano del repositorio en disco es de 1,0 GB |
| Parametros activos | no aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (los cinco modelos ONNX se distribuyen en FP16); no se declaran otras variantes |
| Idiomas soportados | no disponible en los metadatos de Hugging Face; la model card no lista idiomas |
| Licencia | Apache-2.0 (se incluyen LICENSE y THIRD_PARTY_NOTICES.txt en el paquete) |
| Formato de pesos | ONNX (FP16), con vocabularios, diccionarios y manifiesto; se mencionan DirectML y CoreML como ejecutores |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de los cinco modelos ONNX ni detalla el proceso de entrenamiento, el volumen de datos ni el uso de RLHF o DPO. La informacion disponible indica que el paquete incluye dos rutas de deteccion de escritorio: OmniDet db_prob con resolucion de entrada 608x1088 y UniDetV4-Lite con 736x1280, seleccionable mediante la variable BLIP_DESKTOP_DET=unidet. Ademas se incluye una libreria de puntuacion de privacidad textual (text-lib) sin modelos, sin GPU y sin red, con ejemplos en C, Python, C# y Rust.

El flujo de inferencia es hibrido: los modelos visuales generan cajas delimitadoras por fotograma y el componente textual puntua lineas o localiza fragmentos sensibles. La card menciona de forma indirecta mecanismos de estabilizacion temporal en los perfiles "Extra Safe" y "Instant" (ventanas como u[0,+250ms], AffWarp[-12,+15] con histresis o AffHold[-15,0] con ov55), aunque no se describe la implementacion interna de esos perfiles. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de regiones con informacion personal en fotogramas de pantalla y transmisiones, devolviendo cajas (x, y, width, height) en pixeles con origen en la esquina superior izquierda.
- Enmascarado delegado: el modelo no aplica la mascara; la aplicacion anfitriona debe hacerlo antes de guardar o enviar el fotograma.
- Perfiles de operacion "Extra Safe" y "Instant", orientados respectivamente a mayor sensibilidad y menor latencia.
- Puntuacion de privacidad textual independiente con text-lib: evaluar una linea o localizar fragmentos ocultos en microsegundos en Windows, Linux y macOS.
- Inferencia local sin PyTorch, sin toolkit de CUDA y sin API remota; en Windows con ONNX Runtime y DirectML y con soporte declarado para CoreML.
- Integracion mediante proceso auxiliar (BlipPipe.exe), cliente Python (blip_easy.py), biblioteca .NET (Made23.Blip.dll) y ejemplos para Node y pipelines de ffmpeg.
- Ejecucion en memoria baja: el paquete completo ocupa aproximadamente 49,14 MB en disco y el DLL final 659.968 bytes en la compilacion referenciada.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni capacidades generativas de lenguaje.

## Casos de uso

- Grabacion de pantalla con ocultacion automatica de datos: el modelo devuelve cajas por fotograma a ~1 ms p50 en 1080p y la herramienta de captura las difumina antes de escribir el archivo, evitando subir imagenes a un servicio externo.
- Retransmisiones en directo en OBS: un script en OBS invocaria BlipPipe.exe con cada fotograma y aplicaria una mascara sobre las cajas antes de la salida al streaming, con el perfil Instant para no anadir latencia visible.
- Exportacion con ffmpeg: la card describe pipelines de ffmpeg que pasan fotogramas al proceso de Blip y aplican filtros de difuminado sobre las coordenadas devueltas, util para sanear archivos grabados antes de publicarlos.
- Aplicaciones de escritorio en C#: Made23.Blip.dll se referencia en proceso, con un ejemplo de cinco lineas, para anadir redaccion a un grabador existente sin dependencias de red ni de CUDA.
- Censura de datos en cadenas de tratamiento documental: la libreria text-lib puntua lineas y localiza fragmentos sensibles en microsegundos, adecuada para filtrar registros de texto antes de almacenarlos en disco.
- Portales y terminales interactivas kiosco: en un entorno controlado con DirectML o CoreML se puede redactar la pantalla en vivo antes de monitorizar o compartir una sesion, dado el bajo coste de inferencia y el requisito de cero llamadas a la nube.
- Cumplimiento y privacidad por diseno: por estar bajo Apache-2.0 y ejecutarse localmente, encaja en organizaciones que exigen que los datos personales no abandonen el equipo del usuario, aunque debe validarse su tasa de falsos positivos y negativos antes de produccion.

## Benchmarks y rendimiento

Los resultados de la model card corresponden a StreamBench 1.1 public dev (16 clips Classic, 10 clips Street y 100 clips Clean), ejecutados en una RTX 4060 Laptop con DirectML. Las filas comparadoras provienen de CSV publicados y hasheados de StreamBench 1.1 (21 clips Classic y 30 clips Street ocultos), por lo que las particiones no son identicas.

| Sistema | Classic | Street | Clean (100% - FP%) | Particion |
|---|---:|---:|---:|---|
| Blip (Extra Safe) | 94,34 (23/663 lk) | 90,03 (11/214 lk) | 100,00% (0/100) | dev publico, DirectML |
| Blip (Instant) | 90,89 (44/663 lk) | 85,33 (25/214 lk) | 100,00% (0/100) | dev publico, DirectML |
| Heka Guard Light | 74,48 (132/518 lk) | 82,69 (92/753 lk) | 99,46% (Guard 10.3) | 21/30/100 ocultos, hasheados |
| Heka Guard | 74,31 | 82,36 | no disponible | 21/30 ocultos, hasheados |
| GLiNER2 + OCR | 38,15 | 20,58 | no disponible | hashed |
| NVIDIA GLiNER-PII + OCR | 36,77 | 28,88 | no disponible | hashed |
| OpenAI Privacy Filter + OCR | 34,87 | 12,22 | no disponible | hashed |
| OCR + reglas | 29,69 | 0,00 | no disponible | hashed |
| Video Redactor | 17,98 | 0,00 | no disponible | hashed |
| Microsoft Presidio + OCR | 16,65 | 12,27 | no disponible | hashed |
| OBS YTSucks + OCR | 15,07 | 0,00 | no disponible | hashed |

Latencia reportada en RTX 4060 Laptop con Made23.Blip.dll (DirectML, 1080p, DLL de 659.968 bytes, SHA-256 4F512BD1ECDE...), medianas de un lote de tres ejecuciones:

| Detector | Entrada | Inactivo p50 / p95 | Cambios de escena p50 / p95 |
|---|---|---|---|
| OmniDet db_prob (por defecto) | 608x1088 | 0,97 ms / 1,40 ms | 5,05 ms / 6,89 ms (peor ejecucion 5,31 / 9,40 ms) |
| UniDetV4-Lite (opt-in, BLIP_DESKTOP_DET=unidet) | 736x1280 | 1,14 ms / 1,65 ms | 29,57 ms / 38,00 ms |

Notas de honestidad incluidas por el autor: el grafico de la card muestra un valor antiguo de 4 enmascarados en Clean 100; el resultado final verificado es 0 de 100. La cifra de latencia de Blink es una afirmacion de terceros no verificada. El conjunto Classic-16 completo no se volvio a ejecutar contra el DLL en C# reconstruido tras cambiar las guardas de falsos positivos en Clean. Las particiones dev y ocultas son distintas, de modo que la comparacion con las filas hasheadas no es estrictamente equivalente.

## Requisitos de hardware

- Tamano total del paquete: 49,14 MB en ONNX FP16 (24,15 millones de parametros ONNX); el repositorio en Hugging Face ocupa 1,0 GB e incluye artefactos adicionales.
- VRAM: no se indica una cifra explicita; por el tamano de los pesos (decenas de MB) es compatible con GPUs de gama baja y con ejecucion en CPU mediante ONNX Runtime, aunque no se publican mediciones de CPU.
- Las mediciones publicadas se hicieron en una RTX 4060 Laptop, que ejecuta 1080p en ~1 ms p50 con OmniDet db_prob y ~1,14 ms p50 con UniDetV4-Lite (en reposo).
- Opciones de ejecucion: ONNX Runtime con DirectML en Windows y CoreML; no se requieren PyTorch ni toolkit de CUDA.
- Formatos de despliegue y paquetes: Blip-Windows-x64.zip, Blip-Integration-Kit.zip (BlipPipe.exe, blip_easy.py, ejemplo C#), Made23.Blip.dll y blip-text-lib.zip.
- Throughput: no se publica un valor de fotogramas por segundo; a partir de las latencias, el detector principal admite decenas o centenares de fotogramas por segundo en la GPU citada, pero no se reporta una tasa medida.
- No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, dado que el paquete no es un modelo generativo de lenguaje.

## Comparativa con modelos similares

| Sistema | Enfoque | Licencia | Clasificacion Classic / Street / Clean | Disponibilidad |
|---|---|---|---|---|
| Blip | Detectores ONNX FP16 locales + libreria textual | Apache-2.0 | 94,34 / 90,03 / 100,00% (dev publico) | Hugging Face (made23/Blip) |
| Heka Guard Light | Filtro de privacidad evaluado por StreamBench | no disponible | 74,48 / 82,69 / 99,46% (oculto) | CSVs de StreamBench |
| GLiNER2 + OCR | Los etiquetado de entidades + OCR | no disponible | 38,15 / 20,58 / no disponible | CSVs de StreamBench |
| NVIDIA GLiNER-PII + OCR | Deteccion de PII con OCR | no disponible | 36,77 / 28,88 / no disponible | CSVs de StreamBench |
| Microsoft Presidio + OCR | Reglas y reconocedores + OCR | no disponible | 16,65 / 12,27 / no disponible | CSVs de StreamBench |

La comparacion no es homogenea: Blip reporta resultados sobre clips dev publicos mientras las filas comparatorias corresponden a particiones ocultas hasheadas, y los sistemas basados en OCR no tienen valor de Clean. Las metricas de Blip cubren redaccion visual de pantalla, no comprension de lenguaje, por lo que no es comparable con el BLIP original de imagen-texto.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo ni composicion demografica de los datos, por lo que no puede evaluarse el comportamiento diferencial por tipo de contenido.
- Riesgo de errores: el sistema devuelve cajas y no aplica mascaras; un recorte incorrecto o una caja ausente puede exponer datos personales. La card no publica tasas de falsos negativos detalladas por categoria.
- La evaluacion de Clean 100 se reejecuto tras anadir guardas contra falsos positivos y esas guardas se replicaron al DLL en C#, pero la evaluacion Classic-16 completa no se repitio contra el DLL reconstruido.
- Las cifras de Classic y Street de Blip provienen de clips dev publicos, no de las particiones ocultas de StreamBench, y la comparacion contra Heka Guard Light es por tanto imperfecta.
- La latencia de Blink citada en el grafico es una afirmacion de terceros no verificada; el propio autor lo advierte.
- Idiomas no declarados: la card no especifica el conjunto de idiomas soportados, lo que limita su uso en pantallas o transcripciones en idiomas distintos del contenido evaluado.
- Dependencias de plataforma: las mediciones y el DLL se dirigen a Windows con DirectML; el soporte CoreML y de text-lib en macOS y Linux se menciona, pero no acompanan mediciones de rendimiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; incluye LICENSE y THIRD_PARTY_NOTICES.txt, cuyas condiciones de terceros conviene revisar.
- Escasa madurez del repositorio: 0 descargas, 2 likes, creado el 27 de diciembre de 2026, sin publicacion asociada, sin metadatos de idioma y con un nombre que no describe la funcion real del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/made23/Blip
- Model weights y codigo (misma URL indicada en la card): https://huggingface.co/made23/Blip
- Paquete para Windows: https://huggingface.co/made23/Blip/blob/main/Blip-Windows-x64.zip
- Guia rapida de Windows: https://huggingface.co/made23/Blip/blob/main/WINDOWS_QUICKSTART.md
- Notas de benchmarks: https://huggingface.co/made23/Blip/blob/main/BENCHMARKS.md
- Kit de integracion: https://huggingface.co/made23/Blip/blob/main/Blip-Integration-Kit.zip
- Guia de integracion: https://huggingface.co/made23/Blip/blob/main/INTEGRATE.md
- Cliente Python: https://huggingface.co/made23/Blip/blob/main/blip_easy.py
- Libreria textual de privacidad: https://huggingface.co/made23/Blip/tree/main/text-lib
- Paquete de la libreria textual: https://huggingface.co/made23/Blip/blob/main/blip-text-lib.zip
