# mradermacher/Eurydice-24b-v1-GGUF

## Resumen

Eurydice-24b-v1 es un modelo de lenguaje de 23.572.403.200 parametros (aproximadamente 23,6 mil millones) desarrollado originalmente por aixonlab y publicado en Hugging Face. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, un conocido creador de cuantizaciones estaticas y con imatrix para la comunidad open source. El modelo base emplea la arquitectura Mistral, segun las etiquetas de la model card, y esta orientado a generacion de texto conversacional en ingles.

La relevancia de esta ficha radica en que facilita el despliegue local del modelo original en hardware de consumo mediante una amplia gama de cuantizaciones GGUF (desde Q2_K de 9,0 GB hasta Q8_0 de 25,2 GB), lo que permite ejecutar un modelo de casi 24 mil millones de parametros en GPUs consumer con suficiente VRAM. La licencia Apache 2.0 del modelo base y de la cuantizacion permite uso comercial sin restricciones adicionales.

No se dispone de informacion detallada sobre el entrenamiento, la composicion del dataset ni los benchmarks del modelo original en la informacion proporcionada; la model card del repositorio GGUF se limita a listar las cuantizaciones disponibles y las instrucciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta mistral en la model card) |
| Parametros totales | 23.572.403.200 (aprox. 23,6 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repositorio | 161,4 GB |
| Modelo base | aixonlab/Eurydice-24b-v1 |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La model card del repositorio GGUF identifica el modelo base como aixonlab/Eurydice-24b-v1 y lo etiqueta con mistral, lo que sugiere una arquitectura transformer decoder-only de la familia Mistral. Las etiquetas tambien mencionan unsloth y trl, herramientas habitualmente empleadas para fine-tuning eficiente y aprendizaje por refuerzo (RLHF/DPO), aunque no se especifica en la informacion proporcionada que tecnicas concretas se aplicaron ni en que proporcion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La cuantizacion GGUF realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), con una variante adicional con imatrix publicada en un repositorio separado que suele ofrecer mejor calidad por tamano.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational de la model card.
- Compatibilidad con text-generation-inference y transformers, segun las etiquetas del repositorio.
- Ejecucion mediante llama.cpp y derivados (Ollama, LM Studio, etc.) al estar en formato GGUF.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de chat conversacional en ingles: con la cuantizacion Q4_K_M (14,4 GB) el modelo puede ejecutarse en una GPU consumer de 16 GB o superior, ofreciendo respuestas conversacionales sin depender de APIs externas.
- Prototipado rapido de asistentes: al estar disponible en GGUF y ser compatible con llama.cpp y Ollama, permite iterar sobre prompts y flujos conversacionales en estaciones de trabajo sin infraestructura dedicada.
- Fine-tuning o evaluacion comparativa de cuantizaciones: las distintas variantes (Q2_K a Q8_0) permiten estudiar el impacto de la cuantizacion en la calidad de las respuestas para un mismo modelo base.
- Investigacion sobre modelos de ~24 B: util como referencia para comparar tecnicas de cuantizacion estatica frente a imatrix en tareas de generacion de texto.
- Generacion de texto en pipelines offline: integrable mediante llama.cpp en entornos sin conectividad, con la cuantizacion Q8_0 (25,2 GB) para maxima fidelidad respecto al modelo original.
- Educacion y divulgacion: el rango de cuantizaciones facilita demostraciones en hardware modesto (por ejemplo, Q2_K en 9,0 GB) para explicar el funcionamiento de modelos grandes cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q3_K_M ~11,6 GB; Q3_K_L ~12,5 GB; IQ4_XS ~13,0 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_S ~16,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB (cifras de tamano de fichero; la VRAM necesaria es algo superior por el contexto y los buffers de inferencia).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y hasta Q6_K con contexto moderado; RTX 3090/4080 (16-24 GB) para Q4_K_S/Q4_K_M; A100 40/80 GB o H100 para Q8_0 y contextos largos.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas para cuantizaciones Q4; las cuantizaciones Q2_K y Q3 pueden ejecutarse en GPUs de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en safetensors), transformers con el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eurydice-24b-v1 (GGUF) | ~23,6 B | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas e imatrix por mradermacher |
| Mistral Small 24B (referencia de familia) | ~24 B | no disponible | apache-2.0 (segun version) | safetensors, GGUF | Misma familia arquitectonica segun etiqueta mistral; datos de rendimiento no disponibles en esta ficha |
| Modelos de ~24 B de la comunidad | ~24 B | variable | variable | GGUF | Alternativas genericas; no se dispone de comparacion directa con benchmarks |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa fiable con alternativas concretas. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos de sesgo y toxicidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas en la informacion disponible.
- La longitud de contexto no esta documentada; conviene verificarla en el modelo base antes de usarlo en tareas de contexto largo.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base (aixonlab/Eurydice-24b-v1) por si hubiera condiciones adicionales.
- El repositorio tiene muy pocas descargas (70) y ningun like, lo que sugiere poca validacion comunitaria; conviene evaluar el modelo en el caso de uso concreto antes de desplegarlo.
- El tamano del repositorio (161,4 GB) implica que la descarga completa de todas las cuantizaciones es costosa; descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Eurydice-24b-v1-GGUF
- Modelo base: https://huggingface.co/aixonlab/Eurydice-24b-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Eurydice-24b-v1-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Eurydice-24b-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
