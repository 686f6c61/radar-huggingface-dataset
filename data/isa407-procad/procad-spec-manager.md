# isa407-procad/ProCAD-spec-manager

## Resumen

ProCAD-spec-manager es un ajuste fino (fine-tuning) supervisado del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario isa407-procad, orientado a actuar como agente "Spec Manager" dentro del sistema ProCAD / VerdictCAD. Su funcion no es la generacion de codigo CAD directa, sino la gestion estructurada de especificaciones de diseno: transforma descripciones de usuario (incluidas las ambiguas o contradictorias) en un grafo de caracteristicas en formato JSON con trazabilidad de procedencia, actualiza esa especificacion a partir de pares de preguntas y respuestas de aclaracion, y genera preguntas de clarificacion dirigidas exclusivamente a los campos aun no resueltos.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct (7.000 millones de parametros, contexto nativo de 32.768 tokens en el modelo base) y se ha entrenado mediante QLoRA en 4 bits NF4 con rango 32 y alfa 64 sobre todos los modulos, fusionando despues los pesos en bfloat16. El conjunto de entrenamiento consta de 5.981 registros de entrenamiento y 210 de validacion, destilados de un profesor y canonizados, con una longitud de secuencia de corte de 4.096 tokens.

Su relevancia es acotada pero concreta: cubre una etapa especifica del pipeline de diseno asistido por IA, la de convertir lenguaje natural impreciso en una especificacion formal y auditable antes de pasar a la generacion CAD. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados, lo que limita su adopcion en produccion sin una revision adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), fine-tuning de Qwen2.5-7B-Instruct |
| Parametros totales | 7.000 millones (heredados del modelo base; no se especifica en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens de corte en entrenamiento; contexto nativo del modelo base no indicado en la informacion disponible |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit NF4 y fusionado a bfloat16; no se enumeran otras cuantizaciones publicadas |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (checkpoint fusionado en bfloat16) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer densa de Qwen2.5-7B-Instruct, con atencion por cabezas y sin componentes MoE ni SSM. El ajuste se realizo con QLoRA: cuantizacion 4-bit NF4 del modelo base, rango de LoRA 32, alfa 64 y aplicacion a todos los modulos lineales, seguido de la fusion de los adaptadores en un checkpoint bfloat16. La secuencia de entrenamiento se limito a 4.096 tokens, con `train_on_prompt: false` y `mask_history: false`, lo que implica que las perdidas se calculan sobre las respuestas generadas y no sobre el historial de conversacion.

El dataset procede de la destilacion de un modelo profesor y su canonizacion en los tres formatos de tarea del Spec Manager (extraccion de especificacion, actualizacion por Q&A y generacion de preguntas de clarificacion). Se emplearon 5.981 registros de entrenamiento y 210 de validacion, con un esquema de 2 epocas, 748 pasos, tamano de lote efectivo 16 y tasa de aprendizaje 1e-4 con decaimiento coseno. Las metricas finales reportadas son `train_loss = 0.0430` y `eval_loss = 0.0515`, valores coherentes con un ajuste cerrado sobre un dominio estrecho y un conjunto de validacion pequeno.

## Capacidades

- Extraccion de especificacion (E1): parsea descripciones de usuario en lenguaje natural, incluidas las ambiguas o con requisitos en conflicto, y las convierte en un grafo de caracteristicas JSON con etiquetas de procedencia (`user-stated`, `agent-assumed`, `inferred`).
- Actualizacion por Q&A (E2): incorpora pares de pregunta y respuesta de clarificacion a la especificacion existente con etiqueta `answer-confirmed`, preservando las caracteristicas no afectadas y registrando las resoluciones de conflictos.
- Generacion de preguntas de clarificacion (E3): produce preguntas dirigidas exclusivamente a los campos de especificacion no resueltos, y devuelve cero preguntas cuando todos los campos obligatorios estan cubiertos.
- Salida estructurada: el modelo esta orientado a emitir JSON de grafo de caracteristicas, no texto libre conversacional.
- Integracion con pipeline: se invoca mediante el flag `--use-spec-manager` en el pipeline de ProCAD, lo que sugiere un contrato de entrada y salida fijado por el kernel deterministico `src/spec_manager.py`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Conversion de briefs de diseno en especificaciones formales: el modelo recibe la descripcion textual de una pieza o ensamblaje y devuelve un grafo de caracteristicas JSON con trazabilidad de que datos aporto el usuario y cuales infirio el sistema, lo que permite auditar decisiones antes de generar geometria.
- Deteccion temprana de ambiguedades en requisitos: ante prompts contradictorios, el modelo etiqueta las caracteristicas en conflicto y genera preguntas de clarificacion acotadas a los campos no resueltos, evitando iteraciones largas con el cliente.
- Bucle de clarificacion con el usuario final: tras una primera extraccion, el sistema presenta las preguntas generadas por E3, recoge las respuestas y las integra con E2 sin sobrescribir el resto de la especificacion, lo que reduce el riesgo de perder requisitos ya confirmados.
- Generacion de documentacion tecnica trazable: el grafo de procedencia (`user-stated`, `agent-assumed`, `inferred`, `answer-confirmed`) sirve como registro de decisiones de diseno para revisiones de ingenieria o auditorias de calidad.
- Integracion en herramientas CAD basadas en CadQuery: al producir una especificacion estructurada y validable por el kernel deterministico, el modelo actua como capa de lenguaje natural previa a la generacion de scripts CadQuery, separando la interpretacion semantica de la sintesis geometrica.
- Prototipado de asistentes de diseno conversacional: equipos que construyen asistentes para ingenieria mecanica pueden usar este checkpoint como componente de gestion de especificaciones dentro de un sistema mayor, siempre que asuman la revision de licencia y la validacion humana de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: `train_loss = 0.0430` y `eval_loss = 0.0515` sobre 210 registros de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para secuencias largas.
- VRAM estimada con cuantizacion de 8 bits: en torno a 8-9 GB; con 4 bits (GGUF Q4), en torno a 4,5-5,5 GB, aunque no se publican versiones GGUF oficiales de este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en bfloat16 con concurrencia; RTX 4090 (24 GB) suficiente para una instancia en bfloat16 o varias en cuantizacion.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 en bfloat16 con contexto moderado; en RTX 4060 Ti 16 GB o inferiores seria necesario cuantizar.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente vLLM; llama.cpp u Ollama requeririan conversion a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProCAD-spec-manager | 7.000 M (denso) | 4.096 en entrenamiento | Spec Manager para ProCAD (JSON de especificacion) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7.000 M (denso) | 32.768 nativo | Instrucciones generales, multilingue | Apache 2.0 (modelo base) | Ampliamente disponible |
| Qwen2.5-Coder-7B-Instruct | 7.000 M (denso) | 32.768 nativo | Generacion de codigo | Apache 2.0 | Ampliamente disponible |
| Modelos especializados en CAD por lenguaje natural | No disponible | No disponible | Generacion de scripts CAD | No disponible | No disponible |

La comparacion con el modelo base es la mas informativa: ProCAD-spec-manager restringe el comportamiento a tres tareas concretas y reduce el contexto efectivo a 4.096 tokens, por lo que no sustituye a Qwen2.5-7B-Instruct en usos generales. Frente a modelos de codigo como Qwen2.5-Coder, la diferencia es de proposito: este checkpoint no genera geometria ni scripts CadQuery, solo la especificacion previa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido. Es un bloqueo directo para produccion hasta aclararlo con el autor.
- Idiomas no declarados: no se indica que idiomas soporta el ajuste; el modelo base es multilingue, pero el dataset de destilacion puede estar dominado por un solo idioma, con riesgo de degradacion fuera de el.
- Dominio muy estrecho: el ajuste esta disenado para tres tareas del Spec Manager; fuera de ese contrato (JSON de grafo de caracteristicas, Q&A de clarificacion, preguntas dirigidas) el rendimiento no esta garantizado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion estructural: al generar JSON con campos inferidos, el modelo puede inventar caracteristicas marcadas como `inferred` o `agent-assumed` que no se correspondan con la intencion del usuario; la validacion por el kernel deterministico es imprescindible.
- Conjunto de validacion reducido: 210 registros de evaluacion y una unica perdida reportada no permiten estimar la calidad en tareas reales ni la robustez ante distribuciones distintas.
- Contexto de entrenamiento limitado a 4.096 tokens: descripciones de diseno o historiales de Q&A mas largos pueden truncarse o degradar la coherencia de la especificacion.
- Sin benchmarks publicados: no hay resultados en MMLU, HumanEval, GSM8K ni metricas especificas de extraccion de especificaciones, por lo que la comparacion con alternativas es imposible con datos.
- Adopcion nula verificable: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento posterior.
- Ausencia de tool calling documentado: si el pipeline de ProCAD requiere llamadas a herramientas, esa capa debe implementarse fuera del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isa407-procad/ProCAD-spec-manager
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del autor (isa407-procad): https://huggingface.co/isa407-procad
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
