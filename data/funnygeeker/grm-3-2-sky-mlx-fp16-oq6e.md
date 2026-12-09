# funnygeeker/GRM-3.2-Sky-MLX-fp16-oQ6e

## Resumen

GRM-3.2-Sky-MLX-fp16-oQ6e es una cuantizacion en 6 bits del modelo base OrionLLM/GRM-3.2-Sky, publicada por el usuario funnygeeker. Se trata de un modelo de arquitectura qwen3_5_moe (mezcla de expertos) con 35.107.181.936 parametros totales, convertido al formato MLX safetensors para su ejecucion en hardware Apple Silicon. La cuantizacion se ha realizado con la herramienta oQ (oMLX v0.7.0.dev4) en modo de precision mixta, con 6 bits y tamano de grupo 64.

El modelo esta pensado para desarrolladores que trabajan en el ecosistema MLX y necesitan ejecutar un modelo de gran tamano en equipos con memoria unificada de Apple. Al reducir los pesos a 6 bits, el repositorio ocupa 29,6 GB, lo que lo hace viable en configuraciones de gama alta de Mac (por ejemplo, chips con 64 GB o mas de memoria unificada). Los idiomas declarados en la model card son chino, ingles y japones.

La relevancia de esta ficha radica en que es una cuantizacion derivada: no aporta arquitectura ni entrenamiento propios, sino una conversion de pesos. Por tanto, las capacidades y limitaciones heredan las del modelo base OrionLLM/GRM-3.2-Sky, del que no se dispone de documentacion detallada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (mezcla de expertos) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64, precision mixta (oQ) |
| Idiomas soportados | chino, ingles, japones |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen3_5_moe, es decir, un transformer con capas de mezcla de expertos. El modelo cuenta con 35.107.181.936 parametros totales, aunque no se especifica cuantos estan activos por token ni cuantos expertos contiene la red. Tampoco se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta publicacion no entrena el modelo: es una cuantizacion del modelo base OrionLLM/GRM-3.2-Sky realizada con oQ (oMLX v0.7.0.dev4) en modo de precision mixta a 6 bits con group size 64. La innovacion tecnica se limita al proceso de cuantizacion, que asigna distinta precision a distintas capas o tensores para preservar la calidad del modelo original con un menor uso de memoria. El resultado se empaqueta en safetensors compatible con MLX.

## Capacidades

- Generacion de texto en chino, ingles y japones, segun los idiomas declarados en la model card.
- Razonamiento y conversacion multi-turno, heredados del modelo base, aunque sin documentacion especifica en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Ejecucion en hardware Apple Silicon mediante la libreria MLX.

## Casos de uso

- Prototipado local en Mac: un desarrollador puede cargar el modelo con MLX en un Mac de gama alta y probar flujos de generacion de texto sin depender de servicios en la nube, gracias al formato safetensors MLX y a los 29,6 GB del repositorio.
- Asistencia de escritura multilingue: el modelo puede redactar y revisar textos en chino, ingles y japones, lo que resulta util para equipos con documentacion en varios idiomas.
- Traduccion entre los tres idiomas declarados: con 35.000 millones de parametros totales, es adecuado para tareas de traduccion de calidad media-alta en entornos de desarrollo.
- Experimentacion academica con cuantizacion: investigadores pueden comparar la salida del modelo base con esta version de 6 bits para estudiar la degradacion por cuantizacion en arquitecturas MoE.
- Generacion de codigo en local: aunque no hay benchmarks publicados, un modelo de este tamano puede usarse para autocompletado y explicacion de codigo en editores integrados con MLX.
- Evaluacion de despliegue en Apple Silicon: sirve como banco de pruebas para medir latencia y consumo de memoria de un MoE de 35.000 millones de parametros cuantizado a 6 bits en chips de la serie M.
- Chat interno con datos sensibles: al ejecutarse en local, permite conversaciones sobre documentacion interna sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo MLX para Apple Silicon, se usa memoria unificada. Con 29,6 GB de pesos en 6 bits, se recomienda un minimo de 36-40 GB de memoria unificada para dejar margen al contexto y a los estados de activacion; 64 GB o mas es lo aconsejable.
- GPU recomendadas: chips Apple M2 Ultra, M3 Max, M3 Ultra y M4 Max/Ultra con 64 GB o mas de memoria unificada. No es compatible directamente con CUDA (A100, H100, RTX 4090) sin conversion de formato.
- Cabe en GPU de consumo: en el ecosistema Apple, si, en configuraciones de gama alta con memoria unificada suficiente. En GPUs NVIDIA de consumo (24 GB) no cabe en 6 bits.
- Opciones de despliegue: MLX y mlx-lm son las vias naturales; llama.cpp u Ollama requeririan conversion a GGUF, no incluida en este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRM-3.2-Sky-MLX-fp16-oQ6e | 35,1 B (MoE) | no disponible | MLX safetensors 6 bits | apache-2.0 | Hugging Face, 15 descargas |
| OrionLLM/GRM-3.2-Sky (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos de la misma categoria para establecer una comparativa rigurosa de rendimiento.

## Limitaciones y advertencias

- La cuantizacion a 6 bits puede introducir degradacion en la calidad de las respuestas frente al modelo base, especialmente en tareas de razonamiento complejo y generacion de codigo.
- No hay benchmarks publicados que permitan cuantificar la perdida de rendimiento respecto al modelo original.
- Los sesgos del modelo base se heredan sin cambios; no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones especificas publicadas.
- Cobertura idiomatica limitada a chino, ingles y japones; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base OrionLLM/GRM-3.2-Sky antes de desplegarlo en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en servidores con GPUs NVIDIA o AMD.
- El repositorio tiene solo 15 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- No se especifican la longitud de contexto ni el numero de parametros activos, datos criticos para dimensionar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funnygeeker/GRM-3.2-Sky-MLX-fp16-oQ6e
- Modelo base: https://huggingface.co/OrionLLM/GRM-3.2-Sky
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
