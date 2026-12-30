# mlboydaisuke/AdaFace-IR18-CoreML

## Resumen

AdaFace-IR18-CoreML es la conversion a Core ML del modelo AdaFace con backbone iResNet-18, un extractor de embeddings faciales de 512 dimensiones publicado originalmente en CVPR 2022 por investigadores de la Michigan State University. El modelo recibe una cara alineada de 112x112 pixeles y devuelve un vector L2-normalizado que permite comparar identidades mediante similitud coseno. Su rasgo distintivo es que AdaFace pondera el margen de la funcion de perdida segun la calidad de la imagen durante el entrenamiento, de modo que las caras borrosas o de baja calidad degradan de forma gradual en lugar de colapsar hacia representaciones indistinguibles.

Esta version, mantenida por el usuario mlboydaisuke (conversion atribuida a john-rocky), empaqueta los pesos en un `.mlpackage` de 42 MB pensado para inferencia on-device en iPhone, iPad y Mac, con iOS 17.0 como minimo. Los paquetes son sin estado: toda la secuenciacion y el buffering deben implementarse en Swift. Es relevante para desarrolladores que necesitan reconocimiento facial sin salida de datos a la nube, en un formato nativo de Apple que aprovecha Neural Engine y GPU.

El modelo se distribuye bajo licencia AdaFace, restringida a investigacion no comercial, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | iResNet-18 (red residual invertida) para extraccion de embeddings faciales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 112x112 alineada) |
| Tipos de cuantizacion | no disponible (paquete Core ML con compute_units `all`; la model card advierte de cambios de numerica en FP16) |
| Idiomas soportados | no aplica (modelo de vision sin componente textual) |
| Licencia | AdaFace license (solo investigacion no comercial; uso comercial requiere licencia de Michigan State University) |
| Formato de pesos | Core ML `.mlpackage` (empaquetado en `AdaFace_IR18.mlpackage.zip`, 42 MB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone iResNet-18 entrenado con la funcion de perdida AdaFace sobre el conjunto WebFace4M. Los pesos proceden del checkpoint `minchul/cvlface_adaface_ir18_webface4m`. AdaFace introduce un mecanismo de margen adaptativo a la calidad de la imagen: en lugar de aplicar un margen fijo como en ArcFace o CosFace, ajusta el margen segun la norma del vector de features, que correlaciona con la calidad de la cara. Esto reduce el colapso de embeddings en imagenes de baja calidad.

La salida es un embedding de 512 dimensiones L2-normalizado. La comparacion entre identidades se realiza mediante similitud coseno. La conversion a Core ML se realizo con `coremltools`; la model card documenta problemas encontrados durante la conversion, como desbordamiento en atencion FP16, limites de buffer del ANE y manejo de strides, y advierte de que cambiar el `compute_units` respecto a la configuracion verificada (`all`) puede alterar silenciosamente la numerica o provocar cierres en la GPU. No se dispone de datos sobre el numero exacto de tokens, composicion del dataset ni uso de RLHF/DPO (no aplica a un modelo de metric learning).

## Capacidades

- Extraccion de embeddings faciales de 512 dimensiones a partir de imagenes alineadas de 112x112.
- Comparacion de identidades mediante similitud coseno entre embeddings.
- Tolerancia a caras de baja calidad, borrosas o con iluminacion deficiente, gracias al margen adaptativo de AdaFace.
- Inferencia on-device en iPhone, iPad y Mac con Core ML (compute units `all`: CPU, GPU y Neural Engine).
- Ejecucion sin estado: el modelo no mantiene contexto entre llamadas; la gestion de secuencias y buffering es responsabilidad del codigo Swift.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Desbloqueo y autenticacion local en apps iOS: el modelo genera un embedding de la cara del usuario que se compara con el embedding de referencia almacenado en el dispositivo, sin enviar imagenes a servidores externos, gracias a la inferencia on-device y al tamano reducido de 42 MB.
- Deduplicacion de fotos en la galeria del dispositivo: se extraen embeddings de las caras detectadas en el album y se agrupan por similitud coseno para identificar fotos de la misma persona, todo localmente y compatible con iOS 17.0.
- Control de acceso en apps empresariales de campo: verificacion de identidad de operarios en dispositivos sin conectividad, aprovechando que el paquete es sin estado y puede ejecutarse en Neural Engine para minimizar consumo.
- Etiquetado asistido de personas en aplicaciones de gestion documental: el modelo compara la cara de un documento de identidad con una selfie capturada para verificar coincidencia, con margen adaptativo que tolera fotos de DNI de menor calidad.
- Prototipos de investigacion en reconocimiento facial: investigadores que necesitan evaluar AdaFace en entornos Apple pueden usar el `.mlpackage` directamente en Xcode sin recompilar desde PyTorch, con la demo SwiftUI `AdaFaceDemo` como punto de partida.
- Clasificacion y busqueda de rostros en catalogos locales: en apps de archivo fotografico o videotecas, se indexan embeddings de caras y se permite buscar "todas las apariciones de esta persona" mediante similitud coseno, manteniendo los datos en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivos Apple con Neural Engine o GPU compatible con Core ML; minimo iOS 17.0 para iPhone/iPad, y macOS con Core ML para Mac.
- Tamano del paquete: 42 MB, lo que permite incluirlo en el binario de una app sin impacto significativo.
- Configuracion de compute units verificada: `all` (CPU + GPU + Neural Engine). La model card advierte de que otras configuraciones pueden cambiar la numerica o provocar fallos.
- No requiere GPU de servidor ni despliegue en la nube; no aplica vLLM, llama.cpp, Ollama ni TGI (formato Core ML nativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Dimension embedding | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdaFace-IR18-CoreML | iResNet-18 | 512 | Core ML `.mlpackage` | AdaFace (no comercial) | Hugging Face (mlboydaisuke) |
| AdaFace IR-18 original (minchul/cvlface_adaface_ir18_webface4m) | iResNet-18 | 512 | PyTorch | AdaFace (no comercial) | Hugging Face (minchul) |
| ArcFace (modelos comparables) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos Core ML de reconocimiento facial en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia restringida: los pesos son solo para investigacion no comercial. Cualquier uso comercial requiere licencia de Michigan State University; el codigo AdaFace y CVLface es MIT.
- Requiere caras alineadas de 112x112; el preprocesado (deteccion y alineacion) debe realizarse fuera del modelo.
- El paquete es sin estado: la gestion de secuencias, buffering y comparacion de embeddings recae en el codigo Swift del integrador.
- Cambiar `compute_units` respecto a `all` puede alterar la numerica (desbordamiento FP16 en atencion) o provocar cierres en la GPU.
- Riesgo de sesgos demograficos inherentes a los datasets de entrenamiento facial (WebFace4M); no se documentan evaluaciones de equidad en la informacion disponible.
- El modelo no proporciona deteccion de caras ni verificacion de vivacidad (anti-spoofing); debe combinarse con modulos adicionales en aplicaciones de seguridad.
- No hay datos publicados de precision (accuracy) ni de curvas ROC en la informacion disponible para esta version Core ML.

## Enlaces

- [Hugging Face: mlboydaisuke/AdaFace-IR18-CoreML](https://huggingface.co/mlboydaisuke/AdaFace-IR18-CoreML)
- [Pesos originales: minchul/cvlface_adaface_ir18_webface4m](https://huggingface.co/minchul/cvlface_adaface_ir18_webface4m)
- [Repositorio AdaFace (mk-minchul)](https://github.com/mk-minchul/AdaFace)
- [Licencia AdaFace](https://github.com/mk-minchul/AdaFace/blob/master/LICENSE)
- [Repositorio CVLface](https://github.com/mk-minchul/CVLface)
- [CoreML-Models (john-rocky)](https://github.com/john-rocky/CoreML-Models)
- [Script de conversion convert_adaface.py](https://github.com/john-rocky/CoreML-Models/blob/master/conversion_scripts/convert_adaface.py)
- [Notas de conversion Core ML](https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md)
- [Demo SwiftUI AdaFaceDemo](https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/AdaFaceDemo)
- [Core ML Model Zoo (coleccion)](https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631)
- [Repositorio de peticiones on-device](https://github.com/john-rocky/on-device-requests)
- Paper de referencia: arXiv:2204.00964 (AdaFace)
