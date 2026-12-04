# DrenicaP/fotoredigerare-modeller

## Resumen

Fotoredigerare-modeller es un repositorio de modelos ONNX publicado por el usuario DrenicaP que agrupa cinco redes neuronales especializadas en tareas de edición fotográfica. No se trata de un modelo de lenguaje ni de un modelo fundacional único, sino de una colección de artefactos de inferencia que la aplicación Android Fotoredigerare descarga bajo demanda la primera vez que el usuario invoca una función de IA, ejecutándose después de forma totalmente local en el dispositivo.

El repositorio incluye modelos de superresolución (Real-ESRGAN), segmentación de objetos (MobileSAM, dividido en encoder y decoder), balance de blancos automático (Deep White Balance), mejora de color mediante LUT adaptativas (Image-Adaptive 3D LUT) y detección de arañazos en fotografías antiguas (procedente de Bringing Old Photos Back to Life de Microsoft). Cada componente conserva la licencia de su proyecto de origen, lo que convierte al conjunto en un agregado con licencias heterogéneas.

Su relevancia radica en el patrón de despliegue: modelos ONNX optimizados para ejecución en Android sin conexión, con un tamaño total de repositorio de 12,3 GB. Es un caso práctico de integración de visión por computador en aplicaciones móviles de consumo, aunque la documentación técnica sobre arquitecturas, parámetros y rendimiento es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de redes ONNX: superresolución (Real-ESRGAN), segmentación (MobileSAM encoder/decoder), balance de blancos (Deep White Balance), LUT 3D adaptativas, detección de arañazos (Bringing Old Photos Back to Life) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión) |
| Tipos de cuantizacion | no disponible (los artefactos se distribuyen en ONNX; no se detallan precisiones) |
| Idiomas soportados | no disponible (modelos de imagen, sin procesamiento de lenguaje) |
| Licencia | other (agregada: BSD-3-Clause, Apache-2.0, CC BY-NC-SA 4.0, MIT según componente) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no documenta detalles de entrenamiento propios: cada archivo proviene de un proyecto de investigación externo y conserva su arquitectura original. Los componentes de superresolución corresponden a Real-ESRGAN general x4v3 (variantes estándar y con eliminación de ruido), una GAN con generador basado en RRDB que escala imágenes por factor 4 con ventana de tiles de 256 píxeles. La segmentación usa MobileSAM, una versión ligera de Segment Anything con encoder y decoder separados para reducir coste en dispositivos móviles.

El resto de componentes incluye Deep White Balance (estimación de iluminación para corrección de color), Image-Adaptive 3D LUT (predicción de LUT tridimensionales condicionadas a la imagen) y el detector de arañazos de Bringing Old Photos Back to Life (Microsoft), orientado a restauración de fotografías antiguas. No se especifican números de tokens, composición de datasets ni procesos de RLHF/DPO, ya que no son modelos de lenguaje. La innovación destacable es el empaquetado en ONNX para inferencia local en Android.

## Capacidades

- Superresolución de imágenes con factor x4, incluyendo una variante específica para eliminación de ruido.
- Segmentación de objetos e imágenes mediante encoder y decoder MobileSAM.
- Balance de blancos automático a partir de la estimación de iluminación de la escena.
- Mejora de color mediante LUT 3D adaptativas calculadas por imagen.
- Detección de arañazos para restauración de fotografías antiguas.
- Ejecución local en el dispositivo tras la descarga inicial, sin dependencia de servidor.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica (procesamiento de imagen).
- Capacidades especiales: pipeline de edición fotográfica en cadena (segmentación, restauración, color y escalado).

## Casos de uso

- Restauración de fotografías antiguas en móvil: el detector de arañazos identifica daños y el modelo de superresolución reconstruye detalle, todo en local, adecuado para apps de digitalización familiar.
- Eliminación de fondo y recorte de sujetos: el par encoder/decoder de MobileSAM permite generar máscaras de segmentación sobre la imagen capturada, útil en apps de edición con recorte inteligente.
- Mejora de fotos con poca luz o dominante de color: el modelo de balance de blancos corrige la iluminación antes de aplicar la LUT adaptativa, apropiado para cámaras de apps de terceros.
- Escalado de imágenes para impresión: la superresolución x4 permite generar versiones de mayor resolución de fotos antiguas o de baja calidad, con la variante de reducción de ruido para fuentes ruidosas.
- Estilización fotográfica con LUT: la red de LUT 3D adaptativas aplica correcciones de color condicionadas al contenido, útil en apps de filtros que buscan resultados no uniformes.
- Procesamiento por lotes sin conexión: al ejecutarse en ONNX local, permite flujos de edición en dispositivos sin red, relevante para apps de campo o privacidad estricta.
- Integración en pipelines Android de edición: los artefactos ONNX pueden encadenarse en una app Kotlin/Java mediante ONNX Runtime Mobile para segmentar, restaurar y escalar en una sola sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en Android sobre ONNX Runtime Mobile, el consumo depende del componente y de la resolución de entrada.
- GPU recomendadas: no aplica en el contexto móvil; en escritorio podría ejecutarse con ONNX Runtime sobre GPU, pero no se documentan requisitos.
- Cabe en GPU de consumo: no disponible; el tamaño total del repositorio es de 12,3 GB, aunque cada componente se descarga por separado.
- Opciones de despliegue: ONNX Runtime (incluida la variante Mobile para Android), ejecución local en la app Fotoredigerare.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fotoredigerare-modeller | Colección ONNX de visión | no disponible | no aplica | other (agregada) | Hugging Face |
| Real-ESRGAN (xinntao) | Superresolución | no disponible | no aplica | BSD-3-Clause | GitHub / pesos PyTorch |
| MobileSAM (ChaoningZhang) | Segmentación | no disponible | no aplica | Apache-2.0 | GitHub / Hugging Face |
| Segment Anything (Meta) | Segmentación | no disponible | no aplica | Apache-2.0 | Meta AI |

La comparativa se limita a los proyectos de origen, ya que este repositorio es un agregado de los mismos en formato ONNX para Android. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Licencias heterogéneas: el componente de balance de blancos (Deep White Balance) es CC BY-NC-SA 4.0, lo que restringe el uso comercial de esa pieza concreta; el resto son permisivas (BSD-3-Clause, Apache-2.0, MIT).
- La licencia global declarada es "other", sin una única licencia unificada; hay que revisar componente a componente antes de redistribuir.
- No hay model card técnica con arquitecturas, parámetros ni métricas; la documentación se limita a una tabla de origen y licencia.
- Sin información sobre idiomas ni sesgos: al ser modelos de imagen, los sesgos potenciales afectan a la representación visual y a la calidad en distintos tonos de piel o condiciones de iluminación, pero no se documentan.
- Riesgo de artefactos: los modelos GAN de superresolución pueden generar detalles inexistentes (alucinación visual) en imágenes muy degradadas.
- Dependencia de la app: el repositorio está pensado para el cliente Android Fotoredigerare; su uso fuera de ese contexto requiere integrar manualmente cada ONNX.
- Sin garantías de mantenimiento ni soporte: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DrenicaP/fotoredigerare-modeller
- Real-ESRGAN (xinntao): https://github.com/xinntao/Real-ESRGAN
- MobileSAM (ChaoningZhang): https://github.com/ChaoningZhang/MobileSAM
- Deep White Balance (Afifi & Brown): no disponible en la información proporcionada
- Image-Adaptive 3D LUT (Zeng et al.): no disponible en la información proporcionada
- Bringing Old Photos Back to Life (Microsoft): https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life
