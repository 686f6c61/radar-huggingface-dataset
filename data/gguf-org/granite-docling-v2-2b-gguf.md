# gguf-org/granite-docling-v2-2b-gguf

## Resumen

Granite-docling-v2-2b-gguf es una cuantizacion en formato GGUF del modelo ibm-granite/granite-docling-v2-2b, publicada por el usuario gguf-org. Se trata de una conversion de pesos orientada a su uso con herramientas de inferencia local, no de un modelo entrenado desde cero. El modelo base pertenece a la familia Granite de IBM y esta especializado en tareas de documentacion: procesamiento de documentos, extraccion de contenido y comprension de imagenes de paginas combinada con texto.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de vision-lenguaje especializado en documentos en entornos con recursos limitados, sin depender de infraestructura en la nube. El repositorio ocupa 1,4 GB y declara 468.110.832 parametros reales en safetensors, un dato que no coincide con el sufijo "2b" del nombre y que conviene verificar antes de planificar el despliegue.

La informacion disponible es escasa: no hay pipeline declarado, no se listan idiomas y la model card del repositorio cuantizado se limita a una linea de ejemplo de uso con una herramienta no estandar. La licencia Apache 2.0 del modelo base facilita el uso comercial, pero la ausencia de documentacion detallada obliga a consultar el repositorio original de IBM para conocer arquitectura, datos de entrenamiento y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia IBM Granite, orientado a documentos y vision) |
| Parametros totales | 468.110.832 (segun safetensors del modelo base); el nombre del repo indica "2b" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas); la model card menciona un fichero nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la documentacion proporcionada. El modelo base, ibm-granite/granite-docling-v2-2b, pertenece a la linea Granite de IBM y, por el nombre "docling" y el ejemplo de la model card (que pasa una imagen de referencia con un fichero de vision y un adaptador), cabe inferir que combina un codificador visual con un modelo de lenguaje para tareas de comprension de documentos. Esta inferencia no esta confirmada por la informacion disponible.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio cuantizado no aporta informacion adicional sobre el proceso de conversion: no se detalla la herramienta empleada (llama.cpp, gguf-my-repo u otra), ni los niveles de cuantizacion publicados, ni si se preservan todas las capacidades del modelo original. La model card unicamente incluye un comando de ejemplo con una herramienta llamada ggk y ficheros auxiliares (adaptador mtp_docling_bf16.gguf y pig_docling_vision_bf16.gguf) que no forman parte de este repositorio.

## Capacidades

- Procesamiento de documentos: el nombre y el ejemplo de uso con imagen de referencia sugieren capacidad para interpretar paginas y extraer contenido estructurado.
- Vision-lenguaje: el comando de ejemplo incluye un fichero de vision (clip_vision), lo que apunta a entrada multimodal de imagenes.
- Generacion de texto: propia de un modelo de lenguaje de la familia Granite.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Digitalizacion de archivos documentales: el modelo puede procesar imagenes de paginas escaneadas y generar texto estructurado, lo que resulta adecuado para pipelines de conversion de PDF a formatos legibles por maquina.
- Extraccion de datos de facturas y formularios: al combinar vision y lenguaje, puede leer campos clave de documentos administrativos y devolverlos en texto, reduciendo el trabajo manual en departamentos financieros.
- Indexacion de documentacion tecnica: integrado en un pipeline de ingestion, permite convertir manuales y especificaciones en texto indexable para sistemas de busqueda interna.
- Procesamiento local con privacidad: al ser un GGUF de 1,4 GB, puede ejecutarse en estaciones de trabajo sin enviar documentos sensibles a servicios externos, lo que encaja en sectores regulados.
- Prototipado rapido de asistentes documentales: su tamano reducido permite iterar en local con llama.cpp u Ollama antes de escalar a un modelo mayor en produccion.
- Automatizacion de tareas de oficina: extraccion de tablas y parrafos de informes para alimentar hojas de calculo o bases de datos, con supervision humana en los casos de baja confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 468 millones de parametros y cuantizacion de 4 bits, la inferencia cabria en aproximadamente 1-2 GB de VRAM; con cuantizaciones de 8 bits, en torno a 2-3 GB. Estas cifras son estimaciones a partir del tamano del repo (1,4 GB) y no estan confirmadas por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) deberia ser suficiente; en entornos profesionales, A100 o H100 no aportan ventaja para este tamano.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas graficas modernas e incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion. La model card menciona una herramienta llamada ggk no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| granite-docling-v2-2b-gguf (este) | 468 M (segun safetensors) | no disponible | Apache 2.0 | GGUF |
| ibm-granite/granite-docling-v2-2b (base) | 468 M (segun safetensors) | no disponible | Apache 2.0 | safetensors |
| Alternativas de OCR/documentos de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre del repositorio indica "2b" pero el dato de safetensors del modelo base es de 468 millones; conviene verificar el modelo real antes de dimensionar el despliegue.
- Documentacion minima: la model card del repositorio cuantizado solo contiene un comando de ejemplo, sin instrucciones de uso, niveles de cuantizacion ni garantias de fidelidad respecto al modelo original.
- Riesgo de degradacion por cuantizacion: al ser una conversion GGUF sin validacion publicada, la calidad puede diferir del modelo base, especialmente en tareas de vision.
- Herramienta no estandar: el comando de ejemplo usa "ggk" y ficheros auxiliares que no se distribuyen en este repositorio, lo que dificulta la reproducibilidad.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Riesgo de alucinacion: inherente a los modelos generativos; en extraccion documental puede producir contenido plausible pero incorrecto, por lo que se recomienda validacion.
- Sesgos: no documentados en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero al tratarse de una cuantizacion de terceros conviene revisar los terminos del modelo base y citar adecuadamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gguf-org/granite-docling-v2-2b-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
