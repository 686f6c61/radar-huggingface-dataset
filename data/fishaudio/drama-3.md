# fishaudio/drama-3

## Resumen

Fish Audio Drama 3 es un modelo de síntesis de voz (text-to-speech) de nueva generación desarrollado por Fish Audio, disenado especificamente para escenas con multiples personajes y contenido de larga duracion. A diferencia de los TTS convencionales orientados a una sola voz, Drama 3 integra un backbone de texto de tipo Mixture-of-Experts (MoE) de 35.900 millones de parametros totales con 3.000 millones activos por token, lo que le permite procesar guiones complejos con hasta 16 personajes distintos mediante etiquetas de hablante.

El modelo combina un backbone de texto MoE con atencion hibrida (full attention y linear attention) y un decodificador de audio basado en Codebook-MTP que decodifica 10 codebooks de forma causal sobre toda la secuencia. Soporta clonacion de voz, edicion de audio por continuacion (reutilizando tokens VQ previos) y control en lenguaje natural de emociones y eventos paralinguisticos como suspiros o risas. Con 81,1 GB de pesos en el repositorio y soporte para mas de 80 idiomas, se posiciona como una alternativa open source de gran escala para produccion de audio profesional, doblaje y audiolibros.

Su relevancia actual radica en que ofrece capacidades de generacion multi-hablante y edicion iterativa de audio que tradicionalmente requerian pipelines complejos de varios modelos, todo dentro de un unico modelo servible mediante SGLang-Omni y vLLM-Omni con latencias de primer audio inferiores a 100 ms en una unica GPU H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de texto con atencion hibrida (full + linear attention) y decodificador de audio Codebook-MTP |
| Parametros totales | 35.899.643.008 (aproximadamente 35,9B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 para expertos MoE; resto de pesos en bf16 |
| Idiomas soportados | Mas de 80 idiomas, incluyendo zh, en, ja, ko, es, pt, ar, ru, fr, de, it, hi, entre otros |
| Licencia | fish-audio-community-license (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Drama 3 emplea un backbone de texto MoE con atencion hibrida que combina capas de atencion completa con capas de atencion lineal, lo que reduce el coste computacional en secuencias largas manteniendo la capacidad de modelar dependencias globales. Los expertos MoE se almacenan en FP8 mientras el resto de pesos permanece en bf16, una estrategia que reduce el tamano del repositorio (81,1 GB) sin degradar la precision de las capas criticas. El decodificador de audio utiliza Codebook-MTP (multi-token prediction) con 10 codebooks decodificados de forma causal sobre toda la secuencia, lo que permite generar audio de forma coherente y continua.

El modelo soporta etiquetas de hablante del tipo `<|speaker:0|>` hasta `<|speaker:15|>`, permitiendo que un mismo texto contenga hasta 16 personajes diferenciados. El texto largo se fragmenta automaticamente y puede transmitirse en streaming por fragmentos. Para la edicion de audio, Drama 3 trata la modificacion como una continuacion: se envian los tokens VQ de tomas anteriores (`previous_takes`) junto con el texto nuevo, de modo que el modelo genera una version editada coherente con el contexto previo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de voz multi-hablante con hasta 16 personajes en un mismo texto mediante etiquetas de hablante.
- Clonacion de voz a partir de un clip de referencia y su transcripcion.
- Control en lenguaje natural de emociones y eventos paralinguisticos (suspiros, risas) insertados como etiquetas en el texto.
- Edicion de audio por continuacion, encadenando multiples tomas previas para refinar una locucion.
- Generacion de contenido de larga duracion con fragmentacion automatica del texto y streaming por fragmentos.
- Soporte multilingue en mas de 80 idiomas.
- Salida de audio en streaming con baja latencia de primer audio.
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Doblaje y audiolibros multi-personaje: el modelo puede asignar hasta 16 voces distintas dentro de un mismo guion gracias a las etiquetas de hablante, evitando pipelines con multiples instancias y manteniendo coherencia de voz por personaje.
- Produccion de podcast y ficcion sonora: con control de emociones y eventos paralinguisticos, se pueden generar locuciones expresivas con suspiros o risas insertados en posiciones concretas del texto.
- Edicion iterativa de locuciones: la capacidad de continuacion permite corregir palabras o frases concretas reenviando las tomas previas, reduciendo el coste frente a regenerar toda la locucion desde cero.
- Atencion al cliente con voz clonada: la clonacion de voz a partir de un clip de referencia permite desplegar agentes de voz con una identidad sonora consistente y latencias de primer audio inferiores a 100 ms en streaming.
- Localizacion de contenido audiovisual: con soporte para mas de 80 idiomas, el modelo puede generar versiones localizadas de un mismo guion manteniendo el estilo y la expresividad de la locucion original.
- Generacion de contenido educativo y narracion larga: la fragmentacion automatica y el streaming por fragmentos permiten sintetizar textos extensos de forma progresiva, adecuada para cursos, documentales o narraciones continuas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que se trata de un modelo TTS. Si se proporcionan metricas de rendimiento en produccion medidas en NVIDIA H200 con peticiones en streaming sobre prompts en ingles de Seed-TTS (temperatura 1.0, top_p 0.9, top_k 30, max_new_tokens 500):

| Concurrencia | Throughput (frames/s) | TTFA p50 | TTFA p95 | RTF (media) |
|---:|---:|---:|---:|---:|
| 1 | 166,7 | 88,9 ms | 90,8 ms | 0,131 |
| 2 | 287,0 | 96,2 ms | 130,1 ms | 0,152 |
| 4 | 467,6 | 108,2 ms | 156,4 ms | 0,186 |
| 8 | 678,1 | 153,2 ms | 210,9 ms | 0,256 |
| 16 | 927,6 | 210,1 ms | 287,2 ms | 0,373 |
| 32 | 1.244,7 | 304,6 ms | 396,1 ms | 0,551 |
| 64 | 1.687,3 | 450,9 ms | 1.020,1 ms | 0,801 |

Cada celda es la media de cuatro ejecuciones. El throughput cuenta frames acusticos generados por segundo; TTFA es el tiempo hasta el primer audio y RTF es el tiempo desde el envio de la peticion hasta el ultimo fragmento dividido por la duracion del audio devuelto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 81,1 GB con expertos MoE en FP8 y resto en bf16, por lo que se requiere hardware de clase datacenter para cargar los pesos completos.
- GPU recomendadas: NVIDIA H200 (configuracion de referencia para las metricas publicadas). No se especifican otras GPU validas.
- Cabe en GPU consumer: no disponible; el tamano del repositorio (81,1 GB) hace inviable su carga en GPU consumer convencionales.
- Opciones de despliegue: SGLang-Omni (`sgl-omni serve --model-path fishaudio/drama-3 --port 8000`) y vLLM-Omni (`vllm serve fishaudio/drama-3 --omni --port 8091`).
- Latencia y throughput: en una H200, TTFA p50 de 88,9 ms con concurrencia 1 y throughput de 166,7 frames/s; a concurrencia 64, TTFA p50 de 450,9 ms y 1.687,3 frames/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish Audio Drama 3 | 35,9B totales / 3B activos | no disponible | TTS multi-hablante y edicion de audio | fish-audio-community-license | Hugging Face |
| Fish Audio S2-Pro | no disponible | no disponible | TTS controlable en lenguaje natural y expresivo (generacion anterior) | no disponible | GitHub fishaudio/fish-speech |
| Otros TTS open source | no disponible | no disponible | TTS de un solo hablante | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoria y escala para establecer una comparativa cuantitativa rigurosa. La informacion disponible solo menciona Fish Audio S2-Pro como generacion anterior de la misma casa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero puede haber artefactos o inconsistencias en la sintesis de audio; no se documentan tasas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; aunque se listan mas de 80 idiomas, no se detalla la calidad por idioma ni el rendimiento en idiomas de bajos recursos.
- Restricciones de licencia: la licencia es fish-audio-community-license (license: other), por lo que es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Caveats para produccion: el despliegue requiere SGLang-Omni o vLLM-Omni con soporte experimental (`--prerelease=allow` en la instalacion de SGLang-Omni), y el tamano de 81,1 GB exige hardware de clase datacenter como H200.
- La clonacion de voz requiere permiso explicito sobre la voz de referencia; el uso indebido de voces de terceros puede infringir derechos de imagen o voz.

## Enlaces

- Hugging Face: https://huggingface.co/fishaudio/drama-3
- SGLang-Omni: https://sgl-project.github.io/sglang-omni/
- Drama 3 Cookbook (SGLang-Omni): https://sgl-project.github.io/sglang-omni/cookbook/fishaudio_drama3.html
- Repositorio SGLang-Omni: https://github.com/sgl-project/sglang-omni
- Repositorio vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Drama 3 vLLM-Omni Recipe: https://recipes.vllm.ai/fishaudio/drama-3
- Fish Audio (sitio web): https://fishaudio.org/en
- Repositorio fish-speech (generacion anterior): https://github.com/fishaudio/fish-speech
