# isaiah-stamour/isaiah-mawai

## Resumen

Isaiah-mawai es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario isaiah-stamour en Hugging Face bajo licencia Apache 2.0. El modelo se distribuye para generacion de texto y esta etiquetado para su uso con text-generation-inference. El entrenamiento se ha realizado sobre el dataset omarxadel/MaWPS-ar, un corpus de problemas matematicos, aunque la model card declara unicamente el ingles como idioma soportado.

La informacion disponible es muy limitada: no se documentan parametros, longitud de contexto, arquitectura interna ni proceso de entrenamiento mas alla de la referencia al modelo base. El identificador del modelo base (Qwen/Qwen4-35B-A3B) sugiere, por la convencion de nomenclatura de Qwen, una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token, pero este dato no esta confirmado en la informacion proporcionada.

El modelo no registra descargas ni likes en el momento de la consulta y no incluye resultados de benchmarks publicados. La model card incluye una referencia a `new_version: openbmb/MiniCPM5-15B-A2.5B`, lo que apunta a una posible sustitucion o iteracion posterior del autor, sin mas contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen4-35B-A3B; presumiblemente MoE, sin confirmar) |
| Parametros totales | no disponible (el identificador del base sugiere ~35B, sin confirmar) |
| Parametros activos | no disponible (el identificador del base sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo en la model card. El unico dato estructural es la referencia al modelo base Qwen/Qwen4-35B-A3B, del que este modelo es un finetune. Por la nomenclatura del base, cabria esperar una arquitectura de mezcla de expertos con decodificacion autoregresiva, pero no se confirma en la informacion disponible.

Respecto al entrenamiento, la model card declara el dataset omarxadel/MaWPS-ar y las metricas wiki_split y weiqis/pajm, sin detallar el numero de tokens, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, segun la etiqueta de idioma declarada.
- Ajuste orientado a problemas matematicos, a partir del dataset MaWPS-ar referenciado en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`, a pesar de que el dataset de entrenamiento tiene sufijo `-ar` (arabe), lo que genera ambiguedad no resuelta.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos escolares: el modelo se ha ajustado sobre MaWPS-ar, un corpus de problemas aritmeticos con enunciado en lenguaje natural, por lo que su uso principal esperado es la generacion de soluciones paso a paso en ingles.
- Generacion de explicaciones didacticas de matematicas: puede emplearse para producir razonamientos intermedios en tutoria automatizada, aunque sin benchmarks publicados no es posible validar su precision.
- Prototipado de pipelines de text-generation-inference: al estar etiquetado para TGI, sirve para probar despliegues de inferencia con el stack de Hugging Face en entornos de experimentacion.
- Experimentacion academica sobre finetuning de modelos Qwen: util como punto de partida para estudiar el efecto de ajustar un modelo base grande sobre un corpus matematico pequeno.
- Evaluacion comparativa de finetunes comunitarios: puede incluirse en suites internas de evaluacion para contrastar con otros ajustes del mismo base.
- Base para nuevos ajustes: al ser Apache 2.0, puede reutilizarse como punto de partida para finetunes adicionales en dominios matematicos o cientificos.
- Generacion de enunciados de problemas matematicos: posible uso en la creacion de ejercicios sinteticos, condicionado a la calidad real del modelo, no verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona las metricas `wiki_split` y `weiqis/pajm` como etiquetas, pero no incluye valores numericos asociados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Si se confirma un tamano de ~35B parametros totales con ~3B activos, la inferencia en precision completa requeriria del orden de 70 GB de VRAM; con cuantizacion de 4 bits, del orden de 18-20 GB. Estos calculos son estimaciones basadas en la nomenclatura del base y no en datos confirmados.
- GPU recomendadas: no disponible en la informacion proporcionada. Para un modelo de ese tamano, serian necesarias A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: no confirmado. Si el modelo es MoE con pocos parametros activos, una RTX 4090 de 24 GB podria alojarlo con cuantizacion agresiva, pero no hay datos que lo verifiquen.
- Opciones de despliegue: text-generation-inference (TGI), segun la etiqueta del repositorio. Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| isaiah-stamour/isaiah-mawai | no disponible (~35B totales segun base) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (segun nomenclatura) | no disponible | no disponible en la informacion | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (referenciado como `new_version`) | ~15B totales / ~2.5B activos (segun nomenclatura) | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa entre estos modelos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar la calidad del ajuste ni compararlo objetivamente con alternativas.
- Model card practicamente vacia: no se documentan datos de entrenamiento, hiperparametros, tokens vistos ni proceso de alineacion.
- Ambiguedad de idioma: la etiqueta declara solo ingles, pero el dataset de entrenamiento (MaWPS-ar) tiene sufijo arabe; el comportamiento multilingue real es desconocido.
- Riesgo de alucinacion: al ser un finetune sobre un corpus matematico pequeno y sin evaluacion publicada, la fiabilidad en razonamiento matematico no esta verificada.
- Sesgos conocidos: no documentados por el autor; se heredarian los del modelo base, igualmente no documentados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B, que no se detalla en la informacion proporcionada.
- Sin traccion en la comunidad: 0 descargas y 0 likes, lo que reduce la probabilidad de que los fallos hayan sido detectados y corregidos.
- Referencia a una `new_version` (openbmb/MiniCPM5-15B-A2.5B): sugiere que el propio autor podria considerar este modelo obsoleto o sustituido.
- No se especifica el formato de pesos: la disponibilidad de GGUF u otros formatos para inferencia local es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaiah-stamour/isaiah-mawai
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/omarxadel/MaWPS-ar
- Nueva version referenciada: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
