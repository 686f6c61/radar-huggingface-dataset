# MarBad/metaclip-2-worldwide-s16-384-eng-8192-coco-train

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-8192-coco-train es un derivado de facebook/metaclip-2-worldwide-s16-384, el modelo de vision-lenguaje de Meta basado en CLIP con entrenamiento a escala mundial. La modificacion introducida por el autor consiste en un recorte de vocabulario (vocabulary trimming): el tokenizador de texto se reduce a los 8.192 tokens mas frecuentes observados en el split de entrenamiento de COCO, manteniendo el resto de pesos identicos al modelo base.

El objetivo es reducir el tamano del vocabulario del codificador de texto para abaratar el almacenamiento y el coste computacional de la capa de embeddings, a costa de perder cobertura sobre tokens poco frecuentes. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que lo hace util como sustituto directo en dominios acotados al vocabulario de COCO.

El repositorio tiene un tamano de 0,2 GB y 46.576.512 parametros segun los pesos en safetensors, aunque esta cifra parece corresponder solo a una parte del modelo (probablemente el codificador de texto recortado) y no al conjunto completo de MetaCLIP 2. No se dispone de informacion sobre licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje tipo CLIP (MetaCLIP 2), derivado de facebook/metaclip-2-worldwide-s16-384 |
| Parametros totales | 46.576.512 (segun safetensors del repo; no cubre necesariamente el modelo completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el recorte de vocabulario se ha hecho sobre coco-train en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2, un enfoque de contraste imagen-texto que escala el entrenamiento de CLIP a datos distribuidos globalmente. El backbone indicado en el nombre es s16-384, es decir, un Vision Transformer con patch de 16 y resolucion de entrada de 384 pixeles. El componente modificado es el tokenizador y la matriz de embeddings del codificador de texto, que se ha recortado a 8.192 tokens seleccionados por frecuencia sobre el split de entrenamiento de COCO.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el autor solo documenta el proceso de vocabulary trimming. La innovacion tecnica declarada es que los textos cuyos tokens estan todos dentro del vocabulario recortado generan embeddings identicos a los del modelo base, lo que permite sustituir el modelo original sin recalcular embeddings en esos casos.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido (contraste imagen-texto).
- Busqueda y recuperacion multimodal (texto-a-imagen, imagen-a-texto) mediante similitud coseno.
- Clasificacion zero-shot de imagenes usando prompts de texto.
- Descripcion imagen-texto y tareas de alineacion semantica.
- Capacidad multilingue: no disponible; el recorte de vocabulario se ha hecho sobre texto en ingles de COCO.
- Tool calling / function calling: no aplica (no es un modelo generativo de instrucciones).
- Soporte de agentes: no disponible.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Recuperacion de imagenes por texto en catalogos acotados: el modelo puede indexar un catalogo de productos o imagenes y responder a consultas en lenguaje natural, aprovechando que el vocabulario recortado cubre los terminos mas frecuentes de COCO.
- Clasificacion zero-shot de imagenes en pipelines de moderacion o etiquetado: se pueden definir categorias mediante prompts de texto y asignar la clase con mayor similitud, sin reentrenar el modelo.
- Filtrado y deduplicacion de datasets multimodales: usar los embeddings para detectar pares imagen-texto duplicados o mal alineados antes de entrenar otros modelos.
- Busqueda visual en aplicaciones de e-commerce o archivo digital: indexar las imagenes una vez y consultar por texto, con un coste de almacenamiento menor gracias al vocabulario reducido.
- Prototipado rapido de sistemas de recomendacion visual: calcular similitudes entre imagenes y descripciones de usuario para ordenar resultados.
- Evaluacion comparativa de tecnicas de compresion de vocabulario: el modelo sirve como referencia para medir la perdida de calidad al recortar el tokenizador frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 0,2 GB y los pesos en safetensors suman 46.576.512 parametros, pero el modelo base completo puede requerir mas memoria.
- GPU recomendadas: no disponible; por el tamano del backbone (ViT-S/16 a 384 px) cabe previsiblemente en GPUs consumer, pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente si, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: no disponible (no hay variantes GGUF ni integraciones documentadas; al ser safetensors podria cargarse con transformers si la arquitectura es compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-8192-coco-train | 46.576.512 (safetensors del repo) | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-s16-384 | no disponible | no disponible | no disponible | Hugging Face |
| CLIP ViT-S/16 (OpenAI) | ~150 M (total) | 77 tokens de texto | MIT (variantes abiertas) | Hugging Face |
| SigLIP base | ~200 M | no disponible | Apache 2.0 (segun variante) | Hugging Face |

Los datos de los modelos comparativos son orientativos y pueden variar segun la variante concreta; no se dispone de resultados de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes: cualquier texto que use esos tokens producira embeddings distintos o degradados respecto al modelo base.
- El vocabulario esta sesgado hacia el ingles de COCO, por lo que el rendimiento en otros idiomas o dominios especializados puede degradarse de forma significativa.
- No hay informacion sobre la licencia, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base facebook/metaclip-2-worldwide-s16-384 antes de usarlo en produccion.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, el riesgo se traslada a falsos positivos en recuperacion o clasificacion cuando los prompts contienen terminos fuera del vocabulario.
- No se han publicado evaluaciones cuantitativas de la perdida de calidad frente al modelo base.
- El numero de parametros reportado (46.576.512) no parece corresponder al modelo completo, por lo que las estimaciones de memoria basadas en el pueden ser enganosas.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo entrenado con datos web a escala mundial, es probable que herede sesgos del dataset original.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-8192-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
- Paper de MetaCLIP 2: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
