# mradermacher/MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo mondk/MiniCPM5-15B-A2.5B-Uncensored, una variante "abliterated" (sin el alineamiento de rechazo) del modelo MiniCPM5 de OpenBMB. Lo publica mradermacher, un actor habitual en la comunidad de cuantizacion GGUF, y emplea el metodo i1 (imatrix) para generar los ficheros. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales y, segun el nombre, aproximadamente 2.500 millones de parametros activos por token.

La relevancia de esta ficha es doble: por un lado, ofrece una via practica de ejecutar un modelo MoE de 15B en hardware de consumo gracias a las cuantizaciones de 3 a 12 GB; por otro, la variante "uncensored/abliterated" elimina los mecanismos de rechazo del modelo original, lo que tiene implicaciones importantes de seguridad y de cumplimiento que se detallan en la seccion de limitaciones. La licencia declarada es Apache 2.0, lo que permite uso comercial, aunque el caracter "abliterated" debe evaluarse con cautela en entornos de produccion.

El repositorio ocupa 168,6 GB en total e incluye 25 cuantizaciones distintas, desde IQ1_S (3,3 GB) hasta Q6_K (12,4 GB), ademas del fichero imatrix. La model card no documenta arquitectura detallada, datos de entrenamiento ni benchmarks, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 15.002.556.640 |
| Parametros activos | aproximadamente 2.500 millones (deducido del nombre "A2.5B"; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repositorio | 168,6 GB |
| Descargas | 6.575 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 15B parametros totales y aproximadamente 2,5B activos, segun la nomenclatura del nombre. Esta configuracion implica que, en inferencia, solo se activa una fraccion de los parametros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano. La model card del repositorio de cuantizacion no proporciona detalles sobre el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento.

La variante "Uncensored" del modelo base se ha sometido a un proceso de "abliteration", una tecnica que elimina o atenua la direccion de rechazo en el espacio de activaciones para reducir la tasa de respuestas negativas del modelo. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento posteriores. El proceso de cuantizacion i1 de mradermacher emplea un fichero imatrix (importance matrix) generado a partir de datos de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, con el modelo base orientado a dialogos multi-turno.
- Razonamiento y generacion de codigo heredados del modelo MiniCPM5 original (no verificado en esta variante).
- Capacidad de mezcla de expertos que permite activar solo una fraccion de parametros por token, mejorando la eficiencia.
- Variante "abliterated": reduce los rechazos del modelo ante peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles sobre hardware de consumo: las cuantizaciones de 8-9 GB (IQ4_XS, Q4_K_M) permiten ejecutar un MoE de 15B en GPU con 12-16 GB de VRAM, adecuado para desarrollo local.
- Investigacion sobre alineamiento y seguridad: la variante abliterated sirve como objeto de estudio para comparar tasas de rechazo frente al modelo original y analizar los efectos del proceso de abliteration.
- Generacion de texto creativo sin restricciones de contenido: util en entornos controlados de escritura y role-play donde se requiere baja tasa de rechazo.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (4-7 GB) permiten ejecutar el modelo en portatiles con GPU integrada o CPU, a costa de calidad.
- Fine-tuning ligero sobre el modelo base en safetensors: el repositorio base mondk/MiniCPM5-15B-A2.5B-Uncensored permite adaptaciones con LoRA antes de cuantizar.
- Evaluacion comparativa de metodos de cuantizacion: el repositorio incluye 25 variantes i1, lo que facilita estudios de degradacion de calidad frente al tamano.
- Investigacion academica sobre modelos MoE de tamano medio: permite analizar el comportamiento de un MoE de 15B/2,5B activos en tareas de razonamiento en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones con modelos similares. Tampoco se documentan mediciones de perplejidad de las distintas cuantizaciones, mas alla de la referencia generica al grafico comparativo de ikawrakow enlazado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB (IQ1_S) hasta 12,4 GB (Q6_K), segun el fichero GGUF elegido. La cuantizacion recomendada Q4_K_M ocupa 9,2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100, H100. Con cuantizaciones IQ2/IQ3 cabe en GPU de 6-8 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando cuantizaciones IQ3/IQ4; con 16 GB se puede usar Q6_K con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 2,5B parametros activos, el throughput en GPU deberia ser notablemente superior al de un modelo denso de 15B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF (este) | 15B totales / ~2,5B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles |
| mondk/MiniCPM5-15B-A2.5B-Uncensored (base) | 15B totales / ~2,5B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| mradermacher/MiniCPM5-15B-A2.5B-Uncensored-GGUF | 15B totales / ~2,5B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas (no i1) |
| Modelo MiniCPM5 original de OpenBMB | no disponible | no disponible | no disponible | no disponible | Version alineada, sin abliteration |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" elimina los mecanismos de rechazo del modelo original, lo que puede producir contenido ofensivo, ilegal o danino. No es apta para aplicaciones orientadas al publico sin filtros adicionales.
- Solo soporta ingles segun el campo `language`; el rendimiento en castellano no esta garantizado.
- No se documentan la longitud de contexto ni el numero de tokens de entrenamiento, lo que dificulta planificar despliegues con ventanas largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin benchmarks publicados no se puede cuantificar.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede incumplir las politicas de plataformas de despliegue y las normativas de moderacion de contenido.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre la composicion del dataset de entrenamiento.
- El proceso de abliteration puede degradar capacidades de razonamiento y coherencia respecto al modelo original; no se aportan mediciones.
- El repositorio ocupa 168,6 GB; descargar todas las cuantizaciones es poco practico, conviene seleccionar un unico fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/mondk/MiniCPM5-15B-A2.5B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Repositorio de OpenBMB (MiniCPM): https://github.com/OpenBMB/MiniCPM
