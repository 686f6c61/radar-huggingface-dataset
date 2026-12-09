# KU-AGI/SIMB

## Resumen

SIMB (Self-Improving Cross-Modal Distillation via a Mixture of Bridges without Forgetting) es un modelo multimodal desarrollado por KU-AGI que combina un experto de vision-lenguaje congelado (Janus-Pro-7B) con un experto de habla (las primeras 30 capas de Qwen2.5-3B operando sobre tokens DualCodec a 12,5 Hz). El modelo resuelve la generacion cruzada entre modalidades: genera imagenes a partir de audio hablado (speech-to-image), convierte imagenes en habla (image-to-speech) y responde preguntas visuales de forma hablada (spoken visual question answering).

La innovacion central reside en los puentes de clave/valor (key/value bridges) especificos de cada ruta que conectan ambos expertos, permitiendo la transferencia entre modalidades sin modificar los pesos del experto de vision-lenguaje, que permanece bit-identico a Janus-Pro-7B. Esto evita el olvido catastrofico que suele acompanar al ajuste fino de modelos multimodales. El modelo suma 11.768.546.435 parametros en bf16, con un tamano de repositorio de 26,2 GB, y se distribuye de forma autocontenida: el codigo de inferencia carga todo desde el propio repositorio sin descargar otros modelos.

La relevancia actual de SIMB radica en su enfoque de destilacion cruzada auto-mejorable sobre arquitecturas congeladas, una alternativa a los modelos multimodales entrenados de extremo a extremo. La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of transformers: experto VL Janus-Pro-7B (congelado) + experto de habla Qwen2.5-3B (30 capas) con puentes key/value por ruta |
| Parametros totales | 11.768.546.435 |
| Parametros activos | no disponible (no es MoE en el sentido clasico; ambos expertos se ejecutan de forma conjunta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; codec en fp32) |
| Idiomas soportados | no disponible |
| Licencia | simb-composite (composicion de DeepSeek License Agreement, Qwen Research License, MIT para DualCodec y MIT para w2v-BERT 2.0) |
| Formato de pesos | safetensors (model-0000*-of-00005.safetensors), config.json, tokenizer.json, codec en fp32 |

## Arquitectura y entrenamiento

SIMB emplea una arquitectura de mezcla de transformers en la que dos expertos operan en paralelo. El experto de vision-lenguaje es Janus-Pro-7B congelado, que aporta el LLM, el codificador SigLIP, el aligner, el decodificador de imagen VQ y las cabezas de embedding y generacion de imagen. El experto de habla se inicializa a partir de las primeras 30 capas de Qwen2.5-3B y procesa tokens DualCodec a 12,5 Hz. La conexion entre ambos se realiza mediante puentes de clave/valor especificos de cada ruta (S2I, I2S y VQA), lo que permite que la informacion fluya entre modalidades sin alterar los pesos del experto VL.

El pipeline de habla incorpora el codec DualCodec (12,5 Hz) y el codificador semantico w2v-BERT 2.0, junto con estadisticas de normalizacion de caracteristicas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El mecanismo de destilacion cruzada auto-mejorable (self-improving cross-modal distillation) es la innovacion tecnica principal: los puentes se entrenan mientras el experto VL permanece intacto, lo que preserva sus capacidades originales y evita el olvido catastrofico.

## Capacidades

- Generacion de imagen condicionada por habla (speech-to-image): produce imagenes a partir de un prompt de audio.
- Generacion de habla condicionada por imagen (image-to-speech): convierte una imagen en una descripcion hablada.
- Respuesta visual a preguntas en modalidad hablada (spoken visual question answering).
- Procesamiento de habla mediante tokens DualCodec a 12,5 Hz y codificacion semantica con w2v-BERT 2.0.
- Generacion de imagen mediante decodificador VQ y cabezas de generacion de Janus-Pro-7B.
- Capacidades heredadas del experto VL Janus-Pro-7B (comprension de imagen y texto), preservadas bit a bit.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Generacion de imagenes a partir de descripciones habladas: un usuario dicta una descripcion y el modelo la convierte en imagen mediante la ruta S2I, util para interfaces de accesibilidad y creacion de contenido por voz.
- Descripcion hablada de imagenes para personas con discapacidad visual: la ruta I2S transforma una imagen en una narracion de audio, aprovechando el codificador SigLIP y el experto de habla.
- Asistentes de preguntas visuales por voz: el modelo responde en audio a preguntas sobre una imagen, adecuado para aplicaciones de asistencia en tiempo real o entornos manos libres.
- Prototipado de interfaces multimodales en investigacion: la arquitectura de puentes key/value permite estudiar la transferencia entre modalidades sin reentrenar el experto VL, lo que facilita experimentos controlados.
- Educacion y demostraciones interactivas: un sistema que recibe audio y devuelve imagenes o viceversa puede emplearse en entornos docentes para explicar conceptos visuales mediante voz.
- Evaluacion de destilacion cruzada sin olvido: investigadores pueden usar SIMB como referencia para comparar tecnicas de conexion entre expertos congelados en tareas de generacion cruzada.
- Generacion de contenido audiovisual asistida: combinar la ruta S2I con la I2S para crear bucles de descripcion y regeneracion de imagenes en pipelines creativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 11,77 mil millones de parametros en bf16, los pesos ocupan aproximadamente 23,5 GB, a lo que se suma el codec en fp32 y las activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, se requeriria al menos una GPU con 24 GB o mas para bf16.
- Cabe en GPU de consumo: no confirmado; una RTX 4090 (24 GB) queda en el limite para bf16 y requeriria cuantizacion, que no esta documentada.
- Opciones de despliegue: el autor proporciona codigo de inferencia propio (`simb`, instalable con `pip install -e .` desde el repositorio de GitHub); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIMB (KU-AGI) | 11,77B | no disponible | habla, texto, imagen | simb-composite | Hugging Face (26 descargas) |
| Janus-Pro-7B (DeepSeek) | 7B | no disponible | texto, imagen | DeepSeek License Agreement | Hugging Face |
| Qwen2.5-3B (Alibaba) | 3B | no disponible | texto | Qwen Research License | Hugging Face |

La comparativa se limita a los modelos base citados en la model card; no se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria con generacion cruzada habla-imagen en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es compuesta (simb-composite) y obliga a cumplir simultaneamente la DeepSeek License Agreement (con restricciones de uso), la Qwen Research License (solo investigacion y evaluacion), y las licencias MIT de DualCodec y w2v-BERT 2.0; el uso comercial esta restringido por la Qwen Research License.
- El experto de habla se inicializa desde Qwen2.5-3B bajo licencia de investigacion, lo que limita el despliegue en produccion comercial.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez.
- No se especifican idiomas soportados ni la longitud de contexto, lo que impide garantizar cobertura multilingue o conversaciones de contexto largo.
- El modelo tiene un numero muy bajo de descargas (26) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.
- No hay benchmarks publicados que permitan verificar la calidad de las rutas S2I, I2S o VQA.
- La fecha de creacion indicada (2026-11-20) es posterior a la fecha actual, lo que constituye una inconsistencia en los metadatos que conviene verificar.
- El repositorio es autocontenido y no descarga otros modelos, pero depende del codigo de inferencia del repositorio de GitHub para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/KU-AGI/SIMB
- Codigo y uso: https://github.com/KU-AGI/SIMB
- Licencia compuesta (NOTICE): https://huggingface.co/KU-AGI/SIMB/blob/main/NOTICE
- Modelo base Janus-Pro-7B: https://huggingface.co/deepseek-ai/Janus-Pro-7B
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Codec DualCodec: https://huggingface.co/amphion/dualcodec
- Codificador w2v-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
