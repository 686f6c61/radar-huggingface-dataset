# mobilint/efficientnet_el_ra_in1k

## Resumen

`efficientnet_el_ra_in1k` es un clasificador de imagenes basado en EfficientNet-EL (variante "efficientnet_el") entrenado con el esquema de aumento de datos RandAugment sobre ImageNet-1k. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, y esta ficha corresponde a una republicacion de Mobilint en formato ONNX/MXQ empaquetada para su runtime `aries-rb`.

La relevancia de esta version concreta radica en que Mobilint distribuye el checkpoint ya convertido y verificado mediante su release check 1.5.1, con una precision top-1 de 0,81116 sobre las 50.000 imagenes de validacion de ImageNet, lo que supone una retencion del 99,75 % respecto al modelo original. El artefacto pesa aproximadamente 13 MB y se ofrece bajo licencia Apache-2.0, lo que facilita su integracion en pipelines de inferencia en produccion.

Al tratarse de un modelo de vision por computador para clasificacion de imagenes y no de un modelo de lenguaje, no dispone de ventana de contexto, parametros activos ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-EL (familia EfficientNet, convolucional) con entrenamiento RandAugment (`ra_in1k`) |
| Parametros totales | no disponible (el artefacto MXQ ocupa 13.018.203 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7; modos de ejecucion `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | ONNX / MXQv7 (runtime `aries-rb` de Mobilint) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia EfficientNet, una arquitectura convolucional que escala de forma compuesta profundidad, anchura y resolucion de entrada. La variante `el` corresponde a un tamano intermedio-grande dentro de la familia EfficientNet original. El sufijo `ra_in1k` indica que el entrenamiento utilizo RandAugment como politica de aumento de datos sobre el conjunto ImageNet-1k, siguiendo la receta habitual de los modelos de timm.

No se dispone de informacion detallada sobre el numero exacto de tokens o imagenes vistas, la composicion del dataset mas alla de ImageNet-1k, ni sobre si se aplicaron tecnicas de ajuste fino adicionales. La model card no documenta innovaciones tecnicas especificas mas alla del empaquetado en formato MXQv7 para el runtime `aries-rb`, que soporta cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada mediante el runtime `aries-rb` de Mobilint con soporte para los modos `single`, `multi`, `global4` y `global8`.
- Extraccion de caracteristicas visuales (al ser un backbone convolucional, puede reutilizarse como extractor en tareas descendentes, aunque no se documenta explicitamente).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en las 1.000 clases de ImageNet con una precision top-1 de 0,81116, adecuado para sistemas de moderacion de contenido o catalogacion automatica.
- Filtrado previo en pipelines de vision: al ser un modelo ligero (13 MB), puede actuar como primera etapa de cribado antes de modelos mas costosos, descartando imagenes irrelevantes.
- Clasificacion en dispositivos con recursos limitados: el formato MXQv7 y los modos `global4`/`global8` del runtime `aries-rb` estan pensados para ejecucion eficiente en hardware de borde.
- Extraccion de caracteristicas para recuperacion de imagenes: el backbone convolucional puede generar embeddings visuales para busqueda por similitud, aunque requiere adaptacion.
- Monitorizacion de camaras en tiempo real: la baja huella de memoria permite procesar flujos de video en dispositivos embebidos para detectar categorias de objetos.
- Validacion de modelos en pipelines de ML: util como referencia reproducible con hash SHA-256 y protocolo de evaluacion documentado para comparar conversiones o cuantizaciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,81116 | Release check 1.5.1, run `20261205T111608Z-ba858789` |
| ImageNet (val, 50.000 muestras) | Retencion top-1 | 99,754 % | Respecto al modelo original |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 13.018.203 bytes (aproximadamente 13 MB), por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no disponible. El runtime `aries-rb` de Mobilint sugiere despliegue en hardware especifico del fabricante, pero no se documentan modelos de GPU concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del artefacto, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runtime `aries-rb` de Mobilint (formato MXQv7). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificacion de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet_el_ra_in1k (Mobilint) | no disponible (13 MB en MXQ) | no aplica | Top-1 ImageNet 0,81116 | Apache-2.0 | Hugging Face (mobilint) |
| efficientnet_el.ra_in1k (timm) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes EfficientNet (b0-b7) | no disponible | no aplica | no disponible | Apache-2.0 (timm) | Hugging Face (timm) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo restringido a clasificacion de imagenes; no es un modelo de lenguaje ni soporta tareas de texto.
- Entrenado exclusivamente sobre ImageNet-1k, por lo que su vocabulario de clases esta limitado a las 1.000 categorias de ese dataset.
- Riesgo de sesgo heredado de ImageNet-1k: las clases y la distribucion del dataset pueden introducir sesgos en la prediccion.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza, especialmente en imagenes fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que la publicacion no otorga derechos adicionales y que la licencia upstream de timm sigue siendo aplicable.
- El formato MXQv7 y el runtime `aries-rb` son especificos de Mobilint; la portabilidad a otros runtimes no esta documentada.
- No se documentan terminos del dataset de entrenamiento (ImageNet-1k) mas alla de la mencion en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientnet_el_ra_in1k
- Modelo upstream (timm): https://huggingface.co/timm/efficientnet_el.ra_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_el_ra_in1k
