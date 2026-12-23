# Lucasgitguy-co/Fleet-1

## Resumen

Fleet-1 es un modelo experimental de reconocimiento automatico del habla (ASR) publicado por el usuario Lucasgitguy-co, derivado de Sky-Kim/whistle-finetuned-ko, que a su vez se basa en la arquitectura Whistle de Cactus Compute. Se distribuye como un adaptador LoRA continuado mediante entrenamiento adicional multilingue sobre FLEURS, conservando el vocabulario coreano, las etiquetas de idioma y los pesos LoRA del modelo fuente. Cubre ocho idiomas: ingles, aleman, frances, espanol, italiano, neerlandes, polaco y coreano.

El modelo no es un checkpoint estandar de Transformers, sino un artefacto nativo de Cactus (`whistle.cact`) que requiere el motor de inferencia de Cactus para su ejecucion. Su relevancia es limitada y de caracter experimental: el propio autor advierte de que no se ha demostrado una mejora en los ocho idiomas y de que algunos pueden regresar respecto al modelo fuente. El interes principal reside en su valor como ejemplo de continuacion de adaptadores LoRA con entrenamiento cuantizado W4/A8 sobre CPU y de evaluacion multilingue con FLEURS.

El modelo tiene 59 descargas y 0 likes en el momento de redactar esta ficha, con un tamano de repositorio de 0,0 GB y actualizacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whistle de Cactus Compute (arquitectura original no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento con cuantizacion W4/A8 (quantization-aware training); cuantizaciones de inferencia adicionales no disponibles |
| Idiomas soportados | en, de, fr, es, it, nl, pl, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto nativo de Cactus (`whistle.cact`); no es un checkpoint de Transformers AutoModel |

## Arquitectura y entrenamiento

Fleet-1 continua el adaptador LoRA de Sky-Kim/whistle-finetuned-ko, que hereda la arquitectura y los pesos preentrenados de Whistle (Cactus Compute, Mroz et al., 2026). La informacion disponible no detalla el tipo de arquitectura interna (transformer, convolucional o hibrida), el numero de parametros ni la longitud de contexto del modelo. El modelo conserva el vocabulario coreano, las etiquetas de idioma y los pesos LoRA del modelo fuente.

El entrenamiento adicional utiliza 400 clips por idioma de FLEURS train y 50 por idioma de validacion, manteniendo separados los splits originales y excluyendo transcripciones normalizadas repetidas dentro de cada idioma. Se seleccionan las primeras filas unicas elegibles en orden de dataset, con el orden de epocas barajado con semilla 42. El adaptador existente se continua con un optimizador AdamW nuevo, tasa de aprendizaje 2e-05, batch 1, dos epocas, gradient clipping 1 y esquema warmup/cosine, con cuantizacion W4/A8 durante el entrenamiento en CPU. La mejor epoca se selecciona por perdida de validacion macro-promediada (epoca 2), no por puntuaciones de test. La revision del modelo fuente es `b8a4f3188a828a0e87e2713b2d3e83d71d893068` y la del codigo de entrenamiento `ee2ffc67fe0f9537d4928e158440c7d228a63100`.

## Capacidades

- Reconocimiento automatico del habla multilingue en ocho idiomas (en, de, fr, es, it, nl, pl, ko).
- Deteccion automatica del idioma durante la evaluacion.
- Transcripcion de audio en formato WAV mono a 16 kHz.
- Conservacion del vocabulario coreano y las etiquetas de idioma del modelo fuente.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio mas alla de la transcripcion.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de notas de voz en espanol: el modelo obtiene un WER de 11,93% en FLEURS Spanish (es_419), el mejor resultado de los ocho idiomas evaluados, por lo que es adecuado para transcribir clips cortos en espanol en aplicaciones de mensajeria o dictado.
- Subtitulado de clips cortos en ingles y aleman: con WER de 14,39% y 22,18% respectivamente en clips de hasta 12 segundos, puede integrarse en pipelines de generacion de subtitulos para videos breves.
- Prototipado de asistentes de voz multilingues: la deteccion automatica de idioma y el soporte de ocho lenguas permiten construir demos de transcripcion sin seleccionar manualmente el idioma.
- Evaluacion comparativa de adaptadores LoRA en ASR: el modelo sirve como referencia reproducible para investigar el efecto de continuar adaptadores con entrenamiento cuantizado W4/A8 sobre CPU.
- Procesamiento de audio en dispositivos con recursos limitados: al distribuirse como artefacto Cactus y entrenarse con cuantizacion W4/A8, encaja en escenarios de inferencia local con el motor de Cactus.
- Filtrado y busqueda de contenido hablado: la transcripcion de grabaciones cortas permite indexar y buscar por texto en archivos de audio de hasta 12 segundos.
- Investigacion sobre regresion multilingue: el par de modelos fuente y derivado permite estudiar como el entrenamiento adicional afecta de forma desigual a distintos idiomas (por ejemplo, la caida en coreano).

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index de la model card. Corresponden a 100 clips cortos de test de FLEURS por idioma, filtrados a un maximo de 12 segundos y 158 tokens de texto; no son puntuaciones completas del benchmark y no establecen significancia estadistica. La evaluacion usa deteccion automatica de idioma y el mismo motor nativo de Cactus para ambos modelos. Menor es mejor.

| Idioma | Metrica | Modelo fuente | Fleet-1 |
|---|---|---:|---:|
| en | WER | 14,87% | 14,39% |
| de | WER | 22,71% | 22,18% |
| fr | WER | 25,73% | 25,18% |
| es | WER | 11,83% | 11,93% |
| it | WER | 16,60% | 16,32% |
| nl | WER | 29,39% | 29,53% |
| pl | WER | 43,68% | 43,13% |
| ko | CER | 33,68% | 52,35% |

Fleet-1 mejora ligeramente en en, de, fr, it y pl, empeora levemente en es y nl, y muestra un deterioro notable en coreano (CER de 33,68% a 52,35%). El autor advierte explicitamente de que no se ha demostrado mejora en los ocho idiomas y de que algunos pueden regresar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el numero de parametros no se detalla en la informacion proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el entrenamiento se realizo en CPU con cuantizacion W4/A8.
- Opciones de despliegue: motor nativo de Cactus mediante el paquete `cactus` de Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers AutoModel.
- Latencia y throughput estimados: no disponibles.
- Requisito de entrada: audio WAV mono a 16 kHz y la revision de Cactus registrada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fleet-1 | no disponible | no disponible | WER 11,93%-43,13% segun idioma; CER 52,35% en coreano (FLEURS, 100 clips) | Apache 2.0 | Hugging Face, formato Cactus |
| Sky-Kim/whistle-finetuned-ko | no disponible | no disponible | WER 11,83%-43,68%; CER 33,68% en coreano (FLEURS, 100 clips) | no disponible | Hugging Face, formato Cactus |
| Whistle (Cactus Compute) | no disponible | no disponible | no disponible | no disponible | Cactus Compute |

No se dispone de datos de parametros, contexto ni benchmarks de otros modelos ASR multilingues en la informacion proporcionada, por lo que no se incluyen comparaciones adicionales.

## Limitaciones y advertencias

- El autor advierte de que no se ha demostrado mejora en los ocho idiomas y de que algunos pueden regresar; el coreano muestra un deterioro claro (CER de 33,68% a 52,35%).
- Los resultados provienen de 100 clips cortos por idioma (maximo 12 segundos y 158 tokens), no de benchmarks completos, y no establecen significancia estadistica ni precision en grabaciones largas, ruidosas o conversacionales.
- El modelo fuente fue evaluado previamente en FLEURS y entrenado con algunos clips de entrenamiento de FLEURS; la exposicion previa del modelo original de Cactus no se conoce por completo.
- La seleccion de la mejor epoca se baso en perdida de validacion, no en puntuaciones de test, pero no hay garantia de mejora sobre el modelo fuente.
- El modelo no es un checkpoint de Transformers AutoModel; requiere el motor de Cactus y la revision concreta registrada por el autor.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo LICENSE original y consultar UPSTREAM_MODEL_CARD.md para atribucion y citacion.
- No se documentan sesgos conocidos especificos ni tasas de alucinacion; en ASR, los errores de transcripcion en idiomas con WER alto (polaco 43,13%, neerlandes 29,53%) limitan su uso en produccion.
- El modelo tiene un uso muy bajo (59 descargas, 0 likes) y caracter experimental, sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Fleet-1
- Modelo base: https://huggingface.co/Sky-Kim/whistle-finetuned-ko
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper FLEURS: https://arxiv.org/abs/2205.12446
- Dataset Zeroth-Korean: https://www.openslr.org/40/
- Coleccion Speech recognition: https://huggingface.co/collections/Lucasgitguy-co/speech-recognition-6aef2dcbe0ea208136b0ddc9
- Informe tecnico (relativo al repositorio): docs/paper.md, docs/paper.pdf, docs/citation.bib, docs/MODEL_INDEX.md
- Referencia a Whistle: Mroz et al., 2026, Cactus Compute (citado en la model card)
