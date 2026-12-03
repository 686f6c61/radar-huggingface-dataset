# DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune

## Resumen

Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.6-35B-A3B, publicado por el usuario DavidAU en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 35.950 millones de parametros totales, orientado a tareas multimodales de imagen-texto a texto (pipeline `image-text-to-text`) y conversacion. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso esta restringido y requiere aceptar las condiciones en Hugging Face.

El modelo hereda del base Qwen3.6-35B-A3B la arquitectura MoE (etiqueta `qwen3_5_moe`), lo que implica que solo una fraccion de sus parametros se activa por token, reduciendo el coste computacional en inferencia frente a un modelo denso de tamano equivalente. El sufijo "Heavy-Deckard" sugiere un ajuste orientado a un estilo o comportamiento especifico, aunque no se dispone de documentacion publica que detalle la composicion del dataset de ajuste ni la metodologia empleada.

La relevancia de este modelo radica en su combinacion de capacidades multimodales, arquitectura MoE eficiente y licencia permisiva (Apache 2.0), lo que lo hace atractivo para despliegues comerciales. No obstante, la ausencia de documentacion tecnica detallada, el bajo numero de descargas (2) y la falta de benchmarks publicados limitan la evaluacion rigurosa de su rendimiento real frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), etiqueta `qwen3_5_moe` |
| Parametros totales | 35.951.822.704 (~35,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 71,9 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura Mixture-of-Experts (MoE) segun la etiqueta `qwen3_5_moe` del repositorio. La cifra de parametros totales confirmada por los safetensors es de 35.951.822.704. Al ser un modelo MoE, solo un subconjunto de los expertos se activa por token, aunque el numero exacto de parametros activos no se especifica en la informacion disponible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni sobre si se emplearon tecnicas de RLHF, DPO u otras. El autor (DavidAU) no ha publicado detalles sobre la metodologia del fine-tune "Heavy-Deckard" en la informacion proporcionada. El modelo base Qwen3.6-35B-A3B es de desarrollo reciente (posterior a la familia Qwen3), pero sus detalles tecnicos especificos no estan incluidos en esta ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`), lo que implica capacidad de comprension de imagenes combinadas con instrucciones textuales.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Capacidades de razonamiento y generacion de codigo: presumibles por herencia del modelo base Qwen3.6, aunque no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles (no se listan idiomas en el repositorio).

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede gestionar dialogos en los que el usuario adjunta imagenes (capturas, diagramas, fotos) y formula preguntas sobre ellas, gracias a su pipeline `image-text-to-text`. Adecuado para soporte tecnico visual o asistencia en documentacion.
- Analisis de documentos escaneados: extraccion de informacion de facturas, formularios o capturas de pantalla combinando vision y generacion de texto, con salida estructurada o resumen.
- Generacion de codigo asistida por capturas: a partir de una imagen de un fragmento de codigo o de un error en pantalla, el modelo puede transcribir, explicar o corregir el codigo. Util en herramientas de desarrollo.
- Prototipado de agentes multimodales: al ser compatible con endpoints y tener licencia Apache 2.0, sirve para construir prototipos de agentes que razonan sobre imagenes y texto en entornos de investigacion.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes con contexto textual para pipelines de revision de contenido, aprovechando la combinacion de vision y lenguaje.
- Investigacion en fine-tuning MoE: al ser un fine-tune publico de un MoE de ~36B, puede emplearse como caso de estudio para analizar el efecto de ajustes especificos sobre modelos MoE multimodales.
- Despliegue en entornos con restricciones de coste computacional: la naturaleza MoE reduce los FLOPs por token frente a un denso de 36B, lo que puede abaratar la inferencia en produccion (sujeto a verificacion de parametros activos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 72 GB solo para pesos (35,95B parametros x 2 bytes), mas overhead de activaciones y cache KV. Requiere multiples GPU o una GPU de gran memoria.
- Cuantizacion a 8 bits: ~36 GB de pesos; viable en una A100 80GB o H100 80GB, o en dos RTX 4090 (24 GB cada una) con tensor parallelism.
- Cuantizacion a 4 bits: ~18-20 GB de pesos; potencialmente viable en una sola RTX 4090 (24 GB) o RTX 3090, aunque el overhead de activaciones y el contexto pueden exceder la memoria.
- GPU recomendadas: A100 80GB, H100 80GB para precision completa; RTX 4090 / RTX 3090 para cuantizaciones bajas.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura MoE especifica, aunque vLLM suele dar soporte a arquitecturas Qwen MoE.
- Latencia y throughput: no disponibles. Al ser MoE, el throughput por token deberia ser superior al de un denso de 36B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune | ~35,95B (MoE) | no disponible | Apache 2.0 | Si (image-text-to-text) | Gated en HF |
| Qwen/Qwen3.6-35B-A3B (base) | ~35,95B (MoE) | no disponible | no disponible en esta ficha | Si (presumible) | Publico |
| Otros MoE ~30-40B (p. ej. familia Mixtral) | ~8x7B / ~8x22B | variable | Apache 2.0 (Mixtral) | No (solo texto) | Publico |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y modalidad.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar la automatizacion de pipelines.
- Documentacion tecnica minima: no se especifican parametros activos, contexto, idiomas ni metodologia de entrenamiento, lo que dificulta la evaluacion de riesgos en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas, no puede cuantificarse.
- Sesgos: no documentados; al no conocerse la composicion del dataset de ajuste, no es posible evaluar sesgos de genero, raza o idioma.
- Limitaciones de idioma: los idiomas soportados no estan declarados; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0: permisiva para uso comercial, pero el acceso gated puede imponer condiciones adicionales de uso aceptable por parte del autor o de Hugging Face.
- Bajo numero de descargas (2) y likes (3): modelo practicamente sin validacion por la comunidad; no recomendable para produccion sin evaluacion propia.
- Fine-tune no verificado: el ajuste "Heavy-Deckard" podria degradar capacidades del modelo base (olvido catastrofico) sin que existan evaluaciones que lo confirmen.
- Compatibilidad de despliegue incierta: no se confirma soporte en vLLM, llama.cpp u Ollama para esta variante especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Perfil del autor: https://huggingface.co/DavidAU
