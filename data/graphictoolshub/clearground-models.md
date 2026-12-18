# graphictoolshub/clearground-models

## Resumen

Clearground models es un repositorio de modelos ONNX empaquetados para realizar eliminación de fondos (background removal) y segmentación de imágenes directamente en el navegador mediante onnxruntime-web. Lo mantiene el proyecto graphictoolshub como parte de su herramienta Clearground, disponible en su AI Studio, donde las imágenes se procesan en el dispositivo del usuario sin enviarse a servidores externos.

El repositorio contiene dos modelos: una conversión a float16 de ISNet general-use (DIS), de Xuebin Qin et al., con las salidas laterales podadas, y una copia sin modificar de BiRefNet_lite en formato ONNX procedente de onnx-community. Ambos operan sobre entradas de 1024x1024 píxeles RGB y generan una máscara de segmentación binaria que separa el sujeto del fondo.

Su relevancia radica en que ofrece una alternativa de código abierto, con licencias permisivas (Apache-2.0 y MIT), para una tarea de visión por computador muy demandada en aplicaciones web, sin depender de APIs de pago ni de infraestructura de servidor. El tamaño total del repositorio es de aproximadamente 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de segmentación dicotómica de imagen (DIS) basadas en CNN con estructura encoder-decoder; ISNet general-use y BiRefNet_lite |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija de 1024x1024 píxeles) |
| Tipos de cuantizacion | Float16 (pesos) con entrada y salida float32 en ISNet; BiRefNet_lite en float16 |
| Idiomas soportados | No aplica (modelo de imagen); no disponibles en la ficha |
| Licencia | Apache-2.0 (ISNet) y MIT (BiRefNet_lite); el repositorio declara apache-2.0-and-mit |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

ISNet (Highly Accurate Dichotomous Image Segmentation) es una red de segmentación de imagen dicotómica presentada por Qin et al. en ECCV 2022. Se entrenó sobre el conjunto DIS5K, cuyos términos de uso son independientes de la licencia del código. La conversión incluida en este repositorio transforma los pesos de float32 a float16 mediante onnxconverter-common, con una diferencia máxima absoluta de máscara de 0,039 y una media de 0,003 frente a float32 sobre una fotografía de prueba de 1000x1500 píxeles. Las salidas laterales del modelo original se han podado para reducir el tamaño del grafo ONNX.

BiRefNet_lite es una variante ligera de BiRefNet (Bilateral Reference for High-Resolution Dichotomous Image Segmentation), de Zheng et al. (CAAI AIR 2024). Utiliza referencias bilaterales para mejorar la precisión en los bordes de la segmentación. El archivo incluido es una copia sin modificar del export ONNX oficial de onnx-community, en float16. La entrada espera normalización con media y desviación estándar de ImageNet, y la salida requiere aplicar una función sigmoide para obtener la máscara.

## Capacidades

- Eliminación de fondos en imágenes: genera una máscara de segmentación que separa el sujeto principal del fondo.
- Segmentación dicotómica de imagen (DIS): orientada a objetos con bordes finos y estructuras complejas.
- Procesamiento local en navegador mediante onnxruntime-web, sin envío de imágenes a servidores.
- Entrada de imagen RGB de 1024x1024 píxeles normalizada (escala 0..1 menos 0,5 para ISNet; media y desviación estándar de ImageNet para BiRefNet_lite).
- Salida de máscara de segmentación; en BiRefNet_lite es necesario aplicar sigmoide a la salida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Eliminación de fondos en aplicaciones web: integrado con onnxruntime-web, el modelo permite recortar el fondo de fotografías de producto o retratos directamente en el navegador del usuario, sin subir imágenes a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- Herramientas de edición fotográfica online: un editor puede ofrecer una función de "quitar fondo" en un solo clic usando ISNet o BiRefNet_lite como paso de segmentación previo a la composición sobre nuevos fondos.
- Generación de miniaturas y materiales de marketing: procesamiento por lotes de imágenes de catálogo para obtener recortes limpios de producto con bordes precisos, aprovechando la orientación de ambos modelos a segmentación dicotómica de alta precisión.
- Aplicaciones de privacidad en el dispositivo: dado que las imágenes nunca abandonan el dispositivo del usuario, el modelo es adecuado para escenarios con requisitos de privacidad estrictos, como documentos de identidad o fotografías personales.
- Integración en pipelines de diseño gráfico: los archivos ONNX pueden cargarse en flujos de trabajo automatizados (por ejemplo, scripts de Python con onnxruntime) para preparar assets gráficos antes de su publicación.
- Prototipado de aplicaciones de visión en el navegador: desarrolladores que necesiten una segmentación de fondo ligera y sin dependencias de servidor pueden usar estos modelos como base para demos o productos web.
- Creación de stickers y avatares: la máscara binaria generada permite recortar sujetos para generar pegatinas o avatares con transparencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y los modelos están en float16, por lo que la inferencia en CPU o GPU requiere una huella de memoria moderada (del orden de cientos de MB), aunque no se han publicado cifras exactas.
- GPU recomendadas: no disponible. Al tratarse de modelos ONNX ejecutables con onnxruntime-web, están pensados para ejecutarse en el navegador del usuario, potencialmente con aceleración por WebGPU o WebAssembly, sin necesidad de GPU dedicada.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el tamaño reducido del repositorio; no se han publicado requisitos mínimos concretos.
- Opciones de despliegue: onnxruntime-web (navegador), onnxruntime (Python/C++/etc.), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de segmentación de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clearground models (ISNet + BiRefNet_lite) | Segmentación dicotómica ONNX | 1024x1024 RGB | Apache-2.0 y MIT | Hugging Face (graphictoolshub/clearground-models) |
| ISNet / DIS original | Segmentación dicotómica | 1024x1024 | Apache-2.0 (código y pesos) | GitHub xuebinqin/DIS |
| BiRefNet_lite (onnx-community) | Segmentación dicotómica ONNX | 1024x1024 | MIT | Hugging Face onnx-community/BiRefNet_lite-ONNX |
| BiRefNet (completo) | Segmentación dicotómica | Alta resolución | MIT | GitHub ZhengPeng7/BiRefNet |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Orientado exclusivamente a segmentación de imagen; no es un modelo de lenguaje ni soporta tareas de texto, código o razonamiento.
- La entrada está fija a 1024x1024 píxeles; imágenes de otras resoluciones deben redimensionarse, lo que puede afectar a la precisión en detalles finos.
- La conversión de ISNet a float16 introduce una diferencia máxima absoluta de máscara de 0,039 frente a float32, lo que puede degradar ligeramente la precisión en casos límite.
- Los términos de uso del conjunto de datos DIS5K son independientes de la licencia Apache-2.0 del código y los pesos; deben revisarse antes de un uso comercial.
- BiRefNet_lite requiere aplicar sigmoide a la salida y usar normalización de ImageNet; un uso incorrecto de la pre/post-procesado produce máscaras inválidas.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir segmentaciones incorrectas en imágenes con fondos complejos, sujetos múltiples o bordes poco definidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/graphictoolshub/clearground-models
- Aplicación Clearground: https://graphictoolshub.com/ai-studio/clearground/
- ISNet / DIS (GitHub): https://github.com/xuebinqin/DIS
- Términos de uso del dataset DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- BiRefNet (GitHub): https://github.com/ZhengPeng7/BiRefNet
- BiRefNet_lite ONNX (onnx-community): https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
