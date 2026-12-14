# k4ny-dev/birefnet-coreml

## Resumen

BiRefNet para Core ML es una conversión al formato Core ML con cuantización de 8 bits del modelo BiRefNet (Bilateral Reference Network) desarrollado originalmente por ZhengPeng7. Se trata de un modelo especializado en segmentación de primer plano y eliminación de fondos (background removal) de imágenes, empaquetado para su ejecución nativa en el ecosistema Apple (macOS, iOS, iPadOS) a través del framework Core ML.

La conversión la ha realizado el usuario k4ny-dev y está publicada bajo licencia MIT, heredada del modelo original. El repositorio ocupa aproximadamente 0,2 GB, lo que refleja el resultado de la cuantización a 8 bits respecto a los pesos originales. El modelo está pensado para integrarse en aplicaciones que necesiten recortar sujetos de imágenes sin depender de servicios en la nube, aprovechando la aceleración por hardware de los chips Apple (Neural Engine y GPU integrada).

La información disponible en la model card es muy escueta: no se detallan parámetros, contexto, idiomas ni resultados de benchmarks. Esta ficha recoge únicamente los datos verificables de la model card y del repositorio, indicando explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network), red neuronal convolucional para segmentación de imagen; pesos convertidos a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no procesa texto) |
| Tipos de cuantizacion | 8 bits (cuantización incluida en la conversión Core ML) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage / .mlmodel) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de imagen basada en referencias bilaterales, diseñada específicamente para la tarea de segmentación de primer plano y eliminación de fondos. La arquitectura combina módulos de extracción de características con mecanismos de referencia que permiten refinar los bordes y preservar detalles finos del sujeto segmentado. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado, ya que la model card del autor de la conversión no los incluye.

La innovación principal de esta publicación no reside en la arquitectura original, sino en el proceso de conversión: el modelo se ha exportado a Core ML con cuantización de 8 bits, lo que reduce el tamaño del artefacto (0,2 GB en el repositorio) y permite su ejecución optimizada en dispositivos Apple. No se detallan en la información disponible las técnicas exactas de conversión, el pipeline de calibración de la cuantización ni posibles pérdidas de precisión respecto al modelo original en PyTorch.

## Capacidades

- Eliminación de fondos de imágenes: segmentación de primer plano con generación de máscara alfa.
- Segmentación de sujetos con preservación de bordes y detalles finos (característica de BiRefNet).
- Ejecución nativa en Core ML, con posible aprovechamiento del Neural Engine y GPU de chips Apple.
- Inferencia local sin conexión a servicios externos.
- No se ha documentado soporte de tool calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.
- No se ha documentado capacidad multilingüe ni procesamiento de texto.
- No se ha documentado modo thinking, visión general (más allá de la segmentación) ni audio.

## Casos de uso

- Edición fotográfica en macOS e iOS: integrar el modelo en una app de retoque para recortar sujetos y sustituir fondos, aprovechando la ejecución local en Core ML sin subir imágenes a la nube.
- Generación de avatares y fotos de perfil: eliminar el fondo de retratos en aplicaciones de creación de contenido, con procesamiento en el dispositivo que preserva la privacidad del usuario.
- Comercio electrónico: aislar productos sobre fondo blanco o transparente para catálogos, generando máscaras alfa de forma automatizada en un pipeline de preprocesado de imágenes.
- Herramientas de diseño gráfico: ofrecer una función de "quitar fondo" en un editor para Mac o iPad, con latencia baja gracias a la aceleración por hardware del Neural Engine.
- Automatización de flujos de trabajo en macOS: procesar lotes de imágenes (por ejemplo, en un script o app de escritorio) para recortar sujetos antes de pasarlos a otros modelos o servicios.
- Aplicaciones de realidad aumentada: segmentar al usuario en tiempo real para superponer efectos o fondos virtuales en apps de iOS, donde la inferencia local reduce la latencia y el consumo de red.
- Preprocesado para otros modelos de visión: generar máscaras de primer plano que alimenten tareas posteriores como clasificación, detección o generación de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; al ejecutarse en Core ML, el modelo utiliza memoria unificada en chips Apple. El repositorio ocupa 0,2 GB, lo que da una idea del tamaño del artefacto cuantizado a 8 bits.
- GPU recomendadas: no se especifican modelos concretos. Al ser Core ML, está orientado a chips Apple (series M1, M2, M3, M4 y posteriores, así como A-series en iPhone/iPad compatibles con Core ML).
- Cabe en hardware de consumo: sí, previsiblemente en cualquier Mac con chip Apple Silicon y en dispositivos iOS/iPadOS compatibles, dado el reducido tamaño del artefacto.
- Opciones de despliegue: Core ML (framework nativo de Apple), Vision framework, Core ML Tools para integración en apps Swift/Objective-C.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet para Core ML (k4ny-dev) | Segmentación de imagen, conversión Core ML | 8 bits | MIT | Hugging Face (k4ny-dev) |
| BiRefNet original (ZhengPeng7) | Segmentación de imagen, PyTorch | no disponible | MIT | Hugging Face y GitHub |
| Otros modelos de eliminación de fondos (p. ej. U2-Net, RMBG) | Segmentación de imagen | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no se documentan parámetros, dataset de entrenamiento, métricas de calidad ni pérdida de precisión por la cuantización a 8 bits.
- Al ser una conversión no oficial del modelo original, no hay garantía de paridad de resultados con BiRefNet en PyTorch; conviene validar la calidad de las máscaras en el dominio de aplicación concreto.
- La cuantización a 8 bits puede degradar la precisión en bordes finos, pelo o detalles semitransparentes; no se han publicado evaluaciones al respecto.
- El modelo está limitado al ecosistema Apple (Core ML); no es directamente utilizable en Linux, Windows o entornos de servidor sin herramientas de conversión adicionales.
- No procesa texto ni lenguaje natural, por lo que no aplican capacidades multilingües, tool calling ni agentes.
- Licencia MIT: permite uso comercial y modificación, pero se debe conservar el aviso de copyright original (Copyright (c) 2024 ZhengPeng).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se especifican requisitos mínimos de versión de iOS/macOS ni de Core ML Tools para su uso.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/k4ny-dev/birefnet-coreml
- Repositorio original en GitHub: https://github.com/ZhengPeng7/BiRefNet
- Modelo original en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet
