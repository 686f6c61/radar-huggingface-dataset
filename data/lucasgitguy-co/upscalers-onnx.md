# Lucasgitguy-co/upscalers-ONNX

## Resumen

`upscalers-ONNX` es un repositorio de Lucasgitguy-co que agrupa cuatro modelos de superresolución de imagen ya publicados, convertidos al formato ONNX para su ejecución con ONNX Runtime y ONNX Runtime Web. El paquete incluye dos modelos de la familia Real-ESRGAN (realesr-general-x4v3 y realesr-animevideov3), el modelo 4xNomosWebPhoto_RealPLKSR de Philip Hofmann y 2x_Text2HD_v.1-RealPLKSR de asterixcool, con factores de escala de 4x o 2x según el caso. El autor no ha entrenado ni modificado los pesos; únicamente ha cambiado el formato para permitir la inferencia en navegador y en CPU.

El propósito del repositorio es servir de backend de imagen para el proyecto `convert` del mismo autor, que ejecuta los modelos directamente en el navegador mediante ONNX Runtime Web. La selección de los cuatro modelos sigue el criterio del proyecto RePixel. Cada archivo tiene un uso declarado y una licencia distinta: dos con BSD-3-Clause (el repositorio original no establece términos separados para los pesos) y dos con Creative Commons (CC-BY-4.0 y CC-BY-SA-4.0). El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

Este recurso no es un modelo fundacional ni un LLM, sino un paquete de conversiones: no tiene especificaciones de parámetros, contexto o cuantización documentadas. Su relevancia radica en que permite superresolución de imagen de calidad en entornos sin GPU o en el cliente, mediante modelos de la comunidad con licencias identificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de superresolución de imagen (Real-ESRGAN y RealPLKSR); arquitectura detallada no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (se distribuye en formato ONNX, sin cuantización documentada) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | Por archivo ("per-file"): BSD-3-Clause para los dos Real-ESRGAN, CC-BY-4.0 para `web-photo-4x.onnx`, CC-BY-SA-4.0 para `text-2x.onnx` |
| Formato de pesos | ONNX (opset 17) |

Detalle de archivos contenidos en el repositorio:

| Archivo | Modelo original | Autor original | Escala | Uso declarado | Licencia |
|---|---|---|---|---|---|
| `general-4x.onnx` | realesr-general-x4v3 | Xintao Wang y otros | 4x | Fotos ligeramente suaves | BSD-3-Clause |
| `art-4x.onnx` | realesr-animevideov3 | Xintao Wang y otros | 4x | Dibujos, anime y cómics | BSD-3-Clause |
| `web-photo-4x.onnx` | 4xNomosWebPhoto_RealPLKSR | Philip Hofmann | 4x | Fotos reducidas y recomprimidas para web | CC-BY-4.0 |
| `text-2x.onnx` | 2x_Text2HD_v.1-RealPLKSR | asterixcool (starinspace) | 2x | Texto borroso en escaneos y capturas | CC-BY-SA-4.0 |

## Arquitectura y entrenamiento

Los modelos subyacentes pertenecen a dos familias: Real-ESRGAN (realesr-general-x4v3 y realesr-animevideov3), orientados a restauración general de fotos y a ilustración/animación respectivamente, y RealPLKSR (4xNomosWebPhoto y 2x_Text2HD), orientados a fotos comprimidas para web y a texto en escaneos. No se documentan en la información disponible el número de parámetros, los datos de entrenamiento, el número de tokens ni el uso de técnicas como RLHF o DPO; además, en el caso de los modelos de texto, el entrenamiento es de superresolución de imagen, no de texto.

La única intervención documentada sobre los modelos originales es la conversión de formato: realizada con spandrel y `torch.onnx.export` con opset 17, mediante el script `scripts/export-upscalers.py` del repositorio `convert`. El autor verifica la fidelidad de la conversión comparando la salida de ONNX Runtime en CPU y PyTorch sobre imágenes aleatorias de 48x80 y 120x72 píxeles, con una diferencia máxima de 5e-6. Los dos modelos RealPLKSR normalizan sobre toda la imagen de entrada, por lo que el autor recomienda mezclar teselas solapadas (tiling con blending) en imágenes grandes. La interfaz de uso es común: entrada `image` en float32 con forma `[1, 3, height, width]`, en sRGB de 0 a 1, de altura y anchura libres; salida `enlarged` con el mismo layout y 2x o 4x el tamaño, que debe recortarse (clamp) al rango 0..1.

## Capacidades

- Superresolución de imagen 4x para fotografías suaves con `general-4x.onnx`.
- Superresolución de imagen 4x para dibujos, anime y cómics con `art-4x.onnx`.
- Superresolución de imagen 4x para fotos recomprimidas o reducidas para web con `web-photo-4x.onnx`.
- Superresolución de imagen 2x para texto borroso en escaneos y capturas de pantalla con `text-2x.onnx`.
- Inferencia sobre CPU y en navegador mediante ONNX Runtime y ONNX Runtime Web.
- Entrada de tamaño libre en altura y anchura; la salida escala 2x o 4x según el modelo.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües por ser un conjunto de modelos de imagen.

## Casos de uso

- Ampliación de capturas y escaneos con texto: `text-2x.onnx` está pensado específicamente para texto borroso en escaneos y capturas, de modo que OCR posteriores o la lectura humana obtienen imágenes de mayor nitidez a 2x.
- Restauración de fotos familiares o de archivo: `general-4x.onnx` se aplica a fotografías ligeramente suaves para obtener una versión 4x más nítida antes de impresión o publicación.
- Mejora de imágenes de anime y cómics: `art-4x.onnx` está orientado a ilustración, por lo que se usa para reescalar paneles o frames de animación sin perder líneas ni contornos.
- Recuperación de miniaturas y fotos procedentes de la web: `web-photo-4x.onnx` atiende el caso de imágenes reducidas y recomprimidas con pérdida, habituales en catálogos y boletines.
- Superresolución en el navegador: la disponibilidad de conversiones ONNX y el uso de ONNX Runtime Web permiten integrar el escalado en clientes web sin enviar las imágenes a un servidor ni requerir GPU.
- Procesado por lotes en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU, el paquete puede incorporarse a pipelines de conversión de imágenes en servidores o equipos de escritorio modestos.
- Preprocesado para modelos de visión: ampliar 2x o 4x regiones pequeñas o degradadas antes de aplicar un detector o un modelo de OCR puede mejorar la entrada de estos sistemas.
- Integración en el proyecto `convert`: el repositorio sirve como recurso de imagen para la aplicación abierta `convert`, que ejecuta los cuatro modelos en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de la card es la fidelidad de la conversión ONNX frente a PyTorch: diferencia máxima de 5e-6 sobre imágenes aleatorias de 48x80 y 120x72 píxeles.

## Requisitos de hardware

- VRAM: no disponible; al tratarse de conversiones para ONNX Runtime y ONNX Runtime Web, la ejecución en CPU está contemplada por el autor.
- GPU recomendadas: no disponible para los modelos individuales; el autor documenta la ejecución en procesador (CPU) en pruebas de conversión.
- Compatibilidad con GPU de consumo: no documentada; el tamaño del repositorio (0,1 GB) sugiere modelos de pocos millones de parámetros, compatibles en principio con hardware modesto, pero no hay requisitos publicados.
- Opciones de despliegue: ONNX Runtime (CPU y otros backends) y ONNX Runtime Web en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput: no disponibles. Se advierte que los dos modelos RealPLKSR requieren tiling con mezcla de teselas solapadas en imágenes grandes, lo que aumenta el tiempo de procesamiento.
- Memoria: para los modelos RealPLKSR, la normalización sobre toda la imagen implica procesar la entrada completa; no hay cifras de memoria publicadas.

## Comparativa con modelos similares

| Modelo | Escala | Enfoque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| realesr-general-x4v3 (en este repo) | 4x | Fotos suaves | ONNX | BSD-3-Clause | ONNX en este repo; pesos originales en Real-ESRGAN |
| realesr-animevideov3 (en este repo) | 4x | Anime y dibujos | ONNX | BSD-3-Clause | ONNX en este repo; pesos originales en Real-ESRGAN |
| 4xNomosWebPhoto_RealPLKSR (en este repo) | 4x | Fotos web comprimidas | ONNX | CC-BY-4.0 | ONNX en este repo; original en Hugging Face (Phips) |
| 2x_Text2HD_v.1-RealPLKSR (en este repo) | 2x | Texto en escaneos | ONNX | CC-BY-SA-4.0 | ONNX en este repo; original en StarinspaceUpscale |

No hay datos de benchmarks ni de parámetros publicados para establecer una comparativa de rendimiento con alternativas; la comparativa se limita a formato, licencia y especialidad de uso.

## Limitaciones y advertencias

- No es un lanzamiento oficial de ninguno de los proyectos de origen; es una redistribución no oficial con conversión de formato.
- Las licencias varían por archivo: BSD-3-Clause para los Real-ESRGAN (sin términos separados para los pesos), CC-BY-4.0 para `web-photo-4x.onnx` y CC-BY-SA-4.0 para `text-2x.onnx`, que exige atribución y compartir igual; cualquier uso derivado debe respetar estos términos.
- Los dos RealPLKSR normalizan sobre toda la imagen; en imágenes grandes es obligatorio usar tiling con mezcla de teselas solapadas, lo que complica la integración y añade coste computacional.
- La salida debe recortarse al rango 0..1; no hay documentación de postprocesado adicional.
- No se documentan sesgos, idiomas ni tasas de error; en el caso de texto, el modelo es de imagen y no de reconocimiento, por lo que no corrige contenido.
- No hay requisitos de hardware, benchmarks ni datos de parámetros publicados, lo que dificulta la planificación de recursos en producción.
- Riesgo de sobresuavizado o artefactos propios de modelos de superresolución no cuantificados en la información disponible.
- El repositorio no registra descargas ni likes y el autor no ofrece soporte oficial ni actualizaciones documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lucasgitguy-co/upscalers-ONNX
- Licencias y archivos: https://huggingface.co/Lucasgitguy-co/upscalers-ONNX#files-and-licences
- Proyecto convert: https://github.com/Gitguy268/convert
- Script de exportación: https://github.com/Gitguy268/convert/blob/improvements/scripts/export-upscalers.py
- Proyecto RePixel: https://github.com/juansebsol/re-pixel
- Real-ESRGAN (releases v0.2.5.0): https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Modelo original 4xNomosWebPhoto_RealPLKSR: https://huggingface.co/Phips/4xNomosWebPhoto_RealPLKSR
- Proyecto original 2x_Text2HD: https://github.com/starinspace/StarinspaceUpscale
- Spandrel: https://github.com/chaiNNer-org/spandrel
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
