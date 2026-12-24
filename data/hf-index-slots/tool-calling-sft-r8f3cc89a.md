# hf-index-slots/tool-calling-sft-r8f3cc89a

## Resumen

`hf-index-slots/tool-calling-sft-r8f3cc89a` es un ajuste fino (SFT) orientado a *tool calling* y conversacion, derivado del modelo base instruct `Qwen/Qwen2.5-1.5B` de Alibaba Cloud (Qwen Team). Se trata de un modelo de lenguaje causal de 1.540 millones de parametros (1.543.714.304 segun los metadatos del Hub), pensado para generacion de texto y dialogos de varios turnos en ingles, con soporte declarado de herramientas mediante el ajuste especifico al que apunta su nombre.

Su relevancia practica es la de un modelo pequeno, con licencia Apache 2.0, capaz de ejecutarse en GPU de consumo y de integrarse en *pipelines* de agentes o asistentes con llamadas a funciones. El repositorio fue creado y actualizado el 24 de diciembre de 2026, no acumula descargas ni *likes*, y su model card es una copia de la del Qwen2.5-1.5B-Instruct original: no documenta el dataset de SFT ni los hiperparametros del ajuste.

La ficha refleja, por tanto, las capacidades heredadas del modelo base documentadas por el autor original, marcando como no disponible todo lo especifico del ajuste realizado por `hf-index-slots`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo en QKV y *embeddings* atados (familia Qwen2) |
| Parametros totales | 1.543.714.304 (1,54 B); 1,31 B sin *embeddings* |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en la model card de Qwen2.5-1.5B; la model card tambien menciona soporte hasta 128K en la familia y generacion de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo contiene pesos safetensors en precision completa) |
| Idiomas soportados | Ingles (etiqueta del repo); la model card heredada declara 29+ idiomas en la familia Qwen2.5 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 3,1 GB) |
| Libreria | transformers (version >= 4.37.0 recomendada) |
| Capas / cabezas | 28 capas; GQA con 12 cabezas Q y 2 cabezas KV |
| Modelo base | Qwen/Qwen2.5-1.5B |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer causal denso de la familia Qwen2, con atencion agrupada (GQA) de 12 cabezas de consulta y 2 de clave/valor, codificacion posicional rotatoria (RoPE), activacion SwiGLU, normalizacion RMSNorm, sesgo en las proyecciones QKV y *embeddings* de entrada y salida atados. El modelo original se entreno en dos fases declaradas (preentrenamiento y postentrenamiento), pero la model card no especifica el numero de tokens, la composicion del corpus ni si se emplearon RLHF, DPO u otras tecnicas de alineacion.

El ajuste especifico de este repositorio se presenta, por el nombre del identificador, como un SFT para *tool calling* sobre el modelo instruct. No hay informacion publicada sobre el conjunto de datos del SFT, el numero de pasos, el optimizador ni las metricas de evaluacion posteriores al ajuste, por lo que no es posible verificar cuantitativamente la mejora en llamadas a funciones respecto al base.

## Capacidades

- Generacion de texto y conversacion multiturno con plantilla de chat (`apply_chat_template`).
- Razonamiento, matematicas y generacion de codigo heredados del Qwen2.5-1.5B-Instruct, que segun la model card mejora estas areas respecto a Qwen2.
- Seguimiento de instrucciones y generacion de texto largo (mas de 8K tokens segun la documentacion de la familia).
- Comprension y generacion de datos estructurados, en particular JSON, y robustez frente a distintos *system prompts*.
- *Tool calling* / *function calling*: el identificador del modelo indica un ajuste especifico para esta capacidad, aunque no se documentan el esquema de herramientas ni el formato de salida esperado.
- Uso en agentes y razonamiento multipaso: plausible por la combinacion de tool calling y contexto de 32K, pero no hay evaluacion publicada en el repositorio.
- Capacidades multilingues declaradas en la model card heredada (29+ idiomas); el repositorio solo etiqueta ingles.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Agentes de llamadas a funciones: el ajuste SFT apunta a que el modelo emita invocaciones de herramientas en formato estructurado, util para orquestar APIs internas en asistentes ligeros.
- Asistentes de atencion al cliente en ingles: con 32K tokens de contexto puede mantener conversaciones multiturno con historial largo y generar respuestas largas.
- Generacion de JSON en *pipelines* de datos: la model card del base destaca la generacion de salidas estructuradas, util para extraer campos de texto libre.
- Automatizacion de tareas de codigo en entornos con poca VRAM: un modelo de 1,5 B cabe en GPU de consumo y puede servir para autocompletado, generacion de *scripts* o explicacion de codigo.
- Razonamiento matematico de apoyo en entornos educativos o de preprocesado: el base declara mejoras en matematicas respecto a Qwen2, adecuado para problemas de complejidad media.
- Clasificacion y enrutado de consultas en un sistema multiagente: el modelo puede actuar como clasificador previo o generador de argumentos de llamada antes de delegar en modelos mayores.
- Prototipado de agentes en local: al ser Apache 2.0 y de tamano reducido, sirve para validar flujos de tool calling antes de escalar a modelos de mayor capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la entrada de blog de Qwen2.5 y a la documentacion de Qwen para evaluaciones y *throughput*, pero no incluye cifras concretas ni comparativas especificas tras el ajuste SFT.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 3,1 GB en FP16/BF16 (pesos completos); aproximadamente 1,6-1,7 GB en cuantizacion de 8 bits y 0,9-1,1 GB en 4 bits, mas la memoria para la cache KV, que crece con la longitud de contexto.
- GPU recomendadas para produccion: A100, H100 o L40S para lotes grandes y contexto largo; tambien valen GPU de 16-24 GB para uso individual.
- GPU de consumo: cabe comodamente en RTX 4090, RTX 4080, RTX 3090 y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` en el repo), endpoints compatibles, vLLM, llama.cpp u Ollama si se dispone de pesos GGUF (no publicados en este repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card enlaza a la tabla de velocidad de Qwen sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hf-index-slots/tool-calling-sft-r8f3cc89a | 1,54 B | 32.768 (segun base) | Apache 2.0 | Hugging Face, repo sin descargas | SFT de tool calling no documentado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 | Hugging Face, muy usado | Modelo base del anterior, con documentacion completa |
| Qwen/Qwen2.5-1.5B | 1,54 B | 32.768 | Apache 2.0 | Hugging Face | Version sin instrucciones |
| Llama 3.2 1B Instruct | 1,24 B | 128K | Licencia comunitaria Llama 3.2 | Hugging Face | Restricciones de uso comercial distintas a Apache 2.0 |
| Gemma 2 2B Instruct | 2,6 B | 8K | Gemma Terms of Use | Hugging Face | Contexto menor y licencia condicionada |

Rendimiento comparativo: no disponible, al no publicarse benchmarks del ajuste en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del repositorio es una copia de la del Qwen2.5-1.5B-Instruct: no documenta el dataset, el procedimiento ni la evaluacion del ajuste de tool calling, lo que impide verificar su calidad real en esa tarea.
- Alucinacion: como todo modelo de 1,5 B, tiende a inventar hechos, nombres de funciones o argumentos; en tool calling conviene validar el esquema de herramientas en el servidor.
- Idioma: el repositorio solo declara ingles; el uso en castellano no esta verificado pese a que la familia base declare soporte multilingue.
- Contexto: la model card menciona 32K en la seccion del modelo 1.5B y 128K en la descripcion general de la familia; la ventana efectiva debe validarse empiricamente.
- Sesgos: no hay analisis de sesgos publicado para este ajuste ni para el base.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el repositorio enlaza a la licencia de Qwen2.5-1.5B-Instruct; conviene conservar los avisos de atribucion.
- Repositorio sin descargas ni *likes* y con fechas de creacion y actualizacion en el mismo dia: no hay evidencia de mantenimiento ni de uso en produccion.
- `transformers` anterior a 4.37.0 falla al cargar la arquitectura (`KeyError: 'qwen2'`).

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/tool-calling-sft-r8f3cc89a
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Modelo instruct de referencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
