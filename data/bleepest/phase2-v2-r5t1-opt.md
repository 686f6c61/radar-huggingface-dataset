# Bleepest/phase2-v2-r5t1-opt

## Resumen

Bleepest/phase2-v2-r5t1-opt es un artefacto de interpretabilidad mecanística, no un modelo de lenguaje generativo. Se trata de un lector de activaciones de posición única ("single-position activation reader") desarrollado por Bleepest para el Looped Lens Challenge, un reto de investigación impulsado por NDIF (National Deep Inference Fabric). El artefacto se acopla al modelo base thinkingmachines/Inkling-2-Mini y lee las activaciones internas en las visitas 27, 29, 36, 42, 43, 44, 45 y 46 y 47 de un modelo con arquitectura en bucle (looped), un tipo de diseño en el que un mismo bloque se aplica repetidamente sobre el estado oculto.

El repositorio ocupa 0,8 GB y contiene únicamente adaptadores en FP32 para CPU, dos referencias de enrutamiento de tokens derivadas de Inkling-2-Mini y tablas de limpieza de vocabulario y atributos. No incluye el backbone del modelo, datos de entrenamiento, imágenes ni estado del optimizador. La relevancia actual reside en su uso como herramienta de diagnóstico: permite inspeccionar qué predicciones están latentes en una visita concreta del bucle, lo que resulta útil para estudiar cómo se forma la respuesta final en modelos con razonamiento iterativo.

La licencia es MIT para la contribución de Bleepest, mientras que el modelo base y las fuentes de datos conservan sus propios términos (Apache 2.0 para Inkling-2-Mini, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de activaciones (adaptadores FP32) acoplado a un modelo base con arquitectura en bucle |
| Parametros totales | no disponible (el repo contiene solo adaptadores, no el backbone) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los adaptadores se distribuyen en FP32 y portadores nativos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (contribución de Bleepest); modelo base y fuentes con sus propios términos |
| Formato de pesos | safetensors (vision.safetensors y text.safetensors) con carga perezosa |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal entrenada de extremo a extremo, sino un conjunto de lectores de activaciones que operan sobre el estado oculto de Inkling-2-Mini en visitas específicas del bucle. El camino de texto combina un "suffix reader" con un "direct reader", y compuertas lineales controlan cuánto aporta un especialista puente en cada visita. El camino de imagen combina tres lectores de activaciones por visita usando la normalización final y la cabeza de salida de Mini; las predicciones de color y de carácter o forma pueden reservar hasta dos posiciones en el top diez.

En entrenamiento se usaron prompts transformados, ejercicios generados, recortes y etiquetas de un conjunto amplio de fuentes: LVIS, COCO, COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu, 2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, Wikidata5M, GSM8K, SVAMP, MathQA y CRUXEval, además de anotaciones de Visual Genome. Qwen2.5-VL-32B-Instruct se usó como profesor offline de color (no se ejecuta en inferencia) y Thinking Machines Lab Inkling-2-Small se usó offline para la síntesis de prompts b5_text. Todos los objetivos KL de subpreguntas provinieron de Inkling-2-Mini; no se destilaron logits de profesores externos. El split "zero-loss" preserva la precisión FP32 original de R5T1.

## Capacidades

- Lectura de activaciones de posición única en las visitas 27, 29, 36, 42, 43, 44, 45, 46 y 47 del bucle de Inkling-2-Mini.
- Predicción de contenido adyacente o de la respuesta eventual a partir de una visita concreta; el autor advierte explícitamente que estas predicciones no establecen una explicación causal del razonamiento del modelo.
- Lectura de imagen mediante la combinación de tres lectores por visita con la normalización final y la cabeza de salida de Mini.
- Predicción de color, carácter y forma, con hasta dos posiciones reservadas en el top diez.
- Carga perezosa de vision.safetensors para posiciones de imagen y text.safetensors para posiciones de texto.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso por sí mismo.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Investigación de interpretabilidad en modelos en bucle: el lector permite inspeccionar qué predicciones están latentes en visitas intermedias del bucle de Inkling-2-Mini, lo que ayuda a estudiar cómo se refina la representación a lo largo de las iteraciones.
- Diagnóstico de formación de respuesta: comparar las predicciones del lector en las visitas 27, 29, 36 y 42 frente a la salida final permite localizar en qué punto del bucle aparece la información relevante para la respuesta.
- Análisis de representaciones visuales: los lectores de imagen permiten examinar qué atributos (color, forma, carácter) son recuperables en cada visita, útil para estudiar cómo se integra la información visual en el bucle.
- Evaluación de hipótesis causales (con cautela): el artefacto sirve como punto de partida para diseñar experimentos de intervención, aunque el propio autor advierte que las predicciones no constituyen una explicación causal.
- Reproducción de resultados del Looped Lens Challenge: el split zero-loss preserva la precisión FP32 de R5T1, lo que facilita la replicación de experimentos del reto.
- Auditoría de modelos con razonamiento iterativo: en entornos de investigación que necesiten trazar cómo se transforma el estado oculto entre visitas, el lector ofrece una sonda reutilizable sin necesidad de cargar el backbone completo en el repositorio.
- Desarrollo de nuevas sondas: las tablas de enrutamiento y los adaptadores pueden servir de base para construir lectores adicionales sobre Inkling-2-Mini.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,8 GB y contiene adaptadores FP32 para CPU, por lo que la carga de los adaptadores en sí es ligera.
- La inferencia requiere, además, el modelo base Inkling-2-Mini (no incluido en este repo), cuyo tamaño y requisitos de VRAM no están disponibles en la información proporcionada.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090) ni sobre si el conjunto cabe en GPU de consumo.
- Opciones de despliegue: no disponibles; el artefacto está pensado para cargarse con el código del lens de la Fase 2 del Looped Lens Challenge junto a Inkling-2-Mini.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada otros lectores de activaciones comparables para el mismo reto o para modelos en bucle similares.

## Limitaciones y advertencias

- Las predicciones del lector pueden describir contenido adyacente o la respuesta eventual, pero no establecen una explicación causal del razonamiento del modelo; el autor lo advierte de forma explícita.
- El artefacto no incluye el backbone, los registros de entrenamiento, las imágenes, los ítems de evaluación, el estado del optimizador ni credenciales; sin Inkling-2-Mini y el código del lens no es funcional.
- La licencia MIT cubre solo la contribución de Bleepest; el modelo base (Apache 2.0), las fuentes de datos y WordNet 3.0 conservan sus propios términos, algunos con obligaciones de atribución (CC BY-SA 4.0, CC BY-SA 3.0, CC BY 3.0, GPL-3.0).
- La procedencia de los datos de entrenamiento es heterogénea y el propio autor indica que las atribuciones identifican fuentes sin resolver cómo se aplican sus términos a los parámetros aprendidos.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación, ya que no es un modelo generativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se dispone de resultados de benchmarks que permitan evaluar su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bleepest/phase2-v2-r5t1-opt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Versión previa R4V1: https://huggingface.co/Bleepest/phase2-v2-r4v1/tree/df8b7ab0c98df944088732cb4ee249b72f7b3337
- Versión previa R5T1: https://huggingface.co/Bleepest/phase2-v2-r5t1/tree/bf1337b0f839bb02f46d33a330a8e4d29f721897
- Profesor de color offline: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Modelo auxiliar de síntesis de prompts: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Visual Genome: https://visualgenome.org/
- Open Images: https://storage.googleapis.com/openimages/web/factsfigures.html
- LVIS: https://www.lvisdataset.org/
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Open Dutch WordNet: https://github.com/omwn/omw-data/tree/main/wns/nld
- OpenWN-PT: https://github.com/omwn/omw-data/tree/main/wns/por
- MultiWordNet: https://github.com/omwn/omw-data/tree/main/wns/ita
- Wikidata5M (entidades): https://huggingface.co/datasets/Vijaysr4/en_wikidata_5M_entities
- Wikidata5M (etiquetas): https://huggingface.co/datasets/hell0ks/wikidata-label-maps-2025-en-ko
- Wikidata5M (descripciones): https://huggingface.co/datasets/derenrich/wikidata-en-descriptions
