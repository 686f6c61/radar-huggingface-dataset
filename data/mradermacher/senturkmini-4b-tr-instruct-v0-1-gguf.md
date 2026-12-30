# mradermacher/SenturkMini-4B-TR-Instruct-v0.1-GGUF

## Resumen

SenturkMini-4B-TR-Instruct-v0.1-GGUF es la version cuantizada en formato GGUF de SenturkMini-4B-TR-Instruct-v0.1, un modelo de lenguaje de ~4.047 millones de parametros desarrollado por SenturkAI y orientado al idioma turco. La cuantizacion la ha realizado mradermacher, un operador conocido en el ecosistema de Hugging Face por publicar conversiones GGUF de modelos open source para su uso con llama.cpp y derivados.

El modelo base deriva de la familia Qwen3 (etiqueta "qwen3" en los metadatos) y ha sido ajustado especificamente para turco mediante un proceso que combina preentrenamiento continuado (CPT) y ajuste supervisado (SFT), segun las etiquetas de la model card. Esta disenado para entornos empresariales ("enterprise") con soporte de salida estructurada ("structured-output"), una ventana de contexto de 16K tokens y un tamano lo suficientemente reducido como para ejecutarse en hardware consumer.

Su relevancia radica en cubrir un nicho poco atendido: modelos pequenos, apache-2.0 y con buen rendimiento en turco, un idioma con menos representacion que ingles, espanol o chino en el ecosistema open source. La disponibilidad en GGUF con quantizaciones desde Q2_K (1,8 GB) hasta f16 (8,2 GB) facilita el despliegue local y en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (modelo denso) |
| Parametros totales | 4.047.207.936 (~4,05 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K tokens |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas; sin imatrix publicadas por el autor) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde safetensors via transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa heredada de Qwen3, con aproximadamente 4,05 mil millones de parametros. Segun las etiquetas de la model card, el ajuste se realizo en dos fases: preentrenamiento continuado (CPT) y ajuste supervisado (SFT), ambos orientados al idioma turco. No se detalla informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las etiquetas tambien indican optimizaciones orientadas a "structured-output" (probablemente soporte robusto de JSON o esquemas de salida) y a uso empresarial. La cuantizacion GGUF realizada por mradermacher es de tipo estatico, sin matices de imatrix disponibles en el momento de la publicacion; el autor indica que estas se publicarian solo bajo peticion expresa mediante Community Discussion.

## Capacidades

- Generacion de texto en turco, con calidad afinada para el idioma.
- Instrucciones conversacionales y seguimiento de directrices (SFT).
- Salida estructurada (structured output), adecuada para integracion con APIs y pipelines.
- Razonamiento multi-turno dentro de la ventana de 16K tokens.
- Compatibilidad con endpoints tipo OpenAI (tag "endpoints_compatible").
- Despliegue local con llama.cpp, Ollama y motores compatibles con GGUF.
- No se menciona explicitamente soporte de tool calling, vision, audio ni modo "thinking".

## Casos de uso

- Atencion al cliente en turco: gestion de conversaciones multi-turno con 16K tokens de contexto, suficiente para historiales largos y politicas internas embebidas en el prompt.
- Generacion de salidas estructuradas para integracion con backends: gracias al soporte de structured output, puede generar JSON validado para APIs internas, formularios o extraccion de datos.
- Clasificacion y enrutamiento de texto en turco: con 4B de parametros puede ejecutarse en CPU o GPU modesta para tareas de triage de correos, tickets o documentos.
- Asistente interno empresarial offline: despliegue con llama.cpp o Ollama en entornos con requisitos de privacidad y sin conexion a internet.
- Extraccion de informacion de documentos: pipelines que convierten texto libre en estructuras tabulares para sistemas ERP o CRM.
- Prototipado y evaluacion de sistemas multiagente en turco: por su tamano y licencia apache-2.0 es adecuado como componente base para agentes internos antes de escalar a modelos mayores.
- Educacion y formacion en IA en turco: modelo pequeno y abierto para practicas de fine-tuning y despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni evaluaciones especificas en turco. Tampoco se proporcionan comparaciones con modelos equivalentes.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (inferencia, sin overhead de KV cache para 16K de contexto):
  - Q2_K (~1,8 GB): ~2 GB VRAM o CPU-only.
  - Q3_K_M (~2,2 GB): ~2,5 GB VRAM.
  - Q4_K_M (~2,6 GB): ~3-3,5 GB VRAM, con margen para 16K de contexto en tarjetas de 8 GB.
  - Q5_K_M (~3,0 GB): ~3,5-4 GB VRAM.
  - Q6_K (~3,4 GB): ~4 GB VRAM.
  - Q8_0 (~4,4 GB): ~5-5,5 GB VRAM.
  - f16 (~8,2 GB): ~9-10 GB VRAM.
- GPU recomendadas: cualquiera con >= 8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para Q4_K_M-Q6_K. Para f16 se recomienda >= 12 GB (RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4).
- Cabe en GPU consumer sin problemas en cuantizaciones Q4_K_M a Q8_0; Q2_K y Q3 pueden ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF directamente (requeririan los pesos en safetensors del modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada. En funcion del hardware y la cuantizacion, un modelo 4B en GGUF suele ser viable en tiempo real en GPU consumer, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| SenturkMini-4B-TR-Instruct-v0.1-GGUF | ~4,05 B | 16K | Turco | Apache 2.0 | GGUF | Disponible |
| Qwen3 (base familiar) | Varios (1,7B-32B) | Hasta 32K+ | Multilingue | Apache 2.0 | safetensors, GGUF | Disponible (referencia arquitectonica) |
| Modelos 3-4B multilingues tipo Llama 3.2 3B o Gemma 2 2B | 2-3B | 8K-128K | Multilingues con turco limitado | Variadas | safetensors, GGUF | Disponibles |

No hay datos de benchmarks publicados para SenturkMini, por lo que la comparativa de rendimiento frente a alternativas como Llama 3.2 3B o Gemma 2 2B en turco no puede establecerse con rigor. La principal ventaja diferencial de SenturkMini es su especializacion en turco y el ajuste enterprise/structured-output, mientras que las alternativas suelen tener mejor cobertura multilingue pero menor afinidad por el turco.

## Limitaciones y advertencias

- Modelo especializado en turco: el rendimiento en otros idiomas, incluido el espanol, no esta documentado y probablemente sea limitado.
- Ventana de contexto de 16K: insuficiente para tareas que requieran documentos extensos o historiales muy largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas; la evaluacion debe hacerse en el caso de uso concreto.
- Riesgo de alucinacion inherente a modelos de 4B de parametros; en aplicaciones criticas se recomienda validacion de salidas.
- Las cuantizaciones Q2_K y Q3_K_M tienen perdida de calidad notable frente a Q4_K_M o superiores; el propio autor indica "lower quality" para Q3_K_M.
- Sin cuantizaciones imatrix publicadas: para aplicaciones sensibles a calidad en Q4 o inferiores, considerar Q5_K_M o Q6_K.
- Licencia apache-2.0: permite uso comercial con atribucion y avisos de cambios, pero el autor de la cuantizacion recomienda revisar tambien la licencia del modelo base original.
- Los datos de descargas y likes son cero en el momento del registro, lo que indica que el modelo es muy reciente y apenas ha sido validado por la comunidad.
- No se documenta soporte explicito de tool calling; si el caso de uso lo requiere, conviene verificar experimentalmente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/SenturkMini-4B-TR-Instruct-v0.1-GGUF
- Modelo base: https://huggingface.co/SenturkAI/SenturkMini-4B-TR-Instruct-v0.1
- Listado de quantizaciones: https://hf.tst.eu/model#SenturkMini-4B-TR-Instruct-v0.1-GGUF
- Guia de uso GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de quant types: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre quantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelo de mradermacher: https://huggingface.co/mradermacher/model_requests
