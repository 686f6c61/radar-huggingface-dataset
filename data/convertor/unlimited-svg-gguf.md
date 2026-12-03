# convertor/unlimited-svg-gguf

## Resumen

Unlimited-SVG es un modelo desarrollado por Baidu orientado a la generacion de graficos vectoriales SVG, probablemente a partir de instrucciones en lenguaje natural y/o imagenes de referencia. Esta ficha cubre la version cuantizada en formato GGUF publicada por el usuario `convertor` bajo el identificador `convertor/unlimited-svg-gguf`, que empaqueta los pesos del modelo base `baidu/Unlimited-SVG` para su uso con motores de inferencia compatibles con GGUF (como llama.cpp o variantes derivadas).

El modelo cuenta con aproximadamente 2.934 millones de parametros (2,93 mil millones), lo que lo situa en la gama de modelos pequenos y manejables en hardware de consumo. El repositorio ocupa 2,1 GB y se distribuye con licencia MIT, lo que facilita su uso comercial. La model card incluye ejemplos de uso mediante una herramienta llamada `ggk`, con soporte de vision a traves de un fichero `mmproj` (proyector multimodal) en cuantizacion Q8_0, lo que sugiere que el modelo acepta imagenes de referencia ademas de texto.

La relevancia de esta publicacion radica en que permite ejecutar un modelo especializado en generacion de SVG de forma local, con cuantizacion GGUF y soporte multimodal, algo poco habitual en modelos de esta categoria. No obstante, la informacion publicada es muy escasa: no hay detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `baidu/Unlimited-SVG`, presumiblemente transformer con proyector multimodal) |
| Parametros totales | 2.934.734.080 (aprox. 2,93 mil millones) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye variante NVFP4 segun el ejemplo de la model card; proyector multimodal en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 2,1 GB); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. El modelo base es `baidu/Unlimited-SVG`, y la presencia de un fichero `mmproj` (proyector multimodal) en la version GGUF indica que el modelo incorpora un componente de vision que transforma imagenes de entrada en representaciones que el modelo de lenguaje puede procesar. Esto es coherente con un caso de uso en el que se proporciona una imagen de referencia (`--ref-image sheep.png`) junto con una instruccion de texto para generar un SVG.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es la propia especializacion en la salida de codigo SVG estructurado y la integracion de vision mediante proyector multimodal en el formato GGUF.

## Capacidades

- Generacion de graficos vectoriales SVG a partir de instrucciones de texto.
- Generacion de SVG condicionada por imagen de referencia (vision), segun el ejemplo de la model card con `--ref-image`.
- Conversacion e interaccion en formato conversacional (etiqueta `conversational` en Hugging Face).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Generacion de iconos y pictogramas: el modelo puede producir SVG a partir de una descripcion textual, util para disenadores que necesitan assets vectoriales rapidos y editables.
- Vectorizacion guiada por referencia: usando una imagen de entrada (`--ref-image`), se puede pedir al modelo que genere un SVG inspirado en ella, lo que sirve para prototipado de ilustraciones.
- Automatizacion de assets en pipelines de diseno: integracion en flujos que generan graficos vectoriales para documentacion, presentaciones o interfaces, aprovechando la licencia MIT.
- Generacion local de SVG en entornos sin conexion: al estar en formato GGUF, puede ejecutarse en maquinas locales con hardware de consumo, algo util para equipos con requisitos de privacidad.
- Creacion de diagramas y esquemas simples: el modelo puede generar representaciones vectoriales de formas basicas para documentacion tecnica.
- Experimentacion e investigacion: como modelo pequeno (2,93 mil millones de parametros) especializado en una tarea concreta, sirve como base para estudiar generacion de codigo estructurado y modelos multimodales ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 2,93 mil millones de parametros, en cuantizacion de 4 bits el modelo puede ocupar en torno a 1,5-2 GB de VRAM, a lo que se suma el proyector multimodal Q8_0 y el contexto.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien puede ejecutarse en A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs con 6-8 GB o mas de VRAM.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y derivados; la model card menciona la herramienta `ggk`. Compatibilidad con vLLM, Ollama o TGI: no confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas objetivas conocidas:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| convertor/unlimited-svg-gguf | 2,93 mil millones | no disponible | MIT | GGUF | Especializado en SVG, con vision |
| baidu/Unlimited-SVG | no disponible | no disponible | no disponible | safetensors (presumible) | Modelo base del anterior |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos |

## Limitaciones y advertencias

- Informacion muy escasa: no hay datos publicados sobre arquitectura, contexto, idiomas ni entrenamiento, lo que dificulta evaluar su robustez.
- Riesgo de alucinacion: al ser un modelo generativo pequeno, puede producir SVG mal formados o con geometria incorrecta; se recomienda validacion automatica de la salida.
- Especializacion estrecha: su utilidad fuera de la generacion de SVG es incierta; no esta pensado como modelo de proposito general.
- Idiomas: se desconoce si soporta castellano u otros idiomas; la model card solo muestra ejemplos en ingles.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base `baidu/Unlimited-SVG`, ya que la informacion disponible no la detalla.
- Dependencia de herramienta externa: el ejemplo de uso requiere `ggk` y un fichero `mmproj` especifico; la compatibilidad con otros motores no esta confirmada.
- Fecha de creacion futura en los metadatos (2026-12-01), lo que sugiere posibles inconsistencias en la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/convertor/unlimited-svg-gguf
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
