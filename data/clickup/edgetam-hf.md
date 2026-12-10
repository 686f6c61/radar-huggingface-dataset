# clickup/edgetam-hf

## Resumen

EdgeTAM es un modelo de segmentación de vídeo y generación de máscaras desarrollado originalmente por Meta AI (C. Zhou et al., "EdgeTAM: On-Device Track Anything Model", CVPR 2025). El repositorio `clickup/edgetam-hf` es una copia byte a byte del checkpoint en formato transformers publicado por `yonigozlan/EdgeTAM-hf`, mantenida por ClickUp para que su funcionalidad de eliminación de fondo en vídeo dentro de Creative Studio no dependa de un repositorio de terceros. No introduce ninguna modificación sobre los pesos originales.

El modelo resuelve el problema de "track anything" en vídeo: dado un objeto o región de interés en un fotograma, propagar su máscara a lo largo de la secuencia de vídeo con un coste computacional muy reducido, pensado para ejecución en dispositivo (on-device). Con ~13,9 millones de parámetros y un peso de unos 56 MB, es un modelo extremadamente ligero comparado con alternativas como SAM 2 o SAM 2.1, lo que lo hace adecuado para entornos con recursos limitados.

Su relevancia actual radica en que demuestra que la segmentación y el seguimiento de objetos en vídeo pueden llevarse a hardware de borde y a aplicaciones de navegador, manteniendo la licencia permisiva Apache-2.0 que Meta aplicó a EdgeTAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeTAM (variante ligera de SAM 2 orientada a dispositivo; memoria temporal de seguimiento en vídeo) |
| Parametros totales | 13.943.298 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa fotogramas de vídeo, no texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe una variante ONNX en `clickup/edgetam-video-onnx`) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tambien existe variante ONNX en otro repositorio del mismo autor) |

## Arquitectura y entrenamiento

EdgeTAM es una variante optimizada de la familia Segment Anything Model 2 (SAM 2), diseñada específicamente para ejecución en dispositivo. Combina un codificador de imagen ligero con un mecanismo de memoria temporal que permite propagar máscaras de objetos a lo largo de los fotogramas de un vídeo. El checkpoint aquí alojado incluye, entre otros, dos tensores críticos: la codificación temporal de la memoria y el embedding de "sin memoria" (2.816 bytes en total), que son precisamente los que la aplicación de ClickUp lee mediante una petición HTTP `Range` y verifica contra su SHA-256.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens o los procedimientos de ajuste (RLHF/DPO) en la información proporcionada; el modelo se apoya en la investigación publicada por Meta en CVPR 2025. La innovación principal es la reducción drástica de parámetros (frente a los cientos de millones de SAM 2) manteniendo la capacidad de seguimiento de objetos en vídeo, lo que habilita su uso en navegador y en hardware de borde.

## Capacidades

- Segmentación de objetos en imágenes y vídeo a partir de indicaciones (puntos, cajas o máscaras).
- Generación de máscaras (`mask-generation` como pipeline principal).
- Seguimiento temporal de objetos ("track anything") a lo largo de secuencias de vídeo mediante memoria temporal.
- Funcionamiento en dispositivo y en navegador gracias a su reducido tamaño (~56 MB de pesos).
- Lectura selectiva de tensores por bytes mediante peticiones HTTP `Range`, útil para cargas parciales en clientes.
- No dispone de generación de texto, razonamiento, código ni capacidades multilingües: es un modelo puramente de visión.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Eliminación de fondo en vídeo: es el caso concreto para el que ClickUp mantiene este repositorio; el modelo propaga la máscara del sujeto a lo largo de los fotogramas para recortar el fondo en Creative Studio (plugin `@time-loop/scene-studio-plugin-erase`, ADR 0110).
- Edición de vídeo en navegador: al pesar ~56 MB y poder cargarse por partes mediante peticiones `Range`, encaja en aplicaciones web que necesitan segmentación sin enviar el vídeo a un servidor.
- Seguimiento de objetos en tiempo real en dispositivos de borde: cámaras inteligentes, drones o dispositivos móviles que requieren segmentación con latencia baja y sin GPU dedicada.
- Herramientas de videoconferencia: sustitución o desenfoque de fondo en tiempo real procesando localmente cada fotograma.
- Anotación automática de datasets de vídeo: generación de máscaras por objeto para acelerar el etiquetado en pipelines de visión por computador.
- Análisis deportivo o de vigilancia: seguimiento de un jugador o vehículo concreto a lo largo de una secuencia para extraer trayectorias y métricas.
- Prototipado rápido en investigación: al ser un checkpoint transformers estándar, permite integrarse en experimentos con `transformers` y compararse con SAM 2 sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (J&F, IoU, latencia) y la búsqueda web no aporta datos numéricos sobre este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~13,9 M de parámetros y pesos de ~56 MB, cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, GPUs integradas y aceleradores móviles. Una RTX 4090 o A100 no aportan ventaja significativa frente a hardware modesto para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre, y también en CPU.
- Opciones de despliegue: `transformers` (pipeline `mask-generation`), y variante ONNX disponible en `clickup/edgetam-video-onnx` para inferencia en navegador o runtime ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por diseño está orientado a ejecución en dispositivo con requisitos de cómputo reducidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeTAM (este) | 13,9 M | vídeo / imagen | segmentación y tracking | Apache-2.0 | Hugging Face, ONNX |
| SAM 2 (Meta) | cientos de millones (no disponible el dato exacto aquí) | vídeo / imagen | segmentación y tracking | Apache-2.0 | Hugging Face, GitHub |
| SAM 2.1 (Meta) | no disponible | vídeo / imagen | segmentación y tracking | Apache-2.0 | Hugging Face, GitHub |

No se dispone de datos de rendimiento comparativo (métricas J&F, IoU o latencia) en la información proporcionada para establecer una comparación cuantitativa con SAM 2 o SAM 2.1.

## Limitaciones y advertencias

- Es un modelo de visión: no genera texto, no razona y no soporta instrucciones en lenguaje natural; cualquier uso como "modelo de lenguaje" es inadecuado.
- Al ser una variante ligera de SAM 2, su precisión en objetos pequeños, oclusiones prolongadas o escenas complejas puede ser inferior a la de los modelos SAM 2 completos; no hay métricas publicadas para cuantificarlo.
- Riesgo de deriva de máscara en secuencias largas de vídeo por la memoria temporal limitada.
- El repositorio es una copia congelada: los archivos no cambian y una nueva versión del modelo implicaría una nueva revisión; no se garantizan actualizaciones.
- Aunque la licencia es Apache-2.0, conviene revisar el archivo `LICENSE` incluido y las condiciones del modelo base original de Meta para uso comercial en productos derivados.
- La información sobre sesgos o alucinaciones no aplica en el sentido de los LLM, pero sí puede haber sesgos en la calidad de segmentación según el tipo de objeto, iluminación o resolución del vídeo.
- El repositorio no incluye documentación de uso detallada más allá de la model card; la integración depende de la API de `transformers` o de la variante ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/clickup/edgetam-hf
- Modelo base (transformers port): https://huggingface.co/yonigozlan/EdgeTAM-hf/tree/c266ce53b3fc00f0f495b583f6a116c4e57f53bb
- Repositorio oficial de Meta: https://github.com/facebookresearch/EdgeTAM
- Variante ONNX de ClickUp: https://huggingface.co/clickup/edgetam-video-onnx
- Paper: C. Zhou et al., "EdgeTAM: On-Device Track Anything Model", CVPR 2025
- ClickUp: https://clickup.com/
