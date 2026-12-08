# bonsaiai/PP-OCRv6-small

## Resumen

PP-OCRv6-small es un modelo de reconocimiento óptico de caracteres (OCR) desarrollado originalmente por el equipo de PaddlePaddle y redistribuido por bonsaiai en un formato optimizado para unidades de procesamiento neuronal (NPU). El modelo realiza la tarea de image-to-text: detecta las líneas de texto presentes en una imagen y devuelve su contenido transcrito. Con solo 5,2 millones de parámetros, está disenado para ser extremadamente ligero y ejecutable en hardware de consumo.

La relevancia de esta ficha concreta radica en su empaquetado: bonsaiai ha convertido los pesos originales de PaddlePaddle (formato ONNX) a formatos nativos de Apple, incluyendo exportaciones Core AI para el Apple Neural Engine y paquetes Core ML para ejecución en CPU. Esto permite ejecutar OCR en cualquier Mac con macOS 27 o superior sin necesidad de convertir el modelo previamente, aprovechando la NPU del sistema.

El modelo cubre 50 idiomas, incluyendo japones, chino e ingles, y se distribuye bajo licencia Apache 2.0. No es un modelo de transformers ni de llama.cpp: requiere la herramienta bonsaiai para funcionar. Su reducido tamano (0,1 GB de repositorio, 0,09 GB de descarga en Apple Neural Engine) lo hace adecuado para aplicaciones de OCR en local con requisitos de memoria minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para deteccion y reconocimiento de texto (basada en PaddleOCR PP-OCRv6) |
| Parametros totales | 5,2 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto generativo) |
| Tipos de cuantizacion | FP16 (exportaciones Core AI y Core ML en fp16); pesos derivados cuantizados del modelo original |
| Idiomas soportados | 50 idiomas, incluyendo japones, chino e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (`.coreai`), Core ML (`.mlpackage`), archivos `.onnxpart` auxiliares |

## Arquitectura y entrenamiento

El modelo original PP-OCRv6-small de PaddlePaddle es un sistema OCR compuesto por dos etapas: un modulo de deteccion de texto (`det`) que localiza las regiones de texto en la imagen, y un modulo de reconocimiento (`rec`) que transcribe el contenido de cada region detectada. Las exportaciones incluidas en este repositorio reflejan esa separacion: hay tres variantes del detector con resoluciones de entrada distintas (1280x736, 736x1280 y 960x960) y siete variantes del reconocedor con diferentes configuraciones de lote y resolucion (desde 8x320x48 hasta 2x2560x48), todas en FP16.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens o las tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada. La model card indica que para conocer que hace el modelo y con que calidad se debe consultar la ficha del modelo original de PaddlePaddle. La innovacion principal de este repositorio no esta en el entrenamiento sino en la conversion: los pesos se han exportado a formatos nativos de Apple (Core AI para el Neural Engine y Core ML para CPU), con compilacion anticipada por chip (`coreai-h13g` para M1, `h14g` para M2, `h15g` para M3, `h16g` para M4, `h17g` para M5, y sus variantes c/s/d).

## Capacidades

- Deteccion de lineas de texto en imagenes con tres resoluciones de entrada configurables.
- Reconocimiento de texto (transcripcion) en 50 idiomas, incluyendo japones, chino e ingles.
- Ejecucion en Apple Neural Engine (todos los Mac con Core AI, macOS 27 o superior) y en CPU mediante Core ML.
- Compilacion anticipada por chip de Apple (M1 a M5 y variantes) para reducir la latencia de primera ejecucion.
- Ejecucion sin conversion previa: el repositorio contiene los artefactos listos para la NPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de texto).
- No dispone de modo thinking, vision general, audio ni capacidades multimodales mas alla del OCR.

## Casos de uso

- Digitalizacion de documentos en macOS: el modelo puede procesar imagenes de documentos escaneados o fotografias y extraer las lineas de texto, ejecutandose en el Neural Engine del Mac sin conexion a red. Es adecuado por su bajo consumo de memoria (0,45 GB en ejecucion) y su soporte de 50 idiomas.
- Extraccion de texto en aplicaciones de accesibilidad: integrado en una app de macOS, permite leer en voz alta el contenido de imagenes o capturas de pantalla en tiempo real, aprovechando la compilacion anticipada por chip para minimizar la latencia.
- Procesamiento por lotes de imagenes en servidores macOS: la variante Core ML para CPU permite ejecutar OCR en equipos sin NPU compatible, con paquetes de 0,01 GB por modulo y sin dependencia de ONNX Runtime.
- OCR multilingue en herramientas de traduccion: al cubrir 50 idiomas (japones, chino, ingles, etc.), el modelo puede alimentar pipelines de traduccion automatica extrayendo primero el texto de imagenes o capturas.
- Indexacion de contenido visual en aplicaciones de notas: un usuario fotografia una pizarra o un cartel y la app extrae el texto para incluirlo en la busqueda local, usando el detector de 960x960 para imagenes cuadradas o los de 1280x736 / 736x1280 segun la orientacion.
- Automatizacion de flujos de trabajo con capturas de pantalla: el modelo puede transcribir el texto de capturas generadas por scripts de automatizacion en macOS, integrándose en herramientas de productividad que necesitan leer interfaces de usuario.
- Preprocesamiento para pipelines de datos: extraer texto de imagenes antes de pasarlo a un modelo de lenguaje o a un sistema de busqueda, aprovechando que el OCR se ejecuta en local y con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada en ejecucion: 0,45 GB en Apple Neural Engine; el paquete Core ML para CPU ocupa aproximadamente 0,01 GB por modulo.
- GPU/NPU recomendadas: Apple Neural Engine en cualquier Mac con Core AI (macOS 27 o superior), con compilacion anticipada para M1, M2, M3, M4 y M5 (y variantes c/s/d).
- CPU: ejecutable en cualquier sistema operativo que soporte bonsaiai mediante los paquetes Core ML, sin necesidad de NPU.
- Memoria minima de la maquina: 8 GB para las configuraciones que bonsaiai selecciona con Apple Neural Engine.
- No requiere GPU dedicada (A100, H100, RTX 4090); esta orientado a hardware Apple.
- Opciones de despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-image ocr -m PP-OCRv6-small`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Descarga: 0,09 GB en Apple Neural Engine; el repositorio completo ocupa 0,1 GB.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| PP-OCRv6-small (bonsaiai) | 5,2 M | 50 | Core AI, Core ML | Apache 2.0 | Apple Neural Engine, CPU |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | 5,2 M (mismo modelo base) | 50 | ONNX | Apache 2.0 | CPU/GPU con ONNX Runtime |
| PP-OCRv6 (otras variantes de PaddlePaddle) | no disponible | no disponible | ONNX | Apache 2.0 | CPU/GPU |

La comparativa directa con alternativas de otros proveedores (como Tesseract o EasyOCR) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base de PaddlePaddle es el empaquetado para NPU de Apple y la ausencia de dependencia de ONNX Runtime en el caso de Core ML.

## Limitaciones y advertencias

- El modelo solo funciona con la herramienta bonsaiai; no es compatible con transformers, llama.cpp ni ONNX Runtime directamente. El `config.json` incluido es la lista de contenidos de bonsaiai, no una configuracion de transformers.
- Requiere macOS 27 o superior para aprovechar el Apple Neural Engine; en sistemas anteriores o sin NPU compatible se ejecuta en CPU mediante Core ML.
- Es un modelo de OCR, no un modelo generativo: no soporta razonamiento, tool calling, agentes ni generacion de texto libre.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o precision por idioma en la informacion proporcionada; se recomienda consultar la ficha del modelo original de PaddlePaddle.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivados estan cuantizados y sujetos a la misma licencia; se debe conservar el aviso de licencia original de PaddleOCR.
- El rendimiento en idiomas distintos de japones, chino e ingles no esta documentado en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-08) y las fechas de los artefactos (2026-12-03) indican que el ecosistema Core AI es reciente; la compatibilidad futura con versiones de macOS no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/PP-OCRv6-small
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR/blob/main/LICENSE
