# mradermacher/Uni-Merge-Qwen3.5-9B-Embodied-9in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-Embodied-9in1-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas por mradermacher con calibracion imatrix, del modelo fusionado inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1. El modelo original se obtiene mediante Uni-Merge, una tecnica de fusion de modelos (asociada a CalibFlow) aplicada sobre la familia Qwen3.5 de 9B para concentrar capacidades de percepcion encarnada: razonamiento espacial 3D, affordances y uso de interfaces graficas (GUI agents).

Es un modelo multimodal (MLLM/VLM) de 9.197.093.888 parametros (aproximadamente 9,2B) con licencia Apache 2.0 y soporte declarado de ingles, chino y multilingue. La relevancia practica de este repositorio es que traduce ese modelo fusionado a formatos GGUF de 3,1 GB (IQ1_S) hasta 5,9 GB (Q4_K_M), lo que permite ejecutar un modelo multimodal de 9B con razonamiento espacial en hardware de consumo.

El repositorio ocupa 114,7 GB porque incluye el conjunto completo de niveles de cuantizacion (Q2_K, IQ1, IQ2, IQ3, IQ4, Q5, Q6). Los archivos mmproj necesarios para la parte de vision, si existen, se distribuyen en el repositorio estatico del mismo autor, no en este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM/VLM); detalles internos de la arquitectura no disponibles |
| Parametros totales | 9.197.093.888 (aprox. 9,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1 (prefijo i1, calibradas con imatrix) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde Hugging Face Transformers, convert_type: hf) |
| Tamanos de archivo | De 3,1 GB (IQ1_S) a 5,9 GB (Q4_K_M); imatrix 0,1 GB |
| Modelo base | inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1 |
| Cuantizado por | mradermacher |
| Libreria | transformers (el repositorio GGUF mantiene metadatos de transformers) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5 de 9B en version multimodal, especializado en tareas de IA encarnada (embodied AI). Sobre el se aplica Uni-Merge, una tecnica de fusion de modelos que combina pesos de especializaciones distintas (percepcion, razonamiento espacial 3D, affordances, agentes GUI) en un unico modelo. El autor etiqueta la fusion con calibflow y model-merging, y referencia un paper con identificador arXiv:2612.38977. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos no estan disponibles.

Este repositorio concreto no reentrena ni modifica el comportamiento del modelo: solo lo convierte a GGUF. Las cuantizaciones i1 usan un archivo imatrix (Uni-Merge-Qwen3.5-9B-Embodied-9in1.imatrix.gguf, 0,1 GB) para calibrar el error de cuantizacion, lo que mejora la calidad frente a cuantizaciones estaticas de tamano similar. La parte multimodal (vision) requiere archivos mmproj, que segun el autor se alojan en el repositorio estatico Uni-Merge-Qwen3.5-9B-Embodied-9in1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas (etiqueta multilingual).
- Procesamiento multimodal: vision por computador sobre imagenes (MLLM/VLM) mediante proyeccion mmproj.
- Percepcion encarnada (embodied perception): interpretacion de escenas y objetos orientada a agentes fisicos o simulados.
- Razonamiento espacial 3D: relaciones entre objetos, posiciones y geometria de escena.
- Razonamiento de affordances: que acciones son posibles sobre los objetos de una imagen.
- Actuacion como agente GUI: interpretacion de pantallas y generacion de acciones sobre interfaces.
- Integracion con transformers y con el ecosistema GGUF (llama.cpp, Ollama y derivados).
- Tool calling y function calling: no confirmado en la informacion disponible.
- Modo thinking o etiquetas think: no confirmado en la informacion disponible para este modelo.
- Audio: no disponible.

## Casos de uso

- Robótica de manipulacion en laboratorio: el modelo analiza imagenes de la escena, identifica objetos y su geometria, y sugiere agarres o acciones concretas. La especializacion en affordances y razonamiento espacial 3D es directamente aplicable.
- Automatizacion de escritorio con agentes GUI: se le pasan capturas de pantalla y genera acciones sobre la interfaz; la fusion 9in1 incluye entrenamiento para GUI agents.
- Asistente domestico multimodal en local: un modelo de 9B cuantizado a Q4_K_M (5,9 GB) mas mmproj cabe en una GPU de consumo de 8-12 GB, lo que permite procesar imagenes sin enviar datos a la nube.
- Prototipado de percepcion encarnada en simulacion: generar descripciones estructuradas de escenas 3D reconstruidas y evaluar relaciones espaciales antes de entrenar una politica de control.
- Revision de imagenes industriales con razonamiento espacial: detectar posicion relativa de piezas y decidir que accion correctiva corresponde en una linea de montaje.
- Investigacion sobre fusion de modelos: servir como artefacto reproducible para comparar Uni-Merge con los modelos originales de Qwen3.5 9B usando el mismo motor de inferencia GGUF.
- Evaluacion de cuantizaciones: el repositorio ofrece desde IQ1_S (3,1 GB) hasta Q4_K_M (5,9 GB), lo que permite medir la degradacion de la calidad multimodal segun el nivel de cuantizacion en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de tareas encarnadas o GUI.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): 3,1 GB con IQ1_S; aproximadamente 4-5 GB con cuantizaciones IQ3; 5,6 GB con Q4_K_S; 5,9 GB con Q4_K_M.
- Sumar espacio adicional para el proyector multimodal mmproj y para el KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue de maxima calidad (Q6_K o cuantizaciones mayores) con contexto largo; RTX 4090 o RTX 3090 (24 GB) sobran para Q4_K_M con mmproj.
- Cabe en GPU de consumo: si. Con Q4_K_M (5,9 GB) cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y RTX 4080. Con IQ3_M (4,7 GB) cabe en GPU de 8 GB (RTX 3060 Ti, RTX 3070, RTX 4060), siempre que el mmproj y el KV cache quepan en el margen restante.
- Opciones de despliegue: llama.cpp (formato nativo, incluida la ruta multimodal con mmproj), Ollama y derivados basados en llama.cpp; la libreria declarada es transformers, por lo que el modelo original en safetensors puede usarse con transformers y vLLM si el modelo base lo soporta. vLLM para GGUF no esta verificado en la informacion disponible.
- El autor proporciona archivo imatrix para generar cuantizaciones propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-Embodied-9in1 (este, i1-GGUF) | 9,2B | No disponible | Apache 2.0 | GGUF | Fusion 9in1 orientada a IA encarnada y GUI; multiplataforma |
| inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1 | 9,2B | No disponible | Apache 2.0 | Safetensors (transformers) | Modelo base sin cuantizar; requiere GPU con mas VRAM |
| mradermacher/Uni-Merge-Qwen3.5-9B-Embodied-9in1-GGUF | 9,2B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo modelo; incluye mmproj |
| Qwen3.5 9B original | 9B | No disponible | Apache 2.0 | Safetensors | Sin fusion 9in1; menor especializacion en tareas encarnadas |

No hay datos de rendimiento comparativo publicados en la informacion disponible para ordenar estos modelos por calidad.

## Limitaciones y advertencias

- Las cuantizaciones IQ1_S e IQ1_M (3,1-3,2 GB) estan marcadas por el propio autor como para casos desesperados; la calidad multimodal y de razonamiento espacial se degradara de forma notable.
- Q2_K_S (4,0 GB) esta etiquetado como very low quality; Q4_0 como fast, low quality. Para uso en produccion se recomienda Q4_K_M o superior.
- El archivo mmproj para la parte de vision no esta en este repositorio; hay que descargarlo del repositorio estatico del autor, y su disponibilidad no se detalla.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El soporte multilingue no especifica el conjunto exacto de idiomas; solo se confirman ingles y chino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se apoya en Qwen3.5 y en tecnicas de fusion cuyo paper (arXiv:2612.38977) no se ha revisado; conviene verificar las condiciones del modelo base.
- El repositorio acumula 114,7 GB por contener todos los niveles de cuantizacion; descargar solo el archivo necesario.
- No se documenta soporte confirmado de tool calling ni de modo thinking en este modelo concreto.
- La fecha de creacion (2026-12-31) es la misma que la del snapshot consultado; el modelo tiene cero descargas y un solo like, por lo que no hay validacion comunitaria de su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-Embodied-9in1-i1-GGUF
- Resumen y lista de descargas del autor: https://hf.tst.eu/model#Uni-Merge-Qwen3.5-9B-Embodied-9in1-i1-GGUF
- Cuantizaciones estaticas (incluyen mmproj): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-Embodied-9in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1
- Paper de referencia (identificador citado en los tags): arxiv:2612.38977
- README de ejemplo para uso de GGUF (referenciado por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
