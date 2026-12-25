# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5 es una cuantización EXL3 de 2,5 bits por peso (build H5) del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por Honkware con la herramienta pack-llama. El resultado es un checkpoint de 12,9 GB (8,1 GiB de VRAM en inferencia) que conserva la pipeline image-text-to-text del modelo original, es decir, entrada combinada de imagen y texto con salida de texto conversacional.

La relevancia de esta ficha está en el compromiso entre tamaño y fidelidad: el autor publica métricas de divergencia (KL y perplejidad) frente a la referencia BF16, de modo que se puede evaluar objetivamente el coste de comprimir un modelo de 30B a 2,5 bpw. Con 6,43 mil millones de parámetros reportados en los metadatos del Hub para el archivo cuantizado, el checkpoint está pensado para ejecutarse en GPU de consumo con ExLlamaV3, no para entrenamiento ni para fine-tuning.

El modelo base se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y esta cuantización hereda esa misma licencia. La información pública disponible sobre arquitectura interna, datos de entrenamiento, idiomas y benchmarks del modelo base es muy limitada, por lo que varias filas de la ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; familia muse_glimmer) |
| Parametros totales | 30B nominales en el modelo base; 6.429.886.848 parámetros en los pesos del checkpoint cuantizado según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,5 bits por peso (build H5); el autor publica variantes de 2,5, 3,0, 3,5 y 4,0 bpw en builds H5 y H6, y variantes Standard y Self-Calibrated (SC/P) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con cuantización EXL3 (librería exllamav3); requiere ExLlamaV3 para cargar |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound: no se detalla si es un transformer denso, un MoE, un híbrido con capas de atención lineal ni cómo se integra el codificador visual. La pipeline declarada es image-text-to-text, lo que implica un componente de visión acoplado a un decodificador de lenguaje, pero la model card de esta cuantización no describe esa integración.

Lo que sí está documentado es el proceso de cuantización. Honkware aplica pack-llama con calibración general, asignación de precisión sensible a la sensibilidad de cada capa y YAQA bilateral completa ("full 2-sided YAQA"). Se ofrecen dos familias de builds: Standard, optimizada para minimizar la deriva general medida en wiki2, y Self-Calibrated (SC/P), con mezcla 85/15 de self-gen y asignación por probe, orientada a minimizar la deriva en dominio de chat. Las métricas se midieron con qbench frente a la referencia BF16, con wiki2 sin plantilla (32x2048, PPL de referencia 6,51) y una traza self-gen en BF16 (PPL de referencia 1,61). No se indica si el modelo base recibió RLHF, DPO u otro tipo de ajuste por preferencias.

## Capacidades

- Generación de texto conversacional en modalidad image-text-to-text: acepta imágenes junto con texto y produce respuestas de texto.
- Procesamiento de imágenes en contexto de diálogo (pipeline image-text-to-text declarada en el Hub).
- Generación de texto general y continuaciones de contexto largo, sujeto a la ventana del modelo base (no disponible).
- Razonamiento y matemáticas: no hay evidencia publicada en la información disponible.
- Generación de código: no hay evidencia publicada en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el Hub no lista idiomas).
- Modo de razonamiento con etiquetas think: no disponible.
- Audio: no disponible.

## Casos de uso

- Asistente visual conversacional en local: el checkpoint ocupa 8,1 GiB de VRAM, por lo que puede servirse en una GPU de consumo para responder preguntas sobre capturas, diagramas o fotografías dentro de una conversación multi-turno, sin depender de API externa.
- Descripción y etiquetado de imágenes en lotes: la modalidad image-text-to-text permite generar descripciones o metadatos textuales de un corpus de imágenes en un pipeline offline, con el coste de una única GPU de gama media-alta.
- Extracción de información de documentos escaneados: combinando imagen y pregunta en texto, el modelo puede responder consultas sobre facturas, formularios o recibos; conviene validar la fidelidad porque no hay benchmarks publicados de OCR.
- Prototipado de aplicaciones de visión en estaciones de trabajo con VRAM limitada: al caber en 8,1 GiB, es adecuado para desarrolladores que quieren evaluar un modelo de 30B multimodal en una RTX 4080/4090 antes de decidir si migran a un build de 4,0 bpw o al modelo BF16.
- Evaluación comparativa de cuantizaciones: las métricas KL y PPL publicadas por el autor permiten usar este build como punto de partida en estudios sobre el impacto de la cuantización extrema en tareas multimodales, comparándolo con las variantes de 3,0 y 4,0 bpw del mismo repositorio.
- Servicio de chat con imagen en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base y de esta cuantización facilita su integración en productos comerciales, siempre que se respeten las obligaciones de atribución.
- Inferencia de baja latencia en una sola GPU mediante ExLlamaV3: el formato EXL3 está diseñado para decodificación rápida en GPUs NVIDIA, lo que lo hace apto para demos interactivas y pruebas de concepto con respuesta en tiempo real.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuación las cifras del build analizado y de las variantes más cercanas del mismo autor.

| Build | Huella | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|---|
| 2,5 bpw H5 Standard (este) | 12,9 GB / 8,1 GiB | 0,0778 | 6,87 (+5,40 %) | 0,1449 | 1,85 (+14,81 %) |
| 3,0 bpw H5 Standard | 14,5 GB / 9,6 GiB | 0,0408 | 6,68 (+2,49 %) | 0,0646 | 1,70 (+5,67 %) |
| 4,0 bpw H6 Standard | 17,8 GB / 12,7 GiB | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |
| 2,5 bpw H6 SC/P | 13,0 GB / 8,3 GiB | 0,1214 | 7,17 (+9,99 %) | 0,0971 | 1,78 (+10,06 %) |
| 3,0 bpw H6 SC/P | 14,6 GB / 9,7 GiB | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| 3,5 bpw H6 SC/P | 16,2 GB / 11,2 GiB | 0,0275 | 6,63 (+1,80 %) | 0,0245 | 1,65 (+2,14 %) |
| 4,0 bpw H6 SC/P | 17,8 GB / 12,7 GiB | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |
| 4,0 bpw H5 SC/P | 17,6 GB / 12,5 GiB | 0,0158 | 6,58 (+1,04 %) | 0,0118 | 1,63 (+1,12 %) |

Referencias BF16: PPL wiki2 de 6,51 y PPL self-gen de 1,61. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,1 GiB según el propio autor para el build de 2,5 bpw H5, más el espacio de caché KV, que depende de la longitud de contexto (no disponible) y del tamaño del lote.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 10-12 GB de VRAM para dejar margen a la caché KV; tarjetas de 24 GB (RTX 3090, RTX 4090, RTX 5090) permiten contexto y lotes mayores. En centros de datos, A100, H100 y L40S son adecuadas, aunque el modelo queda muy por debajo de su capacidad.
- Cabe en GPU de consumo: sí, en RTX 4080 de 16 GB, RTX 4090 de 24 GB y, con margen ajustado, en tarjetas de 12 GB si se limita el contexto.
- Opciones de despliegue: ExLlamaV3 (librería declarada, obligatoria para este formato EXL3); no es compatible con llama.cpp, Ollama ni vLLM en su formato actual, ya que estos no cargan pesos EXL3.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5 (este) | 30B nominales (6,43B en el checkpoint cuantizado) | no disponible | KL wiki2 0,0778; PPL wiki2 6,87 | apache-2.0 | Hugging Face, formato EXL3 |
| Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5 | 30B nominales | no disponible | KL wiki2 0,0408; PPL wiki2 6,68 | apache-2.0 | Hugging Face, formato EXL3 |
| Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw | 30B nominales | no disponible | KL wiki2 0,0096; PPL wiki2 6,55 | apache-2.0 | Hugging Face, formato EXL3 |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (BF16) | 30B nominales | no disponible | PPL wiki2 6,51 (referencia) | apache-2.0 | Hugging Face, safetensors BF16 |

No se dispone de datos de modelos de otros autores para comparar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,5 bpw introduce una degradación medible: +5,40 % de perplejidad en wiki2 y +14,81 % en self-gen frente a BF16, con KL de 0,0778 y 0,1449 respectivamente. En tareas sensibles a la fidelidad conviene usar 3,0 bpw o superior.
- El build Standard está optimizado para wiki2; si el uso principal es chat, la variante SC/P de 2,5 bpw reduce la deriva en self-gen (KL 0,0971 frente a 0,1449) a costa de empeorar la general (KL 0,1214).
- No hay benchmarks de tareas publicados para el modelo base ni para la cuantización, por lo que no se puede garantizar su rendimiento en código, matemáticas, razonamiento o visión aplicada.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos multimodales cuantizados agresivamente es habitual que aumenten los errores de percepción visual.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el Hub no declara la lista de idiomas.
- Longitud de contexto: no disponible, lo que impide dimensionar la caché KV y planificar cargas de trabajo de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con obligaciones de atribución y aviso de cambios; no se han documentado restricciones adicionales del modelo base.
- Caveat de producción: el formato EXL3 solo se carga con ExLlamaV3, lo que limita las opciones de servido y obliga a mantener esa dependencia; además, el modelo base está marcado como "Unbound", etiqueta cuyo significado no se explica en la información disponible.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, y las fechas de creación y actualización (diciembre de 2026) son posteriores a la fecha habitual de referencia, lo que conviene verificar antes de confiar en la trazabilidad del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Variante 3,0 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5
- Variante 4,0 bpw H6: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Variante 2,5 bpw SC/P: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Variante 3,0 bpw SC/P: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw
- Variante 3,5 bpw SC/P: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw
- Variante 4,0 bpw SC/P: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Variante 4,0 bpw H5 SC/P: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
- Colección de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
