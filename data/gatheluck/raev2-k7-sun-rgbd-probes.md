# gatheluck/raev2-k7-sun-rgbd-probes

## Resumen

`gatheluck/raev2-k7-sun-rgbd-probes` es un modelo de segmentación de imágenes publicado por el usuario gatheluck en Hugging Face, construido como fine-tuning del backbone `facebook/dinov3-vitl16-pretrain-lvd1689m` (DINOv3 ViT-L/16 preentrenado). El identificador sugiere un conjunto de sondas de segmentación (probes) entrenadas sobre el dataset SUN RGB-D, probablemente en el contexto de un método denominado "RAEv2" y una configuración "k7". El pipeline declarado es `image-segmentation`.

El modelo es relevante como referencia técnica para experimentos de segmentación sobre interiores RGB-D y como ejemplo de adaptación de un ViT grande preentrenado a una tarea densa concreta. El repositorio está marcado como restringido (gated) y no presenta descargas ni likes en el momento de la consulta, lo que indica un uso experimental o de investigación más que un despliegue en producción.

La información pública disponible es muy limitada: no se detallan parámetros, contexto, idiomas, datos de entrenamiento ni resultados de benchmarks. Esta ficha recoge únicamente lo verificable y marca explícitamente como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) como backbone, base `facebook/dinov3-vitl16-pretrain-lvd1689m`; cabezales de segmentación (probes) no detallados |
| Parametros totales | no disponible (el backbone ViT-L/16 ronda los 300 M, pero el dato no se confirma en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea visual, sin componente lingüístico declarado) |
| Licencia | dinov3 (etiquetada como `license:other` en Hugging Face) |
| Formato de pesos | no disponible (tamaño del repo 0.0 GB en la ficha) |

## Arquitectura y entrenamiento

El modelo se construye sobre DINOv3 ViT-L/16, un transformer de visión con parches de 16x16 y preentrenamiento auto-supervisado de la familia DINOv3. Sobre ese backbone se han añadido sondas (probes) de segmentación, presumiblemente cabezales ligeros entrenados para producir máscaras densas sobre imágenes del dataset SUN RGB-D, que contiene escenas de interior con anotaciones RGB-D.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO (no aplicable a una tarea densa de visión) ni innovaciones técnicas concretas del método "RAEv2" o de la configuración "k7". Tampoco se detalla si las sondas operan solo sobre RGB o también sobre profundidad, pese a la referencia a SUN RGB-D en el nombre.

## Capacidades

- Segmentación de imágenes (pipeline `image-segmentation` declarado en Hugging Face).
- Segmentación densa de escenas de interior, coherente con el dataset SUN RGB-D referenciado en el identificador.
- Extracción de características visuales mediante el backbone DINOv3 ViT-L/16.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe ni de generación de texto.
- No se declara modo "thinking", visión multimodal con lenguaje, audio ni otras capacidades especiales.

## Casos de uso

- Segmentación de escenas de interior en investigación: el modelo puede emplearse para obtener máscaras densas sobre imágenes de habitaciones y comparar la calidad de las sondas frente a otros backbones ViT en experimentos controlados.
- Prototipado de percepción para robótica doméstica: al estar entrenado sobre SUN RGB-D, encaja en pipelines de percepción que necesitan separar suelo, paredes, muebles y objetos en entornos interiores simulados o reales.
- Evaluación de representaciones DINOv3: sirve como sonda lineal o no lineal para medir cuánta información semántica y espacial conserva el backbone ViT-L/16 en tareas densas.
- Generación de máscaras auxiliares en anotación semi-automática: puede presegmentar imágenes de interior para que anotadores humanos refinen las máscaras, reduciendo el coste de etiquetado.
- Benchmark interno de segmentación: útil como baseline en comparativas de métodos de segmentación sobre SUN RGB-D, siempre que se respete la licencia DINOv3.
- Análisis de imágenes RGB-D en investigación académica: permite estudiar la contribución de la profundidad frente al RGB en la calidad de la segmentación, si las sondas lo permiten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; como referencia orientativa, un ViT-L/16 en precisión FP16 suele requerir del orden de 1-2 GB de VRAM para el backbone, más el coste de los cabezales de segmentación, pero este dato no está confirmado para este repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño típico de un ViT-L/16 es plausible que quepa en GPUs de consumo con 8-16 GB, pero no hay dato oficial.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni similares; al ser un modelo de visión, el despliegue habitual sería vía PyTorch/Transformers).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-sun-rgbd-probes | DINOv3 ViT-L/16 | Segmentación de imágenes | Imagen (resolución no disponible) | dinov3 (`other`) | Gated en Hugging Face |
| facebook/dinov3-vitl16-pretrain-lvd1689m | DINOv3 ViT-L/16 | Backbone visual auto-supervisado | Imagen | dinov3 | Público en Hugging Face |
| Otros modelos de segmentación sobre SUN RGB-D | no disponible | Segmentación | no disponible | no disponible | no disponible |

La comparativa se limita al backbone base, ya que no se han identificado en la información disponible alternativas directamente comparables con la misma configuración de sondas.

## Limitaciones y advertencias

- Información muy escasa: no se documentan parámetros, datos de entrenamiento, métricas ni detalles del método "RAEv2" o de la configuración "k7".
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que limita su uso inmediato.
- Licencia DINOv3 (`license:other`): conviene revisar los términos exactos antes de cualquier uso comercial, ya que las licencias de la familia DINOv3 imponen restricciones específicas.
- Sesgos conocidos: no disponibles; al entrenarse sobre SUN RGB-D, es esperable un sesgo hacia escenas de interior y hacia la distribución de ese dataset, pero no está documentado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de máscaras incorrectas en escenas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica ventana de texto; no se declara soporte multilingüe porque el modelo no genera lenguaje.
- Caveats para producción: el repositorio no muestra descargas ni validación externa, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos podrían no estar publicados o gestionarse de forma separada; no se recomienda su uso en producción sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-sun-rgbd-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
