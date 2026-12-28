# mradermacher/Hemmingway-1-Unlocked-bf16-i1-GGUF

## Resumen

Hemmingway-1-Unlocked es un modelo de generacion de texto orientado a escritura creativa, roleplay y conversacion sin filtros de censura, distribuido por el usuario mradermacher como cuantizacion GGUF del modelo base prithivMLmods/Hemmingway-1-Unlocked-bf16. El modelo original es un merge basado en la familia Qwen 3.8, segun las etiquetas de la model card, y ha sido sometido a tecnicas de abliteration y "unlocking" para eliminar los rechazos de contenido. El repositorio ofrece cuantizaciones con imatrix (denominadas i1) en un rango muy amplio de precisiones, desde IQ1_S hasta Q6_K.

Con 27.320.697.856 parametros en los metadatos del Hub (aproximadamente 27,3 mil millones), es un modelo denso de gran tamano que requiere hardware serio para inferencia en precision completa, pero que puede ejecutarse en GPU de consumo mediante cuantizaciones de 4 bits. Su relevancia actual radica en la demanda de modelos de escritura creativa y roleplay sin restricciones, un nicho activo en la comunidad open source, ademas de su soporte de multi-token prediction (MTP) heredado de la arquitectura base.

El repositorio completo ocupa 311,1 GB, lo que refleja la gran cantidad de variantes GGUF incluidas. La licencia es CC BY-NC 4.0, por lo que se restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen 3.8 (con soporte de multi-token prediction, segun etiquetas); detalles de capas y atencion no disponibles |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base esta en bf16 |

## Arquitectura y entrenamiento

El modelo base es un merge de modelos de la familia Qwen 3.8, segun las etiquetas `qwen3.8`, `merge` y `mtp` de la model card. Incorpora soporte de multi-token prediction (MTP) y ha sido procesado con mtp-repacking. La model card no detalla el numero de capas, dimensiones de atencion, configuracion de RoPE ni el tipo de atencion exacto (GQA, etc.).

El modelo ha sido modificado con tecnicas de abliteration y "decensoring" para eliminar mecanismos de rechazo en la generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco hay datos sobre la intervencion de abliteration: que capas se modificaron ni en que direccion. Las cuantizaciones de mradermacher emplean calibracion con imatrix generada especificamente para este modelo.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa, ficcion, narrativa y roleplay.
- Conversacion multi-turno con modo chat (etiqueta `conversational`).
- Contenido sin censura: el modelo no aplica mecanismos de rechazo y puede generar respuestas en temas que otros modelos alineados rechazan.
- Soporte de multi-token prediction (MTP), que en principio puede acelerar la generacion mediante decodificacion especulativa.
- Compatible con text-generation-inference y endpoints compatibles.
- No se ha documentado soporte de tool calling, function calling, vision, audio ni razonamiento matematico.

## Casos de uso

- Escritura creativa y narrativa: el modelo genera prosa, dialogos y continuaciones creativas; es adecuado para autores que necesitan un asistente de escritura sin restricciones de contenido.
- Roleplay y chatbots de personaje: su etiqueta `roleplay` y la ausencia de censura lo hacen apto para sistemas de personajes conversacionales en entornos de entretenimiento.
- Generacion de ficcion interactiva: integrable en motores de texto donde el usuario dirige la historia y el modelo actua como narrador.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para evaluar los efectos de la abliteration y comparar tasas de rechazo frente a modelos alineados.
- Generacion de contenido de mundo alternativo (`altworld`): util para prototipos de juegos de rol o simulaciones narrativas.
- Fine-tuning experimental de modelado de estilo o escritura: el modelo base en bf16 puede usarse como punto de partida para adaptaciones LoRA en tareas de redaccion creativa.
- No es adecuado para aplicaciones que requieren filtros de seguridad, como atencion al cliente o generacion de codigo para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - IQ1_S (~7,9 GB) a IQ2_M (~10,7 GB): viable en GPU de 12 GB, aunque con perdida notable de calidad.
  - IQ3_S (~12,9 GB) a Q3_K_L (~15,1 GB): requiere 16 GB de VRAM o descarga parcial a RAM.
  - IQ4_XS (~15,7 GB) y Q4_K_S (~16,0 GB): punto optimo entre tamano y calidad; cabe en GPU de 16-24 GB.
  - Q4_K_M (~17,1 GB): recomendado por el autor, cabe con comodidad en GPU de 24 GB.
  - Q5_K_M (~19,8 GB) y Q6_K (~22,6 GB): requieren 24 GB o mas de VRAM para contexto corto.
- GPU recomendadas para las cuantizaciones de 4 bits en precision completa: RTX 3090, RTX 4090, RTX A6000. Para Q6_K o contexto largo: A100 40/80 GB o H100.
- Cabe en GPU de consumo (series RTX 3000/4000 de 16-24 GB) usando cuantizaciones Q4 y menores; las GPU de 12 GB solo admiten IQ1-IQ2 con calidad reducida o descarga de capas.
- Opciones de despliegue: llama.cpp y sus servidores (llama-server), Ollama (si se publica el manifiesto correspondiente), text-generation-inference (mencionado en la model card) y otros runtimes GGUF. El modelo base en bf16 requiere runtimes de transformers con soporte de la arquitectura Qwen 3.8.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hemmingway-1-Unlocked (este) | ~27,3 B | No disponible | CC BY-NC 4.0 | GGUF y bf16 en Hugging Face |
| Qwen 3.8 base (familia) | No disponible | No disponible | No disponible | Hugging Face |
| Modelos abliterados de la familia Llama o Mistral | No disponible | No disponible | Varía por modelo | Comunidad GGUF |

No se dispone de modelos comparables concretos con datos verificables dentro de la informacion proporcionada. Las etiquetas indican como referencia la familia Qwen 3.8, pero no se aportan especificaciones de esos modelos para comparar rigorosamente.

## Limitaciones y advertencias

- La licencia CC BY-NC 4.0 prohibe el uso comercial; cualquier integracion en producto o servicio con animo de lucro queda fuera de los terminos.
- La abliteration y el proceso de "unlocking" pueden degradar capacidades generales del modelo (razonamiento, seguimiento de instrucciones) a cambio de eliminar rechazos; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo alto de alucinacion: al no existir benchmarks ni evaluaciones del merge, el comportamiento factual no esta verificado.
- Soporte de idiomas limitado al ingles segun la model card; no hay garantias en castellano u otros idiomas.
- La longitud de contexto no esta documentada; no es posible planificar uso con ventanas largas sin probar el modelo.
- El contenido generado puede ser inapropiado o sensible; es responsabilidad del operador aplicar filtros aguas abajo si el despliegue lo requiere.
- Las cuantizaciones de muy baja precision (IQ1-IQ2) tienen perdida de calidad reconocida por el propio autor ("for the desperate"), util solo en entornos con memoria muy limitada.
- El tamano del repo (311,1 GB) implica un coste significativo de almacenamiento y transferencia si se descarga completo; conviene seleccionar una sola cuantizacion.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/mradermacher/Hemmingway-1-Unlocked-bf16-i1-GGUF
- Modelo base en bf16: https://huggingface.co/prithivMLmods/Hemmingway-1-Unlocked-bf16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Hemmingway-1-Unlocked-bf16-GGUF
- Pagina de vista general y descargas del autor: https://hf.tst.eu/model#Hemmingway-1-Unlocked-bf16-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
