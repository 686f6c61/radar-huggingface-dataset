# laknoll/diathek-models

## Resumen

Diathek models es un repositorio de modelos de aprendizaje automatico convertidos a Core ML que da soporte a Diathek, una aplicacion de macOS dedicada a la restauracion de diapositivas escaneadas. El repositorio lo mantiene el usuario laknoll y no contiene un modelo de lenguaje, sino una coleccion de redes de vision orientadas al procesado fotografico. En el momento de la consulta solo esta publicado un modelo, Rio, que realiza ajuste automatico de balance de blancos.

Rio es una conversion del modelo AWB (automatic white balance) descrito en el articulo Deep White-Balance Editing de Afifi y Brown (CVPR 2020). El modelo original se distribuye en formato ONNX y se ha convertido a Core ML con onnx2torch y coremltools en precision de coma flotante de 16 bits, de modo que pueda ejecutarse de forma nativa en el ecosistema Apple (macOS e iOS). El paquete resultante ocupa unos 8,1 MB, por lo que esta pensado para ejecutarse en el propio dispositivo.

La relevancia de este repositorio es acotada pero clara: ofrece una via practica para integrar tecnicas de restauracion fotografica basadas en aprendizaje profundo dentro de una aplicacion de escritorio de Apple, sin depender de servicios en la nube. No obstante, la licencia CC BY-NC-SA 4.0 del modelo Rio restringe el uso comercial, lo que condiciona cualquier reutilizacion fuera del contexto de la propia aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de balance de blancos (AWB) de Deep White-Balance Editing, convertida a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | pesos en coma flotante de 16 bits (FP16) en el paquete Core ML |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | por modelo; Rio: CC BY-NC-SA 4.0 (no comercial, compartir igual) |
| Formato de pesos | `.mlpackage.zip` (Core ML); origen ONNX |

## Arquitectura y entrenamiento

Rio es la red de ajuste automatico de balance de blancos del trabajo Deep White-Balance Editing. La entrada y la salida son tensores de 1 x 3 x 656 x 656 en sRGB codificado en gamma, con valores en el rango 0 a 1. La imagen se escala para encajar en el cuadrado y se refleja (mirror) para rellenar el resto del lienzo. La salida del modelo no se aplica directamente pixel a pixel: Diathek ajusta un mapeo de color polinomial de 11 terminos desde la entrada hasta la salida y lo aplica a la imagen a tamano completo, lo que permite trabajar con resoluciones mayores que la ventana de 656 x 656.

La conversion se realizo desde ONNX mediante onnx2torch y coremltools, en precision FP16. El repositorio incluye el script de conversion y la comprobacion en `scripts/convert-rio` dentro del repositorio de Diathek. No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento ni el procedimiento exacto de optimizacion del modelo original en la informacion proporcionada.

## Capacidades

- Ajuste automatico de balance de blancos sobre imagenes escaneadas en sRGB.
- Procesamiento de imagen en el dispositivo mediante Core ML, sin necesidad de conexion a red.
- Entrada y salida de 656 x 656 con relleno por espejo, integrable en un pipeline de restauracion de diapositivas.
- Verificacion de integridad de los archivos descargados mediante SHA-256 y descarga por commit.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o video.

## Casos de uso

- Restauracion de diapositivas escaneadas: la aplicacion Diathek usa Rio para corregir la dominante de color de escaneos antiguos antes de otras etapas de restauracion, aprovechando que el modelo trabaja en el dispositivo.
- Digitalizacion de archivos fotograficos personales: un usuario puede procesar lotes de diapositivas en un Mac sin subir imagenes a servicios externos, lo que preserva la privacidad del material.
- Integracion en aplicaciones macOS nativas: el paquete Core ML se puede cargar directamente con las APIs de Apple, lo que facilita incorporar el ajuste de blancos a un flujo de edicion ya existente.
- Preprocesado en pipelines de vision: el mapeo polinomial de 11 terminos permite aplicar la correccion a la imagen completa, de modo que el modelo puede actuar como paso previo a tareas de mejora, recorte o catalogacion.
- Prototipado e investigacion: al incluir el script de conversion desde ONNX, sirve como referencia para quien quiera convertir modelos de restauracion fotografica a Core ML.
- Verificacion de integridad en despliegues: el uso de SHA-256 y descarga por commit permite auditar que version del modelo se esta ejecutando en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en el dispositivo mediante Core ML; el paquete ocupa unos 8,1 MB, por lo que el requisito de memoria es bajo.
- Ejecutable en Mac con Apple Silicon y en equipos Intel compatibles con Core ML; tambien en dispositivos iOS compatibles, aunque la informacion no detalla la compatibilidad exacta.
- No requiere GPU dedicada de escritorio ni memoria VRAM de gran capacidad.
- Opciones de despliegue: Core ML en macOS/iOS; el modelo original esta disponible en ONNX para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| Rio (Diathek models) | AWB / restauracion fotografica | CC BY-NC-SA 4.0 | Core ML (origen ONNX) | No | Hugging Face |
| Deep White-Balance Editing (original) | AWB / edicion de balance de blancos | no disponible en la informacion | ONNX | no disponible | GitHub |
| Otros modelos AWB en Core ML | no disponible | no disponible | Core ML | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia de Rio es CC BY-NC-SA 4.0, lo que prohibe el uso comercial y obliga a compartir igual; cualquier uso en producto comercial requiere revisar la licencia del modelo original.
- El repositorio declara licencia "per-model": cada modelo conserva la licencia de su origen, por lo que hay que comprobar `LICENSE.md` en cada carpeta.
- El modelo esta especializado en balance de blancos; no corrige otros defectos como ruido, rayaduras o desvanecimiento, que requeririan etapas adicionales.
- La ventana de entrada es de 656 x 656 y el resultado se extrapola con un mapeo polinomial, lo que puede introducir desviaciones en imagenes con contenido muy heterogeneo.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion cuantitativa del modelo en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.
- No se detallan los idiomas ni la compatibilidad completa con versiones de macOS o iOS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/laknoll/diathek-models
- Articulo Deep White-Balance Editing (Afifi, Brown; CVPR 2020): https://github.com/mahmoudnafifi/Deep_White_Balance
- Script de conversion: `scripts/convert-rio` en el repositorio de Diathek (no se proporciona URL directa en la informacion disponible)
