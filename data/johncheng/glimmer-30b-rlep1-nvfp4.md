# JohnCheng/glimmer-30b-rlep1-nvfp4

## Resumen

Glimmer 30B RLep1 NVFP4 es un modelo multimodal de tipo image-text-to-text derivado de la familia Muse Glimmer, publicado por el usuario JohnCheng en Hugging Face. El checkpoint se distribuye en formato NVFP4, una cuantizacion de 4 bits desarrollada por NVIDIA dentro del ecosistema ModelOpt, lo que explica el tag `modelopt` y el tamano del repositorio (75,6 GB) frente a los 20.449.281.024 parametros declarados en los safetensors. El sufijo "rlep1" sugiere una iteracion de entrenamiento con refuerzo (RL) sobre una base previa, aunque no se documenta el detalle del proceso.

El modelo resuelve tareas de comprension conjunta de imagen y texto con salida conversacional, y esta pensado para despliegues que necesitan pesos de baja precision en GPUs con soporte de FP4 (arquitecturas Blackwell de NVIDIA). Es relevante porque combina un modelo de ~20,4 mil millones de parametros con cuantizacion de 4 bits nativa, lo que reduce los requisitos de memoria frente a un checkpoint en BF16 del mismo tamano.

La informacion publicada es muy limitada: no hay model card con datos de entrenamiento, benchmarks, idiomas ni licencia, y el acceso esta restringido mediante gating. Cualquier evaluacion en produccion debe hacerse con precaucion y verificando primero las condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Muse Glimmer; detalles internos no disponibles |
| Parametros totales | 20.449.281.024 (~20,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA ModelOpt); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | no disponible (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors, con cuantizacion NVFP4; libreria transformers |
| Tamano del repositorio | 75,6 GB |
| Modalidad | imagen + texto de entrada, texto de salida |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna mas alla de las etiquetas del repositorio: se trata de un modelo de la familia `muse_glimmer` con pipeline `image-text-to-text`, lo que implica un codificador visual acoplado a un decodificador de lenguaje. El numero de parametros (20,4 B) corresponde a los tensores almacenados en safetensors; no se especifica si incluye el codificador de vision ni si hay componentes con parametros compartidos.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, las etapas de alineacion (RLHF, DPO) ni el significado exacto del sufijo "rlep1". La unica innovacion tecnica verificable es la cuantizacion NVFP4 aplicada con ModelOpt, que almacena pesos en bloques de 4 bits con escalas compartidas, disenada para acelerar la inferencia en GPUs NVIDIA de ultima generacion. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto conversacional a partir de entradas que combinan imagen y texto.
- Comprension de imagenes: descripcion de contenido visual, respuesta a preguntas sobre una imagen y extraccion de informacion presente en ella (inferido del pipeline image-text-to-text; no validado con documentacion).
- Dialogo multi-turno en formato conversacional, segun el tag `conversational`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`), lo que facilita el despliegue gestionado.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Cobertura multilingue: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el modelo recibe la fotografia y genera descripciones textuales para fichas de e-commerce, aprovechando la entrada multimodal y la salida conversacional.
- Respuesta a preguntas sobre documentos escaneados: se puede enviar la imagen de una factura o formulario y solicitar la extraccion de campos concretos en formato de texto estructurado.
- Asistencia en accesibilidad: generacion de descripciones alternativas de imagenes para lectores de pantalla en aplicaciones web, con un modelo de ~20 B que ofrece mas capacidad de matiz que modelos pequenos.
- Moderacion de contenido visual asistida: clasificacion y explicacion en lenguaje natural de imagenes enviadas por usuarios, integrada en un pipeline de revision previa.
- Analisis de capturas de pantalla en soporte tecnico: el usuario adjunta una captura de error y el modelo interpreta la interfaz y propone pasos de resolucion en un dialogo multi-turno.
- Despliegue en GPUs Blackwell con presupuesto de memoria ajustado: al estar cuantizado en NVFP4, permite servir un modelo de 20 B en un unico acelerador donde un checkpoint BF16 no cabria, por ejemplo en entornos de prototipado interno.
- Generacion de texto asistida por imagen en herramientas de documentacion: a partir de diagramas tecnicos, producir borradores de explicacion para manuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos NVFP4 de ~20,4 B parametros, el peso ocupa del orden de 10-11 GB; sumando escalas de cuantizacion, overhead del runtime y cache KV, se recomienda un minimo de 16-24 GB de VRAM. No hay mediciones publicadas.
- GPUs recomendadas: NVIDIA Blackwell (B100, B200, RTX 50xx) por el soporte nativo de FP4; en arquitecturas Hopper o Ada la cuantizacion NVFP4 puede requerir de-cuantizacion a BF16/FP16, lo que eleva el requisito a ~40-48 GB (A100 80 GB, H100, L40S).
- Cabe en GPU de consumo: previsiblemente en RTX 5090 (32 GB) con soporte FP4; en RTX 4090 (24 GB) solo si el runtime de-cuantiza parcialmente y el contexto es corto, sin datos confirmados.
- Opciones de despliegue: transformers (libreria declarada), TensorRT-LLM y NVIDIA ModelOpt para la ruta FP4; vLLM, TGI, llama.cpp u Ollama no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Glimmer 30B RLep1 NVFP4 (este) | 20,4 B | no disponible | no disponible (gated) | safetensors NVFP4 | Cuantizacion FP4, multimodal |
| Qwen2.5-VL-7B / 32B | 7 B / 32 B | 128k (32B) | Apache 2.0 (7B), Qwen license | safetensors, GGUF, AWQ | Referencia abierta en vision-lenguaje |
| InternVL2.5-26B | ~26 B | 32k-128k | MIT / research | safetensors | Alternativa multimodal de tamano similar |
| Llama 3.2 11B Vision | 11 B | 128k | Llama 3.2 Community License | safetensors | Menor, con vision integrada |

La comparacion es orientativa: no hay datos publicados de rendimiento del modelo de JohnCheng que permitan contrastar calidad frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, sesgos, idiomas ni evaluaciones, lo que impide auditar el modelo.
- Riesgo elevado de alucinacion y de errores de grounding visual al no existir benchmarks publicados que lo cuantifiquen.
- Licencia no disponible: el uso comercial no esta autorizado de forma explicita y el acceso esta restringido (gated), por lo que es imprescindible revisar las condiciones en Hugging Face antes de cualquier despliegue.
- La cuantizacion NVFP4 puede degradar la calidad frente al checkpoint original en BF16; no se ofrece informacion sobre la perdida de precision.
- El soporte de NVFP4 esta ligado al ecosistema NVIDIA (TensorRT-LLM, ModelOpt); en hardware no NVIDIA o en runtimes genericos el rendimiento puede ser pobre o requerir conversion.
- Idiomas soportados desconocidos; no se puede garantizar un comportamiento correcto en castellano.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion por parte de la comunidad.
- El nombre "30b" del identificador no coincide con los 20,4 B reales de los safetensors; conviene verificar que se trata del checkpoint esperado.

## Enlaces

- Hugging Face: https://huggingface.co/JohnCheng/glimmer-30b-rlep1-nvfp4
- Paper referenciado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- NVIDIA ModelOpt (formato NVFP4): https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Documentacion de transformers: https://huggingface.co/docs/transformers
