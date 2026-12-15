# mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo base Nanbeige4.3-3B-Uncensored de master-is-six. Se trata de un modelo de lenguaje de aproximadamente 4.170 millones de parametros, derivado de la familia Nanbeige 4.3 (arquitectura de transformer con bucles, "looped transformer") y sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, de modo que el modelo responde sin negativas a practicamente cualquier peticion.

El modelo destaca por combinar un tamano reducido (apto para hardware de consumo y edge AI) con una ventana de contexto declarada de 512k tokens, lo que lo hace interesante para tareas de contexto largo en entornos con recursos limitados. Soporta ingles y chino, y se distribuye bajo licencia Apache 2.0.

Esta ficha corresponde especificamente al repositorio de cuantizaciones i1 (imatrix) de mradermacher, que ofrece un amplio abanico de niveles de cuantizacion desde IQ1_S (1,3 GB) hasta Q6_K (3,5 GB), pensados para distintos presupuestos de memoria y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles) |
| Parametros totales | 4.169.800.704 (aprox. 4,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512k tokens (segun tags del modelo) |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nanbeige 4.3, que emplea una arquitectura de transformer con bucles ("looped transformer"), en la que ciertas capas se reutilizan iterativamente para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El modelo tiene aproximadamente 4,17 mil millones de parametros y declara una ventana de contexto de 512k tokens, orientada a escenarios de edge AI y contexto largo.

Sobre el modelo base se aplico un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) que da lugar a la variante "Uncensored", con comportamiento de "zero-refusal" y un modo dual declarado en los tags. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1 de mradermacher utiliza ficheros imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Nanbeige 4.3; sin datos especificos de evaluacion).
- Contexto largo declarado de hasta 512k tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Comportamiento "uncensored" / "zero-refusal": el modelo no aplica rechazos por contenido, lo que permite respuestas sin filtros de seguridad.
- Modo dual de comportamiento "uncensored" segun los tags del modelo (detalles no disponibles).
- Compatible con endpoints y con el ecosistema transformers/GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo base con filtros, en entornos controlados de laboratorio.
- Procesamiento de documentos largos en local: gracias a la ventana declarada de 512k tokens, puede resumir o extraer informacion de contratos, informes o libros completos en equipos de consumo con cuantizaciones Q4_K_M (2,7 GB).
- Asistentes conversacionales sin filtros en entornos privados: para prototipos donde se necesita que el modelo no rechace consultas sensibles (ficcion, analisis de contenido para moderacion, redaccion creativa sin restricciones), ejecutandose en local para preservar la privacidad.
- Generacion de texto creativo y roleplay: el comportamiento zero-refusal lo hace adecuado para narrativa sin restricciones tematicas, con despliegue en Ollama o llama.cpp en portatiles con GPU de 4-8 GB.
- Edge AI y despliegue en dispositivos: las cuantizaciones IQ2/IQ3 (1,5-2,4 GB) permiten ejecutar el modelo en mini-PC, Raspberry Pi 5 con suficiente RAM o moviles de gama alta mediante llama.cpp.
- Traduccion y asistencia bilingue ingles-chino: el soporte nativo de ambos idiomas permite tareas de traduccion y atencion al cliente en esos pares linguisticos.
- Evaluacion de cuantizaciones: el repositorio ofrece 24 niveles de cuantizacion con fichero imatrix, util para estudiar el compromiso calidad/memoria en modelos de ~4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - IQ1_S: ~1,3 GB; IQ2_M: ~1,8 GB; Q3_K_M: ~2,3 GB; Q4_K_M: ~2,7 GB; Q5_K_M: ~3,1 GB; Q6_K: ~3,5 GB.
  - Con contexto largo (512k) la KV cache puede requerir varios GB adicionales; para contextos de 8k-32k el overhead es moderado.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4070 o superiores ofrecen buen rendimiento. Para contexto muy largo, se recomienda RTX 4090 (24 GB) o A100/H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas (Q4_K_M) y en GPUs integradas con 8 GB de RAM compartida usando cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; tambien es posible usar el modelo base en transformers con vLLM o TGI (formato safetensors), aunque las cuantizaciones GGUF estan pensadas para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (i1-GGUF) | ~4,17 B | 512k (declarado) | Apache 2.0 | Looped transformer, abliterated, en/zh |
| Llama 3.2 3B Instruct | 3,2 B | 128k | Llama 3.2 Community License | Modelo generalista, con filtros de seguridad |
| Qwen2.5 3B Instruct | 3,1 B | 32k (hasta 128k en variantes) | Apache 2.0 | Multilingue (29+ idiomas), con filtros |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Fuerte en razonamiento y codigo, con filtros |

El modelo se diferencia de estos alternativas por su contexto declarado de 512k (muy superior a los 32k-128k de los modelos de ~3B comparables), su arquitectura looped transformer y su comportamiento sin filtros. No hay datos de benchmarks que permitan comparar su calidad objetivamente.

## Limitaciones y advertencias

- Al ser un modelo "uncensored" mediante abliteration, la eliminacion de los mecanismos de rechazo puede degradar la coherencia y la calidad general del modelo, y facilita la generacion de contenido danino, ilegal o sesgado sin advertencias.
- Riesgo elevado de alucinacion, comun en modelos de ~4B y potencialmente agravado por la abliteration; no debe usarse en produccion sin verificacion humana.
- La ventana de 512k tokens esta declarada en los tags pero no hay evidencia publicada de su calidad efectiva en contextos tan largos; en modelos pequenos el rendimiento suele degradarse mucho antes.
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados abliterated pueden quedar sujetos a responsabilidades legales por el contenido generado; el usuario asume el riesgo.
- Las cuantizaciones IQ1/IQ2 tienen calidad muy baja (el propio autor las etiqueta como "for the desperate" o "very low quality"); para uso real se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre datos de entrenamiento, sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Nanbeige4.3-3B-Uncensored-i1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2 (enlace truncado en la model card)
