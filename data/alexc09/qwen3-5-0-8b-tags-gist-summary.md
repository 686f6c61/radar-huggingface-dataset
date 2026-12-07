# alexc09/Qwen3.5-0.8B-Tags-Gist-Summary

## Resumen

Qwen3.5-0.8B-Tags-Gist-Summary es un ajuste fino supervisado del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario alexc09. No es un modelo conversacional de proposito general: ha sido entrenado exclusivamente sobre las peticiones de una aplicacion de transcripcion de voz propia del autor, con el objetivo de etiquetar transcripciones, generar resumenes de una linea (gist), fusionar notas parciales de grabaciones largas y redactar resumenes finales. Resuelve un problema muy concreto de post-procesado de audio transcrito, no la generacion de texto abierta.

El modelo tiene 752.393.024 parametros reales en safetensors (bf16), con una arquitectura `Qwen3_5ForCausalLM` y una ventana de contexto de 4.096 tokens segun las instrucciones del autor. Se distribuye bajo licencia Apache 2.0 y soporta seis idiomas: ingles, chino, espanol, frances, japones y coreano. El repositorio ocupa 4,5 GB e incluye no solo los pesos, sino tambien los prompts exactos de entrenamiento (`prompts.yaml`, `prompts.py`) y el pipeline completo de datos, entrenamiento, conversion y evaluacion.

Su relevancia actual radica en que demuestra un caso de uso de ajuste fino muy especializado sobre un modelo pequeno (sub-1B), con mejoras sustanciales frente al modelo base en la tarea concreta: F1 de etiquetado de 0,504 frente a 0,126 del base, y un ranking medio de resumenes de 1,11 frente a 2,69. Es un ejemplo de como un modelo diminuto, bien alineado con una tarea estrecha, supera a alternativas mayores en ese nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (limite practico indicado por el autor) |
| Tipos de cuantizacion | bf16 (checkpoint publicado); int8 (version LiteRT-LM para movil) |
| Idiomas soportados | en, zh, es, fr, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); LiteRT-LM (int8) en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y conserva sin cambios el tokenizer y la plantilla de chat del modelo base. El ajuste fino es supervisado sobre un dataset propio (`alexc09/voice-recording-transcripts-tags-summaries`) compuesto por 22.039 peticiones de entrenamiento y validacion, reconstruibles byte a byte mediante los ficheros `prompts.py` y `prompts.yaml` incluidos en el repo. No se menciona en la informacion disponible el uso de RLHF ni DPO.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno del entrenamiento: el modelo se entrena exclusivamente sobre cuatro tipos de peticion (etiquetado, fusion de notas parciales, puntos clave y resumen general), con prompts exactos y decodificacion greedy, thinking desactivado y un chat nuevo por peticion. El autor indica que en GPU conviene instalar `flash-linear-attention` y `causal-conv1d` para acelerar la inferencia, lo que sugiere el uso de atencion lineal en la arquitectura base. El numero de tokens de entrenamiento y la composicion detallada del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Etiquetado de transcripciones completas o de partes de aproximadamente 15 minutos (hasta unos 3.000 tokens de texto), con lista de etiquetas opcional y posibilidad de admitir etiquetas nuevas.
- Generacion de gists de una linea, en el idioma de la grabacion o en un idioma de salida elegido.
- Fusion de notas parciales de grabaciones de 1 a 5 horas para producir etiquetas y gist del conjunto.
- Extraccion de puntos clave por parte de aproximadamente 12 minutos.
- Generacion de resumen general (overview) y gist a partir de los puntos clave de todas las partes.
- Soporte multilingue en ingles, chino, espanol, frances, japones y coreano.
- No soporta tool calling ni function calling segun la informacion disponible.
- No esta disenado como agente multi-paso ni como modelo conversacional general.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Etiquetado automatico de transcripciones de reuniones: el modelo recibe el texto de una reunion y una lista de etiquetas (por ejemplo, "meeting", "budget", "product") y devuelve un JSON con etiquetas y gist, lo que permite clasificar y archivar grabaciones sin intervencion manual.
- Resumen de grabaciones largas de 1 a 5 horas: se trocea la transcripcion en partes de unos 15 minutos, se etiqueta cada parte y se usa `merge_request` para obtener etiquetas y gist del conjunto, adecuado para actas de sesiones maratonianas.
- Generacion de notas de reunion por partes: `key_points_request` extrae los puntos clave de cada bloque de 12 minutos, util para producir resumenes estructurados de sesiones largas sin perder detalle.
- Aplicacion movil de transcripcion: la version int8 en LiteRT-LM permite ejecutar el modelo en un telefono, segun el autor, para etiquetar y resumir grabaciones localmente sin conexion.
- Clasificacion multilingue de contenido de audio: con soporte para espanol, frances, japones, coreano, chino e ingles, sirve para etiquetar transcripciones en entornos multilingues con un F1 de 0,42 en el conjunto de prueba de esos idiomas.
- Enriquecimiento de un pipeline de busqueda o archivado: las etiquetas y gists generados pueden indexarse para busqueda semantica o filtrado de grabaciones por tema.
- Preprocesado para analitica: los puntos clave y resumenes permiten alimentar dashboards o sistemas de minutas automaticas a partir de transcripciones brutas.

## Benchmarks y rendimiento

| Prueba | Este modelo | Qwen3.5-0.8B base | LFM2.5 1.2B |
|---|---:|---:|---:|
| F1 de etiquetado, 500 grabaciones cortas reservadas | 0,504 (fichero movil 0,491) | 0,126 | 0,160 |
| F1 de etiquetado en espanol, japones, coreano y frances (482 filas) | 0,42 | 0,095 | no probado |
| F1 de etiquetado en grabaciones de 1-5 horas, fusionadas desde partes de ~15 minutos (520 filas) | 0,47 | 0,12 | no probado |
| Resumenes, 98 grabaciones: ranking medio de un juez ciego GPT-6.2 Sol (1 = mejor de 3) | 1,11 | 2,69 | 2,19 |

El autor indica que la prueba de resumenes se ejecuto sobre el fichero movil y el resto sobre este checkpoint. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con el caracter especializado del modelo.

## Requisitos de hardware

- El checkpoint bf16 ocupa aproximadamente 1,5 GB (`model.safetensors`), por lo que cabe holgadamente en GPUs de consumo con 4 GB o mas de VRAM.
- GPU recomendadas para inferencia comoda: RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es lo bastante pequeno para ejecutarse en cualquiera de ellas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM en bf16.
- Opciones de despliegue: transformers (>=5.20.2) con `flash-linear-attention` y `causal-conv1d` para acelerar en GPU; vLLM 0.33.0 en bf16 segun el autor; LiteRT-LM en int8 para movil.
- Sin las librerias de aceleracion, el autor reporta que una peticion corta tardo unos 2 minutos en CPU de Mac.
- No se proporcionan cifras de latencia o throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 etiquetado | Ranking resumenes | Licencia |
|---|---|---:|---:|---:|---|
| Qwen3.5-0.8B-Tags-Gist-Summary | 752 M | 4.096 | 0,504 | 1,11 | Apache 2.0 |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | 0,126 | 2,69 | no disponible |
| LFM2.5 1.2B | 1,2 B | no disponible | 0,160 | 2,19 | no disponible |

La comparativa se limita a los dos modelos que el autor reporta en su model card. No se dispone de datos de otros modelos especializados en etiquetado y resumen de transcripciones para ampliar la tabla.

## Limitaciones y advertencias

- No es un modelo de chat general: solo responde correctamente a los cuatro tipos de peticion para los que fue entrenado, y debe usarse con los prompts exactos de `prompts.py`.
- Ventana de contexto practica de 4.096 tokens, lo que obliga a trocear grabaciones largas en partes de unos 15 minutos (etiquetado) o 12 minutos (puntos clave).
- El F1 de etiquetado en idiomas distintos del ingles es de 0,42, notablemente inferior al 0,504 en ingles, lo que refleja menor calidad en espanol, frances, japones, coreano y chino.
- Riesgo de alucinacion en gists y resumenes no cuantificado en la informacion disponible; los resumenes se evaluan por ranking relativo, no por exactitud factual.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse por separado en cuanto a sus terminos.
- Requiere transformers >=5.20.2 y, para rendimiento adecuado en GPU, dependencias adicionales (`flash-linear-attention`, `causal-conv1d`).
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- El modelo tiene 0 likes y unas 2.754 descargas, lo que indica adopcion limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary
- Version LiteRT-LM int8 para movil: https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/voice-recording-transcripts-tags-summaries
