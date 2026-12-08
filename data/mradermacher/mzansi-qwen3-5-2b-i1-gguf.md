# mradermacher/Mzansi-Qwen3.5-2B-i1-GGUF

## Resumen

Mzansi-Qwen3.5-2B-i1-GGUF es la version cuantizada con tecnicas de imatrix del modelo Mzansi-Qwen3.5-2B, un modelo de lenguaje de aproximadamente 1.940 millones de parametros afinado para el contexto sudafricano. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF, mientras que el modelo base original procede de mrDayz. El modelo parte de la familia Qwen3.5 (segun la etiqueta qwen3_5) y ha sido ajustado con tecnicas de Unsloth y QAT (quantization-aware training) para mejorar su eficiencia en entornos de borde (edge).

La propuesta principal del modelo es el soporte multilingue de las lenguas oficiales de Sudafrica: ingles, afrikaans, zulu, xhosa, swati, ndebele del sur, sotho del norte, tswana, sotho del sur, tsonga y venda. Ademas, incorpora etiquetas orientadas a conversacion coloquial y code-switching, es decir, alternancia de idiomas dentro de una misma conversacion, algo muy habitual en el contexto sudafricano real.

Esta version concreta se distribuye en formato GGUF con cuantizaciones i1 (imatrix), lo que la hace adecuada para inferencia en CPU, GPUs de consumo y dispositivos de borde. La licencia es Apache 2.0, lo que facilita su uso comercial. El modelo esta pensado para despliegues ligeros y multilingues mas que para tareas de razonamiento complejo de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun etiqueta qwen3_5) |
| Parametros totales | 1.942.653.248 (aprox. 1,94 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas de fichero imatrix |
| Idiomas soportados | en, af, zu, xh, ss, nr, nso, tn, st, ts, ve |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Mzansi-Qwen3.5-2B deriva de la familia Qwen3.5, con aproximadamente 1.940 millones de parametros en un transformer denso (no se menciona que sea MoE). El proceso de ajuste se realizo con Unsloth y QAT (quantization-aware training), segun las etiquetas de la model card. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

La innovacion principal de esta version es la cuantizacion con imatrix (importance matrix), que asigna pesos de importancia a las matrices del modelo para reducir la perdida de calidad en cuantizaciones agresivas. El autor proporciona un fichero imatrix independiente para que otros usuarios puedan generar sus propias cuantizaciones. La model card menciona que se trata de un modelo de vision (vision model) y que los ficheros mmproj, si existen, estarian en el repositorio estatico (mradermacher/Mzansi-Qwen3.5-2B-GGUF), aunque no se confirma la presencia efectiva de dichos ficheros.

## Capacidades

- Generacion de texto conversacional en once idiomas sudafricanos (ingles, afrikaans, zulu, xhosa, swati, ndebele del sur, sotho del norte, tswana, sotho del sur, tsonga y venda).
- Soporte de conversacion coloquial y registro informal, segun la etiqueta colloquial.
- Capacidad de code-switching, es decir, alternancia entre idiomas dentro de una misma conversacion o frase.
- Orientacion a despliegue en dispositivos de borde (edge) por su tamano reducido y cuantizaciones ligeras.
- Posible soporte de vision segun la model card, aunque no se confirman los ficheros mmproj en este repositorio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades especificas de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente multilingue en Sudafrica: el modelo puede gestionar conversaciones en varias lenguas oficiales del pais y alternar entre ellas segun el idioma del usuario, algo habitual en un contexto con once lenguas oficiales.
- Chatbots de borde en dispositivos con recursos limitados: con cuantizaciones de 1,1 a 1,7 GB, puede ejecutarse en moviles, Raspberry Pi o mini-PC sin GPU dedicada, lo que permite asistentes locales sin conexion.
- Moderacion y clasificacion de contenido coloquial: su entrenamiento en registro informal y code-switching lo hace util para procesar comentarios y mensajes en redes sociales sudafricanas donde se mezclan idiomas.
- Traduccion asistida entre lenguas sudafricanas: puede servir como base para tareas de traduccion o parafraseo entre ingles, afrikaans y lenguas bantu, con la cautela de validar la calidad por idioma.
- Educacion y alfabetizacion digital: asistentes de estudio o tutoria en lengua materna para estudiantes que aprenden en zulu, xhosa, sotho u otras lenguas, desplegados en entornos con hardware modesto.
- Procesamiento de documentos y formularios localizados: extraccion y resumen de texto en lenguas sudafricanas en pipelines ligeros, con integracion en herramientas basadas en llama.cpp u Ollama.
- Prototipado rapido de aplicaciones NLP regionales: gracias a la licencia Apache 2.0 y al formato GGUF, es adecuado para experimentar y desplegar rapidamente en produccion sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 GB (i1-Q2_K) y 1,7 GB (i1-Q6_K) para los pesos; se recomienda anadir margen para el contexto KV cache (depende de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores permiten ejecutar las cuantizaciones mayores con holgura.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Tambien es viable en CPU pura mediante llama.cpp, dado el reducido tamano de los pesos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere soporte en plataformas de endpoints gestionados. No se confirma soporte en vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles. Por el tamano (1,94 mil millones de parametros), se espera una latencia baja en GPU y aceptable en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-2B-i1-GGUF (este) | 1,94 mil millones | no disponible | 11 lenguas sudafricanas + ingles | apache-2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (referencia de la familia) | 1,54 mil millones | 32.768 tokens (tipico en la familia) | multilingue amplio | apache-2.0 | safetensors, GGUF |
| Gemma 2 2B | 2,6 mil millones | 8.192 tokens | multilingue | Gemma license | safetensors, GGUF |
| SmolLM2-1.7B | 1,7 mil millones | 8.192 tokens | principalmente ingles | apache-2.0 | safetensors, GGUF |

Nota: los datos de los modelos comparables son orientativos y pueden variar segun la version concreta; no se dispone de comparaciones de rendimiento directas con este modelo.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas estandar (MMLU, HumanEval, GSM8K) es desconocido.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con conversaciones largas.
- El modelo esta especializado en lenguas sudafricanas; su rendimiento en castellano u otras lenguas no esta garantizado y probablemente sea limitado.
- Riesgo de alucinacion inherente a los modelos de este tamano, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La calidad de las cuantizaciones i1 depende del fichero imatrix; las cuantizaciones muy agresivas (Q2_K, IQ2) pueden degradar notablemente la calidad.
- Aunque la model card menciona que es un modelo de vision, no se confirma la presencia de ficheros mmproj en este repositorio; verificar en el repositorio estatico antes de asumir capacidades multimodales.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion sin validacion previa.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original (mrDayz/Mzansi-Qwen3.5-2B) y de la familia Qwen3.5 de la que deriva.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-2B-i1-GGUF
- Modelo base original: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-2B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mzansi-Qwen3.5-2B-i1-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
