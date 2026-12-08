# mradermacher/Gemma-4-22B-A4.20B-i1-GGUF

## Resumen

Gemma-4-22B-A4.20B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Nitral-AI/Gemma-4-22B-A4.20B. El nombre sugiere una arquitectura MoE (mezcla de expertos) con 22B parametros totales y 4.20B parametros activos por token, derivada de la familia Gemma 4 de Google. El repositorio contiene unicamente pesos cuantizados en formato GGUF, no el modelo original en safetensors.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de tipo MoE de 22B parametros en hardware mas modesto gracias a las cuantizaciones (desde IQ1_S hasta Q6_K), manteniendo solo 4.20B parametros activos por token, lo que reduce el coste computacional de inferencia. Las cuantizaciones se han generado con imatrix (importance matrix), lo que mejora la calidad respecto a cuantizaciones estandar a igual tamano.

No obstante, la informacion disponible es muy limitada: no se especifican licencia, idiomas, contexto ni detalles de entrenamiento. El dato real de parametros en safetensors (20.948.991.566) es ligeramente inferior a los 22B nominales del nombre, algo habitual por el redondeo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), derivada de Gemma 4; detalles no disponibles |
| Parametros totales | 20.948.991.566 (segun safetensors); 22B nominales en el nombre |
| Parametros activos | 4.20B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors no esta incluido en este repo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El nombre indica una arquitectura MoE con 22B parametros totales y 4.20B activos, lo que implica que solo una fraccion de los expertos se activa por token, reduciendo el coste de inferencia frente a un modelo denso del mismo tamano. El modelo base es Nitral-AI/Gemma-4-22B-A4.20B, presumiblemente un fine-tune o merge de la familia Gemma 4 de Google, aunque no se confirma en la informacion proporcionada.

Respecto al entrenamiento, no se dispone de datos sobre numero de tokens, composicion del dataset, ni si hubo RLHF/DPO. Las cuantizaciones de este repositorio se han generado con imatrix (importance matrix), una tecnica que pondera la importancia de cada peso durante la cuantizacion para preservar mejor la calidad en cuantizaciones agresivas (IQ1, IQ2, IQ3). El repositorio incluye un amplio rango de cuantizaciones, desde IQ1_S (muy agresiva) hasta Q6_K (casi sin perdida), lo que permite ajustar el equilibrio calidad/tamano.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" sugiere un modelo ajustado para dialogo multi-turno.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Gemma, aunque no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un MoE de 22B con 4.20B activos en GPUs consumer de 16-24 GB, usando llama.cpp u Ollama, con un equilibrio razonable entre calidad y VRAM.
- Servicio de chat conversacional autoalojado: la etiqueta "conversational" y el bajo numero de parametros activos lo hacen adecuado para atender peticiones concurrentes en un servidor modesto con llama.cpp server o vLLM (si soporta el formato GGUF).
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ2/IQ3 permiten inferencia en CPU con RAM suficiente (del orden de 7-10 GB para IQ2), util para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite medir el impacto de cada cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Fine-tuning o destilacion sobre el modelo base: aunque este repo solo contiene GGUF, el modelo base Nitral-AI/Gemma-4-22B-A4.20B puede usarse como punto de partida para ajustes especificos.
- Investigacion sobre eficiencia de MoE: el modelo permite estudiar el trade-off entre parametros totales y activos en tareas de razonamiento, comparandolo con modelos densos de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y tamano del repo de 32.1 GB para todas las variantes):
  - IQ1_S / IQ1_M: en torno a 5-6 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: en torno a 6-8 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: en torno a 8-10 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: en torno a 9-11 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M / small-IQ4_NL: en torno a 11-13 GB.
  - Q5_K_S / Q5_K_M: en torno a 14-16 GB.
  - Q6_K: en torno a 17-19 GB.
  - Q4_0 / Q4_1: en torno a 12-13 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q5/Q6; RTX 4080/4070 Ti Super (16 GB) para Q4; RTX 4060 Ti 16 GB o RTX 3060 12 GB para IQ3/IQ4; A100/H100 no necesarias para este tamano, pero utiles para alto throughput.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones (desde IQ1 hasta Q6_K) en GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y potencialmente vLLM si soporta GGUF MoE.
- Latencia y throughput estimados: no disponibles; dependen de la cuantizacion, GPU y backend. Al activar solo 4.20B parametros por token, el throughput deberia ser superior al de un modelo denso de 22B.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-22B-A4.20B-i1-GGUF (este) | 20.9B | 4.20B | no disponible | no disponible | GGUF |
| Mixtral 8x7B | 46.7B | 12.9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14.3B | 2.7B | 32K | Apache 2.0 | safetensors, GGUF |
| Gemma 2 27B (denso) | 27B | 27B | 8K | Gemma Terms | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de este repositorio, por lo que no puede establecerse una comparacion cuantitativa. Los modelos alternativos se incluyen por similitud de categoria (MoE de tamano medio o denso de tamano similar).

## Limitaciones y advertencias

- Informacion incompleta: no se especifican licencia, idiomas, contexto ni detalles de entrenamiento, lo que impide garantizar el uso comercial.
- Licencia no disponible: al derivar de Gemma 4, es probable que herede los terminos de Google (Gemma Terms of Use), que imponen restricciones de uso comercial y de redistribucion; debe verificarse antes de produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se dispone de evaluaciones de fidelidad.
- Cuantizaciones agresivas (IQ1, IQ2): pueden degradar notablemente la calidad y la coherencia, especialmente en razonamiento y codigo; se recomienda Q4_K_M o superior para produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: desconocidas; no se confirma soporte multilingue ni ventana de contexto.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; el modelo base Nitral-AI/Gemma-4-22B-A4.20B tampoco cuenta con informacion publica verificable en esta ficha.
- El nombre "Gemma-4" no corresponde a una familia oficial confirmada de Google en la informacion disponible; tratar con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-22B-A4.20B-i1-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-22B-A4.20B
