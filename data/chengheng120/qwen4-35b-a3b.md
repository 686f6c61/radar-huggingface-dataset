# chengheng120/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) publicado en el Hub de Hugging Face por el usuario chengheng120, con licencia Apache 2.0. Segun la model card, forma parte de la serie abierta Qwen4 y se presenta como una variante de 35B de parametros totales con 3B activos por token, mas 20B adicionales en embeddings n-gram y 2B en un modulo de Multi-Token Prediction (MTP). El pipeline declarado es image-text-to-text, lo que indica que incorpora un codificador de vision.

La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un patron hibrido de 40 capas, lo que reduce el coste de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo y tareas profesionales, con enfasis declarado en eficiencia de tokens y velocidad de generacion.

Es relevante porque propone una arquitectura MoE ultra-dispersa (256 expertos, 8 enrutados mas 1 compartido por token) con MTP y embeddings n-gram, un diseno que busca rebajar el coste por tarea sin aumentar el consumo de acelerador. No obstante, la ficha se basa exclusivamente en los metadatos del Hub y en la model card; no hay informacion independiente sobre calidad, entrenamiento ni evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con Gated Residual y MTP |
| Parametros totales | 35B (lenguaje) + 20B (embeddings n-gram) + 2B (MTP); metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un LM causal con codificador de vision. El backbone tiene 40 capas con un layout hibrido de 10 bloques, cada uno compuesto por tres sub-bloques de Gated DeltaNet seguidos de MoE y un sub-bloque de Qwen Sparse Attention seguido de MoE. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de Q y 2 de KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512. La dimension oculta es 2048, el embedding de tokens es de 248.320 (con padding) y existe un embedding n-gram de 10.000.000 de bigramas/trigramas en la capa 2. El bloque Gated Residual tiene 4 ramas y rango de cuello de botella 256. El modulo MTP consta de una capa entrenada con multiples pasos y, segun la model card, se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin cambiar los pesos principales.

Sobre el entrenamiento, la model card solo indica que hubo pre-entrenamiento y post-entrenamiento. No se especifican el numero de tokens, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detallan los datos del codificador de vision.

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con evaluacion de tareas visuales como ChartoGraphy.
- Generacion de codigo y tareas de desarrollo, incluyendo frontend, modelado 3D y desarrollo de videojuegos segun la model card.
- Capacidades agenticas de largo horizonte: la model card cita benchmarks como Terminal Bench 4.1, FrontierCode-AA 2.0, AutomationBench-AA, APEX-Agents v1.1 y Work360.
- Modo de razonamiento con niveles de esfuerzo ("effort levels") y thinking mas conciso segun el autor.
- Multi-Token Prediction (MTP) para acelerar la decodificacion.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no se detalla en la informacion disponible, aunque la model card menciona herramientas integradas en el servicio Qwen Cloud.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar, reduciendo la perdida de contexto en soporte tecnico.
- Analisis de documentos e imagenes: al aceptar entrada image-text-to-text, es adecuado para extraer informacion de graficos, capturas de pantalla y documentos escaneados junto con texto, por ejemplo en revision de informes financieros.
- Generacion de codigo en produccion: su orientacion a tareas de desarrollo (frontend, 3D, videojuegos) y su compatibilidad con vLLM y SGLang permiten integrarlo en pipelines de CI/CD para generacion y revision de codigo.
- Agentes autonomos de largo horizonte: los benchmarks citados (Terminal Bench, APEX-Agents, AutomationBench) apuntan a tareas de automatizacion multi-paso, como ejecucion de comandos en terminal o gestion de flujos de trabajo profesionales.
- Analisis de repositorios y bases de codigo completas: la ventana de un millon de tokens permite cargar repositorios enteros para busqueda, refactorizacion y explicacion de codigo.
- Asistente de conocimiento profesional: la model card menciona Work360 como benchmark de flujos industriales y profesionales, lo que sugiere uso en tareas de conocimiento estructurado (informes, analisis, resumenes).
- Despliegue local y autoalojado: el diseno MoE con 3B activos y atencion lineal reduce el coste de inferencia, lo que lo hace viable en infraestructura propia para equipos que no quieren depender de API.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y cita fuentes externas (Artificial Analysis, Mercor, Work360, ChartoGraphy), pero no presenta los valores numericos en texto. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, con 35B de parametros de lenguaje mas 20B de embeddings n-gram y 2B de MTP, en precision bf16 el peso completo ronda los 110-115 GB (el repo ocupa 113,7 GB); en cuantizacion de 8 bits se situaria en torno a 55-60 GB y en 4 bits alrededor de 28-30 GB, aunque estos valores son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un despliegue en bf16 requeriria multiples GPU de clase A100/H100 (80 GB) o similar; el modelo activa solo 3B por token, lo que reduce el coste computacional frente a un denso de 35B.
- Cabe en GPU de consumo: no confirmado. Con cuantizacion agresiva (4 bits) podria aproximarse a GPUs de 24-32 GB, pero no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la informacion proporcionada. La model card menciona Qwen4-Max (modelo insignia de la serie, ultra-disperso) y Qwen3.8-Flash-Next como referencias de la misma familia, pero no aporta especificaciones comparativas de parametros, contexto ni rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No hay informacion sobre sesgos demograficos, culturales o linguisticos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo LM generativo, existe riesgo, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la ventana es de 1.048.576 tokens, pero no se especifica el rendimiento real en el extremo de esa ventana ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar los terminos del servicio Qwen Cloud si se usa la API oficial.
- Caveats para produccion: el autor recomienda frameworks de serving dedicados (SGLang, vLLM, TokenSpeed) y advierte que la eficiencia varia entre ellos. El modulo MTP se actualizo sin cambiar pesos principales, lo que puede afectar a la reproducibilidad de resultados entre versiones. El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia comunitaria de validacion independiente. El identificador del autor (chengheng120) no coincide con el canal oficial de Qwen, por lo que conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- No se detallan los datos de entrenamiento ni los metodos de alineamiento, lo que limita la evaluacion de riesgos de seguridad y sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/chengheng120/Qwen4-35B-A3B
- Qwen Cloud (servicio API oficial citado): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
