# artificiallouis/SYNTHSCAN-NO-v1

## Resumen

SYNTHSCAN-NO-v1 es un clasificador de texto especializado en la deteccion de contenido generado por IA, desarrollado por artificiallouis. Se construye como un fine-tuning del modelo base FacebookAI/xlm-roberta-base y se orienta a un caso de uso muy concreto: clasificar texto en noruego (bokmal, `nb`) y noruego nynorsk (`nn`) para investigacion sobre deteccion de texto sintetico. El pipeline declarado en Hugging Face es `text-classification`, con salida de etiquetas propias del dominio de deteccion.

El modelo se publica bajo una licencia personalizada denominada `synthscan-research` y con acceso restringido (gated), por lo que su uso requiere aceptar las condiciones del autor en Hugging Face. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un clasificador basado en un transformer encoder de tamano base. La etiqueta `deprecated` en los metadatos indica que la version v1 se considera obsoleta y que los autores pueden haber continuado la linea en versiones posteriores.

Su relevancia es acotada pero especifica: cubre un nicho poco atendido, la deteccion de texto sintetico en lenguas nordicas minoritarias, donde los detectores entrenados principalmente en ingles pierden rendimiento. No obstante, al no estar disponibles datos de entrenamiento, benchmarks ni documentacion tecnica detallada en la informacion proporcionada, debe tratarse como un artefacto de investigacion y no como una solucion de produccion lista para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo XLM-RoBERTa (fine-tuning de FacebookAI/xlm-roberta-base); detalle de capas y cabezas de clasificacion no disponible |
| Parametros totales | No disponible (el modelo base es de tamano "base", pero el autor no publica el conteo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base XLM-RoBERTa soporta 512 tokens, pero no se confirma para este fine-tuning |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales listadas) |
| Idiomas soportados | Noruego bokmal (`nb`) y noruego nynorsk (`nn`) |
| Licencia | `synthscan-research` (licencia personalizada de investigacion, con acceso gated) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder multilingue con tokenizacion SentencePiece y entrenamiento por denoising objetivo (masked language modeling) sobre corpus multilingues. Sobre esa base se aplica un fine-tuning de clasificacion con una cabeza de texto clasificacion, resultando en un repo de ~0,1 GB y formato safetensors.

No se dispone de informacion sobre el dataset de entrenamiento: numero de tokens, composicion de textos humanos frente a textos generados por IA, modelos generadores usados para crear los ejemplos negativos, si el conjunto incluye solo noruego o una mezcla de lenguas, ni si se aplico validacion cruzada o tecnicas de robustez. Tampoco consta si el fine-tuning usa weighted loss, data augmentation, ni si se realizo alguna fase de RLHF o DPO; en un clasificador encoder, ninguna de estas estan esperables. La etiqueta `deprecated` sugiere que el autor ha abandonado esta version en favor de otra, pero no se especifica en la ficha.

## Capacidades

- Clasificacion binaria o multiclase de texto para deteccion de contenido generado por IA, segun el framework `text-classification` de Transformers.
- Procesamiento de texto en `nb` (bokmal) y `nn` (nynorsk).
- Funciona con el tokenizer y el pipeline estandar de Hugging Face, por lo que puede integrarse con los mismos patrones que cualquier modelo XLM-RoBERTa.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso: es un clasificador puro.
- No hay capacidad de generacion de texto; las tareas de salida son etiquetas y probabilidades asociadas.
- No se indica capacidad multilingue adicional mas alla de los dos idiomas listados, aunque el backbone XLM-RoBERTa original cubre 100 idiomas, el fine-tuning puede haber degradado ese soporte.

## Casos de uso

- Deteccion de texto generado por IA en articulos y noticias de medios noruegos: el modelo clasifica fragmentos o parrafos completos en `nb` y `nn`, sirviendo como filtro de primera linea en redacciones que quieren marcar contenido no humano.
- Moderacion de comentarios en plataformas nordicas: como etapa previa a la revision humana, permite etiquetar comentarios sospechosos de ser generados por LLM y priorizar la cola de moderacion.
- Investigacion academica sobre atribucion de autoria: al estar orientado a investigacion y restringido, es adecuado para corpus controlados donde se comparan articulos humanos con generados por distintos modelos.
- Evaluacion de calidad en generadores de texto en noruego: sirve como metrica automatica para monitorear la tasa de texto sintetico en un dataset o en las respuestas de un sistema desplegado.
- Filtrado de datos para entrenamiento de modelos nordicos: permite descartar ejemplos generados por IA al construir corpus para fine-tuning, siempre que el modelo se use dentro de las condiciones de la licencia.
- Analisis forense de contenido digital: en auditorias de cuentas o comunicaciones, el clasificador puede aportar una senal preliminar sobre la autoria sintetica de mensajes en lengua nordica.
- Construccion de baselines en papers de deteccion de texto: al tener un pipeline estandar y un backbone conocido, es facil de comparar con detectores multilingues genericos y con detectores especificos por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; por el tamano del repo (~0,1 GB) y por estar basado en un modelo "base", la inferencia en GPU consumer es viable (habitualmente por debajo de 2-4 GB en fp16 para modelos de esta familia, pero no consta dato oficial).
- GPU recomendadas: no especificadas; un clasificador encoder de tamano base puede ejecutarse en una GPU consumer RTX 3060 / 4070 o superior con holgura, pero no hay mediciones publicadas.
- Cabe en GPU consumer: si, segun el tamano del repo, aunque no se publica requisito oficial.
- Opciones de despliegue: transformers + PyTorch (formato safetensors), y por tanto pipelines compatibles con TGI o inferencia embebida; no hay versiones GGUF publicadas para llama.cpp ni Ollama por parte del autor, aunque tecnicamente podria convertirse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso | Rendimiento |
|---|---|---|---|---|---|---|
| SYNTHSCAN-NO-v1 | No disponible (base) | No disponible (base XLM-R = 512) | nb, nn | synthscan-research | Gated | No disponible |
| Detectores multilingues genericos de texto IA (p. ej. basados en XLM-R o mDeBERTa) | Base | 512 | Multilingue | Variable | Abierto o gated | No disponible |
| Detectores especificos en ingles (Grid detector, OpenAI detector, etc.) | Base | 512 | en | Variable | Abierto | No disponible |
| Detectores especificos en nordico | No disponible | No disponible | nb, nn, sv, da | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de ninguno de estos comparadores en la informacion proporcionada; la comparativa es, por tanto, estructural y no de metricas.

## Limitaciones y advertencias

- El modelo esta marcado como `deprecated` en sus propios metadatos; no se recomienda su uso nuevo en produccion sin verificar si existe una version posterior.
- Acceso restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de descargar los pesos.
- La licencia `synthscan-research` es personalizada y limitada a investigacion; no se detallan en la ficha los terminos exactos, por lo que el uso comercial requiere revision legal y posible autorizacion expresa del autor.
- No hay informacion sobre el dataset de entrenamiento, sesgos demograficos, de estilo o de tematica, ni sobre la tasa de falsos positivos y negativos; el riesgo de clasificar texto humano como IA (o viceversa) es dificil de cuantificar.
- Un clasificador de texto IA puede verse afectado por cambios en los modelos generadores que han sido usados para crear los ejemplos negativos; si el entrenamiento se hizo con generadores desactualizados, la deteccion frente a LLM actuales puede degradarse.
- Cobertura limitada a `nb` y `nn`: texto en ingles, sueco, danes o aleman puede clasificarse de forma no fiable aunque el backbone original sea multilingue.
- El pipeline es `text-classification` con etiquetas propias del dominio; los umbrales para decidir "humano" frente a "IA" deben calibrarse en cada conjunto de datos.
- Repositorio muy pequeno (~0,1 GB) y sin documentacion tecnica publicada en la ficha: no hay model card descrita, lo que complica la trazabilidad y el uso reproducible en investigacion.
- Uso de este clasificador en moderacion automatica sin revision humana puede generar sanciones injustas si la tasa de falsos positivos no ha sido caracterizada.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v1
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
