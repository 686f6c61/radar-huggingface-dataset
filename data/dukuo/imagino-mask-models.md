# dukuo/imagino-mask-models

## Resumen

Imagino mask models es un paquete de tres modelos de segmentacion de imagen convertidos a ExecuTorch 1.6.0 por el usuario dukuo para su ejecucion en telefonos moviles. El repositorio no contiene modelos entrenados desde cero: son conversiones de pesos de tres arquitecturas existentes (PP-MobileSeg base, MobileSAM y BiRefNet_lite) adaptadas para ejecutarse con el runtime ExecuTorch y el backend XNNPACK (mas Core ML en iOS para el modelo de sujeto).

El problema que resuelve es el despliegue de segmentacion de imagen en dispositivos con recursos limitados sin depender de un framework de servidor: cada tarea (segmentacion semantica de escena, segmentacion guiada por prompts y extraccion del sujeto principal) se expone como un archivo `.pte` con interfaz de entrada y salida documentada y formas fijas, lo que simplifica la integracion en aplicaciones nativas.

Su relevancia ahora es practica: el repositorio se publico el 22 de diciembre de 2026, pesa 0,3 GB y ofrece artefactos listos para produccion movil con licencias permisivas (Apache-2.0 para los dos primeros modelos y MIT para BiRefNet_lite). No se dispone de informacion sobre parametros, contexto o idiomas porque son modelos de vision, no de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de segmentacion de imagen (no transformers de lenguaje): PP-MobileSeg base, MobileSAM y BiRefNet_lite, convertidos a ExecuTorch |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision sin contexto textual) |
| Tipos de cuantizacion | BiRefNet_lite almacenado en media precision (half precision); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelos de imagen) |
| Licencia | Apache-2.0 para PP-MobileSeg y MobileSAM; MIT para BiRefNet_lite (etiqueta `apache-2.0-and-mit`) |
| Formato de pesos | `.pte` (ExecuTorch) con backend XNNPACK y `.pte` Core ML para iOS 17 o posterior |

Detalles de interfaz por archivo:

| Archivo | Entrada | Salida |
|---|---|---|
| `scene-1.pte` | imagen `[1, 3, 512, 512]` | probabilidades `[1, 2, 512, 512]` (edificio y cielo) |
| `object-1.pte` (`encode`) | imagen `[1, 3, 1024, 1024]` | embedding `[1, 256, 64, 64]` |
| `object-1.pte` (`decode2` a `decode8`) | embedding, puntos `[1, N, 2]`, etiquetas `[1, N]` | mascara `[1, 1, 256, 256]` |
| `subject-1.pte` y `subject-coreml-1.pte` | imagen `[1, 3, 768, 768]` | mapa de pertenencia al sujeto `[1, 1, 768, 768]` en rango 0 a 1 |

Preprocesado comun: imagenes RGB normalizadas con media (123.675, 116.28, 103.53) y desviacion estandar (58.395, 57.12, 57.375).

## Arquitectura y entrenamiento

Los tres modelos son redes de segmentacion de imagen de proposito especifico, no modelos generativos. PP-MobileSeg base procede de PaddleSeg y se segmenta en dos clases sobre ADE20K (edificio y cielo), con una entrada fija de 512x512. MobileSAM separa la fase de codificacion de imagen (que produce un embedding de 256x64x64 a partir de 1024x1024) de la fase de decodificacion guiada por prompts, con variantes `decode2` a `decode8` segun el numero de prompts N; las etiquetas admiten 1 para objeto, 0 para fondo, 2 y 3 para las esquinas de una caja y -1 para prompts no usados, y sin caja debe anadirse un prompt no usado. BiRefNet_lite produce un mapa continuo de pertenencia al sujeto principal a 768x768.

No hubo entrenamiento adicional ni ajuste fino: la model card indica explicitamente que los modelos no se entrenaron mas alla del proceso original. El trabajo realizado consistio en la conversion de formato a ExecuTorch 1.6.0, el almacenamiento de BiRefNet_lite en media precision y la adaptacion de entradas y salidas descrita. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO, por tratarse de modelos de vision.

## Capacidades

- Segmentacion semantica de escena en dos clases (edificio y cielo) mediante `scene-1.pte`.
- Segmentacion de objetos guiada por prompts: puntos y cajas, con decodificadores especificos para entre 2 y 8 prompts.
- Extraccion del sujeto principal con un mapa de probabilidad por pixel en rango 0 a 1.
- Ejecucion en dispositivo mediante el runtime ExecuTorch, con backend XNNPACK en todas las plataformas y backend Core ML en iOS 17 o posterior para el modelo de sujeto.
- Interfaces de formas fijas y documentadas, adecuadas para integracion en aplicaciones moviles nativas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni tool calling.

## Casos de uso

- Recorte automatico de fondos en aplicaciones de edicion fotografica movil: `subject-1.pte` devuelve un mapa 0-1 a 768x768 que se umbraliza para obtener una mascara de sujeto y componer una imagen con fondo nuevo, todo en el dispositivo.
- Eliminacion o sustitucion de cielo en fotografia de paisaje: `scene-1.pte` clasifica cada pixel entre edificio y cielo, de modo que la mascara de cielo permite aplicar un degradado o una imagen de reemplazo.
- Segmentacion interactiva con toques del usuario en apps de retoque: `object-1.pte` acepta puntos y etiquetas, se ejecuta la codificacion una vez y se reutiliza el embedding para multiples llamadas a `decodeN` a medida que el usuario anade o mueve puntos.
- Segmentacion asistida por caja delimitadora en herramientas de anotacion: las etiquetas 2 y 3 de `object-1.pte` representan las esquinas de una caja, lo que permite generar mascaras a partir de un rectangulo dibujado manualmente.
- Privacidad por diseno en aplicaciones de documentos o identidad: al ejecutarse en el telefono con ExecuTorch no se envian imagenes a un servidor, lo que reduce riesgos de cumplimiento en datos personales.
- Procesado en lote en galerias moviles: la inferencia local con XNNPACK permite preprocesar miniaturas y decidir que imagenes contienen un sujeto antes de subirlas o sincronizarlas.
- Filtrado previo en pipelines de captura de camara: aplicar la mascara de sujeto o de cielo sobre fotogramas para efectos en tiempo real o para comprobar encuadre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio completo ocupa 0,3 GB, por lo que la huella de cada artefacto es del orden de decenas o centenas de megabytes segun el modelo y la precision (BiRefNet_lite en media precision).
- GPU recomendadas: no se especifican; estan disenados para CPU movil con XNNPACK y para Neural Engine en iOS 17 o posterior con Core ML.
- Cabe en GPU de consumo: no es aplicable como requisito; los modelos se dirigen a telefonos, aunque los `.pte` podrian ejecutarse en escritorio con el runtime ExecuTorch (no documentado por el autor).
- Opciones de despliegue: runtime ExecuTorch 1.6.0 con backend XNNPACK; Core ML para `subject-coreml-1.pte` en iOS 17 o posterior. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles; no se publican mediciones por dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion de entrada | Licencia | Formato de despliegue |
|---|---|---|---|---|
| Imagino mask models (`scene-1.pte`) | Segmentacion semantica de 2 clases | 512x512 | Apache-2.0 | `.pte` ExecuTorch/XNNPACK |
| PP-MobileSeg base (PaddleSeg) | Segmentacion semantica completa sobre ADE20K | configurable | Apache-2.0 | PaddlePaddle / ONNX |
| Imagino mask models (`object-1.pte`) | Segmentacion guiada por prompts | 1024x1024 (encode), 256x256 (mascara) | Apache-2.0 | `.pte` ExecuTorch/XNNPACK |
| MobileSAM | Segmentacion guiada por prompts | 1024x1024 | Apache-2.0 | PyTorch / ONNX |
| Imagino mask models (`subject-1.pte`) | Matting de sujeto principal | 768x768 | MIT | `.pte` ExecuTorch/XNNPACK y Core ML |
| BiRefNet_lite | Matting de sujeto principal | configurable | MIT | PyTorch / safetensors (repo original) |

No se dispone de datos de rendimiento comparado (mIoU, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; al derivar de modelos entrenados con datasets publicos, heredan los sesgos de dichos datos, pero no se detalla ninguno.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de mascaras incorrectas en imagenes fuera de dominio; no se publican metricas de calidad.
- Limitaciones de resolucion: las formas de entrada son fijas (512x512, 1024x1024 y 768x768), lo que exige reescalado previo y puede degradar objetos pequenos.
- Restricciones de interfaz: `object-1.pte` requiere anadir un prompt no usado (etiqueta -1) cuando no se usa caja, y la mascara de salida se selecciona por umbral mayor que 0; no hay decodificadores para N fuera de 2 a 8.
- `scene-1.pte` solo distingue dos clases (edificio y cielo), por lo que no sirve para segmentacion semantica general.
- Licencias: Apache-2.0 y MIT son permisivas y permiten uso comercial, pero la licencia global declarada en el repositorio es `other` con nombre `apache-2.0-and-mit`; conviene revisar los archivos `LICENSE` y `LICENSE-BiRefNet` para obligaciones de atribucion.
- Compatibilidad: `subject-coreml-1.pte` requiere iOS 17 o posterior; la model card no documenta versiones minimas para XNNPACK ni para Android.
- Soporte de la comunidad: 47 descargas y 0 likes en el momento de la consulta, sin evidencia de mantenimiento continuado.
- Idiomas: no aplica; el repositorio no contiene componentes de lenguaje ni OCR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dukuo/imagino-mask-models
- Licencia del repositorio: https://huggingface.co/dukuo/imagino-mask-models/blob/main/README.md
- ExecuTorch: https://github.com/pytorch/executorch
- PP-MobileSeg / PaddleSeg: https://github.com/PaddlePaddle/PaddleSeg
- Exportacion ONNX de PP-MobileSeg base ADE20K: https://huggingface.co/srom5/pp-mobileseg-base-ade20k-onnx
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- BiRefNet_lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
