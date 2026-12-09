# ConnorYU/Qwen3.5-9B-Medical-SFT-3e-compile-ep2

## Resumen

ConnorYU/Qwen3.5-9B-Medical-SFT-3e-compile-ep2 es un ajuste fino (SFT) del modelo base unsloth/Qwen3.5-9B, orientado a tareas del ambito medico. Lo publica el usuario ConnorYU en Hugging Face bajo licencia Apache 2.0. El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text) y anade un entrenamiento supervisado adicional sobre datos medicos, presumiblemente para mejorar la calidad de las respuestas en dominios clinicos.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un finetune de comunidad con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni resultados de evaluacion publicados. La informacion disponible se reduce a metadatos del repositorio, al modelo base declarado y a la mencion de que el entrenamiento se realizo con Unsloth y TRL.

Con 9.653.104.368 parametros reales (segun safetensors) y un repositorio de 19,3 GB, el modelo se situa en la categoria de 9B. No se dispone de datos sobre contexto, composicion del dataset medico, hiperparametros de entrenamiento ni evaluaciones. Cualquier uso en produccion clinica requeriria validacion externa independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; el modelo base admite cuantizaciones habituales (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en (segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de unsloth/Qwen3.5-9B, un checkpoint de la familia Qwen3.5 con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). No se detalla en la informacion disponible la arquitectura interna exacta del base (numero de capas, dimension oculta, mecanismo de atencion, posible atencion lineal o hibrida), por lo que debe consultarse la model card del modelo base para esos datos.

El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre el checkpoint base, realizado con la libreria Unsloth y TRL, segun declara el autor. El nombre del repositorio sugiere una ejecucion de 3 epocas con compilacion (posiblemente torch.compile) y checkpoint ep2. No se especifica el volumen de tokens, la composicion del dataset medico, si hubo RLHF/DPO posterior ni hiperparametros concretos. Tampoco se documenta si el ajuste cubrio la torre de vision o solo el decodificador de texto.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto (image-text-to-text): puede recibir imagenes junto con prompts de texto, segun el pipeline declarado.
- Razonamiento y respuesta a preguntas de dominio medico, presumiblemente reforzado por el SFT (sin evidencia publicada).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; el base Qwen3.5 suele incluir esta capacidad, pero no se verifica en este finetune.
- Capacidades de agente y razonamiento multi-paso: no documentadas en este repositorio.
- Capacidades multilingues: los metadatos declaran solo ingles; no se confirma soporte de castellano.
- Modo thinking: no confirmado; si el base lo incluye mediante etiquetas think, el finetune podria conservarlo, pero no hay evidencia.

## Casos de uso

- Asistencia en triaje clinico no diagnostico: el modelo podria clasificar sintomas descritos en texto y sugerir nivel de urgencia, siempre con supervision humana y validacion externa, dado su ajuste en dominio medico.
- Resumen de informes medicos en ingles: con capacidad de contexto largo (a confirmar en el base), podria condensar notas clinicas o articulos, aunque requiere verificacion de fidelidad por riesgo de alucinacion.
- Extraccion de entidades en textos biomedicos: identificacion de farmacos, dosis y diagnosticos en corpus en ingles, integrable en pipelines de NLP clinico.
- Apoyo a la formacion medica: generacion de explicaciones y preguntas de repaso para estudiantes, con revision por parte de docentes.
- Procesamiento de imagenes medicas acompanadas de texto (por ejemplo, descripcion de hallazgos en radiografias): uso exploratorio, nunca diagnostico, dado que el ajuste SFT no documenta entrenamiento especifico en vision medica.
- Prototipado de asistentes conversacionales sanitarios en ingles: gracias a su tamano de 9B, puede desplegarse en una unica GPU para pruebas internas antes de escalar.
- Investigacion sobre finetuning medico: sirve como referencia reproducible de un SFT con Unsloth sobre Qwen3.5-9B para comparar metodologias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19-20 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 10-11 GB; en 4 bits, alrededor de 6-7 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente en FP16 ajustado o BF16 con batch pequeno.
- GPU de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 (24 GB) en BF16; en 4 bits podria ejecutarse en GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB) con llama.cpp u Ollama, siempre que se generen los GGUF.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), vLLM, llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-Medical-SFT-3e-compile-ep2 | 9,65B | no disponible | Apache 2.0 | Finetune medico de comunidad, sin benchmarks publicados |
| unsloth/Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 (segun herencia) | Checkpoint base sin ajuste medico; referencia directa |
| Qwen3.5 (familia oficial) | varios tamanos | no disponible | Apache 2.0 en variantes abiertas | Modelos oficiales con evaluaciones publicadas |
| Alternativas medicas de 7-9B (por ejemplo, variantes Meditron o BioMistral) | 7-8B | variable | variable (a menudo no comercial) | Suelen publicar benchmarks medicos; este modelo no |

La comparativa es limitada porque no hay datos de rendimiento de este finetune ni contexto documentado. La principal ventaja frente al base es el ajuste en dominio medico; la desventaja, la ausencia total de evaluacion y de adopcion por la comunidad.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evidencia publicada de mejora sobre el modelo base en tareas medicas ni generales.
- Riesgo alto de alucinacion en contexto clinico: un SFT medico sin evaluacion puede producir afirmaciones plausibles pero incorrectas; no apto para decision clinica sin supervision.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que no pueden evaluarse sesgos demograficos, linguisticos ni de otro tipo.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Contexto y arquitectura interna no documentados: dificulta planificar despliegues con requisitos de ventana larga.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; la responsabilidad legal y regulatoria (por ejemplo, MDR en la UE para software medico) recae en el integrador.
- Cero descargas y cero likes: sin validacion comunitaria; el repositorio podria no mantenerse.
- Capacidad multimodal heredada pero no verificada para imagenes medicas: el ajuste SFT podria no haber cubierto la torre de vision.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-Medical-SFT-3e-compile-ep2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
