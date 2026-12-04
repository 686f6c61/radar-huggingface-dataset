# mradermacher/lion-gemma-7b-cn-GGUF

## Resumen

lion-gemma-7b-cn-GGUF es la version cuantizada en formato GGUF del modelo KeyonZeng/lion-gemma-7b-cn, un ajuste fino del modelo base Gemma de 7B de Google. La cuantizacion la ha realizado mradermacher, un conocido publicador de versiones GGUF de modelos open source, que distribuye los pesos en multiples niveles de compresion (desde Q2_K hasta f16) bajo licencia Apache 2.0.

El modelo base es un fine-tuning de Gemma-7B orientado a conversacion y con soporte para ingles y chino. Con 8.537.680.896 parametros totales (aproximadamente 8,5B, coherente con la arquitectura Gemma de 7B), el modelo esta pensado para su uso en entornos de inferencia local mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B afinado en chino e ingles en hardware de consumo, gracias a las cuantizaciones que reducen el peso desde 17,2 GB en f16 hasta 3,6 GB en Q2_K. No obstante, la informacion publicada por el autor es muy limitada: no se detallan datos de entrenamiento, benchmarks ni capacidades especificas, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Gemma-7B, segun el modelo base) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma-7B de Google, un transformer decoder-only con atencion multi-cabeza y normalizacion RMSNorm, segun la especificacion publica del modelo Gemma. El modelo lion-gemma-7b-cn es un ajuste fino realizado por KeyonZeng sobre dicha base, orientado a conversacion y con enfasis en chino e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT.

La version aqui descrita es una cuantizacion estatica (static quants) realizada por mradermacher mediante herramientas de conversion a GGUF. Segun la model card, no se han publicado cuantizaciones ponderadas ni con imatrix para este modelo en el momento de la publicacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento basico y respuesta a instrucciones (modelo afinado para conversacion).
- Soporte multilingue limitado a en y zh.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo thinking.
- Compatible con endpoints (tag endpoints_compatible) para despliegue en infraestructuras de inferencia estandar.

## Casos de uso

- Chatbot local en ingles y chino: el modelo puede gestionar conversaciones multi-turno en un equipo de sobremesa con GPU de consumo, usando la cuantizacion Q4_K_M (5,4 GB) para un equilibrio entre calidad y velocidad.
- Prototipado rapido de asistentes bilingues: gracias a su tamano de 7B y a las cuantizaciones ligeras (Q3_K_S, 4,1 GB), permite iterar en el diseno de prompts sin necesidad de infraestructura cloud.
- Inferencia en el borde (edge): la version Q2_K (3,6 GB) cabe en dispositivos con poca VRAM o incluso en CPU, adecuada para demos y pruebas de concepto.
- Traduccion y generacion de contenido en chino: el ajuste fino sobre Gemma orientado a chino lo hace util para tareas de redaccion y resumen en ese idioma.
- Educacion e investigacion: permite estudiar el comportamiento de un modelo de 7B afinado y cuantizado sin costes de API, util para comparativas academicas.
- Despliegue en pipelines de CI/CD para pruebas de regresion de prompts: al ser GGUF y ligero, puede integrarse en tests automatizados de calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,6 GB (Q2_K) y 17,2 GB (f16), pasando por 5,4 GB (Q4_K_M) y 9,2 GB (Q8_0).
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4/Q5; RTX 4090 o A100 para f16 o Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; las versiones Q2_K y Q3_K_S pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base tambien es compatible con transformers y vLLM (via safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lion-gemma-7b-cn-GGUF | 8,5B | no disponible | en, zh | apache-2.0 | GGUF |
| Gemma-7B (base) | 8,5B | 8K (segun especificacion publica de Gemma) | multilingue | Gemma Terms | safetensors |
| Qwen2.5-7B-Instruct | 7,6B | 128K | multilingue | Apache 2.0 | safetensors, GGUF |
| Mistral-7B-Instruct | 7,2B | 32K | en | Apache 2.0 | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo lion-gemma-7b-cn para contrastar con las alternativas. La principal diferencia frente a Qwen2.5-7B-Instruct y Mistral-7B-Instruct es la falta de documentacion sobre contexto y benchmarks, asi como su enfoque especifico en chino e ingles.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan datos de entrenamiento, contexto, benchmarks ni capacidades especificas, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion: como todo modelo generativo de 7B, puede producir informacion falsa, especialmente sin datos de evaluacion publicados.
- Sesgos conocidos: no documentados; al derivar de Gemma, puede heredar sesgos del modelo base y del dataset de ajuste fino.
- Limitacion de idiomas: solo se declaran en y zh; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la cuantizacion se distribuye como apache-2.0, pero el modelo base Gemma tiene sus propios terminos de uso (Gemma Terms of Use), que pueden imponer restricciones adicionales para uso comercial. Conviene revisar ambos.
- Cuantizaciones bajas (Q2_K, Q3_K_M) degradan la calidad; la model card advierte que Q3_K_M es de "lower quality".
- No hay cuantizaciones imatrix disponibles, lo que puede limitar la calidad en tamanos pequenos frente a otros modelos.
- El repo ocupa 77 GB, lo que implica descargas grandes si se quieren todas las variantes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/lion-gemma-7b-cn-GGUF
- Modelo base: https://huggingface.co/KeyonZeng/lion-gemma-7b-cn
- Pagina de overview del autor: https://hf.tst.eu/model#lion-gemma-7b-cn-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
