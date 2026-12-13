# kzome/manga-cleaner

## Resumen

Manga Cleaner es un pipeline de limpieza de texto para páginas de manga y cómic desarrollado por el usuario kzome y publicado en Hugging Face bajo el identificador `kzome/manga-cleaner`. No se trata de un modelo de lenguaje generativo, sino de un sistema compuesto por dos modelos de visión por computador empaquetados junto con una aplicación Gradio lista para ejecutar: un detector de texto basado en comic-text-detector exportado a ONNX y un modelo de inpainting LaMa en formato TorchScript. El repositorio ocupa aproximadamente 0,3 GB e incluye tanto los pesos como el código de inferencia y la interfaz web bilingüe en árabe e inglés.

El problema que resuelve es concreto y muy demandado en el ecosistema del escaneo y la traducción de manga: eliminar los globos de diálogo, efectos sonoros y cajas de narración de una página y reconstruir el fondo de forma plausible, de modo que el resultado pueda usarse para rotular una traducción, para archivado o para redistribución limpia. La innovación práctica no está en un modelo nuevo, sino en la orquestación: se combina una vía rápida de relleno con el color mediano del entorno para fondos planos (globos blancos, paneles lisos) y una vía de inpainting con LaMa solo cuando el fondo es complejo, lo que reduce coste computacional sin sacrificar calidad donde importa.

Es relevante ahora porque automatiza una tarea que tradicionalmente se hacía a mano en herramientas de edición de imagen, y porque su empaquetado (Space, cuaderno de Colab, scripts para Windows, túneles de Cloudflare) está pensado para que un usuario sin experiencia en visión por computador pueda ejecutarlo en local o compartirlo. No hay información sobre el tamaño en parámetros de los modelos ni sobre datos de entrenamiento propios, ya que ambos componentes son modelos de terceros reutilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de texto CNN (comic-text-detector, exportado a ONNX y ejecutado vía OpenCV DNN) + inpainting con LaMa (TorchScript) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en ONNX (~90 MB) y TorchScript (~196 MB) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje; la interfaz de la app está en árabe e inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`data/comictextdetector.pt.onnx`) y TorchScript (`data/big-lama.pt`) |

## Arquitectura y entrenamiento

El sistema es un pipeline, no un modelo único. La primera etapa es el detector de texto de comic-text-detector, una red convolucional entrenada para segmentar regiones de texto en páginas de cómic y manga, distribuida aquí como grafo ONNX de unos 90 MB y ejecutada mediante el módulo DNN de OpenCV. La segunda etapa es LaMa (Large Mask Inpainting), un modelo de inpainting basado en convoluciones con arquitectura de tipo U-Net con dilatación y percepción de Fourier, distribuido como TorchScript de unos 196 MB y cargado por un envoltorio mínimo propio (`lama.py`). No se aportan datos sobre el número de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO, porque no aplican a este tipo de modelos y porque el autor no documenta reentrenamiento alguno: reutiliza pesos de terceros.

La contribución técnica propia está en la lógica de `cleaner.py`: tras la detección se dilata la máscara según el parámetro de grosor, se fusionan regiones cercanas para que el inpainter vea un bloque único, y se decide por región entre dos estrategias. Si la desviación de color en el borde de la región está por debajo de un umbral configurable, se rellena con el color mediano de los píxeles circundantes, lo que es rápido y sin pérdida de detalle en globos blancos y paneles lisos. Si el fondo es complejo (ilustración, degradados), se recorta la región con un margen de contexto y se pasa a LaMa. La salida es un ZIP de páginas limpias en PNG o JPG más una previsualización con superposición roja de lo borrado.

## Capacidades

- Detección de regiones de texto en páginas de manga y cómic: globos de diálogo, efectos sonoros y cajas de narración.
- Eliminación del texto detectado mediante relleno por color mediano en fondos planos.
- Reconstrucción de fondo complejo mediante inpainting con LaMa en regiones con ilustración o degradados.
- Fusión de regiones de texto próximas para tratarlas como un solo bloque de inpainting.
- Procesamiento por lotes: acepta una página suelta o un ZIP de páginas y devuelve un ZIP con los resultados.
- Generación de previsualización con superposición roja que muestra exactamente qué se ha borrado.
- Interfaz web Gradio bilingüe en árabe e inglés, con controles de grosor de máscara, distancia de fusión, margen de contexto y umbral de fondo plano.
- Despliegue en múltiples modalidades: Space de Hugging Face, cuaderno de Colab con enlace público temporal, ejecución local en Windows mediante `setup.bat`/`run.bat`, compartición en LAN con `share.bat` y exposición por túnel de Cloudflare con `tunnel.bat`.
- No soporta tool calling, razonamiento multi-paso, agentes ni generación de texto: es exclusivamente un modelo de visión aplicado a limpieza de imágenes.

## Casos de uso

- Traducción y rotulación de manga: el pipeline limpia los globos originales y deja el fondo reconstruido, de modo que un rotulador pueda insertar el texto traducido sin restos del idioma de origen. Es adecuado porque separa la detección de texto del relleno y permite ajustar el grosor de máscara para capturar también los contornos de las letras.
- Escaneo y archivado de colecciones: para digitalizar tomos antiguos con ruido o texto superpuesto, el modo de relleno por color mediano restaura paneles lisos de forma prácticamente instantánea y sin artefactos, lo que abarata el procesamiento por lotes de cientos de páginas.
- Limpieza de efectos sonoros (SFX) integrados en la ilustración: al subir el grosor de máscara se cubren trazos de SFX dibujados sobre el dibujo, y LaMa reconstruye las líneas del fondo en las regiones complejas. Requiere revisar la previsualización roja para no dañar caras.
- Preparación de material para fan-traducciones y comunidades de scanlation: el cuaderno de Colab y el túnel de Cloudflare permiten que un grupo distribuido procese páginas sin infraestructura propia, compartiendo un enlace temporal mientras el cuaderno esté en ejecución.
- Creación de datasets de imagen limpia para entrenamiento: el par página original / página limpia más la máscara roja de previsualización sirve como dato supervisado para entrenar modelos de segmentación de texto o de inpainting específicos de cómic.
- Restauración de páginas para impresión o reedición: el modo de inpainting con contexto permite recuperar fondos con degradados y tramas de semitono, algo que un simple borrado con relleno plano destruiría.
- Integración en una herramienta de escritorio o servidor propio: al ser ONNX y TorchScript, ambos modelos se ejecutan sin depender del ecosistema de entrenamiento, y `cleaner.py` puede importarse desde otro script Python para automatizar flujos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de precisión de detección, IoU de máscaras ni calidad de inpainting (PSNR, SSIM, FID), y tampoco compara con alternativas. El único dato de rendimiento mencionado es cualitativo: la detección se ejecuta sobre OpenCV DNN, sin cifras de latencia o throughput publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño de los pesos (unos 90 MB en ONNX y 196 MB en TorchScript), el pipeline cabe holgadamente en GPUs de consumo, pero la model card no publica cifras de memoria ni de latencia.
- GPU recomendadas: no disponibles. El detector se ejecuta mediante OpenCV DNN, que puede correr en CPU, y LaMa en TorchScript puede usar CPU o GPU; el autor no especifica requisitos mínimos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, aunque no hay confirmación documentada ni lista de modelos probados (RTX 3060, 4090, etc.).
- Opciones de despliegue: aplicación Gradio propia (`app.py`), cuaderno de Colab (`Manga_Cleaner_Colab.ipynb`), ejecución local con `python app.py`, scripts de Windows (`setup.bat`, `run.bat`, `share.bat`, `tunnel.bat`), túnel de Cloudflare para acceso externo. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles. La model card solo indica que la detección corre sobre OpenCV DNN y que el relleno plano es la vía rápida frente al inpainting con LaMa.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kzome/manga-cleaner | Pipeline detección + inpainting | ~0,3 GB (ONNX + TorchScript) | Detección de texto de cómic y reconstrucción de fondo con vía rápida y LaMa | AGPL-3.0 | Hugging Face, Colab, local |
| comic-text-detector (Gue3bara) | Detector de texto | no disponible | Solo detección/segmentación de texto en cómic, sin reconstrucción | no disponible en la información | GitHub |
| LaMa (big-lama) | Inpainting | ~196 MB | Inpainting genérico de máscaras grandes, sin detección específica de texto | no disponible en la información | Pesos TorchScript incluidos aquí |

No se dispone de datos de benchmarks ni de otros pipelines equivalentes documentados en la información proporcionada, por lo que la comparación se limita a los componentes que este repositorio reutiliza.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en red de una versión modificada obliga a liberar el código fuente correspondiente; conviene revisar las implicaciones antes de integrarlo en un servicio comercial o en un producto propietario.
- El modelo no procesa lenguaje: no hay soporte multilingüe, tool calling ni razonamiento; cualquier expectativa de modelo generativo es errónea.
- Riesgo de dañar la ilustración: si el grosor de máscara es demasiado alto, el inpainting puede borrar caras, líneas o tramas; la model card recomienda bajarlo o subir el umbral de fondo plano y usar la previsualización roja para verificarlo.
- Riesgo de texto superviviente: si el grosor de máscara es bajo, quedan restos de letras o contornos; exige ajuste manual por tipo de página.
- Sin métricas publicadas: no hay benchmarks de precisión ni de calidad de reconstrucción, por lo que la evaluación depende de inspección visual.
- Dependencia de modelos de terceros: la calidad final está acotada por comic-text-detector y LaMa, cuyos datos de entrenamiento, sesgos y limitaciones no se documentan en este repositorio.
- Idiomas de la interfaz limitados a árabe e inglés: aunque el modelo no procesa texto, la app no está localizada al castellano.
- Exposición en red: `share.bat` y `tunnel.bat` publican la app y envían las páginas a través de la máquina que la ejecuta; la model card advierte de compartir solo con personas de confianza.
- Sin información sobre sesgos: al ser un modelo de visión aplicado a imágenes, los posibles sesgos se refieren a estilos de dibujo (manga japonés, cómic occidental, árabe) y no están evaluados en la documentación disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kzome/manga-cleaner
- Repositorio de comic-text-detector: https://github.com/Gue3bara/comic-text-detector
- Cuaderno de Colab: https://huggingface.co/kzome/manga-cleaner/blob/main/Manga_Cleaner_Colab.ipynb
- Documentación de Cloudflare Tunnel: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/
- Paper de LaMa: no disponible en la información proporcionada
