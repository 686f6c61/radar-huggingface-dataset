# agu18dec/mobench-continued-sft

## Resumen

`agu18dec/mobench-continued-sft` es un adaptador PEFT (LoRA/QLoRA, segun los tags de la libreria `peft`) publicado por el usuario agu18dec sobre el modelo base `allenai/Olmo-3-7B-Instruct`, un transformer denso de 7.000 millones de parametros desarrollado por el Allen Institute for AI (Ai2). El adaptador se ha entrenado mediante SFT continuado sobre el benchmark MoBench, y se distribuye como un "model organism" para investigacion en interpretabilidad: es decir, un artefacto disenado para estudiar comportamientos concretos inducidos por el entrenamiento, no como un asistente de proposito general.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes, acceso restringido (gated) y un unico idioma declarado (ingles). Su interes tecnico esta en servir como caso de estudio de SFT continuado sobre un modelo instruct de 7B y de como se documentan (o no) los "model organisms" en el ecosistema Hugging Face. No hay model card publica con detalles de entrenamiento, hiperparametros, datos ni evaluaciones.

El tamano del repositorio (15,9 GB) es coherente con pesos en precision alta del modelo base de 7B mas el adaptador, lo que sugiere que el checkpoint incluye el modelo fusionado o los tensores completos ademas del adaptador PEFT, aunque la informacion disponible no detalla la composicion exacta de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `allenai/Olmo-3-7B-Instruct`), con adaptador PEFT |
| Parametros totales | ~7.000 millones (modelo base; el adaptador anade un porcentaje no especificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; repo de 15,9 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT sobre `allenai/Olmo-3-7B-Instruct`, un modelo de la familia OLMo 3 de Ai2. La arquitectura subyacente es un transformer denso de 7B de parametros, de la que no se dispone de detalles adicionales (numero de capas, dimensiones, atencion, tokenizador) en la informacion proporcionada. El adaptador se ha obtenido mediante SFT continuado ("continued-sft") sobre el benchmark MoBench, segun los tags del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, la configuracion LoRA (rango, alpha, modulos objetivo) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los tags `model-organism` e `interpretability` indican que el entrenamiento se ha orientado deliberadamente a inducir un comportamiento concreto para su estudio, pero el comportamiento objetivo no se documenta en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base instruct.
- Razonamiento y respuesta a instrucciones: el modelo base es de tipo instruct, aunque no hay evaluaciones del adaptador que confirmen el nivel de rendimiento tras el SFT continuado.
- Codigo y matematicas: capacidades esperables del modelo base, no verificadas en el adaptador.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: el modelo se etiqueta como `model-organism`, por lo que su uso previsto es analizar el comportamiento inducido por el SFT continuado sobre MoBench (activaciones, representaciones internas, sensibilidad a prompts) y compararlo con el modelo base sin adaptar.
- Estudio de metodologias de SFT continuado: sirve como referencia reproducible para evaluar como un adaptador PEFT de bajo rango modifica las capacidades de un instruct de 7B y que degradacion o deriva introduce.
- Evaluacion de seguridad y alineamiento: los model organisms se emplean para probar detectores de comportamiento indeseado y pipelines de red-teaming antes de desplegar modelos reales.
- Analisis de artefactos PEFT en pipelines de CI: permite validar herramientas de carga de adaptadores (`peft`, `transformers`), fusion de pesos y verificacion de integridad en repos de 15,9 GB.
- Docencia y formacion: caso practico de como se estructura un repositorio de adaptador con acceso restringido, tags de linaje (`base_model`) y licencia Apache 2.0.
- Benchmarking de infraestructura de inferencia: al derivar de un 7B denso, es util para medir latencia y throughput de despliegues con adaptadores LoRA en vLLM o TGI, siempre que se acepte la licencia y el acceso gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base de 7B: ~14-16 GB en FP16/BF16; ~8-10 GB en cuantizacion de 8 bits; ~4-6 GB en cuantizacion de 4 bits. El adaptador PEFT anade una sobrecarga pequena (del orden de cientos de MB en FP16, no confirmado).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio en produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia local en FP16.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en FP16/BF16 y en tarjetas de 8-12 GB con cuantizacion de 4-8 bits, siempre que se genere o disponga de una version cuantizada (no se publican variantes GGUF en la informacion disponible).
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp/Ollama requeririan convertir y fusionar primero el adaptador a GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `agu18dec/mobench-continued-sft` | ~7B (base) + adaptador PEFT | No disponible | Apache 2.0 | Gated en Hugging Face | Model organism para interpretabilidad; 0 descargas |
| `allenai/Olmo-3-7B-Instruct` | ~7B | No disponible en esta ficha | Apache 2.0 (segun el adaptador) | Publico en Hugging Face | Modelo base sin el SFT continuado de MoBench |
| Mistral-7B-Instruct | ~7,2B | 32K (segun version) | Apache 2.0 | Publico | Alternativa generalista de 7B; no es un model organism |
| Llama 3.1 8B Instruct | ~8B | 128K | Licencia comunitaria de Llama | Gated | Alternativa generalista de 8B con contexto largo |

La comparativa con Mistral-7B-Instruct y Llama 3.1 8B Instruct es orientativa: son los modelos densos de 7-8B mas habituales como referencia, pero no comparten el proposito de interpretabilidad del artefacto analizado. No hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el repositorio.
- Modelo de investigacion: el tag `model-organism` implica que el comportamiento inducido por el SFT continuado puede ser artificial y no apto para uso en produccion ni como asistente general.
- Sin model card detallada: no se documentan datos de entrenamiento, hiperparametros, evaluaciones ni el comportamiento objetivo, lo que impide auditar el artefacto.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: heredado del modelo base de 7B; no hay evaluaciones especificas del adaptador.
- Sesgos: no disponibles en la informacion proporcionada; se recomienda evaluar el modelo base OLMo 3 para conocer los sesgos de partida.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de documentacion y el proposito de interpretabilidad desaconsejan su despliegue en produccion sin evaluacion previa.
- Repositorio de 15,9 GB: el almacenamiento y la transferencia requieren planificacion; no se especifica si contiene pesos fusionados o solo el adaptador.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta; no hay issues ni discusiones que permitan contrastar experiencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agu18dec/mobench-continued-sft
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
