# mradermacher/70B-L3.3-Cirrus-x1-GGUF

## Resumen

70B-L3.3-Cirrus-x1-GGUF es la distribucion en formato GGUF del modelo 70B-L3.3-Cirrus-x1, un fine-tune de Llama 3.3 70B publicado por Sao10K y cuantizado por mradermacher. El modelo original parte de la arquitectura transformer densa de Llama 3.3 70B (70.553.706.560 parametros) y se ha ajustado con entrenamiento supervisado (tag `generated_from_trainer`), orientandose a uso conversacional en ingles. Esta publicacion concreta no es un modelo nuevo, sino un conjunto de cuantizaciones estaticas pensadas para ejecutar el modelo en hardware mas modesto mediante llama.cpp y ecosistemas compatibles.

La relevancia de esta ficha radica en que permite desplegar un modelo de 70B en infraestructura local o en GPUs de consumo, a costa de perder precision numerica. El repositorio incluye cuantizaciones desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), con opciones intermedias IQ4_XS y Q4_K_M que suelen ofrecer el mejor equilibrio tamano/calidad. Existe ademas un repositorio hermano con cuantizaciones ponderadas/imatrix (i1-GGUF) que el autor recomienda para mayor calidad a igual tamano.

La licencia es llama3.3, heredada del modelo base, y el idioma declarado es unicamente ingles. No se dispone de informacion sobre contexto, datos de entrenamiento ni benchmarks en la documentacion proporcionada, por lo que muchos campos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3 70B; detalles no disponibles) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1/imatrix en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Llama 3.3 70B, un transformer denso de 70.553.706.560 parametros. La model card del repositorio GGUF no aporta detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico indicio es la etiqueta `generated_from_trainer`, que sugiere un ajuste supervisado sobre el modelo base. No se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible.

La aportacion de esta publicacion es puramente de cuantizacion: mradermacher ha generado cuantizaciones estaticas (sin calibracion imatrix) del modelo original. El autor indica que las cuantizaciones ponderadas/imatrix estan en un repositorio aparte y que los quants IQ suelen ser preferibles a los no-IQ de tamano similar. No se especifica el metodo exacto de conversion mas alla de `convert_type: hf` y `quantize_version: 2`.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.3 70B (no verificados en esta ficha).
- Capacidades de codigo y matematicas presumiblemente heredadas del base, aunque no documentadas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Despliegue local de un modelo de 70B en estaciones de trabajo con GPU de consumo: usando Q4_K_M (42,6 GB) o IQ4_XS (38,4 GB) se puede ejecutar en configuraciones con 48 GB de VRAM o mediante offload parcial a CPU con llama.cpp.
- Asistentes conversacionales en ingles autoalojados: el modelo esta orientado a dialogo y puede integrarse en aplicaciones de chat internas donde no se quiera enviar datos a APIs externas.
- Prototipado e investigacion de fine-tunes de Llama 3.3: sirve para evaluar el comportamiento del fine-tune de Sao10K sin necesidad de descargar los safetensors completos (481,3 GB de repo).
- Generacion de texto creativo y roleplay: el linaje Sao10K suele asociarse a este tipo de ajustes, aunque la model card no lo confirma explicitamente; conviene validarlo con pruebas propias.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un espectro amplio (Q2_K a Q8_0) para medir la degradacion de calidad segun el nivel de cuantizacion en tareas concretas.
- Inferencia en entornos con CPU y RAM abundante: las cuantizaciones Q2_K y Q3_K permiten ejecutar el modelo con llama.cpp en servidores sin GPU dedicada, a costa de menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de archivo, requiere margen adicional para contexto y KV cache):
  - Q2_K: ~26,5 GB
  - Q3_K_M: ~34,4 GB
  - IQ4_XS: ~38,4 GB
  - Q4_K_M: ~42,6 GB
  - Q5_K_M: ~50,0 GB
  - Q6_K: ~58,0 GB
  - Q8_0: ~75,1 GB
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0 sin offload; 2x RTX 4090 (48 GB) para Q4_K_M/IQ4_XS; RTX 3090/4090 individuales solo con offload parcial a CPU.
- Cabe en GPU de consumo: parcialmente. Q4_K_M requiere ~43 GB, por lo que no cabe en una sola GPU de 24 GB; es viable con dos RTX 4090 o con offload a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| 70B-L3.3-Cirrus-x1-GGUF (este) | 70,55B | no disponible | llama3.3 | GGUF | Fine-tune de Llama 3.3 70B, solo ingles |
| Llama 3.3 70B Instruct | 70,55B | 128K (segun documentacion de Meta) | llama3.3 | safetensors, GGUF | Modelo base oficial, multilingue |
| mradermacher/70B-L3.3-Cirrus-x1-i1-GGUF | 70,55B | no disponible | llama3.3 | GGUF (imatrix) | Misma base, cuantizaciones ponderadas de mayor calidad |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la model card.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; el autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como opcion rapida.
- La licencia llama3.3 impone restricciones de uso comercial heredadas de Llama 3.3; es necesario revisar los terminos de la licencia de Meta antes de desplegar en produccion.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del fine-tune.
- El repositorio ocupa 481,3 GB; conviene descargar solo la cuantizacion necesaria.
- El modelo base es un fine-tune de terceros (Sao10K) sin documentacion tecnica detallada en esta publicacion; la calidad final depende del ajuste original, no verificable aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/70B-L3.3-Cirrus-x1-GGUF
- Modelo base: https://huggingface.co/Sao10K/70B-L3.3-Cirrus-x1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/70B-L3.3-Cirrus-x1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#70B-L3.3-Cirrus-x1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
