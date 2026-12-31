# mradermacher/SixanAI-Pro-1-GGUF

## Resumen
SixanAI-Pro-1-GGUF es la distribucion cuantizada en formato GGUF del modelo SixanAI-Pro-1, publicada por el usuario mradermacher. El modelo original lo desarrolla SixanAI y esta etiquetado con la familia gemma4, lo que indica que se construye sobre una arquitectura tipo Gemma 4, con tecnicas de ajuste fino LoRA/DoRA y TRL segun las etiquetas del repositorio. Esta pensado para generacion de texto conversacional multilingue y su relevancia ahora radica en que permite ejecutar localmente un modelo grande (con versiones desde 4,5 GB) en hardware de consumo gracias a la cuantizacion.

El repositorio ofrece 12 cuantizaciones estaticas (de Q2_K a f16) mas dos suplementos multimodales mmproj (f16 y Q8_0), lo que sugiere que el modelo base tiene capacidades de vision. El modelo esta disponible bajo licencia Apache 2.0, lo que facilita su uso comercial. Las especificaciones completas del modelo original (parametros, contexto, datos de entrenamiento) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de familia Gemma 4 (segun etiqueta gemma4); detalles especificos no disponibles |
| Parametros totales | no disponible (recuento sin verificar; no inferible del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas mmproj-Q8_0 y mmproj-f16 para multimodal |
| Idiomas soportados | multilingue (sin lista detallada disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/peft |

## Arquitectura y entrenamiento
El modelo base SixanAI-Pro-1 esta etiquetado como perteneciente a la familia gemma4 y como resultado de ajuste fino con PEFT, DoRA y TRL. Esto indica una arquitectura transformer con ajuste parametrizado eficiente sobre un modelo preentrenado de la familia Gemma, posiblemente con capacidades multimodales dado que el repositorio GGUF incluye ficheros mmproj (suplementos de proyeccion multimodal).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas especificas del modelo original.

## Capacidades
- Generacion de texto conversacional (etiqueta conversational).
- Capacidad multimodal probable: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16 como suplementos multimodales, lo que indica soporte de entrada de imagen y audio/video segun el formato mmproj de llama.cpp.
- Capacidades multilingues (etiqueta multilingual, sin lista de idiomas confirmada).
- Compatible con text-generation-inference y transformers.
- El ajuste mediante DoRA/LoRA sugiere especializacion afinada sobre el modelo base Gemma 4.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion.

## Casos de uso
- Chat conversacional local en equipos de sobremesa: las cuantizaciones Q4_K_M (5,4 GB) y Q5_K_M (5,8 GB) permiten ejecutar el modelo en GPUs de consumo de 8 GB o mediante CPU+RAM en portatiles, ofreciendo un asistente conversacional multilingue sin conexion a la nube.
- Procesamiento multimodal en local: los ficheros mmproj permiten pasar imagenes a modelos GGUF en llama.cpp, apto para clasificacion de imagenes, extraccion de texto de capturas o analisis de documentos visuales en entornos privados.
- Prototipado de aplicaciones de IA en entornos sin GPU: la cuantizacion Q2_K (4,5 GB) permite ejecutar inferencia en CPU con llama.cpp o Ollama para pruebas de concepto y desarrollos en equipos modestos.
- Despliegue con vLLM o TGI: el formato GGUF es compatible con text-generation-inference y llama.cpp, permitiendo montar endpoints compatibles en infraestructura propia bajo licencia Apache 2.0 sin restricciones comerciales.
- Generacion de texto multilingue en servidores on-premise: para organizaciones que requieren residencia de datos y no pueden enviar contenido a APIs externas, la licencia Apache 2.0 y el formato GGUF permiten despliegue en servidores propios.
- Integracion en pipelines de agentes propios: si el modelo base expone tool calling (no confirmado en la informacion), las cuantizaciones Q6_K (6,3 GB) y Q8_0 (8,1 GB) preservarian mejor la calidad para razonamiento y llamadas a funciones en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, sin KV cache): Q2_K 4,5 GB; Q4_K_M 5,4 GB; Q5_K_M 5,8 GB; Q6_K 6,3 GB; Q8_0 8,1 GB; f16 15,0 GB. Anadir memoria para contexto y cache KV segun longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M/Q5_K_M, GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 3080) o superiores; para Q8_0, 12 GB o 16 GB; para f16, 24 GB (RTX 4090, A100 40 GB).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, y en GPUs de 8 GB con cuantizaciones Q2_K-Q4_K_S (riesgo de offload parcial de KV cache).
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI), y en general cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SixanAI-Pro-1-GGUF | no disponible | no disponible | apache-2.0 | GGUF | Hugging Face (mradermacher) |
| SixanAI-Pro-1 (base) | no disponible | no disponible | apache-2.0 | transformers/peft | Hugging Face (SixanAI) |
| SixanAI-Pro-1-i1-GGUF | no disponible | no disponible | apache-2.0 | GGUF imatrix | Hugging Face (mradermacher) |
| Otros modelos de la familia Gemma 4 cuantizados | no disponible en la informacion | no disponible | Apache 2.0 (Gemma) | GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos concretos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion; se recomienda evaluar sesgos en el modelo base SixanAI-Pro-1.
- Riesgo de alucinacion: inherente a modelos de lenguaje conversacionales; las cuantizaciones de baja precision (Q2_K, Q3_K_S) incrementan degradacion de calidad.
- Limitaciones de contexto o idioma: lista de idiomas no confirmada; el contexto maximo no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; revisar terminos del modelo base original si los hubiera.
- Caveat de produccion: las cuantizaciones Q2_K y Q3 recomendadas como "lower quality" en la model card pueden degradar significativamente el rendimiento; preferir Q4_K_M o superiores para produccion. El recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir VRAM.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/SixanAI-Pro-1-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Pro-1
- Cuantizaciones iterativas (imatrix): https://huggingface.co/mradermacher/SixanAI-Pro-1-i1-GGUF
- Pagina de descargas: https://hf.tst.eu/model#SixanAI-Pro-1-GGUF
- FAQ/requests del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
