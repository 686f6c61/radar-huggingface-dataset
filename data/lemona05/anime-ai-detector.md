# lemona05/anime-ai-detector

## Resumen

Anime AI Detector es un modelo ONNX de clasificación binaria diseñado para distinguir ilustraciones de anime generadas por IA de las dibujadas por humanos. Lo publica el usuario lemona05 en Hugging Face bajo licencia MIT. No se trata de un modelo generativo, sino de un clasificador construido sobre las representaciones internas de CLIP ViT-L/14 (openai/clip-vit-large-patch14): extrae las características CLS de las capas 12, 16, 20 y 24 del encoder visual y entrena una regresión logística sobre ellas para producir un logit de decisión.

El modelo está pensado para ejecutarse en el navegador, gracias a su exportación a ONNX con cuantización dinámica int8. Acepta una imagen RGB de 224×224 píxeles normalizada en el rango 0-255 y devuelve dos salidas: un logit global y 256 puntuaciones por parche, lo que permite señalar regiones de la imagen con mayor probabilidad de haber sido generadas artificialmente. El repositorio ocupa 0,3 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

Su relevancia es acotada pero concreta: cubre la detección de arte anime sintético en un formato ligero y desplegable en cliente, un nicho donde los detectores genéricos de imágenes IA rinden peor por el estilo estilizado del dominio. El autor advierte explícitamente que es una herramienta auxiliar y que no debe usarse como prueba concluyente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (encoder visual) + regresión logística sobre características CLS de capas 12, 16, 20 y 24 |
| Parametros totales | no disponible (el repo pesa 0,3 GB; el backbone CLIP ViT-L/14 tiene ~428 M de parámetros, pero el modelo exportado incluye solo el encoder visual y la regresión logística) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | int8 dinámica (ONNX) |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo no entrena un transformer desde cero: reutiliza el encoder visual de CLIP ViT-L/14, congelado, y extrae el token CLS de cuatro capas intermedias (12, 16, 20 y 24). Sobre esas representaciones concatenadas ajusta una regresión logística que produce un logit de clasificación. Esta aproximación de "sonda lineal sobre características preentrenadas" es barata de entrenar y de ejecutar, y explica el reducido tamaño del artefacto final.

La exportación se realiza a ONNX con cuantización dinámica int8, lo que permite inferencia en CPU y en navegador mediante ONNX Runtime Web. La entrada se define como `image` con forma (1, 224, 224, 3) en rango 0-255 RGB. Las salidas son `logit` (puntuación global) y `patch` (256 puntuaciones por parche de la rejilla 16×16 de ViT). El autor fija dos umbrales sobre el logit en el conjunto de validación con el modelo int8: por encima de 1,1771 se considera "alta probabilidad de IA" y por debajo o igual a -0,9252 "alta probabilidad de humano". No se detalla la composición del dataset de entrenamiento, el número de imágenes, el proceso de etiquetado ni si hubo aumentación de datos.

## Capacidades

- Clasificación binaria de imágenes de anime en dos clases: generada por IA o dibujada por humano.
- Salida de un logit global y de 256 puntuaciones por parche, útiles para localizar regiones sospechosas.
- Inferencia en navegador vía ONNX Runtime Web, sin necesidad de servidor.
- Ejecución en CPU gracias a la cuantización int8 dinámica.
- Procesamiento de imágenes RGB de 224×224 píxeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No procesa lenguaje natural: es exclusivamente un modelo de visión.
- No se documentan capacidades multilingües ni de otro tipo.

## Casos de uso

- Moderación de comunidades de arte: integrado en el cliente web de un foro o galería, permite marcar automáticamente ilustraciones sospechosas de ser generadas por IA antes de su publicación, sin enviar la imagen a un servidor.
- Etiquetado de datasets de ilustración: al ejecutarse en local y en CPU, sirve para prefiltrar grandes colecciones de imágenes de anime y separar candidatas sintéticas de las dibujadas a mano antes de una revisión humana.
- Extensión de navegador para artistas: un complemento que, al pasar el cursor sobre una imagen en una red social, muestre el logit y un mapa de calor de parches para indicar posibles zonas generadas.
- Herramienta educativa sobre detección de IA: por su tamaño reducido y su licencia MIT, es adecuado para demostraciones en talleres donde se explique cómo funcionan las sondas lineales sobre CLIP.
- Filtrado previo en pipelines de curación de contenido: como primera etapa barata (int8, ONNX) antes de un clasificador más pesado o de una revisión manual, reduciendo el volumen a inspeccionar.
- Auditoría de portfolios: verificación auxiliar de que una colección de ilustraciones no contiene piezas sintéticas, siempre como señal de apoyo y nunca como veredicto único.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC en conjunto de prueba | 0,944 |
| Umbral "alta probabilidad de IA" (int8, validación) | logit > 1,1771 |
| Umbral "alta probabilidad de humano" (int8, validación) | logit ≤ -0,9252 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ni comparaciones con detectores alternativos. El único dato de rendimiento reportado es el AUC de 0,944 sobre el conjunto de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el artefacto ONNX ocupa 0,3 GB, por lo que la huella en memoria es del orden de cientos de MB en int8.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y navegador.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (CPU, WebAssembly).
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), servidores de inferencia compatibles con ONNX.
- Latencia y throughput estimados: no disponibles; dependerá del hardware y del backend ONNX Runtime empleado.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Contexto / dominio | Disponibilidad |
|---|---|---|---|---|---|
| lemona05/anime-ai-detector | Sonda lineal sobre CLIP ViT-L/14, ONNX int8 | Imagen 224×224 | MIT | Detección de anime IA | Hugging Face |
| Alternativas de detección de imágenes IA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento o licencia. La comparativa queda, por tanto, limitada al propio modelo.

## Limitaciones y advertencias

- El autor indica explícitamente que es una herramienta auxiliar y que no debe usarse como base única para un veredicto.
- No se documenta el dataset de entrenamiento, por lo que se desconoce su sesgo respecto a estilos, autores, resoluciones o generadores concretos.
- Riesgo de falsos positivos y negativos fuera de la distribución de entrenamiento; el AUC de 0,944 corresponde al conjunto de prueba del autor y no garantiza el mismo rendimiento en otros datos.
- Los umbrales publicados (1,1771 y -0,9252) están calibrados en el conjunto de validación del autor con el modelo int8; pueden no transferirse a otros datos.
- Sin información sobre idiomas ni sobre sesgos demográficos o culturales, aunque al ser un modelo de visión estos se manifiestan en el dominio visual.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los pesos de CLIP ViT-L/14 subyacentes, que el autor cita como MIT.
- La cuantización int8 puede degradar ligeramente la calibración respecto al modelo en precisión completa.
- No apto para generación de texto, razonamiento, código ni tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lemona05/anime-ai-detector
- CLIP ViT-L/14 base: https://huggingface.co/openai/clip-vit-large-patch14
