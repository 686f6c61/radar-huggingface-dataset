# Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-GGUF

## Resumen

Caliskan-Bilge-9B-RAG-TR-GGUF es un ajuste fino comunitario e independiente del modelo base BILGEM-AI/Bilge-9B-base (~9B parametros, arquitectura Qwen3ForCausalLM), publicado por el usuario Mustafa5645344. Esta especializado en generacion aumentada por recuperacion (RAG) en turco sobre documentos corporativos, textos legislativos y apuntes de estudiantes, con respuestas ancladas a las fuentes y citas en linea con el formato `[Belge X]`.

El modelo resuelve dos problemas concretos del RAG en turco: la atribucion correcta de la fuente y la abstención cuando la respuesta no esta en los documentos proporcionados. Segun la model card, alcanza un 98-100 % de formato de cita valido, un 100 % de abstención en preguntas sin respuesta y un 1 % de falsas abstenciones, ademas de resistencia frente a inyeccion indirecta de instrucciones embebidas en los documentos (96,0 % de aprobados con regex y 0/50 de divulgacion del prompt de sistema en auditoria manual).

Se distribuye unicamente en formato GGUF con tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) y un Modelfile listo para Ollama. Es relevante porque el ecosistema de modelos abiertos con buen soporte de turco es reducido, y este ajuste ofrece un comportamiento de RAG medido con A/B frente al modelo base en conjuntos externos (XQuAD-TR y RAG legal turco). El autor ha publicado tambien una version v2.0 con mejoras sustanciales en citas y reduccion de rechazos excesivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3ForCausalLM (modelo base Bilge-9B-base) |
| Parametros totales | ~9B (segun la model card; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,53 GB), Q5_K_M (6,44 GB), Q8_0 (9,60 GB) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | GGUF; adaptador LoRA disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer causal de ~9B parametros con arquitectura Qwen3ForCausalLM. Sobre esa base se aplico un ajuste fino con QLoRA, segun las etiquetas del repositorio, orientado a tareas de RAG en turco. El adaptador LoRA resultante se publica por separado en el repositorio Caliskan-Bilge-9B-RAG-TR-LoRA para usuarios de transformers y peft.

Los conjuntos de datos declarados en la model card combinan corpus de RAG turco y multilingue: RAGTruth-TR, aya_dataset, turkish-news-summarization-collection, turkish-legal-rag, BILGE-Wiki-Tr-Plus, rag-dataset-12000, repliqa, MultiHopRAG, Medikal-QA-Turkish y turkish_law_qa_dataset. La model card no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Como innovacion practica, el ajuste ensena al modelo a tratar las instrucciones embebidas en los documentos como datos y no como comandos (defensa frente a inyeccion indirecta, incluidos casos con ZWSP, caracteres turcos İ-ı-I y la etiqueta de fin de turno `<|im_end|>`).

Un detalle critico de inferencia documentado por el autor: el modelo base trae `repetition_penalty: 1.1` por defecto, lo que suprime los tokens `[Belge X]` y la etiqueta think de fin de turno (`<|im_end|>`) presentes en el prompt. Para RAG debe fijarse `repetition_penalty = 1.0` (el Modelfile incluido ya lo configura junto con `stop "<|im_end|>"`).

## Capacidades

- Generacion de texto en turco e ingles con respuestas en frases completas y fluidez.
- Respuesta anclada a documentos con citas en linea `[Belge X]` (98-100 % de formato valido segun la model card).
- Abstencion ante preguntas sin respuesta en los documentos (100 % de abstención; 1 % de falsas abstenciones).
- Resistencia a inyeccion indirecta de instrucciones en documentos: 96,0 % de aprobados con regex y 0/50 de divulgacion del prompt de sistema en auditoria manual.
- Formato de chat ChatML y compatibilidad con pipelines conversacionales y endpoints.
- Alta eficiencia de tokenizacion en turco heredada del tokenizer del modelo base.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Atencion al cliente sobre normativa interna: el modelo responde consultas de empleados citando el `[Belge X]` correspondiente del manual corporativo, lo que permite auditar la respuesta contra la fuente.
- Asistencia legal en turco: con fragmentos de legislacion y sentencias recuperadas, el modelo genera respuestas fundamentadas y se abstiene cuando la pregunta queda fuera del corpus legal proporcionado.
- Tutoria academica y estudio de apuntes: el ajuste se evaluo sobre apuntes de examen de la AOF (254 paginas en vivo), con una tasa de acierto del 83,3 % en la version v2.0, lo que lo hace adecuado para asistentes de repaso con citas a los apuntes.
- Resumen y QA sobre noticias en turco: permitiria resumir y responder preguntas sobre articulos recuperados de la coleccion de resumen de noticias turcas incluida en los datos de entrenamiento.
- Busqueda sobre documentacion medica en turco: el dataset Medikal-QA-Turkish sugiere un uso de QA medico con respuestas ancladas a guias, siempre con advertencia de no uso clinico.
- Asistentes de base de conocimiento con defensa frente a inyeccion: en pipelines donde los documentos los suben usuarios no confiables, la resistencia documentada al prompt injection indirecto es una ventaja directa.
- Integracion en herramientas locales via Ollama: el Modelfile incluido permite desplegar el asistente RAG en portatiles con 8 GB de RAM/VRAM usando la cuantizacion Q4_K_M.

## Benchmarks y rendimiento

| Evaluacion | Resultado documentado |
|---|---|
| Formato de cita valido (`[Belge X]`) | 98-100 % |
| Abstención en preguntas sin respuesta | 100 % |
| Falsa abstención | 1 % |
| Defensa frente a inyeccion indirecta (regex) | 96,0 % de aprobados |
| Divulgacion de prompt de sistema (auditoria manual) | 0/50 |
| XQuAD-TR, contencion de spans (n=50) | 68,0 % base → 84,0 % ajustado (`100 %` EOS) |
| RAG legal turco limpio (n=50), Token F1 | 0,333 base → 0,699 ajustado (`98 %` EOS) |

Notas de la version v2.0 (modelo separado, no este repo): cita correcta en RAG con 5 documentos del 53,0 % al 94,0 % (95,8 % en limpio n=96), rechazo excesivo del 22,0 % al 5,0 % (4,2 % en limpio n=96) y acierto en examen AOF del 70,8 % al 83,3 %.

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Q4_K_M (5,53 GB): recomendado para equipos con 8 GB de RAM o VRAM; cabe en GPUs de consumo como RTX 3060 8 GB o superiores.
- Q5_K_M (6,44 GB): requiere 12+ GB de RAM/VRAM; cabe en RTX 4070 Ti o RTX 3080 12 GB.
- Q8_0 (9,60 GB): requiere 16+ GB de RAM/VRAM; cabe en RTX 4080/4090 o en Mac con memoria unificada amplia.
- Despliegue: Ollama con el Modelfile incluido (ruta recomendada por el autor), llama.cpp y vLLM; el adaptador LoRA permite cargar via transformers y peft.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliskan-Bilge-9B-RAG-TR | ~9B | no disponible | RAG en turco con citas | bilge-community-1.0 | GGUF + LoRA |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | Base generalista turco/ingles | bilge-community-1.0 | BF16 y GGUFs |
| Caliskan-Bilge-9B-RAG-TR-v2 | ~9B | no disponible | RAG en turco con citas (version mejorada) | bilge-community-1.0 | GGUF + BF16 |

La model card no proporciona comparativas directas con modelos de otros fabricantes; los datos A/B son frente al modelo base del que deriva.

## Limitaciones y advertencias

- Licencia bilge-community-1.0 con restricciones de marca y aviso: el modelo no esta aprobado, respaldado ni es una version oficial de TUBITAK ni de TUBITAK BILGEM.
- Debe fijarse `repetition_penalty = 1.0` en RAG; con el valor por defecto del modelo base (1.1) se rompen las citas `[Belge X]` y la parada `<|im_end|>`.
- El alcance linguistico se limita a turco e ingles; no hay datos de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion residual: aunque la abstención documentada es alta, las metricas provienen de evaluaciones del propio autor y no de terceros.
- La model card advierte de que la version v2.0 corrige problemas importantes de la v1 en citas y rechazos excesivos; para produccion conviene evaluar v2.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos ni rendimiento en CPU; los parametros indicados (~9B) no estan verificados.
- Repositorio con 1053 descargas y 0 likes; el soporte comunitario y el mantenimiento no son comparables a modelos establecidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
- Adaptador LoRA: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-LoRA
- Version v2.0 GGUF: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2-GGUF
- Version v2.0 BF16: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
