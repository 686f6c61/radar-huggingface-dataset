# jcursed/lunar-memories-26b-a4b-exl3-6bpw

## Resumen

Lunar-Memories-26B-A4B en formato EXL3 es una cuantizacion de 6 bits del modelo Sorihon/Lunar-Memories-26B-A4B, publicada por el usuario jcursed. El modelo original es un merge de tipo Karcher Mean construido con mergekit a partir de dos modelos de la familia Gemma 4: un checkpoint local identificado como R11 y Gryphe/Gemma-4-26B-A4B-StyleTune-V2. La arquitectura de origen es un transformer con mezcla de expertos (MoE), segun indican las etiquetas del repositorio, con 26B parametros nominales en el nombre y aproximadamente 4B activos por token (sufijo A4B).

Esta publicacion no es un modelo nuevo, sino una version cuantizada pensada para inferencia eficiente con TabbyAPI y el backend exllamav3. El objetivo es reducir el peso en disco y en VRAM respecto al checkpoint en bfloat16, manteniendo una calidad cercana al original, para desplegarlo en hardware de consumo o en servidores modestos. El resultado ocupa 22 GB en disco con una media de 6,292 bits por peso, lo que lo hace viable en GPUs con 24 GB de VRAM si se ajusta el contexto.

La relevancia actual radica en que combina dos tendencias: los merges de modelos afinados estilisticamente (StyleTune) sobre arquitecturas MoE eficientes, y el ecosistema de cuantizacion EXL3 orientado a servidores de inferencia locales con buen throughput. La licencia Apache 2.0 facilita su uso comercial, aunque la procedencia del checkpoint R11 no esta documentada publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Gemma 4 |
| Parametros totales | 11.267.197.390 (dato real de safetensors); el nombre comercial indica 26B |
| Parametros activos | aproximadamente 4B por token (segun sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,292 bpw (objetivo 6,0 bpw); embeddings, head y norms en mayor precision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (codebook mul1 + indice trellis) |

## Arquitectura y entrenamiento

El modelo base es un merge Karcher Mean de dos checkpoints Gemma 4 de tipo MoE, realizado con mergekit en bfloat16. La tecnica Karcher Mean promedia los pesos en una variedad riemanniana, lo que suele producir merges mas estables que el promedio aritmetico simple cuando los modelos de origen divergen. Los dos componentes son un checkpoint local (R11) sin publicacion verificable y Gryphe/Gemma-4-26B-A4B-StyleTune-V2, un afinado estilistico de Gemma 4 26B-A4B. No se documentan tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO adicionales; el merge no introduce entrenamiento nuevo.

La cuantizacion EXL3 aplica cuantizacion por bloques con codebook compartido (mul1) e indice trellis, calibrada sobre 250 filas de 2048 tokens. Se mantienen embeddings, cabeza de salida y capas de normalizacion en mayor precision para limitar la degradacion. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de las propias de la arquitectura Gemma 4.

## Capacidades

- Generacion de texto conversacional, orientada a dialogos multi-turno.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4; no verificados de forma independiente en esta cuantizacion.
- Capacidad multilingue presumible por la familia Gemma, aunque no se declara lista de idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia optimizada para servidores exllamav3 y TabbyAPI, con soporte de batching y API compatible con OpenAI a traves de TabbyAPI.

## Casos de uso

- Asistente conversacional local: desplegado con TabbyAPI en una GPU de 24 GB, el modelo puede atender dialogos multi-turno con un estilo pulido gracias al componente StyleTune del merge.
- Generacion creativa y escritura asistida: el afinado estilistico del modelo base lo hace adecuado para redaccion con tono controlado, siempre que se valide la calidad frente al checkpoint original.
- Prototipado de aplicaciones LLM en estaciones de trabajo: el formato EXL3 y los 22 GB en disco permiten iterar rapidamente sin necesidad de infraestructura en la nube.
- Servicio de inferencia interno con API compatible con OpenAI: TabbyAPI expone endpoints estandar, lo que facilita integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Evaluacion comparativa de merges: util para investigadores que quieran medir el efecto del merge Karcher Mean frente a los modelos de origen en tareas de estilo y dialogo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial, aunque conviene revisar la procedencia del checkpoint R11.
- Experimentacion con cuantizacion EXL3: sirve como referencia practica de hasta donde llega la calidad a 6 bpw en un MoE de esta familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GB para los pesos a 6,292 bpw, mas overhead de contexto y cache KV; con contexto largo puede superar los 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para contexto corto o moderado; A6000, L40S, A100 40 GB o H100 para contextos amplios y batching.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con contexto limitado; no cabe en GPUs de 16 GB o menos sin reducir precision adicional.
- Opciones de despliegue: TabbyAPI con backend exllamav3 (via oficial); no compatible directamente con llama.cpp, Ollama o vLLM al usar formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jcursed/lunar-memories-26b-a4b-exl3-6bpw | 11,27B reales (26B nominales, ~4B activos) | no disponible | EXL3 6,292 bpw | Apache 2.0 | Hugging Face, 71 descargas |
| Sorihon/Lunar-Memories-26B-A4B | 26B nominales (~4B activos) | no disponible | bfloat16 safetensors | Apache 2.0 (segun base) | Hugging Face |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 26B nominales (~4B activos) | no disponible | safetensors | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6,292 bpw introduce degradacion respecto al bfloat16 original; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El checkpoint R11 usado en el merge no tiene repositorio publico verificable, lo que dificulta auditar la procedencia y los datos de entrenamiento.
- No se declara la lista de idiomas soportados ni la longitud de contexto, lo que complica planificar despliegues con requisitos especificos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el merge estilistico puede aumentar la fluidez sin mejorar la veracidad.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan de los modelos de origen Gemma 4.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del checkpoint R11 no esta confirmada y podria imponer condiciones adicionales.
- El formato EXL3 solo es compatible con exllamav3 y TabbyAPI; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI sin reconvertir.
- El modelo tiene solo 71 descargas y ningun like, por lo que no hay validacion comunitaria significativa.
- No se han publicado benchmarks; cualquier afirmacion de rendimiento debe validarse con evaluaciones propias antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcursed/lunar-memories-26b-a4b-exl3-6bpw
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-26B-A4B
- Componente del merge: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- mergekit: https://github.com/cg123/mergekit
- Paper del metodo Karcher Mean: https://arxiv.org/abs/2603.04972
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Backend exllamav3: https://github.com/turboderp-org/exllamav3
