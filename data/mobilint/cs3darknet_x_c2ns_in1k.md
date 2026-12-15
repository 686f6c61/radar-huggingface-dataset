# mobilint/cs3darknet_x_c2ns_in1k

## Resumen

`mobilint/cs3darknet_x_c2ns_in1k` es un modelo de clasificación de imágenes derivado de la arquitectura CSP-DarkNet (`cs3darknet_x`) del repositorio `pytorch-image-models` (timm) de Hugging Face, reempaquetado por Mobilint en su formato propietario MXQv7 para su plataforma de aceleración Aries-RB. El checkpoint original está entrenado sobre ImageNet-1k y clasifica imágenes en las 1000 clases estándar de dicha base de datos.

La relevancia de esta publicación no reside en una arquitectura novedosa, sino en que Mobilint distribuye una versión compilada y verificada del modelo (release check 1.5.1) con métricas reproducibles: exactitud top-1 de 0,8212 sobre las 50.000 muestras de validación de ImageNet y una retención del 99,86 % respecto al modelo de referencia. Es un artefacto orientado a despliegue en hardware de inferencia, no a investigación en entrenamiento.

El modelo se publica bajo licencia Apache-2.0 (tanto el código timm como la model card del checkpoint original), lo que facilita su uso comercial, aunque el formato MXQv7 y los modos de ejecución soportados lo vinculan al ecosistema de herramientas de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSP-DarkNet (`cs3darknet_x`, familia cspnet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen única) |
| Tipos de cuantizacion | no disponible (formato MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (37.893.977 bytes; SHA-256 `74620d460ab8f14180f5cc3667561403b845fc40889fec10fc437999c06902c2`) |

## Arquitectura y entrenamiento

El modelo original es un `cs3darknet_x` de la familia CSPNet (Cross Stage Partial Network), una red convolucional de tipo DarkNet con conexiones parciales por etapa que reduce la redundancia de gradientes y el coste computacional frente a una DarkNet convencional. La variante `_c2ns_in1k` indica un ajuste de canales/etapas y un entrenamiento sobre ImageNet-1k. No se dispone de datos sobre el número de capas, canales por etapa, resolución de entrada ni el número de parámetros totales en la información proporcionada.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases), según la model card. No se documentan detalles del pipeline de entrenamiento (épocas, aumentos de datos, optimizador, regularización) ni si hubo destilación o ajuste posterior. La contribución de Mobilint consiste en la compilación del checkpoint al formato MXQv7 para su runtime, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y una verificación de release (release check 1.5.1, run `20261205T111608Z-42cd6d03`, toolchain `2ce0bc8a4676`) que mide la exactitud tras la conversión.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia de imagen única con salida de etiqueta de clase (y, presumiblemente, puntuaciones por clase; no se detalla el formato de salida).
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) orientados a distintos esquemas de paralelismo o reparto en el acelerador Aries-RB.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingüe ni procesa lenguaje natural; su dominio es exclusivamente visual.
- No se documentan capacidades especiales como detección, segmentación o etiquetado multimodal.

## Casos de uso

- Clasificación de imágenes en producción con acelerador Aries-RB: el modelo está compilado en MXQv7 y verificado con el runtime de Mobilint, por lo que es adecuado para despliegues sobre ese hardware con latencia predecible y sin necesidad de reconvertir el checkpoint.
- Filtrado y moderación de contenido visual: al clasificar en 1.000 categorías de ImageNet, puede usarse como primera etapa para descartar o etiquetar imágenes en pipelines de subida de contenido, con un coste computacional bajo.
- Etiquetado automático de catálogos de producto: útil para asignar categorías gruesas (animales, vehículos, objetos domésticos, instrumentos) a imágenes de inventario antes de un refinamiento manual o de un modelo más específico.
- Clasificación en dispositivos de borde: al ser una CNN de tamaño moderado (checkpoint de ~38 MB en MXQv7), encaja en escenarios de borde donde no hay GPU de gran formato y se requiere un clasificador genérico preentrenado.
- Extracción de características para búsqueda visual: el backbone CSP-DarkNet puede emplearse como extractor de embeddings para recuperación de imágenes por similitud, aunque la model card no documenta explícitamente la salida de características intermedias.
- Baseline de evaluación en proyectos de visión: sirve como referencia reproducible (top-1 0,8212 en ImageNet val) para comparar modelos propios o para validar que una conversión a MXQv7 no degrada la precisión (retención del 99,86 %).
- Prototipado de pipelines de visión en investigación: punto de partida con licencia permisiva para experimentos de clasificación antes de entrenar modelos específicos.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,8212 | 50.000 muestras (val) | Release check 1.5.1, run `20261205T111608Z-42cd6d03` |
| ImageNet-1k | Retención top-1 | 99,8565 % | 50.000 muestras | Respecto al modelo de referencia tras la compilación |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El checkpoint MXQv7 ocupa 37.893.977 bytes (~36,1 MiB); en ejecución, la memoria necesaria depende del runtime de Mobilint y del tamaño de lote, no documentados.
- GPU recomendadas: el modelo está empaquetado para la plataforma Aries-RB de Mobilint; no se especifican GPU convencionales (A100, H100, RTX 4090) compatibles con el formato MXQv7.
- ¿Cabe en GPU de consumo? No disponible. El tamaño del checkpoint sugiere que sí cabría en cualquier GPU de consumo si se dispusiera de una conversión a un formato estándar, pero el artefacto publicado es MXQv7.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`) sobre Aries-RB. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/cs3darknet_x_c2ns_in1k | CSP-DarkNet (cs3darknet_x) | no disponible | no aplica | 0,8212 (verificado en MXQv7) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/cs3darknet_x.c2ns_in1k | CSP-DarkNet (cs3darknet_x) | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, formato PyTorch (timm) |
| Otras variantes CSP-DarkNet de timm | CSP-DarkNet | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al modelo upstream de timm, del que este artefacto es una recompilación; no se dispone de datos de benchmarks de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación de imagen única: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Entrenado exclusivamente sobre ImageNet-1k: su vocabulario visual se restringe a las 1.000 clases de esa base de datos; cualquier objeto fuera de ellas se asignará a la clase más cercana, con el consiguiente riesgo de error.
- Riesgo de sesgo heredado de ImageNet-1k: la distribución de clases y las anotaciones de ImageNet presentan desequilibrios y sesgos conocidos que el modelo reproduce.
- No se documentan métricas de calibración ni de robustez ante corrupción, cambios de dominio o imágenes fuera de distribución.
- El formato MXQv7 y los modos de ejecución (`single`, `multi`, `global4`, `global8`) están ligados al runtime de Mobilint; no se garantiza portabilidad a otros frameworks sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre el modelo upstream de timm y de que no se registraron términos específicos del dataset ImageNet-1k en el proceso de incorporación; conviene revisar las condiciones de uso de ImageNet antes de un despliegue comercial.
- No se dispone de información sobre parámetros totales, resolución de entrada ni requisitos de memoria, lo que dificulta estimar costes de despliegue sin consultar la documentación del runtime de Mobilint.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada (2026-12-15) es posterior a la fecha habitual de publicación; se recomienda verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/cs3darknet_x_c2ns_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/cs3darknet_x.c2ns_in1k/blob/8b23c7ad32dc0ad829b9059316e9f855ed1e4a02/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3darknet_x_c2ns_in1k
