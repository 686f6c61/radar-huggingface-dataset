# Earlychildhoodeducation/EleMo-V3

## Resumen

EleMo-V3 (Elementary Pedagogical Model, Community Edition) es un modelo de generacion de texto afinado para tareas de educacion infantil temprana, desarrollado por la organizacion Earlychildhoodeducation en el marco del proyecto KI-Insel / KITA DIGITAL. Segun la model card, parte de un checkpoint base de la familia Qwen de 27B en configuracion densa (descripcion del desarrollador) y se distribuye con 26.895.998.464 parametros en pesos completos segun los metadatos del Hub.

El modelo esta orientado a la generacion de historias de aprendizaje, documentacion pedagogica y acompanamiento de profesionales de educacion infantil, con enfasis declarado en mitigacion de sesgos, inclusion y despliegue local con privacidad. Soporta cuatro idiomas (aleman, ingles, frances y espanol) y se publica en formatos MLX, safetensors y GGUF, lo que facilita su ejecucion en equipos de sobremesa y portatiles Apple.

Su relevancia actual radica en que se ofrece como alternativa local y sin coste para usuarios elegibles bajo una licencia comunitaria propia (EleMo Community License 1.0), no equivalente a una licencia open source estandar. La model card incluye una evaluacion cualitativa exploratoria de 37 salidas sobre cinco casos ficticios, con una media ponderada de 7,90 sobre 10 para la variante Q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 27B segun descripcion del desarrollador; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (variante evaluada); GGUF y MLX publicados; subtipo exacto de Q8 no confirmado |
| Idiomas soportados | Aleman, ingles, frances, espanol |
| Licencia | EleMo Community License 1.0 (licencia personalizada, no open source) |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

La model card describe EleMo-V3 como un modelo denso de 27B de la familia Qwen, sin detallar la arquitectura interna (numero de capas, dimensiones, atencion, etc.). El modelo base declarado es `Earlychildhoodeducation/EleMo-V3-Merged`, lo que sugiere un proceso de fusion de pesos, aunque no se especifican los checkpoints de origen ni la receta de fusion.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card menciona etiquetas relacionadas con mitigacion de sesgos, investigacion de transiciones e inclusion, pero no aporta metodologia cuantitativa. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los identificadores exactos del checkpoint Qwen upstream, la revision del modelo y el subtipo de cuantizacion Q8 quedan explicitamente sin confirmar segun la propia model card.

## Capacidades

- Generacion de texto conversacional en aleman, ingles, frances y espanol.
- Generacion de historias de aprendizaje y documentacion pedagogica para educacion infantil.
- Acompanamiento en casos ficticios de observacion pedagogica (construccion, juego de rol, actividades creativas, experimentacion, iniciativa).
- Capacidad declarada de mitigacion de sesgos e inclusion, sin metricas publicadas que la respalden.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Documentacion pedagogica asistida: el modelo puede redactar informes de observacion y historias de aprendizaje a partir de notas del educador, en cualquiera de los cuatro idiomas soportados, manteniendo un tono adecuado al contexto de educacion infantil.
- Formacion de profesionales de KITA: integrado en cursos y materiales de la KITA DIGITAL Akademie para generar ejemplos de casos, responder dudas pedagogicas y simular situaciones de aula.
- Despliegue local con privacidad: al ejecutarse en MLX o GGUF sobre hardware propio, permite tratar datos sensibles de menores sin enviarlos a servicios en la nube, lo que encaja con el enfoque "sovereign-ai" declarado.
- Apoyo a la inclusion y diversidad: generacion de materiales y actividades adaptadas a distintos perfiles, con enfasis declarado en mitigacion de sesgos (sin validacion cuantitativa publicada).
- Simulacion de casos formativos: los cinco casos ficticios de la evaluacion (Emil, Leyla, Jonas, Hannah, Amira) muestran el tipo de escenarios para los que se ha ajustado el modelo.
- Prototipado de asistentes conversacionales en entornos educativos: la etiqueta `endpoints_compatible` y el pipeline `text-generation` permiten integrarlo en infraestructuras compatibles con la API de inferencia de Hugging Face.
- Investigacion sobre transiciones educativas: la etiqueta `transition-research` sugiere uso en estudios sobre el paso de educacion infantil a primaria, aunque no se documentan metodologias concretas.

## Benchmarks y rendimiento

La model card incluye una evaluacion cualitativa exploratoria, no ciega, realizada por ChatGPT sobre cinco casos ficticios y 37 salidas (32 locales y 5 de referencia en la nube). Las puntuaciones son medias ponderadas por caso en una escala de 0 a 10 y no constituyen porcentajes de acierto ni evidencia de validez educativa.

| Configuracion | Familia | Cuantizacion | Salidas | Media ponderada (0-10) |
|---|---|---|---|---|
| GPT-6.2 (ChatGPT, High Thinking) | Referencia en la nube | No revelada | 5 | 8,80 |
| EleMo-V4-Midi | Gemma 4 12B | Q8_0 | 5 | 7,96 (provisional) |
| **EleMo-V3 (este modelo)** | Qwen 27B denso | Q8 | 5 | **7,90** |
| EleMo-V4 | Qwen 35B MoE | Q6_K | 5 | 7,70 |
| EleMo-V4-Mini | Gemma 4 E4B | Q8_0 | 6 | 7,65 |
| EleMo-V4-Mini | Gemma 4 E4B | Q4_K_M | 11 | 6,69 |

Desglose por caso ficticio de EleMo-V3 Q8: Emil (construccion) 7,50; Leyla (juego de rol) 8,00; Jonas (actividad creativa) 7,50; Hannah (experimentacion) 8,50; Amira (iniciativa) 8,00. Mediana de 8,00 y rango de 7,50 a 8,50.

Advertencias de la propia model card: evaluacion cualitativa no ciega realizada por ChatGPT, incluyendo salidas de su propia familia de productos; prompts, ajustes de muestreo y numero de generaciones no totalmente controlados; las puntuaciones no son porcentajes de correccion ni evidencia de equivalencia estadistica, validez educativa, reduccion de sesgos o ahorro de tiempo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 26.895.998.464 parametros, una cuantizacion Q8 requiere aproximadamente 27 GB de pesos, mas overhead de contexto y cache KV; una cuantizacion Q4 rondaria los 14-15 GB. Estas cifras son estimaciones derivadas del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo denso de 27B en Q8 encaja en A100 40/80 GB, H100 y GPUs de 48 GB o mas; en Q4 podria caber en RTX 4090 (24 GB) con contexto limitado.
- Cabe en GPU consumer: probablemente en RTX 4090 o similar solo con cuantizacion agresiva (Q4 o inferior) y contexto reducido; no confirmado por el autor.
- Opciones de despliegue: MLX (libreria declarada en el Hub), llama.cpp / Ollama / LM Studio a traves del formato GGUF, y endpoints compatibles con la API de Hugging Face. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EleMo-V3 | 26,9B denso | No disponible | 7,90 (media ponderada, evaluacion cualitativa propia) | EleMo Community License 1.0 | Hugging Face (MLX, GGUF, safetensors) |
| EleMo-V4 | Qwen 35B MoE | No disponible | 7,70 (misma evaluacion) | No disponible en esta ficha | Hugging Face (GGUF, MLX) |
| EleMo-V4-Midi | Gemma 4 12B | No disponible | 7,96 provisional (metodologia distinta) | No disponible en esta ficha | Hugging Face |
| EleMo-V4-Mini | Gemma 4 E4B | No disponible | 7,65 (Q8_0) / 6,69 (Q4_K_M) | No disponible en esta ficha | Hugging Face |

La comparativa se limita a la propia familia EleMo porque la model card no incluye referencias a modelos externos comparables en tareas de educacion infantil. No hay datos de contexto, licencia ni benchmarks estandar para establecer una comparacion tecnica solida con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia EleMo Community License 1.0 es una licencia personalizada, no open source; la propia model card aclara que no se reclama caracter open source. El uso comercial y los requisitos de elegibilidad deben verificarse en LICENSE.md antes de cualquier despliegue en produccion.
- La evaluacion publicada es cualitativa, no ciega, realizada por ChatGPT e incluye salidas de su propia familia; prompts y ajustes de muestreo no estan totalmente controlados. No debe interpretarse como evidencia de validez educativa ni de reduccion de sesgos.
- Los identificadores exactos del checkpoint Qwen upstream, la revision del modelo y el subtipo de cuantizacion Q8 no estan confirmados por el autor.
- No se documentan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO), lo que dificulta evaluar riesgos de sesgo y alucinacion.
- La longitud de contexto no esta publicada; no se puede garantizar el rendimiento en conversaciones multi-turno largas.
- El soporte multilingue se limita a aleman, ingles, frances y espanol; no hay datos sobre calidad por idioma.
- Riesgo de alucinacion: no cuantificado; en un dominio pedagogico con menores, cualquier salida debe ser revisada por un profesional.
- El modelo esta etiquetado como "community-edition" y "for eligible users"; el acceso gratuito esta sujeto a condiciones de elegibilidad no detalladas en esta ficha.
- No hay evidencia publicada de soporte de tool calling, agentes o modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Earlychildhoodeducation/EleMo-V3
- DOI: https://doi.org/10.57967/hf/10808
- Proyecto EleMo: https://ki-insel.de/elemo/
- Curso de introduccion gratuito: https://ki-insel.de/kurse/elemo-community/
- KITA DIGITAL Akademie: https://ki-insel.de/ki-fortbildungen-kita/
- Espacio de licencias: https://huggingface.co/spaces/Earlychildhoodeducation/License
- Espacio del proyecto EleMo: https://huggingface.co/spaces/Earlychildhoodeducation/EleMo
- EleMo-V4 GGUF: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-GGUF
- EleMo-V4 MLX: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-MLX
- EleMo-V4-Mini: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-Mini
- EleMo-V4-Midi: https://huggingface.co/Earlychildhoodeducation/EleMo_V4_Midi
- Informe de evaluacion central: https://huggingface.co/Earlychildhoodeducation/EleMo_V4_Midi/blob/main/EleMo_Evaluationsbericht.md
- Modelo base: https://huggingface.co/Earlychildhoodeducation/EleMo-V3-Merged
