# Aivis-Project/marine-plus-models

## Resumen

marine-plus-models es un repositorio de artefactos de modelo publicados por Aivis-Project, derivados del modelo base sbintuitions/modernbert-ja-30m. No se trata de un modelo conversacional ni de un LLM generativo al uso, sino de un conjunto de ficheros (en formatos ONNX y safetensors) que el proyecto marine-plus, una herramienta de sintesis de voz, utiliza internamente para sus tareas de procesamiento de texto en japones. La model card es explicita: el repositorio existe como dependencia del software marine-plus y el autor recomienda no cargar los ficheros directamente, sino usar la propia aplicacion.

El modelo base, modernbert-ja-30m, es una variante japonesa de la familia ModernBERT con aproximadamente 30 millones de parametros, orientada a tareas de comprension del lenguaje (encoder) y no a generacion autoregresiva. Sobre esa base, Aivis-Project publica pesos cuantizados y exportados a ONNX, lo que sugiere un uso centrado en inferencia ligera y local dentro de un pipeline de TTS.

Su relevancia es acotada pero concreta: para desarrolladores que construyan herramientas de sintesis de voz en japones y quieran reutilizar el preprocesado linguistico de marine-plus, este repositorio ofrece los pesos ya empaquetados y compatibles con ONNX Runtime. No es un modelo para evaluar en tareas generales de NLP ni para comparar con LLMs generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), variante japonesa de 30M |
| Parametros totales | aproximadamente 30 millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados (tag `base_model:quantized`); niveles concretos no disponibles |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |
| Tamano del repositorio | 0,5 GB |
| Modelo base | sbintuitions/modernbert-ja-30m |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un encoder transformer con las optimizaciones introducidas por esa familia (rotary position embeddings, atencion con soporte para secuencias largas y capas alternas de atencion global y local). La variante japonesa de 30 millones de parametros fue entrenada por SB Intuitions sobre corpus en japones; los detalles de composicion del dataset, numero de tokens y posibles fases de ajuste no se especifican en la informacion disponible.

El repositorio de Aivis-Project no documenta un entrenamiento propio: lo que publica son los pesos del modelo base transformados para su uso en marine-plus, con exportacion a ONNX y cuantizacion incluida. No hay informacion sobre RLHF, DPO ni tecnicas de alineacion, algo esperable en un encoder de este tipo. La innovacion practica del repositorio es el empaquetado: ofrece artefactos listos para inferencia en runtime ONNX, lo que facilita el despliegue en entornos sin GPU y con requisitos de latencia bajos.

## Capacidades

- Codificacion de texto en japones para tareas de comprension (representaciones contextuales por token y por secuencia).
- Preprocesado linguistico dentro del pipeline de sintesis de voz de marine-plus: analisis y normalizacion de texto de entrada.
- Inferencia via ONNX Runtime, adecuada para ejecucion en CPU.
- Pesos cuantizados para reducir huella de memoria y acelerar la inferencia.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- Capacidades multilingues limitadas al japones.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Preprocesado de texto en herramientas de TTS en japones: integrado en marine-plus, el modelo procesa la entrada textual antes de la sintesis, tarea para la que fue empaquetado por el propio autor.
- Normalizacion y analisis linguistico en pipelines de voz: util para convertir texto japones en representaciones que alimenten modulos de prosodia o fonemizacion.
- Clasificacion y etiquetado de texto japones: al ser un encoder de 30M, puede ajustarse con fine-tuning para tareas de clasificacion ligera con coste computacional bajo.
- Extraccion de embeddings para busqueda semantica en japones: las representaciones del encoder sirven para indexar y recuperar documentos en ese idioma.
- Despliegue en entornos con CPU o hardware modesto: la exportacion ONNX y la cuantizacion permiten ejecutar el modelo sin GPU dedicada, por ejemplo en aplicaciones de escritorio.
- Prototipado de funciones NLP dentro de proyectos de sintesis de voz: sirve como componente reutilizable para quienes extiendan marine-plus con nuevas etapas de procesamiento.
- Filtrado y validacion de texto de entrada en servicios de voz: detectar entradas anomalas o no soportadas antes de pasarlas al sintetizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene unos 30 millones de parametros; en fp32 ocuparia aproximadamente 120 MB y en cuantizacion de 8 bits alrededor de 30-40 MB, aunque los niveles exactos de cuantizacion del repositorio no estan documentados.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (GTX 1060 o superior, RTX 3060, RTX 4090, A100, H100) puede ejecutarlo sobradamente.
- Cabe en cualquier GPU de consumo e incluso en CPU: el tamano del repositorio (0,5 GB) incluye varios formatos y artefactos, no solo los pesos.
- Opciones de despliegue: ONNX Runtime es la via prevista; tambien es posible cargar los safetensors con Transformers o con llama.cpp en su modo de embeddings, aunque el autor recomienda usar marine-plus directamente.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| marine-plus-models (este) | ~30M | no disponible | Apache 2.0 | Encoder japones empaquetado para TTS |
| sbintuitions/modernbert-ja-30m | ~30M | no disponible | no disponible | Encoder japones base |
| ModernBERT-base | ~149M | 8192 tokens | Apache 2.0 | Encoder multilingue/ingles |
| Modelos de embeddings japoneses tipo ruri | variable | variable | variable | Embeddings para japones |

La comparacion se limita al modelo base y a alternativas de la misma familia; no hay datos de rendimiento publicados para este repositorio que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no debe emplearse para chat, generacion de codigo ni razonamiento.
- Solo soporta japones; el rendimiento en otros idiomas no esta garantizado.
- La model card desaconseja cargar los ficheros directamente y remite a marine-plus, lo que implica que el uso fuera de esa herramienta no esta soportado por el autor.
- No hay informacion sobre sesgos del modelo base ni sobre evaluaciones de robustez.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir representaciones erroneas en texto ruidoso o fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base sbintuitions/modernbert-ja-30m, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Los niveles exactos de cuantizacion y la longitud de contexto no estan documentados, lo que dificulta planificar el despliegue con precision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aivis-Project/marine-plus-models
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Proyecto marine-plus: https://github.com/tsukumijima/marine-plus
