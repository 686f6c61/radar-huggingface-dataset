# mradermacher/Velary-2.0-alpha-Aurum-2.6B-GGUF

## Resumen

Velary-2.0-alpha-Aurum-2.6B es un modelo de lenguaje denso de 2.697.198.592 parametros (aproximadamente 2,7 mil millones) desarrollado por AuroraSystem y distribuido en formato GGUF por el cuantizador mradermacher. Se trata de un modelo bilingue ingles-ruso construido sobre la arquitectura LFM2 (Liquid Foundation Model 2) de Liquid AI, segun indican las etiquetas del repositorio, y orientado a tareas de razonamiento y conversacion. La version aqui documentada es una publicacion de cuantizaciones estaticas del modelo base original.

La relevancia de esta ficha radica en que la publicacion es una alpha (fase temprana de desarrollo) y su ecosistema de cuantizaciones permite ejecutar un modelo de 2,7B parametros en hardware de consumo. El repositorio ofrece un abanico de cuantizaciones GGUF desde Q2_K (1,2 GB) hasta f16 (5,5 GB), lo que facilita el despliegue en equipos con recursos limitados mediante llama.cpp u Ollama.

No obstante, la informacion publicada es escasa: no se detallan datos de entrenamiento, longitud de contexto, resultados de benchmarks ni capacidades especificas mas alla de las etiquetas del repositorio. El modelo se distribuye bajo licencia lfm1.0 (licencia de Liquid AI), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (Liquid Foundation Model 2), transformer denso |
| Parametros totales | 2.697.198.592 (aprox. 2,7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | lfm1.0 (licencia de Liquid AI) |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |
| Tamano del repositorio | 24,3 GB |
| Cuantizador | mradermacher |
| Modelo base | AuroraSystem/Velary-2.0-alpha-Aurum-2.6B |
| Descargas | 1.837 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM2 de Liquid AI, segun las etiquetas del repositorio (lfm2, liquid). Se trata de un transformer denso con 2,7 mil millones de parametros, etiquetado como bilingue (ingles y ruso) y orientado a razonamiento (tag reasoning) y conversacion (tag conversational). La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

La informacion disponible no permite confirmar si la arquitectura incorpora mecanismos hibridos propios de la familia LFM2 (como capas de estado recurrente o atencion lineal), mas alla de la etiqueta generica lfm2. Cualquier afirmacion adicional sobre el proceso de entrenamiento seria especulativa y no se incluye en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles y ruso, segun los idiomas declarados.
- Razonamiento (tag reasoning en el repositorio), aunque sin especificacion del formato de razonamiento ni de si emplea etiquetas think.
- Modelo bilingue: soporte declarado de ingles y ruso.
- Uso conversacional multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional bilingue ingles-ruso: el modelo puede mantener dialogos multi-turno en ambos idiomas, aprovechando su etiqueta conversational y su naturaleza bilingue para atender usuarios en ingles y ruso con un unico modelo.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M (1,8 GB) o Q4_K_S (1,7 GB), es viable ejecutarlo en portatiles y equipos de sobremesa con GPU modesta o incluso en CPU mediante llama.cpp.
- Prototipado rapido de aplicaciones de razonamiento: al ser un modelo de 2,7B con etiqueta reasoning, sirve para experimentar con cadenas de razonamiento en entornos de desarrollo sin requerir infraestructura de servidor.
- Generacion de texto en entornos con memoria limitada: las cuantizaciones Q2_K (1,2 GB) y Q3_K_S (1,4 GB) permiten ejecutar el modelo en dispositivos con muy poca RAM/VRAM, como mini-PC o Raspberry Pi de gama alta.
- Traduccion y asistencia de redaccion ingles-ruso: su condicion de bilingue permite usarlo como apoyo en tareas de traduccion o redaccion tecnica entre ambos idiomas.
- Evaluacion y experimentacion con la familia LFM2: investigadores interesados en la arquitectura Liquid pueden usar esta cuantizacion para comparar el comportamiento del modelo frente a otras variantes LFM2 sin necesidad de descargar los pesos completos en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~1,2 GB; Q3_K_S ~1,4 GB; Q4_K_M ~1,8 GB; Q5_K_M ~2,0 GB; Q6_K ~2,3 GB; Q8_0 ~3,0 GB; f16 ~5,5 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: al ser un modelo de 2,7B, cabe en practicamente cualquier GPU consumer moderna. Una RTX 3060 de 12 GB, RTX 4060 de 8 GB o RTX 4090 pueden ejecutar incluso la cuantizacion f16 sin problemas. En GPUs de 4-6 GB (GTX 1650, RTX 3050) funcionan las cuantizaciones Q4 y Q5.
- Cabe en GPU consumer: si, en todas las cuantizaciones habituales (Q4_K_M en adelante) con GPUs de 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Velary-2.0-alpha-Aurum-2.6B (esta ficha) | 2,7B | no disponible | en, ru | lfm1.0 | GGUF, safetensors |
| Gemma 2 2B | 2,6B | 8K | multilingue | Gemma license | safetensors, GGUF |
| Qwen2.5 3B | 3,1B | 32K | multilingue (incl. en, ru) | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3,2B | 128K | multilingue | Llama 3.2 license | safetensors, GGUF |

Nota: los datos de los modelos comparativos proceden de sus fichas publicas conocidas; la comparacion de rendimiento no puede establecerse porque no hay benchmarks publicados para Velary-2.0-alpha-Aurum-2.6B.

## Limitaciones y advertencias

- Modelo en fase alpha: la version 2.0-alpha indica desarrollo temprano, por lo que puede presentar inestabilidad en la generacion, comportamiento inconsistente y cambios sustanciales en versiones posteriores.
- Informacion tecnica incompleta: no se documentan longitud de contexto, datos de entrenamiento, benchmarks ni capacidades de tool calling, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: inherente a modelos de este tamano y sin datos de evaluacion publicados que permitan cuantificarlo.
- Sesgos conocidos: no documentados; al ser un modelo bilingue en/ru, puede heredar sesgos de sus datos de entrenamiento (no disponibles).
- Restricciones de licencia: la licencia lfm1.0 (propiedad de Liquid AI) puede imponer condiciones al uso comercial; es necesario revisar el texto completo de la licencia antes de desplegarlo en produccion.
- Limitacion de idiomas: solo se declaran ingles y ruso; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sin garantias de soporte: al ser una cuantizacion de un modelo alpha de un autor independiente, no hay soporte oficial ni mantenimiento garantizado.
- Contexto desconocido: la ausencia de datos sobre la ventana de contexto impide planificar su uso en tareas que requieran documentos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Velary-2.0-alpha-Aurum-2.6B-GGUF
- Modelo base: https://huggingface.co/AuroraSystem/Velary-2.0-alpha-Aurum-2.6B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Velary-2.0-alpha-Aurum-2.6B-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Velary-2.0-alpha-Aurum-2.6B-GGUF
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
