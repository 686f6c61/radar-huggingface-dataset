# husnainbinmunawar/docfusion-train-only-entity-prior-calibrator-experimental

## Resumen

DocFusion train-only entity-prior calibration es un candidato de investigacion publicado por el usuario de Hugging Face husnainbinmunawar dentro del proyecto `04-DocFusion`. No se trata de un modelo de lenguaje generativo, sino de una capa compacta de calibracion de logits (class-prior logit calibrator) que se aplica sobre los logits de entidades multimodales de un checkpoint DocFusion congelado. Su funcion es corregir el sesgo de las probabilidades predichas para las clases de entidad en tareas de comprension de documentos, sin reentrenar el modelo base.

El problema que aborda es el desequilibrio de clases y el sesgo de priors en la deteccion de entidades sobre documentos. La fuerza de calibracion se selecciono mediante cinco particiones internas agrupadas por documento sobre el conjunto de entrenamiento, dejando intacta la particion de validacion disjunta por documento (18 documentos). En esa particion, la exactitud de entidad paso de 0,8382978723 a 0,8553191489 y el macro-F1 de entidad de 0,4742313647 a 0,4756921735, mientras que la exactitud de relacion se mantuvo en 0,9610274579 y la salida de orden de lectura no cambio.

Es relevante ahora como evidencia reproducible de una tecnica de post-procesado barata (calibracion de priors) aplicada a un pipeline multimodal de documentos, con verificacion independiente de hash, seleccion y disyuncion de documentos. El autor lo etiqueta explicitamente como research-candidate y advierte de que no sustituye al modelo DocFusion insignia ni constituye un parser de produccion. El repositorio ocupa 0,0 GB y no redistribuye medios fuente ni texto OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de calibracion de logits (class-prior) sobre un checkpoint DocFusion multimodal congelado; no es un transformer generativo |
| Parametros totales | no disponible (checkpoint `docfusion_train_only_entity_prior_calibrator.pt`, tamano no declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a una capa de calibracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, libreria `pytorch`) |
| Dataset de referencia | DocLayNet |
| Dominio | Comprension de documentos (document understanding) |
| Tipo de artefacto | Candidato de investigacion (research candidate) |
| Descargas | 2 |
| Likes | 0 |

## Arquitectura y entrenamiento

El artefacto es una capa de calibracion de priors de clase aplicada a los logits de entidades de un modelo DocFusion multimodal que permanece congelado. No se reentrena el modelo base ni se modifican sus pesos: la calibracion actua como post-procesado sobre los logits de entidad, ajustando la distribucion de probabilidades para compensar el sesgo de priors de clase. La fuerza de calibracion se eligio a partir de cinco particiones internas agrupadas por documento (document-grouped inner folds) sobre los documentos de entrenamiento, de modo que la particion de validacion disjunta por documento no participo ni en entrenamiento ni en seleccion.

El entrenamiento es exclusivamente sobre el split de entrenamiento (train-only), lo que da nombre al candidato. La evidencia se limita a geometria numerica, estadisticas de celdas OCR/PDF y estadisticas de imagen de pagina fuente derivadas de DocLayNet. El autor no declara numero de tokens, composicion del dataset ni uso de RLHF/DPO, y no se describe ninguna innovacion de decodificacion especulativa ni atencion lineal. La reproducibilidad se documenta mediante un script de experimento, un verificador y un registrador, con verificacion independiente del hash del checkpoint, la seleccion, las metricas y la disyuncion de documentos.

## Capacidades

- Calibracion de logits de entidad sobre las salidas de un checkpoint DocFusion congelado.
- Mejora de la exactitud de entidad y del macro-F1 de entidad en la particion de validacion document-disjoint (0,8383 a 0,8553 y 0,4742 a 0,4757, respectivamente).
- Preservacion de la exactitud de relacion (0,9610274579) y de las salidas de orden de lectura.
- Integracion como etapa de post-procesado en pipelines de comprension de documentos basados en DocFusion.
- Verificacion reproducible de hash, seleccion de hiperparametros y disyuncion de documentos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.
- No es un motor OCR, un enlazador semantico de entidades ni un parser de documentos de produccion.

## Casos de uso

- Post-procesado de deteccion de entidades en documentos: aplicar la capa sobre los logits de entidad de un checkpoint DocFusion para corregir el sesgo de priors y mejorar la exactitud en la tarea de entity recognition sobre DocLayNet.
- Investigacion en calibracion de modelos: usar el candidato como referencia reproducible para estudiar tecnicas de class-prior calibration en tareas de document understanding con splits disjuntos por documento.
- Validacion de pipelines de documentos: incorporar la capa como etapa de calibracion antes de evaluar la exactitud de entidades y relaciones en un pipeline DocFusion existente.
- Reproduccion de experimentos: ejecutar los scripts de experimento, verificacion y registro para auditar hash, seleccion de calibracion y metricas sobre la particion de validacion.
- Analisis de impacto de la calibracion: comparar las salidas calibradas y sin calibrar para medir el efecto sobre exactitud y macro-F1 de entidad sin alterar el orden de lectura ni las relaciones.
- Docencia y formacion: ilustrar con un caso verificado como una capa de post-procesado barata puede modificar metricas de entidad en un modelo multimodal de documentos congelado.
- Baseline para futuros calibradores: servir como punto de partida para experimentos que apliquen priors de clase a otras cabezas de entidad en modelos de documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la particion de validacion document-disjoint de 18 documentos (sin usar en entrenamiento ni seleccion):

| Metrica | Antes de calibracion | Despues de calibracion |
|---|---|---|
| Exactitud de entidad | 0,8382978723 | 0,8553191489 |
| Macro-F1 de entidad | 0,4742313647 | 0,4756921735 |
| Exactitud de relacion | 0,9610274579 | 0,9610274579 |
| Orden de lectura | sin cambios | sin cambios |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint es una capa de calibracion compacta y el requisito dominante es el del checkpoint DocFusion base, cuyo tamano no se declara.
- GPU recomendadas: no disponible; depende del checkpoint DocFusion subyacente.
- Cabe en GPU de consumo: no disponible; la capa de calibracion en si es ligera, pero el modelo base condiciona el requisito.
- Opciones de despliegue: PyTorch (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de calibracion de priors de entidad sobre DocFusion, ni alternativas de la misma categoria con parametros, contexto o licencia comparables.

## Limitaciones y advertencias

- Es un candidato de investigacion experimental, no un modelo de produccion ni un sustituto del modelo DocFusion insignia.
- La evidencia esta acotada a geometria numerica, estadisticas de celdas OCR/PDF y estadisticas de imagen de pagina fuente derivadas de DocLayNet; no generaliza necesariamente a otros dominios.
- No es un motor OCR, un enlazador semantico de entidades ni un parser de documentos completo.
- La mejora en macro-F1 de entidad es marginal (0,4742 a 0,4757), por lo que el beneficio practico es limitado y debe validarse en cada caso.
- No se redistribuyen medios fuente ni texto OCR, lo que limita la reproducibilidad completa fuera del espacio de trabajo del proyecto.
- El checkpoint base DocFusion no se incluye ni se sobrescribe; el candidato depende de un checkpoint local no distribuido en este repositorio.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte de produccion.
- No se declaran sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma; al no ser un modelo generativo, estos riesgos no aplican de la misma forma, pero la calibracion puede introducir sesgo hacia clases mayoritarias si el prior estimado no es representativo.
- Solo 2 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/husnainbinmunawar/docfusion-train-only-entity-prior-calibrator-experimental
- Dataset de referencia DocLayNet: no disponible en la informacion proporcionada
- Paper, blog, repositorio o demo del proyecto DocFusion: no disponible en la informacion proporcionada
