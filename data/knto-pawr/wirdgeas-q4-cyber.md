# KNTO-PAWR/wirdGEAS-Q4-Cyber

## Resumen

wirdGEAS-Q4-Cyber es un modelo de generacion de texto publicado por el usuario KNTO-PAWR bajo licencia Apache 2.0. Se trata de un derivado afinado (finetune) construido a partir de dos modelos base: ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF y orcarouter/Qwen4-35B-A3B-abliterated-GGUF, ambos variantes del modelo Qwen4-35B-A3B en formato GGUF. El nombre y las etiquetas de la model card (KNTO, 関東機関) apuntan a un proyecto de caracter comunitario y tematico, sin documentacion tecnica publicada.

El modelo hereda del linaje Qwen4-35B-A3B una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, segun la convencion de nomenclatura "35B-A3B". La cuantizacion Q4 del nombre indica que los pesos distribuidos estan comprimidos a 4 bits.

La relevancia de esta ficha es limitada por la escasez de informacion verificable: la model card publica unicamente metadatos de licencia y modelos base, sin detallar datos de entrenamiento, benchmarks ni capacidades. Las descargas y likes son cero en el momento de la consulta, lo que sugiere un modelo recien publicado o de difusion muy restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, inferida del linaje Qwen4-35B-A3B; no confirmada en la model card |
| Parametros totales | 35.000 millones (aprox., segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aprox., segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (cuantizacion de 4 bits); otros tipos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo. Por el identificador del modelo base (Qwen4-35B-A3B) se infiere una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, pero esta deduccion no esta confirmada por la model card del autor.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El modelo deriva de una variante "abliterated" (orcarouter/Qwen4-35B-A3B-abliterated-GGUF), lo que sugiere la eliminacion de mecanismos de rechazo en las respuestas, y de una variante GSQ-RCO (ISTA-DASLab), cuyo significado concreto no se especifica en la informacion proporcionada. La cuantizacion Q4 se aplico sobre los pesos en formato GGUF.

## Capacidades

- Generacion de texto: tarea declarada en el pipeline del modelo (text-generation).
- Razonamiento y codigo: capacidades esperables del linaje Qwen4, pero no documentadas en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta relleno).
- Modo thinking, vision o audio: no disponible.
- Comportamiento sin rechazo: heredado presumiblemente de la variante abliterated del modelo base, aunque no se documenta explicitamente.

## Casos de uso

- Experimentacion con modelos MoE cuantizados en local: el formato GGUF y la cuantizacion Q4 permiten ejecutar un modelo de 35.000 millones de parametros totales en hardware de gama alta de consumo mediante llama.cpp u Ollama, con un coste de memoria reducido frente a los pesos completos.
- Prototipado de generacion de texto en entornos de desarrollo: al ser un modelo de texto con licencia Apache 2.0, puede integrarse en pipelines de pruebas para evaluar la calidad de respuestas antes de adoptar un modelo en produccion.
- Investigacion sobre alineacion y comportamiento: al derivar de una variante abliterated, resulta util para estudiar como afecta la eliminacion de rechazos a la calidad y seguridad de las respuestas en tareas controladas.
- Evaluacion comparativa de finetunes comunitarios: sirve como punto de comparacion frente a otros derivados de Qwen4-35B-A3B para medir el efecto de finetunes especificos sobre el rendimiento base.
- Despliegue en entornos con recursos limitados: la combinacion de MoE con 3.000 millones de parametros activos y cuantizacion Q4 reduce el coste computacional por token frente a modelos densos de tamano similar, lo que lo hace apto para servidores con una sola GPU.
- Generacion de contenido tematico: las etiquetas del proyecto (KNTO, 関東機関) sugieren un uso orientado a contenido de nicho, aunque no se especifica cual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4 y 35.000 millones de parametros totales, se estiman aproximadamente 18-22 GB de memoria para los pesos, mas overhead de contexto KV; la cifra exacta no esta disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, serian necesarias GPU con 24 GB o mas de VRAM (RTX 3090/4090, A100, H100) para una ejecucion comoda.
- GPU de consumo: es probable que quepa en una RTX 4090 (24 GB) con cuantizacion Q4 y contexto moderado, aunque no esta confirmado.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wirdGEAS-Q4-Cyber | 35B totales / 3B activos (aprox.) | no disponible | Apache 2.0 | GGUF Q4 | Finetune comunitario sin benchmarks |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors/GGUF | Modelo original del linaje |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Variante sin rechazos, uno de los modelos base |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Variante GSQ-RCO, uno de los modelos base |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card no detalla arquitectura, datos de entrenamiento ni evaluaciones, lo que impide validar su calidad de forma objetiva.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no puede estimarse la fiabilidad de las respuestas.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset ni sobre procesos de mitigacion de sesgos.
- Comportamiento sin rechazo: la herencia de una variante abliterated implica que el modelo puede producir contenido que otros modelos rechazarian; debe evaluarse antes de cualquier uso en produccion.
- Idiomas no declarados: se desconoce el soporte real multilingue, especialmente para castellano.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que los modelos base no impongan restricciones adicionales.
- Cero descargas y likes: no existe evidencia de uso ni validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-06): conviene tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/KNTO-PAWR/wirdGEAS-Q4-Cyber
- Modelo base 1: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base 2: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
