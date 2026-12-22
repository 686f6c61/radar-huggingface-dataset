# mradermacher/BgGPT-4-G4-31B-GGUF

## Resumen

BgGPT-4-G4-31B-GGUF es la version cuantizada en formato GGUF del modelo BgGPT-4-G4-31B, desarrollado originalmente por el INSAIT-Institute y convertido a GGUF por mradermacher. Se trata de un modelo conversacional de aproximadamente 30,7 mil millones de parametros orientado a bulgaro e ingles, con capacidades declaradas de razonamiento y decodificacion especulativa. La nomenclatura "G4" sugiere que deriva de la familia Gemma 4 de Google, tal como refleja el enlace a la licencia de Gemma 4 incluido en la model card.

El modelo resulta relevante para la comunidad hispanohablante y europea porque cubre una lengua de bajos recursos como el bulgaro con un modelo grande de codigo abierto bajo licencia Apache 2.0, algo poco frecuente. La version GGUF facilita su despliegue en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF, sin necesidad de GPUs de datacenter.

La ficha se centra en la version GGUF publicada por mradermacher, que incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de ficheros mmproj para capacidades multimodales, lo que indica que el modelo base soporta entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun la nomenclatura y la licencia referenciada); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; quants ponderados/imatrix en el repo i1-GGUF |
| Idiomas soportados | bulgaro (bg) e ingles (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los metadatos indican que pertenece a la familia Gemma 4 (etiqueta `gemma4` y enlace a la licencia de Gemma 4) y que es un modelo conversacional con capacidades de razonamiento y decodificacion especulativa. El numero de parametros (30,7 B) corresponde a un modelo denso de gran tamano, aunque no se confirma si emplea mezcla de expertos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del cuantizador no incluye informacion de entrenamiento; seria necesario consultar la ficha del modelo base (INSAIT-Institute/BgGPT-4-G4-31B) para obtener esos detalles.

## Capacidades

- Generacion de texto conversacional en bulgaro e ingles.
- Razonamiento, segun la etiqueta `reasoning` de la model card (se mencionan etiquetas think en el modelo base).
- Capacidades multimodales: la presencia de ficheros `mmproj` (Q8_0 y f16) indica soporte de entrada de imagen en el modelo base.
- Decodificacion especulativa, segun la etiqueta `speculative-decoding`, lo que puede acelerar la inferencia cuando se combina con un modelo draft.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servidores tipo OpenAI API.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a bulgaro e ingles segun los metadatos.

## Casos de uso

- Atencion al cliente en bulgaro: el modelo puede gestionar conversaciones multi-turno en bulgaro con calidad superior a modelos multilingues genericos, al estar especializado en esa lengua. Su tamano de 30 B permite respuestas coherentes en dominios como banca, telecomunicaciones o administracion publica bulgara.
- Traduccion y localizacion bulgaro-ingles: util para pipelines de traduccion automatica o revision de contenidos bilingues, aprovechando que el modelo cubre ambos idiomas de forma nativa.
- Analisis de documentos con imagenes: gracias a los ficheros mmproj, puede procesar capturas, formularios o documentos escaneados en entornos donde se requiera extraccion de informacion visual junto con texto.
- Asistentes de codigo en entornos bilingues: aunque no se confirma soporte especifico de codigo, su tamano y capacidades de razonamiento lo hacen apto para generar y revisar codigo en proyectos con documentacion en bulgaro e ingles.
- Despliegue en servidores locales con llama.cpp u Ollama: la version GGUF permite ejecutar el modelo en infraestructura propia sin depender de APIs externas, relevante para organizaciones con requisitos de soberania de datos en Bulgaria o la UE.
- Prototipado rapido de aplicaciones conversacionales: la disponibilidad de cuantizaciones desde Q2_K (12 GB) hasta Q8_0 (32,7 GB) permite elegir el equilibrio entre calidad y recursos segun el hardware disponible.
- Investigacion en procesamiento de lenguaje natural para lenguas eslavas: el modelo sirve como base para fine-tuning o evaluacion en tareas de PLN en bulgaro, un idioma con menos recursos que el ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~12 GB, Q3_K_S ~13,9 GB, Q3_K_M ~15,4 GB, Q3_K_L ~16,7 GB, IQ4_XS ~17 GB, Q4_K_S ~17,9 GB, Q4_K_M ~18,8 GB, Q5_K_S ~21,4 GB, Q5_K_M ~21,9 GB, Q6_K ~25,3 GB, Q8_0 ~32,7 GB. A estos valores hay que sumar el espacio para el contexto KV cache y, si se usa vision, el mmproj (~0,9-1,3 GB).
- GPU recomendadas: para Q4_K_M (18,8 GB) se necesita al menos una GPU de 24 GB como RTX 4090 o A10G; para Q8_0 (32,7 GB) se recomienda A100 40 GB, H100 o dos RTX 4090. Para cuantizaciones Q2_K-Q3_K puede caber en GPUs de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q5_K_M aproximadamente; en GPUs de 16 GB solo con cuantizaciones bajas (Q2_K a Q3_K_L).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (por ejemplo, llama-cpp-python o vLLM con soporte GGUF experimental). El modelo base puede desplegarse con transformers, TGI o vLLM en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BgGPT-4-G4-31B-GGUF (este) | ~30,7 B | no disponible | bg, en | Apache 2.0 | GGUF |
| Gemma 2 27B | 27 B | 8K | multilingue | Gemma License | safetensors, GGUF |
| Mistral Small 24B | 24 B | 32K | multilingue | Apache 2.0 | safetensors, GGUF |
| Qwen 2.5 32B | 32,5 B | 128K | multilingue | Apache 2.0 | safetensors, GGUF |

La comparativa se basa en modelos de tamano similar; no se dispone de datos de rendimiento comparativo para BgGPT-4-G4-31B. Su principal diferenciador es la especializacion en bulgaro, mientras que los alternativas son modelos multilingues genericos. La licencia Apache 2.0 con enlace a la licencia de Gemma 4 introduce cierta ambiguedad sobre las condiciones reales de uso comercial, que conviene verificar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en bulgaro e ingles, puede presentar sesgos culturales y linguisticos propios de esos datos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de 30 B, puede producir contenido plausible pero incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: solo se declaran bulgaro e ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior. La longitud de contexto no se especifica.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el enlace a la licencia de Gemma 4 sugiere que el modelo base puede estar sujeto a terminos adicionales de Google. Es necesario revisar la licencia del modelo base antes de uso comercial.
- Caveats para produccion: las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; para produccion se recomienda Q4_K_M o superior. La decodificacion especulativa requiere un modelo draft adicional. La presencia de mmproj implica que el soporte multimodal depende del runtime utilizado (llama.cpp con soporte de vision).
- El repositorio ocupa 213,9 GB, lo que puede dificultar la descarga completa; se recomienda descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BgGPT-4-G4-31B-GGUF
- Modelo base: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/BgGPT-4-G4-31B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#BgGPT-4-G4-31B-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
