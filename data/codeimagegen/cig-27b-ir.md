# CodeImageGen/CIG-27B-IR

## Resumen

CIG-27B-IR (publicado en la model card como Pictor-27B-ablation-IR) es un modelo derivado de Qwen3.8-27B, desarrollado por el grupo CodeImageGen, que aborda la generacion de imagenes desde una perspectiva poco habitual: en lugar de producir pixeles directamente, el modelo escribe un programa JavaScript que, al renderizarse en un navegador headless (Chrome sin interfaz), da lugar a la imagen final. El modelo no es la version principal del proyecto, sino una ablacion de comparacion dentro del articulo "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards" (arXiv:2612.02434), que estudia distintas funciones de recompensa para el ajuste con GRPO.

La relevancia de esta ficha radica en que documenta una de las variantes experimentales del trabajo: el modelo parte de Qwen3.8-27B, se somete a un ajuste supervisado (SFT) y despues a GRPO con una recompensa basada unicamente en la imagen renderizada (IR, image reward), es decir, el juez evalua solo el resultado visual y no el codigo intermedio. El checkpoint publicado corresponde al paso 250 de GRPO, con pesos fusionados en fp16.

Con 26.895.998.464 parametros (unos 26,9 mil millones) y un repositorio de 54,7 GB, el modelo se distribuye en formato safetensors y bajo licencia Apache-2.0, heredada del modelo base. Incluye ademas una cabeza MTP opcional para decodificacion especulativa. Su interes practico es doble: como referencia para reproducir experimentos de generacion de imagen basada en codigo y como ejemplo de aplicacion de RL con recompensas visuales sobre un LLM de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, tag qwen3_5_text); generacion de codigo JavaScript que se renderiza en Chrome headless |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en fp16 con pesos fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` opcional para decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8-27B, un transformer de aproximadamente 27 mil millones de parametros. El pipeline de entrenamiento consta de dos fases: primero un ajuste supervisado (SFT) sobre el dataset Pictor-SFT-35k, y despues un ajuste con GRPO (Group Relative Policy Optimization) hasta el paso 250. La particularidad de esta ablacion es la funcion de recompensa: la recompensa IR (image reward) evalua unicamente la imagen renderizada, sin considerar la calidad o estructura del codigo JavaScript generado. Esto contrasta con otras variantes del proyecto (PR, avgR) que incorporan senales adicionales sobre el programa.

La tarea del modelo es, por tanto, la generacion de codigo: dado un prompt de texto, produce un programa JavaScript que, ejecutado en un navegador headless, dibuja la imagen solicitada. El checkpoint se publica en fp16 con los pesos ya fusionados, e incluye una cabeza MTP (multi-token prediction) opcional que habilita decodificacion especulativa para acelerar la inferencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de GRPO.

## Capacidades

- Generacion de codigo JavaScript a partir de descripciones textuales, orientado a la creacion de imagenes mediante renderizado en navegador.
- Generacion de imagenes indirecta: el resultado visual es el programa renderizado en Chrome headless, no una salida de pixeles directa.
- Conversacion multiturno (tag conversational en el repositorio).
- Decodificacion especulativa opcional mediante la cabeza MTP incluida.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Razonamiento y generacion de texto general, heredados del modelo base Qwen3.8-27B (no verificado en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de ilustraciones programaticas: el modelo escribe JavaScript que dibuja la escena descrita; util para producir graficos vectoriales o basados en canvas reproducibles y editables, ya que la salida es codigo y no una imagen opaca.
- Prototipado rapido de visualizaciones: a partir de una descripcion textual se obtiene un programa renderizable en navegador, adecuado para generar diagramas o esquemas en entornos web.
- Investigacion en recompensas visuales: sirve como linea base de ablacion (recompensa IR) para comparar con otras variantes del paper y estudiar el efecto de la senal de recompensa en el ajuste con GRPO.
- Reproduccion de experimentos: al estar publicado el checkpoint en el paso 250 de GRPO, permite reproducir y auditar los resultados reportados en el articulo.
- Generacion de assets para pruebas de UI: el codigo JavaScript resultante puede integrarse en pipelines de pruebas para generar imagenes de referencia de forma determinista.
- Evaluacion comparativa de modelos de imagen basada en codigo: util para medir el rendimiento en GenEval2 frente a Pictor-27B y sus otras ablaciones.
- Aceleracion de inferencia con MTP: la cabeza opcional permite experimentar con decodificacion especulativa en despliegues de produccion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de GenEval2 para esta variante:

| Benchmark | Metrica | Resultado |
|---|---|---|
| GenEval2 | GM | 45,8 |
| GenEval2 | AM | 75,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con los modelos hermanos (Pictor-27B, Pictor-27B-ablation-PR, Pictor-27B-ablation-avgR, Pictor-27B-SFT).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 54 GB solo para los pesos (26,9 mil millones de parametros x 2 bytes), mas memoria para el contexto y el renderizador.
- No cabe en GPU de consumo en fp16; requiere GPU de clase profesional o数据中心. En cuantizaciones de 8 bits o 4 bits (no publicadas oficialmente para este checkpoint) el requisito bajaria aproximadamente a 27 GB y 14 GB respectivamente, pero dichas cuantizaciones no estan disponibles en el repositorio.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. Una RTX 4090 (24 GB) no es suficiente en fp16.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible. El renderizado requiere ademas Chrome headless y el entorno del repositorio de GitHub (aun no publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GenEval2 (GM / AM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIG-27B-IR (esta ficha) | ~26,9 mil M | no disponible | 45,8 / 75,0 | Apache-2.0 | Hugging Face |
| Pictor-27B | ~27 mil M (base Qwen3.8-27B) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-PR | ~27 mil M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-avgR | ~27 mil M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Pictor-9B | ~9 mil M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda pendiente.

## Limitaciones y advertencias

- Es un modelo de ablacion, no la version principal del proyecto; el autor recomienda usar Pictor-27B para uso general.
- La generacion de imagen depende de un renderizador externo (Chrome headless) y de un entorno de ejecucion cuyo repositorio de GitHub aun no esta publicado, lo que limita la reproducibilidad inmediata.
- La recompensa IR evalua solo la imagen renderizada; puede descuidar la calidad, legibilidad o seguridad del codigo JavaScript generado.
- Riesgo de alucinacion en el codigo generado: programas que no renderizan correctamente o que producen resultados distintos a lo solicitado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3.8-27B.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una version modificada de Qwen3.8-27B conviene revisar los terminos del modelo base.
- Requisitos de hardware elevados en fp16 (~54 GB), lo que dificulta el despliegue en infraestructura de consumo.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks mas alla de GenEval2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/CIG-27B-IR
- Modelo principal Pictor-27B: https://huggingface.co/CodeImageGen/Pictor-27B
- Ablacion PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Ablacion avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-27B-SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2612.02434
- Pagina del proyecto: https://codeimagegen.github.io
- Codigo (proximamente): no disponible
