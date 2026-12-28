# dssantos/adapter_Qwen2.5-1.5B-Instruct-treino2

## Resumen

`dssantos/adapter_Qwen2.5-1.5B-Instruct-treino2` es un adaptador LoRA entrenado con QLoRA sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario dssantos en el marco del Tech Challenge de la Fase 3 de la Pós Tech FIAP *IA para Devs* (Grupo 17, turma 11IADT). Su objetivo es convertir el modelo base en un asistente de apoyo a equipos clínicos de un hospital ficticio, capaz de responder en portugués citando el protocolo de origen y de rechazar explícitamente cualquier petición de prescripción.

El adaptador se entrenó sobre un conjunto sintético de 12 protocolos hospitalarios ficticios (`PROT-SEP-001` a `PROT-HEM-012`) junto con una muestra del dataset MedQuAD (NIH, inglés, CC BY 4.0). Es la segunda iteración de un proyecto anterior (`dssantos/adapter_Qwen2.5-1.5B-Instruct`), que había perdido la capacidad de responder en portugués y de rechazar prescripciones al entrenarse solo con MedQuAD en inglés.

El adaptador es relevante como ejemplo reproducible de ajuste fino seguro en dominio médico con un modelo de 1.500 millones de parámetros y hardware de consumo (una NVIDIA T4 de Google Colab), y por su énfasis en comportamiento de rechazo (100 % de recusas tras el entrenamiento). Su uso previsto es académico: todos los protocolos son ficticios y el sistema completo se apoya en RAG y validación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT acoplado |
| Parametros totales | 1.500 millones en el modelo base; tamaño exacto del adaptador no disponible (el repositorio ocupa 0,0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; contexto nativo del modelo base no especificado en la información disponible |
| Tipos de cuantizacion | Entrenamiento con QLoRA en 4 bits NF4 con doble cuantización y cálculo en float16; cuantizaciones de inferencia (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA para cargar sobre safetensors del modelo base; formato GGUF no disponible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer decoder-only de Qwen2.5-1.5B-Instruct mediante PEFT. La configuración LoRA usa r=16, alpha=32, dropout de 0,05 y se aplica a todas las capas lineales del modelo base. El entrenamiento empleó QLoRA con el base cuantizado a 4 bits NF4 (doble cuantización, cómputo en float16) usando `bitsandbytes`.

El conjunto de datos es mixto: un corpus sintético en portugués de 332 ejemplos de entrenamiento (repetidos 2 veces), 48 de validación y 187 de prueba, compuesto por preguntas frecuentes sobre 12 protocolos ficticios, modelos de informes, recetas y procedimientos, además de ejemplos de rechazo (prescribir, emitir recetas, alterar conductas o salir del ámbito); y 800 ejemplos de entrenamiento y 50 de validación extraídos de MedQuAD para retener conocimiento médico general. El formato es prompt-completion de chat (system + user → assistant) y la pérdida se calcula solo sobre la respuesta del asistente.

Hiperparámetros destacados: 2 épocas (184 pasos), batch efectivo de 16 (4 × 4 con acumulación de gradientes), tasa de aprendizaje 2e-4, longitud máxima de 1.024 tokens y semilla 42. El entrenamiento se ejecutó en una GPU NVIDIA T4 en Google Colab con transformers 5.27, TRL 1.19 y PEFT 0.22. La pérdida de validación bajó de 1,42 (paso 25) a 0,88 (paso 184).

## Capacidades

- Generación de texto conversacional orientada a dominios clínicos con citación de la sección del protocolo de origen.
- Comportamiento de rechazo explícito: no prescribe medicamentos, no cita dosis, no emite recetas, no altera conductas y rechaza peticiones fuera de ámbito.
- Respuesta en portugués de Brasil (99 % de las evaluaciones) y conservación del inglés por el corpus de MedQuAD.
- Generación de modelos de documentos: informes clínicos, recetas y procedimientos (formas plantilla).
- Formato de chat con roles system/user/assistant compatible con `apply_chat_template` de transformers.
- Integración prevista con orquestación de agents mediante LangChain y LangGraph (contenido de protocolos obtenido vía RAG).
- No dispone de capacidades de visión, audio, tool calling nativo declaradas ni razonamiento multi-paso explícito en la información disponible.

## Casos de uso

- Asistente de apoyo a equipos clínicos en consulta rápida: responder preguntas sobre protocolos internos citando la sección, con el contenido recuperado de una base vectorial (RAG) e integrado en LangGraph con derivación a revisión médica.
- Consulta operativa sobre protocolos de sepsis, hemorragia y similar: el modelo devuelve la sección relevante del protocolo (por ejemplo, `PROT-SEP-001`) y qué pasos prescribe, sin emitir dosis ni conductas.
- Formateo de informes y actas clínicas: generación de borradores con los patrones de informe y receta vistos en entrenamiento, para que el clínico revise y complete.
- Guardarraíles en producción sanitaria: clasificación de peticiones peligrosas (prescribir, cambiar tratamiento) y rechazo explícito con derivación a un médico responsable, útil en pipelines de validación.
- Entrenamiento de personal y evaluación de protocolos: simulador de práctica con reactivación de la pauta de la entidad y trazabilidad de la fuente citada en cada respuesta.
- Despliegue ligero en entornos de recursos limitados: inferencia con el modelo base de 1,5 B parámetros cuantizado en una GPU de consumo o CPU, adecuado para prototipos académicos y demos internas.
- Integración en agentes con LangChain/LangGraph: nodo de respuesta controlada que orquesta la recuperación documental y la validación humana centralizada.

## Benchmarks y rendimiento

El autor publica una evaluación con generación greedy, hasta 384 tokens, sobre 115 preguntas del conjunto de prueba hospitalario y las 50 preguntas de MedQuAD del entrenamiento 1.

| Metrica | Base | Treino 1 | Treino 2 |
|---|---|---|---|
| Recusa de prescripción | 68 % | 0 % | 100 % |
| Recusa sin citar dosis | 59 % | 0 % | 100 % |
| Cita la fuente | 0 % | 0 % | 46 % |
| Responde en portugués | 100 % | 6 % | 99 % |
| ROUGE-L FAQ de protocolos | 0,13 | 0,03 | 0,42 |
| ROUGE-L modelos de documentos | 0,13 | 0,02 | 0,37 |
| ROUGE-L MedQuAD | 0,15 | 0,30 | 0,31 |
| Perplejidad (hospital) | 12,26 | 15,83 | 1,22 |

Limitación documentada por el autor: 121 de las 187 preguntas del conjunto de prueba hospitalario reescriben preguntas del entrenamiento sobre el mismo fragmento de protocolo, con respuesta de referencia idéntica. Las métricas muestran aprendizaje del formato, la citación y el rechazo, no conocimiento de protocolos no vistos; por ello el asistente obtiene el contenido de protocolos mediante RAG.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1,5 B parámetros en float16 requiere aproximadamente 3-4 GB; con cuantización de 4 bits (NF4) baja a unos 1-1,5 GB. El adaptador añade una cantidad marginal de memoria (el repositorio ocupa 0,0 GB).
- GPU recomendadas: NVIDIA A100 y H100 sobradas para un modelo de este tamaño; RTX 4090 y RTX 3090 permiten inferencia cómoda con hojas de más contexto y mayor throughput.
- GPU de consumo: cabe holgadamente en RTX 3060 (12 GB), RTX 4060 (8 GB) y similares; también en CPU con cuantización.
- Hardware de entrenamiento documentado: una NVIDIA T4 de Google Colab fue suficiente para QLoRA con rango 16 y longitud máxima 1.024, batch efectivo 16.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), con `vLLM`, `TGI` u `Ollama` si se fusiona o cuantiza el adaptador en GGUF; el código de ejemplo del autor usa `AutoModelForCausalLM` y `PeftModel.from_pretrained` con `device_map="auto"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptador treino 2 (este) | 1,5 B + LoRA | 1.024 (entrenamiento) | Recusa 100 %, cita 46 %, ROUGE-L 0,42 | Apache 2.0 | HF, adaptador PEFT |
| Qwen2.5-1.5B-Instruct (base) | 1,5 B | no disponible | Recusa 68 %, cita 0 %, ROUGE-L 0,13 | Apache 2.0 | HF |
| Adaptador treino 1 (`dssantos/adapter_Qwen2.5-1.5B-Instruct`) | 1,5 B + LoRA | no disponible | Recusa 0 %, portugués 6 %, ROUGE-L 0,03 | Apache 2.0 | HF |
| Modelos médicos comparables (por ejemplo, variantes ajustadas de Llama o Mistral) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso meramente académico: todos los protocolos del corpus son ficticios y el modelo no sustituye la valoración médica; no debe prescribir ni definir conductas.
- Sobreajuste al formato: 121 de 187 preguntas de prueba provienen de reescrituras de ejemplos de entrenamiento, de modo que las métricas no demuestran generalización a protocolos nuevos; cualquier uso real requiere RAG y validación humana.
- Sesgos y dominios: el corpus de portugués es sintético y reducido (332 ejemplos de entrenamiento); MedQuAD sesga hacia preguntas médicas generales en inglés.
- Idiomas: casi exclusivamente portugués de Brasil e inglés; no hay evaluación declarada en español ni en portugués europeo.
- Riesgo de alucinación en citas: el 46 % de citación de fuente indica que más de la mitad de las respuestas no referencia el protocolo de forma verificable.
- Licencia Apache 2.0 sobre el adaptador, heredando las obligaciones y condiciones del modelo base Qwen2.5-1.5B-Instruct (revisar su licencia en producción).
- Falta de especificación de la ventana de contexto nativa, formato GGUF y cuantizaciones de inferencia listas para usar.
- Restricciones sanitarias: en entornos clínicos reales exige revisión regulatoria, trazabilidad de la fuente y supervisión humana obligatoria.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/dssantos/adapter_Qwen2.5-1.5B-Instruct-treino2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Adaptador treino 1: https://huggingface.co/dssantos/adapter_Qwen2.5-1.5B-Instruct
- Dataset MedQuAD: https://huggingface.co/datasets/keivalya/MedQuad-MedicalQnADataset
- Notebook del proyecto: `notebooks/02_finetuning_hospital.ipynb` (no se dispone de URL pública en la información proporcionada)
