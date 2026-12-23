# dendriteholdings/Ingot-VI-Affine-9B

## Resumen

Ingot-VI-Affine-9B es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) publicado por dendriteholdings en formato GGUF, derivado del modelo base dendriteholdings/Affine-9B-head mediante cuantizacion. Su origen es una competicion en la subred de Bittensor llamada Ingot, donde los mineros cuantizan un modelo profesor fijo y el validador corona la copia cuantizada que permanece mas cerca del profesor en terminos de divergencia KL sobre las distribuciones de siguiente token.

El modelo fue enviado por el minero con hotkey `5EqZTqyrXTzTjENZSAar67ZPa4PZfCoHoYc2TE8yaosT7Vc7` (uid 208) y coronado a partir de la sumision `f7797df2-2cb8-4dba-ad1f-71dd45a4cd1c`. Los pesos son exactamente los subidos por el minero, sin modificaciones por parte del publicador. El repositorio ocupa 4.1 GB y esta etiquetado para generacion de texto conversacional.

Su relevancia radica en que documenta un caso real de cuantizacion optimizada mediante evaluacion automatica contra un profesor BF16, con una metrica KL(teacher || model) de 0.08031 por token de respuesta, inferior a la del modelo rey al que supero (0.08717) en la misma evaluacion. Es un artefacto de investigacion util para estudiar tecnicas de cuantizacion y para ejecutar inferencia local de un modelo de ~9B en un espacio de 4 GB, aunque requiere un fork especifico de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de dendriteholdings/Affine-9B-head; el nombre sugiere arquitectura tipo transformer, no confirmado) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion especifica no detallada; tamano de repo 4.1 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (layout y tokenizer de dendriteholdings/Ingot-genesis-Affine-9B-4GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base dendriteholdings/Affine-9B-head ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: el modelo es el resultado de una competicion de cuantizacion en la subred Ingot de Bittensor, donde un minero produce una version cuantizada de un profesor fijo y el validador mide la fidelidad frente al profesor BF16.

La metrica de evaluacion es la divergencia KL(teacher || model) de las distribuciones de siguiente token sobre los tokens de respuesta de cada dominio, ponderando los dominios por su cuota de muestras. El modelo obtuvo 0.08031 frente a 0.08717 del modelo rey anterior en la misma evaluacion, lo que indica una menor perdida de fidelidad respecto al profesor. El formato GGUF emplea el layout y el tokenizer de Ingot-genesis-Affine-9B-4GB, y requiere un fork especifico de llama.cpp (DendriteLabs/llama.cpp en el commit `40e2018`) porque llama.cpp estandar no lo ejecuta.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, etiqueta conversational).
- Inferencia local en formato GGUF mediante llama.cpp (fork de Dendrite).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking ni multilingueismo; no disponible.

## Casos de uso

- Investigacion en cuantizacion de LLM: usar el modelo como referencia para comparar tecnicas de cuantizacion midiendo la divergencia KL frente al profesor BF16, replicando la metodologia de la subred Ingot.
- Inferencia local en equipos con VRAM limitada: al ocupar 4.1 GB en GGUF, permite ejecutar un modelo de ~9B en GPUs de consumo (por ejemplo, RTX 3060 12 GB o superiores) con llama.cpp, siempre que se use el fork de Dendrite.
- Validacion de pipelines de Bittensor/Ingot: servir el modelo como referencia coronada para comparar nuevas sumisiones de mineros contra el rey actual.
- Generacion de texto conversacional en entornos sin conexion: despliegue con llama-server para prototipos de chat local, dado el tag conversational y la compatibilidad con endpoints.
- Estudio de fidelidad de tokenizer y layout: al compartir tokenizer con Ingot-genesis-Affine-9B-4GB, sirve para probar compatibilidad de formatos GGUF personalizados en herramientas propias.
- Benchmarking de forks de llama.cpp: utilizar el modelo como caso de prueba para validar el commit `40e2018` y medir rendimiento de llama-server con `-ngl 99 -fa on --jinja`.
- Docencia y demostraciones de cuantizacion: ilustrar con un caso real como una cuantizacion bien optimizada reduce la divergencia KL respecto al profesor sin aumentar el tamano del artefacto.

## Benchmarks y rendimiento

| Metrica | Ingot-VI-Affine-9B | Rey anterior (misma evaluacion) |
|---|---|---|
| KL(teacher ‖ model) por token de respuesta | 0.08031 | 0.08717 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.1 GB solo para los pesos en GGUF; con overhead de contexto y KV cache, se recomienda al menos 6-8 GB de VRAM para uso comodo.
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en consumer GPU: si, en modelos con 8 GB o mas de VRAM, usando `-ngl 99` para descargar todas las capas a GPU.
- Opciones de despliegue: llama.cpp (fork DendriteLabs/llama.cpp, commit `40e2018`) con `llama-server -m Ingot-VI-Affine-9B.gguf -ngl 99 -fa on --jinja`. llama.cpp estandar no lo ejecuta. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ingot-VI-Affine-9B | ~9B | no disponible | GGUF | no disponible | Requiere fork de llama.cpp; KL 0.08031 frente al profesor |
| Ingot-genesis-Affine-9B-4GB | no disponible | no disponible | GGUF | no disponible | Comparte layout y tokenizer; mismo ecosistema Ingot |
| dendriteholdings/Affine-9B-head | ~9B (base) | no disponible | no disponible | no disponible | Modelo base del que deriva por cuantizacion |

No se dispone de datos suficientes para comparar con modelos externos de la misma categoria (por ejemplo, Llama 3.1 8B o Qwen 2.5 7B) en parametros, contexto o rendimiento, por lo que la comparativa se limita al ecosistema Ingot.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingue.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin verificar en el GGUF.
- Requiere un fork especifico de llama.cpp (DendriteLabs/llama.cpp, commit `40e2018`); llama.cpp estandar no lo ejecuta, lo que limita la portabilidad.
- Es una cuantizacion de un profesor: la divergencia KL de 0.08031 implica una perdida no nula de fidelidad respecto al modelo original, con posible degradacion en tareas sensibles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad que lo midan.
- Los pesos son la subida literal del minero; el publicador no ofrece garantias adicionales sobre el proceso de entrenamiento o los datos.
- Etiquetas think: la model card no las menciona; no se documenta modo de razonamiento explicito.
- Modelo orientado a investigacion y competicion; no hay evidencia publicada de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VI-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo con layout y tokenizer compartidos: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
