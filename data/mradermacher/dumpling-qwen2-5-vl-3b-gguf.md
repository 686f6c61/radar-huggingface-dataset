# mradermacher/Dumpling-Qwen2.5-VL-3B-GGUF

## Resumen

Dumpling-Qwen2.5-VL-3B-GGUF es la version cuantizada en formato GGUF del modelo nbeerbower/Dumpling-Qwen2.5-VL-3B, un ajuste fino (DPO) del Qwen2.5-VL-3B-Instruct de Alibaba con capacidades multimodales (vision y lenguaje) y orientacion "uncensored". Lo produce mradermacher, autor conocido por publicar cuantizaciones GGUF de modelos abiertos para su uso en llama.cpp y entornos de consumo.

El modelo base tiene 3.085.938.688 parametros (aproximadamente 3B) y es un transformer multimodal de Qwen2.5-VL, disenado para tareas que combinan imagen y texto. La capa de ajuste fino se realizo con una docena de datasets DPO (GreatFirewall-DPO, Schule-DPO, Purpura-DPO, Arkhaios-DPO, HelpSteer2-DPO, Gutenberg-DPO, entre otros), lo que sugiere un entrenamiento orientado a reducir rechazos y moderacion excesiva en las respuestas.

Su relevancia actual reside en que permite ejecutar un modelo de vision-lenguaje de 3B en hardware de consumo mediante cuantizacion GGUF (desde 1,4 GB en Q2_K hasta 6,3 GB en f16), con licencia qwen-research heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen2.5-VL, derivado de Qwen2.5-VL-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes imatrix en el repo i1-GGUF) |
| Idiomas soportados | en |
| Licencia | qwen-research |
| Formato de pesos | GGUF (original en transformers/safetensors en nbeerbower/Dumpling-Qwen2.5-VL-3B) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen2.5-VL en su variante de 3B, con la arquitectura de vision-lenguaje de Qwen2.5-VL (codificador visual mas LLM de ~3.000 millones de parametros). No se dispone de detalles especificos del numero de capas, dimensiones o cabezas de atencion en la informacion proporcionada.

El ajuste fino DPO de nbeerbower se realizo sobre una mezcla de 12 datasets DPO: GreatFirewall-DPO, Schule-DPO, Purpura-DPO, Arkhaios-DPO, truthy-dpo-v0.1, physical-reasoning-dpo, Date-DPO-NoAsterisks, Prude-Phi3-DPO, HelpSteer2-DPO, gutenberg-dpo-v0.1, gutenberg2-dpo y gutenberg-moderne-dpo. No se han detallado hiperparametros, tokens de entrenamiento ni metodologia de RLHF mas alla del uso de DPO. La cuantizacion GGUF la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2, output_tensor_quantised 1). El repositorio especifica que las cuantizaciones con imatrix estan disponibles por separado en mradermacher/Dumpling-Qwen2.5-VL-3B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (tags: conversational, multimodal, uncensored).
- Procesamiento multimodal: entrada de imagenes combinada con texto, al heredar la arquitectura Qwen2.5-VL.
- Capacidades del Qwen2.5-VL-3B-Instruct base: razonamiento visual, comprension de imagenes, extraccion de informacion de documentos visuales, generacion de codigo y matematicas (capacidades heredadas del base, no documentadas explicitamente en esta ficha).
- Ajuste DPO orientado a reducir censura y rechazos en respuestas ("uncensored").
- Soporte de plantilla conversacional (tag conversational).
- Tool calling / function calling: no documentado en la informacion proporcionada; depende del modelo base.
- Modo think / razonamiento explicito: no documentado.
- Capacidades de audio: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en aplicaciones de escritorio: al ser un modelo de 3B en GGUF, puede desplegarse en un portatil con GPU consumer y usarse para describir imagenes, extraer texto de capturas o generar alt-text de forma local.
- Asistente visual offline con privacidad: al ejecutarse en local mediante llama.cpp, permite procesar imagenes medicas, documentos o capturas sin enviar datos a la nube, relevante cuando la confidencialidad impide usar APIs externas.
- Prototipado rapido de apps VLM: su tamano reducido (entre 1,4 GB y 2,3 GB en cuantizaciones Q4/Q5) permite iterar sobre prompts y pipelines multimodales en una sola GPU de gama media.
- Chat conversacional sin filtros restrictivos: el ajuste DPO sobre datasets como GreatFirewall-DPO o Date-DPO orienta el modelo a responder con menos rechazos, adecuado para entornos de investigacion que analizan el efecto de la moderacion en modelos abiertos.
- Generacion de texto creativo en ingles: los datasets Gutenberg-DPO (gutenberg-dpo-v0.1, gutenberg2-dpo, gutenberg-moderne-dpo) apuntan a mejorar la escritura narrativa, util para generacion de ficcion o guiones en ingles.
- Evaluacion academica de DPO en modelos multimodales pequenos: su combinacion de 12 datasets DPO sobre una misma base lo convierte en un sujeto de comparacion frente al Qwen2.5-VL-3B-Instruct sin ajustar, util para estudiar alineacion y trade-offs de helpfulness/harmlessness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,4 GB (Q2_K) y 6,3 GB (f16) solo para los pesos; hay que anadir overhead de contexto y del codificador visual. Para Q4_K_M (~2,0 GB) se recomiendan al menos 4 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100, H100 (las de mayor VRAM permiten contextos mas largos o cuantizaciones superiores).
- Cabe en GPU consumer: si, en practicamente cualquier GPU de 6 GB o mas usando cuantizaciones Q4_0/Q4_K_M; incluso en GPUs integradas o CPU via llama.cpp con cuantizaciones Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y otros backends compatibles con GGUF. La variante f16 o los pesos originales safetensors permiten despliegue con vLLM o TGI si el soporte para Qwen2.5-VL esta disponible.
- Latencia y throughput estimados: no disponible. Dependen de la cuantizacion, la GPU y el tipo de entrada multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dumpling-Qwen2.5-VL-3B-GGUF | 3,08B | no disponible | no disponible | qwen-research | GGUF, HF |
| Qwen2.5-VL-3B-Instruct | ~3B | no disponible | no disponible en esta ficha | qwen-research | HF, safetensors/GGUF |
| SmolVLM-2B (alternativa multimodal pequena) | ~2B | no disponible | no disponible en esta ficha | Apache 2.0 | HF, GGUF |
| PiperVLM / PaliGemma 3B (alternativas multimodales pequenas) | ~3B | no disponible | no disponible en esta ficha | variable | HF |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. Al ser un ajuste DPO "uncensored", puede producir respuestas potencialmente inapropiadas o sin filtros de seguridad; hay que tratarlo con cautela en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible. Los modelos de 3B suelen tener mayor tasa de alucinacion que modelos mas grandes, especialmente en tareas de vision complejas.
- Limitacion de idioma: solo ingles ("en"). No hay soporte documentado para espanol.
- Longitud de contexto: no especificada en la informacion; debe verificarse en el modelo base Qwen2.5-VL-3B-Instruct.
- Restricciones de licencia: la licencia qwen-research heredada del Qwen2.5-VL-3B-Instruct (con LICENSE en el repo de Qwen) limita el uso comercial en funcion de los terminos de Qwen Research License; hay que revisar dicha licencia antes de un despliegue en produccion.
- Ajuste DPO con datasets de terceros: la calidad y diversidad del ajuste no ha sido validada en benchmarks publicos en la informacion disponible.
- La cuantizacion Q2_K o Q3 puede degradar notablemente la calidad; los documentos recomiendan Q4_K_M o superior para un equilibrio calidad/tamano.
- Multimodalidad: no se han documentado en esta ficha pruebas especificas de calidad en tareas de vision tras el ajuste DPO; el ajuste DPO puede haber degradado capacidades visuales del base.
- Despliegue: para procesar imagenes hay que usar backends GGUF que soporten el proyector visual de Qwen2.5-VL (llama.cpp reciente); versiones antiguas no podran procesar imagenes.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/Dumpling-Qwen2.5-VL-3B-GGUF
- Modelo base: https://huggingface.co/nbeerbower/Dumpling-Qwen2.5-VL-3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Dumpling-Qwen2.5-VL-3B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Dumpling-Qwen2.5-VL-3B-GGUF
- Licencia Qwen2.5-VL-3B: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- FAQ de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets DPO usados: https://huggingface.co/datasets/nbeerbower/GreatFirewall-DPO, https://huggingface.co/datasets/nbeerbower/Schule-DPO, https://huggingface.co/datasets/nbeerbower/Purpura-DPO, https://huggingface.co/datasets/nbeerbower/Arkhaios-DPO, https://huggingface.co/datasets/jondurbin/truthy-dpo-v0.1, https://huggingface.co/datasets/antiven0m/physical-reasoning-dpo, https://huggingface.co/datasets/flammenai/Date-DPO-NoAsterisks, https://huggingface.co/datasets/flammenai/Prude-Phi3-DPO, https://huggingface.co/datasets/Atsunori/HelpSteer2-DPO, https://huggingface.co/datasets/jondurbin/gutenberg-dpo-v0.1, https://huggingface.co/datasets/nbeerbower/gutenberg2-dpo, https://huggingface.co/datasets/nbeerbower/gutenberg-moderne-dpo
