# MichaaAI/pp-matting-v2-litert-g4

## Resumen

PP-MattingV2 STDC1 human_512 para Tensor G4 es una exportación en formato LiteRT (TFLite) del modelo de *image matting* PP-MattingV2 con backbone STDC1, especializado en la segmentación fina de personas (extracción de alfa) a partir de imágenes RGB de 512 × 512 píxeles. Lo publica el usuario MichaaAI en Hugging Face y deriva de los pesos oficiales de PaddleSeg, convertidos a PyTorch por Yakhyokhuja Valikhujaev antes de su compilación AOT para el SoC Google Tensor G4.

El modelo no es un LLM ni un modelo generativo de texto: es una red convolucional de visión orientada a producir un *alpha matte* de alta calidad en el borde del sujeto, pensada para ejecutarse en el acelerador de IA del Tensor G4 (dispositivos Pixel). Su relevancia radica en que empaqueta el pipeline completo en cuatro grafos TFLite estáticos con un *stem* por teselas de 144 × 144, lo que permite inferencia en dispositivo con memoria y latencia controladas.

La información pública es muy escasa: el repositorio ocupa 0,0 GB, no tiene descargas ni likes, y la model card solo describe el proceso de exportación. No se publican métricas de calidad, número de parámetros ni detalles del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de image matting PP-MattingV2 con backbone STDC1 (PaddleSeg), exportada a grafos TFLite estáticos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 512 × 512 RGB, stem por teselas de 144 × 144) |
| Tipos de cuantizacion | no disponible (el sufijo "g4" y la compilación AOT sugieren cuantización para Tensor G4, pero no se especifica) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (cuatro grafos estáticos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es PP-MattingV2 de PaddleSeg con backbone STDC1, una red convolucional diseñada para *image matting* de alta resolución que combina una rama de segmentación gruesa con refinamiento de bordes para producir un canal alfa continuo. La exportación a LiteRT reorganiza el cómputo en cuatro grafos: un *stem* de 144 × 144 que procesa teselas solapadas y tres grafos adicionales que operan sobre características de imagen completa. La entrada RGB se normaliza al rango [-1, 1] y la salida es un *alpha matte* de 512 × 512.

Los cambios introducidos respecto al modelo original incluyen la conversión a grafos TFLite estáticos, *pooling* de tamaño fijo explícito, el *stem* por teselas y la compilación AOT para Tensor G4. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset original (presumiblemente el conjunto human_512 de PaddleSeg) ni sobre el uso de técnicas de ajuste fino adicionales. La model card remite a LICENSE y NOTICE para los detalles legales, pero no aporta datos de entrenamiento.

## Capacidades

- Extracción de *alpha matte* de personas a partir de imágenes RGB de 512 × 512 píxeles.
- Segmentación fina de bordes (pelo, ropa, contornos) gracias a la arquitectura de matting de PP-MattingV2.
- Procesamiento por teselas solapadas mediante el *stem* de 144 × 144, lo que permite cubrir la imagen completa con memoria acotada.
- Inferencia en dispositivo sobre el acelerador de IA de Google Tensor G4 mediante LiteRT AOT.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de audio.
- No se documenta modo *thinking* ni ninguna capacidad especial adicional.

## Casos de uso

- Videollamadas y conferencias con fondo virtual: el modelo genera un alfa preciso del participante que permite sustituir o desenfocar el fondo en tiempo real en dispositivos Pixel con Tensor G4, con latencia reducida al ejecutarse en el acelerador local.
- Edición fotográfica en aplicación móvil: recorte automático de personas para composición, cambio de fondo o aplicación de máscaras en apps de retoque, aprovechando la entrada de 512 × 512 y el procesamiento por teselas para imágenes de mayor resolución.
- Herramientas de creación de contenido para redes sociales: generación de *stickers* o recortes de personas a partir de fotos, con el alfa como canal de transparencia listo para exportar.
- Preprocesado en pipelines de visión por computador: separación de primer plano y fondo antes de tareas de reconocimiento, reidentificación o análisis de pose, reduciendo el ruido del fondo.
- Efectos de realidad aumentada: integración del sujeto en escenas sintéticas con oclusión correcta gracias al alfa continuo, en aplicaciones de cámara en dispositivo.
- Automatización de *background removal* por lotes en el propio dispositivo: procesamiento de galerías fotográficas sin enviar imágenes a la nube, con las ventajas de privacidad y coste que ello implica.
- Prototipado de investigación en matting: uso del modelo exportado como referencia reproducible en experiments de segmentación fina sobre hardware móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TFLite compilado AOT para Tensor G4, está pensado para ejecutarse en el acelerador de IA del SoC, no en GPU de escritorio.
- GPU recomendadas: no aplica en su formato actual; el artefacto está compilado específicamente para Google Tensor G4.
- ¿Cabe en GPU de consumo? No disponible en formato TFLite para Tensor G4; requeriría reconversión para otros *runtimes*.
- Opciones de despliegue: LiteRT / TFLite con el *delegate* de Tensor G4; para otros entornos sería necesaria una reexportación desde los pesos originales de PaddleSeg o PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PP-MattingV2 STDC1 human_512 (este) | CNN matting, TFLite AOT Tensor G4 | 512 × 512 RGB | Apache 2.0 | Hugging Face (MichaaAI) |
| PP-MattingV2 original (PaddleSeg) | CNN matting, PaddlePaddle | variable | Apache 2.0 | Repositorio PaddleSeg |
| Conversión PyTorch de ppmatting (Yakhyokhuja Valikhujaev) | CNN matting, PyTorch | variable | según repositorio | GitHub |
| Modelos de matting genéricos (p. ej. U2Net, MODNet) | CNN matting / salient object detection | variable | variable | Hugging Face / repositorios |

No se dispone de datos de rendimiento comparativo (métricas SAD, MSE, Grad, Conn) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El artefacto está compilado AOT para Google Tensor G4; no es portable a otras GPU o SoC sin reexportación.
- No se publican métricas de calidad del alfa (SAD, MSE, Grad, Conn), por lo que no puede evaluarse su precisión frente al modelo original.
- El modelo está especializado en personas (checkpoint human_512); su rendimiento en otros sujetos u objetos no está documentado.
- La entrada está fijada a 512 × 512 RGB; imágenes de otra resolución requieren redimensionado o procesamiento por teselas externo.
- No se documentan sesgos demográficos ni de otro tipo; al derivar de un dataset de entrenamiento no especificado, pueden existir sesgos en la calidad del matting según tono de piel, ropa o iluminación.
- Riesgo de artefactos en bordes finos (pelo, transparencias) no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a LICENSE y NOTICE para condiciones adicionales que no se detallan.
- No hay descargas ni validación comunitaria (0 descargas, 0 likes), lo que reduce la confianza en la reproducibilidad del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/MichaaAI/pp-matting-v2-litert-g4
- Repositorio de conversión a PyTorch: https://github.com/yakhyo/ppmatting
- PaddleSeg (modelo original PP-MattingV2): no disponible en la información proporcionada
