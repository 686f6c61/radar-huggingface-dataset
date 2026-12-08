# KietNguyen-92/vi-pdf-summarizer-qwen25-7b-grpo

## Resumen

vi-pdf-summarizer-qwen25-7b-grpo es un adaptador LoRA (PEFT) publicado por el usuario KietNguyen-92 sobre el modelo base unsloth/Qwen2.5-7B-Instruct. El nombre del repositorio sugiere un ajuste orientado a la summarizacion de documentos PDF en vietnamita, aunque la model card no documenta explicitamente la tarea, el dataset ni los idiomas de entrenamiento. El adaptador se ha entrenado mediante GRPO (Group Relative Policy Optimization), la tecnica de aprendizaje por refuerzo introducida en DeepSeekMath, usando la libreria TRL de Hugging Face.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con aproximadamente 7.600 millones de parametros, atencion con RoPE, GQA y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). Al ser un adaptador LoRA, no contiene pesos completos: el repositorio ocupa 0,3 GB y requiere cargar el modelo base por separado.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de fine-tuning con RL sobre un modelo open source, con cero descargas y una unica interaccion, y sin model card detallada. Sirve como referencia de como se estructura un adaptador GRPO en el ecosistema TRL/PEFT y de las precauciones que hay que tomar ante artefactos de este tipo (licencia sin declarar, ausencia de evaluacion y de datos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre atencion y MLP |
| Parametros totales | ~7.600 millones (modelo base Qwen2.5-7B); el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct (hasta 131.072 con YaRN, segun el modelo base) |
| Tipos de cuantizacion | no disponible en el adaptador; el modelo base admite GPTQ, AWQ, GGUF, bitsandbytes (4/8 bits) |
| Idiomas soportados | no disponibles en la model card; el modelo base Qwen2.5 soporta oficialmente 29 idiomas, con vietnamita e ingles entre ellos |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin concretar; el modelo base Qwen2.5-7B-Instruct se distribuye bajo Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con 28 capas, atencion de consultas agrupadas (GQA) con 28 cabezas de consulta y 4 de clave/valor, embeddings de 3.584 dimensiones, activacion SwiGLU y normalizacion RMSNorm. El contexto nativo es de 32.768 tokens, ampliable a 131.072 mediante escalado YaRN. El modelo base fue preentrenado con 18 billones de tokens y posteriormente alineado con SFT y DPO por el equipo de Qwen (Alibaba).

El entrenamiento del adaptador emplea GRPO, un algoritmo de RL sin critico que estima la ventaja relativa de cada respuesta dentro de un grupo de muestras generadas para el mismo prompt. Segun la model card, se uso TRL 1.15.0 sobre PEFT 0.21.2, Transformers 5.17.0, PyTorch 2.14.0 y Unsloth para acelerar el entrenamiento. No se especifican el dataset, el numero de pasos, la funcion de recompensa, el rango LoRA ni los hiperparametros, lo que impide reproducir el ajuste. La referencia al paper de DeepSeekMath (arXiv:2402.03300) es la unica documentacion metodologica aportada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento matematico y resolucion de problemas de varios pasos (capacidad del modelo base, no verificada tras el ajuste).
- Generacion de codigo en lenguajes populares (Python, JavaScript, Java, C++, etc.), segun el modelo base.
- Soporte de tool calling y function calling estructurado (JSON), heredado de Qwen2.5-Instruct.
- Capacidad de agente con razonamiento multi-paso y uso de herramientas externas.
- Capacidades multilingues del modelo base (29 idiomas oficiales), con vietnamita e ingles destacados; el ajuste parece orientado a vietnamita por el nombre del repositorio, aunque no se documenta.
- Procesamiento de documentos largos hasta 32.768 tokens, adecuado para resumir PDF extensos si el texto se convierte previamente a tokens.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Resumen de articulos cientificos en vietnamita: el adaptador se uso sobre el modelo base para condensar PDF academicos; su ventana de 32.768 tokens permite procesar papers completos de 20-30 paginas en una sola pasada, siempre que se extraiga el texto con un parser previo.
- Resumen de informes corporativos y actas: util para condensar documentos internos en vietnamita en parrafos ejecutivos, con la ventaja de que el modelo base ya maneja registro formal y terminologia administrativa.
- Extraccion de puntos clave de contratos o normativas: combinado con prompts estructurados, puede devolver listas de obligaciones, fechas y partes implicadas; conviene validar la salida por el riesgo de alucinacion en cifras.
- Preprocesado en pipelines RAG: el adaptador puede generar resumenes intermedios de fragmentos de PDF antes de indexarlos en una base vectorial, reduciendo el ruido y el coste de almacenamiento.
- Asistente de lectura para estudiantes: integrado en una interfaz de chat, permite hacer preguntas sobre un PDF cargado y obtener respuestas citando secciones, gracias al contexto largo del modelo base.
- Traduccion y sintesis bilingue vietnamita-ingles: el modelo base cubre ambos idiomas, por lo que el adaptador puede resumir un PDF en ingles y producir la salida en vietnamita, util en entornos academicos.
- Prototipado de agentes de documentacion: al conservar el soporte de tool calling de Qwen2.5-Instruct, puede encadenarse con herramientas de lectura de PDF, busqueda web o calculo en flujos de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones propias ni comparaciones con el modelo base, y el repositorio no aporta curvas de recompensa ni metricas de validacion del entrenamiento GRPO.

## Requisitos de hardware

- VRAM para inferencia del adaptador mas el modelo base en BF16: aproximadamente 16 GB solo para pesos, mas 4-8 GB de cache KV para contextos largos; en la practica se recomienda 24 GB o mas.
- Cuantizacion 8 bits (bitsandbytes): ~8-9 GB de pesos, viable en una RTX 4090 de 24 GB con contexto moderado.
- Cuantizacion 4 bits (GPTQ, AWQ o GGUF Q4_K_M): ~4,5-5 GB de pesos, cabe en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB) con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para produccion con contexto completo; RTX 4090 o RTX A6000 para desarrollo.
- Despliegue: el adaptador se carga con PEFT sobre Transformers; para servir en produccion conviene fusionar el LoRA con el modelo base y exportar a vLLM, TGI, llama.cpp u Ollama. Unsloth permite exportar a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion. Como referencia del modelo base en BF16 sobre A100, se situa en decenas de tokens por segundo por peticion en vLLM, pero no hay mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vi-pdf-summarizer-qwen25-7b-grpo | 7,6 B (LoRA sobre Qwen2.5-7B) | 32.768 | Resumen de PDF (presunto), GRPO | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 (131.072 con YaRN) | Instruccion general, multilingue | Apache 2.0 | Amplia, muy usado |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Instruccion general, tool calling | Apache 2.0 | Amplia |
| Llama-3.1-8B-Instruct | 8,0 B | 128.000 | Instruccion general, multilingue | Llama 3.1 Community | Amplia |
| Qwen2.5-14B-Instruct | 14,7 B | 32.768 (131.072 con YaRN) | Instruccion general, mayor calidad | Apache 2.0 | Amplia |

El adaptador no aporta ventajas verificables frente al modelo base ni frente a alternativas con licencia clara y evaluaciones publicadas. Su interes es experimental.

## Limitaciones y advertencias

- Licencia sin declarar: la model card deja el campo `licence` sin concretar, lo que impide confirmar el uso comercial aunque el modelo base sea Apache 2.0. Hay que contactar con el autor antes de desplegarlo en produccion.
- Sin documentacion de entrenamiento: no se especifican dataset, funcion de recompensa, hiperparametros ni criterios de evaluacion, por lo que no se puede reproducir ni auditar el ajuste.
- Riesgo de alucinacion: como todo modelo de 7 B en tareas de resumen, puede inventar cifras, fechas o nombres; en documentos legales o financieros requiere verificacion humana.
- Sesgos del modelo base: Qwen2.5 puede reproducir sesgos culturales y de genero presentes en sus datos de preentrenamiento; el ajuste GRPO no los corrige y podria amplificarlos si la recompensa no los penaliza.
- Limitacion de idioma: aunque el modelo base cubre 29 idiomas, el ajuste parece orientado a vietnamita y no hay evidencia de su comportamiento en castellano.
- Contexto largo con coste: procesar 32.000 tokens consume mucha VRAM y degrada la calidad en las posiciones centrales (efecto lost in the middle), comun en modelos de 7 B.
- Sin evaluacion publica: cero descargas y ausencia de benchmarks implican que su calidad real es desconocida; no debe asumirse que supere al modelo base.
- Dependencia de versiones concretas: la model card cita Transformers 5.17.0 y PyTorch 2.14.0, versiones que pueden no estar disponibles o ser incompatibles con el ecosistema actual; conviene probar la carga con versiones estables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KietNguyen-92/vi-pdf-summarizer-qwen25-7b-grpo
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio PEFT: https://github.com/huggingface/peft
