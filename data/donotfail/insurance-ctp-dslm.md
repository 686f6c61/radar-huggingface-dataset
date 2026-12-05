# donotfail/insurance-CTP-DSLM

## Resumen

El modelo `donotfail/insurance-CTP-DSLM` es un ajuste fino (fine-tuning) del modelo abierto Qwen3-8B, especializado en seguros CTP (Compulsory Third Party, el seguro obligatorio de responsabilidad civil de terceros del contexto australiano, con referencia explícita al folleto de NRMA). Lo desarrolla el usuario donotfail como trabajo personal, y se distribuye empaquetado en formato GGUF con cuantización Q4_K_M, lo que reduce el peso de los aproximadamente 16 GB del modelo base a unos 5 GB.

La relevancia del modelo es acotada y muy específica: no busca competir en capacidades generales, sino demostrar un flujo completo de especialización de un LLM abierto mediante LoRA sobre un conjunto de datos mínimo (39 ejemplos, unos 33 para entrenamiento y 6 reservados para prueba) y su despliegue local en CPU sin GPU dedicada. El autor documenta el proceso completo (Unsloth, Hugging Face, Jupyter en Google Colab T4) y recomienda su uso combinado con un folleto PDF en el chat como técnica de "RAG pobre" (context-augmented generation).

Arquitectónicamente hereda todo del modelo base Qwen3-8B (transformer denso de 8.190.735.360 parámetros), y el ajuste LoRA de rango 16 entrena unos 43,6 millones de parámetros de adaptador que luego se fusionan en el modelo base antes de cuantizar. La información pública disponible no incluye resultados de benchmarks ni detalles sobre la composición del dataset más allá del número de ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor sugiere fijar num_ctx a 4096 en Ollama) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor menciona que el modelo base partia de una version bnb-4bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base Qwen3-8B segun el autor); la ficha de Hugging Face no declara licencia |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning mediante LoRA de rango 16 sobre `unsloth/Qwen3-8B-unsloth-bnb-4bit`, un Qwen3-8B cuantizado en 4 bits para entrenamiento eficiente. El adaptador entrena aproximadamente 43,6 millones de parámetros, que posteriormente se fusionan en el modelo base y se cuantizan a Q4_K_M para producir el archivo GGUF de unos 5 GB. El entrenamiento se realizó en una GPU T4 de Google Colab con las herramientas de Unsloth y Hugging Face, y el autor indica que duró apenas minutos debido al tamaño reducido del dataset.

El dataset de ajuste fino consta de 39 ejemplos cuidadosamente redactados, de los cuales unos 33 se usaron para entrenamiento y 6 se reservaron para prueba; el archivo `.jsonl` está referenciado en la model card. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones técnicas propias más allá del flujo de especialización y empaquetado para inferencia local en CPU.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-8B.
- Razonamiento general de un LLM de 8B parámetros, según indica el autor ("can reason like an LLM").
- Especialización declarada en seguros CTP: el autor afirma que los pesos están ajustados para responder mejor como experto en este dominio.
- Uso combinado con documentos PDF cargados en el chat (context-augmented generation manual) para fundamentar respuestas en el folleto de NRMA.
- Ejecución local y privada: el modelo funciona sin conexión a internet, de modo que las consultas no salen de la máquina.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.
- Capacidades multilingües: no disponibles; el material de referencia está en inglés y orientado al contexto australiano.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Consulta de cobertura de seguros CTP: un usuario puede preguntar, por ejemplo, si una fractura de pelvis es reclamable, y el modelo responde apoyándose en el folleto de NRMA cargado en el contexto. Es adecuado por su ajuste específico en el dominio y por la posibilidad de fundamentar la respuesta en el PDF.
- Asistencia interna para tramitadores de siniestros: el modelo puede servir como borrador de respuestas sobre elegibilidad y procedimientos, con revisión humana posterior, al ejecutarse localmente y mantener la confidencialidad de los datos de los casos.
- Demostración educativa de fine-tuning con LoRA: el repositorio documenta el flujo completo (Unsloth, Colab T4, fusión del adaptador, cuantización GGUF) y sirve como plantilla para especializar un modelo abierto con un dataset mínimo.
- Prototipado de asistentes verticales sin GPU: al requerir unos 16 GB de RAM y funcionar en CPU, permite validar un asistente de dominio en un portátil antes de invertir en infraestructura.
- Generación de preguntas frecuentes y material de formación: a partir del folleto de póliza, el modelo puede redactar explicaciones de coberturas y exclusiones para uso interno.
- Evaluación de la técnica de "RAG pobre" con contexto largo: útil para comparar la calidad de respuestas con y sin el PDF cargado, y para medir el impacto de la especialización frente al modelo base.
- Despliegue en entornos con requisitos de privacidad estrictos: al no necesitar red ni GPU, encaja en escenarios donde los datos no pueden salir de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación específica del dominio, y solo menciona que el entrenamiento usó 6 ejemplos reservados para prueba sin reportar resultados sobre ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el autor indica que bastan unos 16 GB de RAM libre para ejecutar el modelo en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA T4 de Google Colab, pero la inferencia está pensada para CPU.
- ¿Cabe en GPU de consumo? No se documenta, pero por tamaño (5 GB en Q4_K_M) cabría en GPUs de consumo con al menos 6-8 GB de VRAM; el autor no lo confirma.
- Opciones de despliegue: LM Studio (GUI) y Ollama (CLI); el autor señala que LM Studio suele ser más rápido en CPU por su gestión de hilos y sus kernels SIMD de llama.cpp.
- Ajustes recomendados por el autor: fijar `num_thread` al número de núcleos físicos P (por ejemplo, 4 o 6 en un CPU de 8 núcleos/16 hilos) y `num_ctx` a 4096 para no desperdiciar ancho de memoria.
- Latencia y throughput: no se proporcionan cifras; el autor advierte que el primer mensaje puede tardar unos segundos si se ejecuta solo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| donotfail/insurance-CTP-DSLM | 8,19 B | No disponible | Seguros CTP (fine-tuning LoRA) | Apache 2.0 (segun el autor) | GGUF Q4_K_M |
| Qwen3-8B (base) | 8,19 B | No disponible en la informacion proporcionada | Generalista | Apache 2.0 | Safetensors, GGUF y otros |
| Otros fine-tunes de Qwen3-8B | Variable | Variable | Variable | Segun el autor de cada ajuste | Variable |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para este ajuste ni datos que permitan contrastarlo con alternativas.

## Limitaciones y advertencias

- Dataset de entrenamiento mínimo (39 ejemplos, 33 de entrenamiento): el ajuste puede sobreajustarse a ese contenido y no generalizar a otras aseguradoras, jurisdicciones o tipos de póliza.
- Riesgo elevado de alucinación en un dominio regulado: las respuestas sobre coberturas o reclamaciones no deben usarse como asesoramiento legal o de seguros sin validación con la póliza y un profesional.
- Dependencia del contexto manual: el autor recomienda cargar el folleto de NRMA y pegar el prompt de `role.txt`; sin ese material, la calidad de las respuestas en el dominio puede degradarse.
- Contexto limitado en la práctica: el autor sugiere `num_ctx` de 4096 en Ollama, lo que restringe conversaciones largas o documentos extensos.
- Idiomas: no se declaran idiomas soportados; el material de referencia está en inglés y orientado a Australia, por lo que el rendimiento en castellano no está garantizado.
- Licencia: la ficha de Hugging Face no declara licencia; el autor afirma que se usa Qwen3-8B bajo Apache 2.0, pero conviene verificar los términos antes de un uso comercial.
- Estado del proyecto: trabajo personal distribuido "as is", sin garantías, con 111 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento ni de evaluación independiente.
- Sesgos: no documentados, pero hereda los del modelo base Qwen3-8B, que no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donotfail/insurance-CTP-DSLM
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Qwen3-8B (modelo original): https://huggingface.co/Qwen/Qwen3-8B
- Unsloth: https://github.com/unslothai/unsloth
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
