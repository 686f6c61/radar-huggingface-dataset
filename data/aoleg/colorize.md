# aoleg/colorize

## Resumen

aoleg/colorize es un repositorio de pesos para colorizacion de fotografias en blanco y negro y restauracion de color, publicado por aoleg el 20 de diciembre de 2026. No es un modelo unico, sino un paquete de tres checkpoints DDColor-L (convertidos a safetensors en bfloat16) y siete adaptadores LoRA para Kandinsky ImageSR 2.0, todos en el formato que carga la aplicacion de escritorio SR Upscale.

Su relevancia es de infraestructura mas que de investigacion: los pesos originales de DDColor se distribuyen como pickles de PyTorch, y este repositorio los reempaqueta con nombres de tensor y metadatos compatibles con un motor CUDA en C++, ademas de anadir un ajuste fino especifico para fotografias de epoca (1950-1980) entrenado sobre el archivo PastVu. El repo ocupa 3,7 GB.

La licencia de los pesos DDColor es Apache-2.0, pero la aplicacion SR Upscale es MIT y esta restringida a Windows 11 de 64 bits y GPU GeForce RTX 30 o superior, lo que condiciona su uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor-L (decodificadores duales, imagen a imagen); adaptadores LoRA sobre Kandinsky ImageSR 2.0 |
| Parametros totales | no disponible (repo de 3,7 GB; DDColor-L y adaptadores sobre un modelo base de 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | bfloat16 en safetensors (sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (modelo de imagen, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

Los tres archivos principales son DDColor-L, el modelo presentado en "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders" (Kang et al., ICCV 2023), que predice cromaticidad sobre una imagen en escala de grises mediante dos decodificadores acoplados: uno para color y otro para la representacion estructural de la imagen. Los pesos de partida son `piddnad/ddcolor_artistic` (entrenado sobre ImageNet mas datos privados) y `piddnad/ddcolor_modelscope` (entrenado sobre ImageNet).

El repositorio realiza tres cambios sobre los originales: conversion de pickle de PyTorch a safetensors en bfloat16 con metadatos para el motor de SR Upscale; un ajuste fino del checkpoint artistico, llamado `old-photos-1.safetensors`, sobre fotografias en color del archivo PastVu y un conjunto de fotografias de transporte de epoca, transformadas a gris simulando la respuesta de pelicula, y entrenado tambien para el pase local por mosaicos de la aplicacion.

Los siete adaptadores de la carpeta `adapters` no derivan de DDColor: son LoRA sobre Kandinsky ImageSR 2.0 (4B, licencia MIT) que requieren sus pesos para ejecutarse. No se publican detalles de hiperparametros, numero de imagenes, epocas ni funcion de perdida.

## Capacidades

- Colorizacion automatica de fotografias en blanco y negro en dos estilos: Artistic (color vivo, DDColor-L) y Natural (color contenido, pesos ModelScope).
- Restauracion de fotografias de epoca: el checkpoint Old photos esta especializado en pelicula en blanco y negro y virada de los anos 1950-1980.
- Colorizacion con apariencia de pelicula antigua (Vintage film y Vintage film 2) y con aspecto fotografico moderno (Modern look) mediante adaptadores LoRA.
- Recuperacion de tonos: devuelve informacion a blancos quemados y negros empastados y abre diapositivas oscuras (Recover tones 2).
- Recuperacion de color en fotografias desvaidas o con tinte (Faded photos).
- Colorizacion guiada por el color residual (Guided color), con resultado no necesariamente fiel al original; no ejecutable en SR Upscale 0.4.0.
- Recuperacion experimental de cielos sobreexpuestos (Sky recovery, trial 3).
- No ofrece generacion de texto, razonamiento, codigo, tool calling, agentes, vision por comprension ni capacidades multilingues: es un modelo de imagen a imagen.

## Casos de uso

- Digitalizacion de archivos fotograficos historicos: aplicar el checkpoint Old photos a escaneos de pelicula en blanco y negro o virada de los anos 1950-1980 para obtener una referencia en color, usando el pase por mosaicos que la aplicacion ya soporta en su entrenamiento.
- Restauracion de albumes familiares: combinar Recover tones 2 con Faded photos para recuperar primero el rango tonal de copias muy contrastadas o desvaidas y despues el color residual, antes de reescalar.
- Edicion y publicacion de fotografia antigua: el adaptador Vintage film permite una colorizacion deliberadamente amortiguada y calida, adecuada para reproduccion editorial, frente al look limpio y neutro de Modern look.
- Integracion en un flujo de reescalado: SR Upscale aplica Kandinsky ImageSR 2.0 y las colorizaciones en un unico proceso C++ con CUDA, sin dependencia de Python, lo que facilita el procesado por lotes en puesto de trabajo Windows.
- Recreacion de color a partir de pruebas de color parciales: Guided color utiliza los colores que quedan en la imagen como guia; es util cuando se conservan fragmentos sin decolorar pero no se busca replica exacta.
- Procesado de video en blanco y negro: la aplicacion declara soporte de reescalado de video, de modo que la colorizacion puede aplicarse fotograma a fotograma sobre material historico.
- Campo de pruebas para investigacion en colorizacion: al estar en safetensors y Apache-2.0, los tres checkpoints DDColor se pueden cargar fuera de la aplicacion para comparar estilos y evaluar el ajuste de dominio sobre PastVu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (LPIPS, FID, PSNR ni comparaciones frente a otros metodos de colorizacion).

## Requisitos de hardware

- Repositorio de 3,7 GB; los tres DDColor-L en bfloat16 requieren por si solos aproximadamente 3,5-4 GB de VRAM si se cargan completos, por estimacion a partir del tamano de los archivos (dato no confirmado en la documentacion).
- Los adaptadores LoRA requieren ademas los 4B de Kandinsky ImageSR 2.0, modulo base para el que no se publican requisitos de VRAM en esta informacion.
- GPU objetivo declarada para la aplicacion: GeForce RTX 30-series o superior. No se mencionan A100, H100 ni otras GPU de centro de datos.
- No cabe la ejecucion completa con los adaptadores en GPU consumer de gamas bajas; no hay datos de consumo en tarjetas de 8 GB.
- SR Upscale usa un motor CUDA propio en C++, sin Python; los modelos indican el indice, no requisitos de latencia ni throughput. No se han publicado cifras de velocidad.
- Opciones de despliegue distintas de SR Upscale (vLLM, llama.cpp, Ollama, TGI) no estan soportadas ni disponibles, al tratarse de un modelo de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| aoleg/colorize (DDColor-L + LoRA) | no disponible; repo de 3,7 GB | Colorizacion DDColor y LoRA sobre Kandinsky ImageSR 2.0 | Apache-2.0 | Hugging Face, safetensors, orientado a SR Upscale |
| piddnad/ddcolor_artistic | no disponible | DDColor-L artistico, origen de este repo | Apache-2.0 | Hugging Face, pesos en pickle de PyTorch |
| piddnad/ddcolor_modelscope | no disponible | DDColor-L natural, entrenado sobre ImageNet | Apache-2.0 | Hugging Face, pesos en pickle de PyTorch |
| kandinskylab/Kandinsky-ImageSR-2.0 | 4B | Superresolucion de imagen, base de los LoRA | MIT | Hugging Face |

No se dispone de resultados de benchmark publicados en la informacion proporcionada para establecer comparaciones de calidad entre estas alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion cromatica: la colorizacion de DDColor y de los LoRA es predictiva; los colores resultantes pueden diferir del original real de la escena, y la propia model card advierte de que Guided color puede separarse del original.
- El adaptador Sky recovery (trial 3) esta marcado como experimental y, segun el autor, tiene poco efecto en cielos totalmente blancos dentro de SR Upscale.
- Guided color no se ejecuta en SR Upscale 0.4.0: requiere una version posterior.
- Los adaptadores dependen de los pesos de 4B de Kandinsky ImageSR 2.0; sin ellos no funcionan.
- Restriccion de licencia del componente base: los pesos DDColor son Apache-2.0, pero Kandinsky ImageSR 2.0 es MIT, con obligacion de conservar el aviso de copyright en redistribuciones.
- Dependencia de plataforma: la aplicacion que consume estos pesos exige Windows 11 de 64 bits y GPU GeForce RTX 30-series o superior, sin soporte documentado para Linux ni macOS.
- No se documentan sesgos de dominio, composicion de los datos privados de artistic ni evaluacion cualitativa de los adaptadores; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No hay cuantizaciones alternativas ni requisitos de VRAM declarados, por lo que no puede planificarse su despliegue en hardware distinto del previsto sin prueba previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aoleg/colorize
- Carpeta de adaptadores: https://huggingface.co/aoleg/colorize/tree/main/adapters
- Aplicacion SR Upscale: https://github.com/aoleg/SR-Upscale
- Kandinsky ImageSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Codigo DDColor: https://github.com/piddnad/DDColor
- Pesos originales ddcolor_artistic: https://huggingface.co/piddnad/ddcolor_artistic
- Pesos originales ddcolor_modelscope: https://huggingface.co/piddnad/ddcolor_modelscope
