# changh95/PaddleOCR-VL

## Resumen

PaddleOCR-VL es el reconocedor de elementos del pipeline de análisis documental de PaddlePaddle (Baidu). Combina un codificador visual de estilo NaViT (27 capas, anchura 1152, posiciones rotatorias 2D) que procesa la imagen a su resolución nativa —hasta aproximadamente un megapíxel en las versiones 1.5 y 1.6, y 2,8 megapíxeles en la primera versión—, un proyector que fusiona parches de 2 x 2 en un único token y el modelo de lenguaje ERNIE-4.5-0.3B como decodificador. El resultado es un modelo de aproximadamente 0,9B parámetros especializado en reconocimiento de texto (109 idiomas), tablas (secuencia de celdas OTSL), fórmulas (LaTeX) y gráficos.

La ficha que nos ocupa, `changh95/PaddleOCR-VL`, no es el modelo original sino un port de terceros empaquetado con `tt-model-manager` para ejecutarse sobre hardware Tenstorrent p150 (acelerador de inferencia). Los pesos son los oficiales de PaddlePaddle, sin modificar, y el paquete añade el preprocesado de imagen, la plantilla de chat y los presets de tareas, además de compilar el codificador visual y el prefill como grafos tt-nn trazados (pesos bfloat16) y cada token decodificado como un megakernel (pesos block-float-8). Es relevante para quienes despliegan OCR de alta precisión en aceleradores Tenstorrent en lugar de GPU convencionales.

El port no incluye la etapa de layout de página del pipeline oficial (PP-DocLayout), cuyos pesos solo se publican en formato propio de PaddlePaddle; por tanto, no ofrece un endpoint de parsing de documento completo. Se sirven tres checkpoints (1.6 por defecto, 1.5 y vl) desde una misma imagen como perfiles de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual NaViT (27 capas, anchura 1152, posiciones rotatorias 2D) + proyector de parches 2x2 + LLM ERNIE-4.5-0.3B |
| Parametros totales | ~0,9B (PaddleOCR-VL-0.9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (codificador visual y prefill), block-float-8 (megakernel del decodificador) |
| Idiomas soportados | 109 idiomas para reconocimiento de texto |
| Licencia | apache-2.0 |
| Formato de pesos | pesos oficiales de PaddlePaddle descargados de los repositorios originales; empaquetado como contenedor tt-model con grafos tt-nn compilados |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño del PaddleOCR-VL original: un codificador visual tipo NaViT que lee la imagen a su resolución propia sin reescalado fijo, con posiciones rotatorias bidimensionales, seguido de un proyector que agrupa parches de 2 x 2 en un token y un modelo de lenguaje ERNIE-4.5-0.3B que genera la respuesta condicionada por una tarea (OCR, tabla, fórmula, gráfico, spotting o sello). El modelo se activa mediante prompts de tarea predefinidos incluidos en el paquete.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se especifican en la información disponible; la model card remite a las fichas originales de PaddlePaddle para esos datos. La innovación técnica del port reside en la implementación: el codificador visual y la fase de prefill se ejecutan como grafos tt-nn trazados con pesos bfloat16, y cada token decodificado se lanza como un megakernel con pesos block-float-8 y decodificación greedy o muestreo en dispositivo. La primera compilación de los programas de dispositivo (unos 1500 kernels, aproximadamente 18 minutos en un host de 8 núcleos) se cachea para arranques posteriores de alrededor de un minuto.

## Capacidades

- Reconocimiento de texto en 109 idiomas sobre líneas y párrafos.
- Reconocimiento de tablas como secuencia de celdas OTSL, convertida a HTML por el paquete.
- Reconocimiento de fórmulas en LaTeX.
- Interpretación de gráficos.
- Text spotting (detección de líneas con sus polígonos) en las versiones 1.5 y 1.6.
- Reconocimiento de sellos en las versiones 1.5 y 1.6.
- Procesamiento de imágenes a resolución nativa (hasta ~1 MP en 1.5/1.6; hasta 2,8 MP en la primera versión).
- Servidor HTTP propio en el puerto 20000 con endpoints `/ocr` (JSON y multipart) y `POST /v1/chat/completions` en formato OpenAI.
- Streaming de deltas de texto mediante SSE.
- Tres perfiles de servicio seleccionables (`1.6`, `1.5`, `vl`) desde una misma imagen.
- No incluye tool calling, agentes ni razonamiento multi-paso; es un modelo de reconocimiento de elementos, no un asistente conversacional general.

## Casos de uso

- Digitalización de facturas y albaranes: enviar recortes de cada elemento detectado por un layout detector propio al endpoint `/ocr` con tarea `table` para extraer la tabla de líneas en HTML y volcarla a un sistema de contabilidad.
- Extracción de fórmulas científicas: procesar recortes de artículos con la tarea `formula` para obtener el LaTeX y reinsertarlo en editores o repositorios de documentación técnica.
- Reconocimiento de texto multilingüe en archivos históricos: usar la tarea `ocr` sobre líneas recortadas en cualquiera de los 109 idiomas soportados, con el codificador visual leyendo a resolución nativa para preservar detalles tipográficos.
- Verificación de sellos y firmas en documentos oficiales: emplear la tarea `seal` de los perfiles 1.5 y 1.6 sobre recortes de la zona del sello para validar su presencia y contenido.
- Extracción de datos de gráficos en informes financieros: enviar el recorte del gráfico con la tarea `chart` para obtener los valores representados y alimentar un pipeline de análisis.
- Text spotting en páginas completas: usar la tarea `spotting` con páginas enteras (hasta ~1 MP) para obtener líneas de texto con sus polígonos, útil como etapa previa a un OCR estructurado o para anotación automática de datasets.
- Despliegue en infraestructura Tenstorrent: servir el modelo en un p150 para OCR de baja latencia y una petición simultánea, en entornos donde no se dispone de GPU NVIDIA o se busca descargar el cómputo de la GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent p150 (requisito exclusivo del port; no se ejecuta en GPU convencional con este paquete).
- VRAM estimada: no aplica; el modelo reside en la memoria del p150. Los pesos se sirven en bfloat16 y block-float-8 según la etapa.
- Disco: aproximadamente 2 GB por perfil servido (5,8 GB para los tres checkpoints), más la imagen del contenedor.
- Primera compilación: unos 1500 kernels, aproximadamente 18 minutos en un host de 8 núcleos; empaquetado del megakernel del decodificador, unos 20 segundos. Arranques posteriores en torno a un minuto (66 s para el perfil 1.6).
- Despliegue: `tt serve changh95/PaddleOCR-VL` (requiere Tenstorrent CLI y Docker) o `tt-model serve changh95/PaddleOCR-VL` sin tt-cli. Servidor HTTP propio en el puerto 20000.
- No compatible con vLLM, llama.cpp, Ollama ni TGI en esta distribución.
- Latencia y throughput: no disponibles; el diseño apunta a una petición simultánea y baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL (port changh95) | ~0,9B | no disponible | Tenstorrent p150 | apache-2.0 | Reconocimiento de elementos; sin etapa de layout |
| PaddleOCR-VL original (PaddlePaddle) | ~0,9B | no disponible | GPU convencional | apache-2.0 | Pipeline completo con PP-DocLayout |
| Alternativas OCR-VL de propósito general | no disponible | no disponible | GPU convencional | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es un port de terceros no afiliado ni respaldado por Baidu ni por el equipo de PaddlePaddle; la responsabilidad de validación recae en el desplegador.
- No incluye la etapa de layout de página (PP-DocLayout): hay que enviar recortes de elementos o páginas completas con las tareas `ocr`/`spotting`. No existe endpoint de parsing de documento completo.
- El servidor expone la API propia del modelo, no una API de chat compatible con OpenAI plena; las formas de petición y respuesta son específicas.
- Una sola petición simultánea: no apto para alta concurrencia sin replicar instancias.
- Dependencia de hardware Tenstorrent p150; no ejecutable en GPU convencional con este paquete.
- Riesgo de alucinación inherente al decodificador ERNIE-4.5-0.3B en textos ambiguos o imágenes de baja calidad; conviene validar la salida en producción.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Limitaciones de resolución: ~1 MP en 1.5/1.6 y 2,8 MP en la primera versión; imágenes mayores requieren recorte previo.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia de los checkpoints originales de PaddlePaddle en sus repositorios.
- La primera compilación de kernels es costosa en tiempo; planificar el arranque en frío en entornos de producción.

## Enlaces

- Repositorio del port: https://huggingface.co/changh95/PaddleOCR-VL
- Modelo base 1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Modelo base 1.5: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5
- Modelo base original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- Código oficial: https://github.com/PaddlePaddle/PaddleOCR
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Requisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
