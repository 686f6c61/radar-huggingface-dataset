# Aspirantman/Hy4-mxfp4

## Resumen

Hy4-mxfp4 es una distribucion cuantizada en MXFP4 del modelo Hy4 (tambien referenciado como Hy-V4-VL), un transformer multimodal de tipo mixture-of-experts (MoE) orientado a tareas de image-text-to-text. El repositorio lo publica el usuario Aspirantman sobre la base del modelo de Tencent Hunyuan, con licencia propia de Tencent (tencent-hy-license) y acceso restringido que obliga a aceptar condiciones en Hugging Face. Los pesos suman 402.382.460.126 parametros totales en formato safetensors, con un tamano de repositorio de 428,7 GB.

La relevancia de esta ficha radica en que se trata de una version cuantizada a 8 bits mediante compressed-tensors y el formato MXFP4, pensada para reducir el coste de despliegue de un modelo multimodal de gran escala sin abandonar el ecosistema transformers. El pipeline declarado es image-text-to-text, lo que situa al modelo en la categoria de asistentes conversacionales con entrada de imagen y texto.

No obstante, la informacion publica disponible es muy limitada: no se detallan idiomas soportados, no hay resultados de benchmarks y la model card no aporta datos de entrenamiento ni de arquitectura interna mas alla de las etiquetas. Esta ficha recoge lo verificable y marca explicitamente como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag hy_v4_vl, hunyuan, moe) |
| Parametros totales | 402.382.460.126 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8-bit, compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (acceso restringido/gated) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo se etiqueta como hy_v4_vl, hunyuan, hy4 y moe, lo que indica una arquitectura transformer con mezcla de expertos y capacidad multimodal de entrada imagen-texto. El repositorio es una conversion cuantizada a MXFP4 de 8 bits usando compressed-tensors, no un entrenamiento desde cero; por tanto, la arquitectura subyacente corresponde al modelo Hy4 original de Tencent Hunyuan y esta distribucion solo altera la precision de los pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Tampoco consta el numero de parametros activos por token, dato clave en un MoE. Todo ello debe considerarse no disponible a partir de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional e instruct (tags instruct, conversational).
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto.
- Razonamiento multi-turno en formato chat (pipeline image-text-to-text).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue gestionado.
- Integracion con transformers y pesos en safetensors.
- Capacidades de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Cobertura multilingue: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia conversacional con imagenes: el modelo puede recibir una imagen y mantener un dialogo multi-turno sobre ella, adecuado para soporte visual al cliente donde se adjuntan capturas o fotos.
- Analisis documental con OCR asistido: extraer y razonar sobre el contenido de documentos escaneados en un pipeline image-text-to-text, combinando lectura visual y generacion de resumenes.
- Moderacion de contenido visual: clasificar y describir imagenes enviadas por usuarios en plataformas, usando el modelo como primer filtro antes de revision humana.
- Descripcion automatica de productos: generar fichas y descripciones a partir de fotografias de catalogo en comercio electronico.
- Asistencia a accesibilidad: producir descripciones textuales de imagenes para usuarios con discapacidad visual en aplicaciones.
- Prototipado de agentes multimodales: integrar el modelo en flujos con endpoints compatibles para experimentar con razonamiento sobre imagenes y texto antes de escalar a produccion.
- Investigacion en cuantizacion: servir como referencia para estudiar el impacto de MXFP4 de 8 bits en un MoE multimodal de ~402B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 402.382.460.126 parametros en MXFP4 (8 bits), el peso bruto ronda los 400 GB; se requiere un nodo multi-GPU con memoria agregada muy superior a 400 GB para inferencia.
- GPU recomendadas: configuraciones multi-GPU de clase H100 (80 GB) o A100 (80 GB), tipicamente 8 o mas unidades para cubrir pesos y cache KV.
- Consumer GPU: no cabe en una GPU de consumo (RTX 4090 de 24 GB u otras); se necesitaria offload a CPU/RAM o sharding en varios equipos.
- Opciones de despliegue: transformers con compressed-tensors; vLLM, llama.cpp, Ollama y TGI no estan confirmados para este formato y deben considerarse no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion fiable.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar la licencia tencent-hy-license antes de descargar.
- Licencia de uso comercial: la tencent-hy-license impone condiciones propias de Tencent; deben revisarse antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera de los idiomas originales del modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks publicados no hay evidencia cuantitativa de fiabilidad.
- Parametros activos desconocidos: al ser MoE, el coste real por token depende de los expertos activados, dato no disponible.
- Cuantizacion MXFP4: puede degradar la calidad frente a los pesos originales en precision completa; no hay evaluacion publicada del delta.
- Model card incompleta: sin datos de entrenamiento, contexto ni evaluaciones, lo que dificulta la validacion en produccion.
- Repositorio de terceros: publicado por un usuario (Aspirantman) sobre el modelo de Tencent; conviene verificar integridad y procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Aspirantman/Hy4-mxfp4
- Paper referenciado (arxiv:2512.02556): https://arxiv.org/abs/2512.02556
- Paper referenciado (arxiv:2603.12201): https://arxiv.org/abs/2603.12201
