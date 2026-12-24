# justindal/sharp-depthpro2-photo-coreml

## Resumen

sharp-depthpro2-photo-coreml es una coleccion de paquetes Core ML (`.mlpackage`) derivados del modelo Depth Pro 2 de Apple Machine Learning Research, publicada por el usuario justindal. Resuelve la estimacion de profundidad monoculo a partir de una sola imagen fija (single-frame), devolviendo un mapa de profundidad inversa normalizado por la longitud focal, lo que permite reconstruir distancias metricas si se conoce `f_px`. El repositorio ocupa 5,3 GB e incluye cuatro variantes de tamano (s, b, l, h) con cinco funciones de resolucion cada una.

La relevancia de esta publicacion es practica: son los paquetes que la aplicacion Sharp descarga para medir profundidad en fotografias, y a diferencia de los paquetes Core ML oficiales de Apple (16:9 y ventana de 4 fotogramas para video), estos estan preparados para fotos con proporciones 4:3, 3:4, 16:9, 9:16 y 1:1, de modo que la imagen se procesa completa en lugar de recortarse por el centro. La conversion se hizo con el exportador upstream `demo/export` (coremltools 9.0) sobre el commit `aa389cbb0b74341664ed663a0966c859905cd6c0`, con ventana de un fotograma (`-w 1`) y sin modificar los pesos.

La licencia es Apple Machine Learning Research Model License Agreement (`apple-amlr`), restringida a investigacion no comercial. El modelo no esta fabricado, soportado ni respaldado por Apple; se trata de un derivado no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de estimacion de profundidad monoculo de un solo fotograma; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible (cuatro variantes s, b, l, h; numero de parametros no especificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision; ventana de 1 fotograma) |
| Tipos de cuantizacion | no disponible; entrada en float16 y salida de profundidad inversa con la forma `(1, H, W)` |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement), solo investigacion no comercial |
| Formato de pesos | Core ML `.mlpackage` (packages: `depthpro2-s_w1`, `depthpro2-b_w1`, `depthpro2-l_w1`, `depthpro2-h_w1`) |

Resoluciones de entrada soportadas por paquete (H x W): 768x1024, 1024x768, 576x1024, 1024x576 y 896x896, exportadas como funciones `res_1024x768`, `res_768x1024`, `res_1024x576`, `res_576x1024` y `res_896x896`. Entrada `frame`: float16 `(1, 3, H, W)`, RGB en [0, 1]. Salida `inverse_depth`: `(1, H, W)`. Conversion de profundidad a metros: `metros = f_px / (W * inverse_depth)`.

## Arquitectura y entrenamiento

No se dispone de informacion publicada en este repositorio sobre la arquitectura interna de Depth Pro 2 (tipo de backbone, mecanismo de atencion, numero de capas o componente de prediccion de focal). Lo unico documentado en la model card es que los paquetes son conversiones de los pesos originales de Depth Pro 2 sin cambios en los pesos: la unica modificacion es la conversion a Core ML con el exportador upstream `demo/export`, usando coremltools 9.0 en el commit `aa389cbb0b74341664ed663a0966c859905cd6c0` del repositorio `ml-depth-pro-2`.

La configuracion de exportacion emplea una ventana de un fotograma (`-w 1`) y expone cinco funciones, una por relacion de aspecto (4:3, 3:4, 16:9, 9:16 y 1:1), lo que permite alimentar la fotografia completa sin recorte central. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion como RLHF o DPO, ya que se trata de un modelo de profundidad y no de lenguaje.

## Capacidades

- Estimacion de profundidad monoculo a partir de una sola imagen fija (single-frame depth estimation), con salida de profundidad inversa normalizada por focal.
- Prediccion de profundidad metrica cuando se conoce la focal en pixeles `f_px` y el ancho `W` de la imagen.
- Soporte de cinco relaciones de aspecto por paquete (4:3, 3:4, 16:9, 9:16 y 1:1), adecuadas para fotografias habituales.
- Cuatro variantes de capacidad (s, b, l, h) para ajustar coste computacional y precision segun el dispositivo.
- Ejecucion en el ecosistema Core ML de Apple (integrable en apps de iOS, macOS y visionOS).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes: es exclusivamente un modelo de vision.
- No se documentan capacidades multilingues, de audio ni de vision-lenguaje.

## Casos de uso

- Medicion de profundidad en fotografias dentro de una app iOS o macOS: integrando el `.mlpackage` con Core ML y conociendo `f_px` del EXIF, se obtienen distancias metricas por pixel para funciones de medicion o realidad aumentada.
- Edicion con desenfoque de fondo (bokeh) en postprocesado: el mapa de profundidad generado permite separar sujeto y fondo y aplicar un desenfoque controlado en apps de edicion fotografica.
- Inspeccion de escenas en investigacion: estudios sobre analisis de escenas, segmentacion asistida o reconstruccion 2.5D en entornos no comerciales, aprovechando que la licencia cubre investigacion.
- Gestion de bibliotecas fotograficas: indexacion y clasificacion por distancia o planos (primer plano, paisaje) usando el mapa de profundidad como senal auxiliar.
- Prototipos de AR y mediciones: estimacion de distancias entre objetos en escenas estaticas cuando la camara es monoculo y se dispone de focal.
- Evaluacion local en macOS con Apple Silicon: al ser paquetes Core ML standalone, se pueden ejecutar sin dependencias de PyTorch para validar la conversi

on de un modelo de profundidad en un dispositivo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos: el repositorio completo ocupa 5,3 GB, lo que corresponde a cuatro variantes (s, b, l, h) con cinco resoluciones cada una; no se documenta el peso individual de cada `.mlpackage`.
- VRAM estimada: no disponible. No se publican cifras de memoria por variante; la inferencia en Core ML usa memoria unificada en Apple Silicon y memoria del SoC en iOS.
- GPU recomendadas: no disponible. Core ML puede ejecutar en Neural Engine (ANE), GPU o CPU, segun el dispositivo Apple; no hay datos de rendimiento en GPU discretas (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no disponible; esta orientado al ecosistema Apple y no se indica soporte fuera de Core ML.
- Opciones de despliegue: Core ML / coremltools (libreria declarada `coreml`); no se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.
- Termica: con 5,3 GB de repositorio, las variantes l y h son las que mayor huella de memoria requieren, aunque no se publican cifras concretas.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables con datos de parametros, contexto, rendimiento y licencia para contrastar.

## Limitaciones y advertencias

- Licencia `apple-amlr`: restringida a investigacion no comercial; no se permite uso comercial sin acuerdo con Apple. El repositorio indica que los paquetes son derivados no oficiales y no estan fabricados, soportados ni respaldados por Apple.
- Son "Model Derivatives" de Depth Pro 2; no se garantiza soporte ni mantenimiento por parte de Apple ni del autor original.
- Riesgo de alucinacion/error: no se publican metricas de error de profundidad ni benchmarks que permitan estimar la precision; la prediccion puede fallar en superficies reflectantes, transparentes, sin textura o en escenas con iluminacion compleja.
- Dependencia de la focal: sin `f_px` no es posible convertir la profundidad inversa a metros; la salida es relativa en ese caso.
- Limitacion de entrada: solo fotogramas individuales (ventana de 1) y solo las cinco resoluciones soportadas; no hay soporte de video ni de resoluciones arbitrarias (las paquetes oficiales de Apple estan pensados para video 16:9 con ventana de 4).
- Formato exclusivo Core ML: no hay pesos en safetensors ni GGUF en este repositorio, lo que limita su uso a ecosistema Apple.
- Sin informacion sobre idiomas, sesgos, seguridad ni rendimiento fuera de dispositivos Apple.

## Enlaces

- Hugging Face: https://huggingface.co/justindal/sharp-depthpro2-photo-coreml
- Licencia del modelo: https://github.com/apple-aiml-research/ml-depth-pro-2/blob/main/LICENSE_MODEL
- Repositorio upstream de Depth Pro 2 (referenciado en la model card): https://github.com/apple-aiml-research/ml-depth-pro-2
