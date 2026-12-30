# hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF es una coleccion de cuantizaciones GGUF de asignacion por tensor y con restriccion de presupuesto (budget-constrained) del modelo base hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated, un modelo de 31.352.980.480 parametros (~31,35 B) de la familia Mistral, derivado a su vez mediante tecnicas de abliteration ("Heretic" y "BERT-Abliterated") para reducir rechazos y sesgos de alineamiento. Lo publica el usuario hf92739 y se distribuye con licencia Apache 2.0.

El valor diferencial de esta publicacion no es el modelo en si, sino el metodo de cuantizacion: se ha utilizado la herramienta open source `knapquant` (MissingPackage/knapquant), que elige automaticamente un tipo GGUF por tensor (desde IQ2_XXS hasta Q8_0) para ajustarse exactamente a un presupuesto de bytes minimizando el dano predicho. El flujo sigue la receta que ISTA-DASLab describe para sus publicaciones GSQ + RCO: base de datos por tensor, busqueda con presupuesto y ensamblado final. El resultado es un GGUF estandar ejecutable en llama.cpp sin cambios, con trazabilidad reproducible.

Es relevante ahora porque el repositorio ocupa 13,5 GB, lo que permite ejecutar un modelo de ~31 B en hardware de consumo de gama alta mediante cuantizaciones agresivas, y porque el pipeline es completamente reproducible y auditable (se guardan tipos por tensor y estadisticas de error). El modelo tiene 2.704 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (según tags del repositorio; detalles de capas y atencion no disponibles) |
| Parametros totales | 31.352.980.480 (~31,35 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Asignacion por tensor entre IQ2_XXS y Q8_0 (tipos individuales por mapa de asignacion no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Mistral, segun los tags del repositorio. El sufijo del nombre indica dos etapas de modificacion: "Heretic" y "BERT-Abliterated", que en la practica de la comunidad corresponden a tecnicas de abliteration para eliminar direcciones de rechazo del espacio de activaciones y reducir el comportamiento de negativa ante peticiones. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion esta en la cuantizacion. El proceso documentado por el autor consta de cinco pasos: (1) cuantizar cada tensor individualmente en todos los tipos disponibles (IQ2_XXS a Q8_0) usando una importance matrix y llama-quantize estandar, guardando tipos y estadisticas de error; (2) evaluar el modelo en precision completa contra un conjunto de evaluacion y guardar los logits; (3) medir la tasa de KL de cada tensor cuantizado frente al modelo completo; (4) generar mapas de asignacion para distintos presupuestos de bytes con un solver de mochila (knapsack) denominado mkcp; (5) ensamblar los tensores en un GGUF estandar segun el mapa calibrado por coste. El autor indica explicitamente que no se aplica RCO ni GSQ. Las matrices de calibracion y datasets asociados son OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext.

## Capacidades

- Generacion de texto conversacional (tag "conversational" y "endpoints_compatible").
- Razonamiento, codigo y matematicas: capacidades esperables de un modelo Mistral de 31 B, aunque no documentadas explicitamente en la informacion disponible.
- Reduccion de rechazos y filtros de seguridad por el proceso de abliteration aplicado al modelo base.
- Compatible con endpoints estandar de llama.cpp y servidores de inferencia GGUF.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio, modo thinking: no disponible.

## Casos de uso

- Ejecucion local de un modelo de ~31 B en estacion de trabajo o servidor con GPU de 24 GB: con un GGUF de 13,5 GB y cuantizaciones IQ2_XXS a Q8_0 por tensor, el modelo carga en una RTX 4090 o RTX 3090 con offload parcial o total, evitando depender de APIs.
- Generacion creativa y narrativa sin filtros estrictos: el proceso de abliteration y la calibracion con SaladTechnologies/fiction-1b hacen que el modelo sea adecuado para escritura de ficcion que requiera menos rechazos automáticos.
- Experimentacion academica con tecnicas de cuantizacion: los artefactos reproducibles (tipos por tensor y estadisticas de error) permiten comparar curvas de KL frente a presupuesto de bytes y validar la metodologia knapquant frente a cuantizaciones uniformes.
- Despliegue en entornos aislados o sin red: al ser GGUF y ejecutable en llama.cpp, se puede integrar en pipelines de generacion air-gapped con llama.cpp server u Ollama, aunque la conversión a Ollama no está documentada.
- Prototipado de asistentes conversacionales en endpoint compatible: el tag endpoints_compatible facilita montar una API tipo OpenAI-compatible con llama.cpp server y conectar un chat conversacional de un solo turno o multi-turno, siempre que el contexto configurado no exceda el soportado por el modelo (no especificado).
- Evaluacion de impacto del abliteration: comparar la calidad de logits y la tasa de KL del GGUF aquí publicado contra el modelo base para medir cuanto de la perdida de rendimiento viene de la cuantizacion y cuanto de la modificacion del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 13,5 GB; segun el subconjunto de archivos GGUF descargado y el presupuesto de cuantizacion elegido, la huella de memoria puede oscilar aproximadamente entre los ~10 GB y los ~35 GB (estimacion propia en funcion del rango IQ2_XXS–Q8_0; no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: con los shards de menor presupuesto (13,5 GB totales) es plausible ejecutarlo en GPU de 24 GB (RTX 3090, RTX 4090) con offload parcial; no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp (stock, segun indica la model card) y servidores compatibles con GGUF (llama.cpp server, Ollama tras conversión, TGI no aplica). El repositorio está marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF | ~31,35 B | no disponible | GGUF | Apache 2.0 | Hugging Face (este repo) |
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated | no disponible | no disponible | no disponible | Apache 2.0 (heredada del base) | Hugging Face |
| Otros modelos Mistral de 31 B: no disponible | - | - | - | - | - |

No se han identificado en la informacion proporcionada modelos comparables concretos de la misma categoria; la unica referencia directa es el modelo base del que se han derivado estos GGUF.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base ha sido modificado con tecnicas de abliteration ("Heretic", "BERT-Abliterated"), lo que reduce los rechazos y puede aumentar la probabilidad de respuestas inapropiadas o no seguras. No se han documentado evaluaciones de seguridad tras la modificacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en cuantizaciones muy bajas (IQ2_XXS) la degradacion adicional puede incrementar errores.
- Limitaciones de contexto o idioma: el contexto y los idiomas soportados no estan documentados; no debe asumirse soporte multilingue ni ventanas largas sin verificar los metadatos del GGUF.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de calibracion (Uncensored-Imatrix-Calibration-Mixed-Data, fiction-1b, wikitext) tienen sus propias condiciones y pueden afectar al uso derivado; conviene revisarlos.
- Caveats de produccion: el autor indica que no se aplica RCO ni GSQ, por lo que la estrategia difiere de las publicaciones de ISTA-DASLab. El repositorio no incluye model card con contexto, tipologia de quant por archivo ni benchmarks, lo que dificulta decisiones de despliegue.
- No se documentan capacidades de tool calling, agentes ni function calling; no asumirlas en produccion sin prueba previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Herramienta de cuantizacion knapquant: https://github.com/MissingPackage/knapquant
- Dataset de calibracion: https://huggingface.co/datasets/OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data
- Dataset de ficcion: https://huggingface.co/datasets/SaladTechnologies/fiction-1b
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
