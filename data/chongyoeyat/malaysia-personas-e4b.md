# CHONGYOEYAT/malaysia-personas-e4b

## Resumen

malaysia-personas-e4b es un modelo de lenguaje de 4.000 millones de parametros (E4B) derivado de NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, publicado por el usuario CHONGYOEYAT. Se trata de un merge completo en BF16 de un adaptador QLoRA (r=32, alpha=64) entrenado sobre el dataset sintetico Nemotron-Personas-Malaysia de NVIDIA, junto con datos de dialogo, matematicas y tool calling generados por un modelo profesor.

El modelo resuelve un nicho concreto: ofrecer un asistente pequeno en bahasa melayu que conozca la poblacion sintetica de personas malayas y, al mismo tiempo, conserve las capacidades de codigo y tool calling del modelo base. Su relevancia radica en que demuestra que un ajuste fino ligero sobre un modelo pequeno permite especializar un dominio linguistico y cultural sin degradar el rendimiento general del modelo original.

El contexto nativo del modelo base es de 65.536 posiciones, aunque el entrenamiento del adaptador se limito a 3.072 tokens. El repo ocupa 0,0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar subidos o que la informacion esta incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma-4-E4B-it via Nemotron-3.5-Bolt-E4B), 42 capas, vocabulario de 262.144 tokens |
| Parametros totales | 4.000 millones (E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 posiciones (entrenamiento del adaptador limitado a 3.072) |
| Tipos de cuantizacion | BF16 de origen; compatible con cuantizaciones derivadas (4-bit NF4 usada durante el QLoRA) |
| Idiomas soportados | ms (bahasa melayu), en (ingles) |
| Licencia | OpenMDW-1.1 (uso comercial, modificacion y redistribucion permitidos; requiere mantener avisos de origen) |
| Formato de pesos | safetensors (BF16, modelo fusionado completo) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, un transformer de 42 capas con vocabulario de 262.144 tokens, que a su vez fue post-entrenado a partir de Google Gemma-4-E4B-it (Apache-2.0). Sobre esa base se aplico un QLoRA en 4-bit NF4 con rango 32, alpha 64, dropout 0,05 y 258 pares de adaptadores LoRA, durante 1 epoca con tasa de aprendizaje 2e-4 y longitud maxima de secuencia de 3.072 tokens.

Los datos de entrenamiento combinan tres fuentes: el dataset de personas `anywhere` (47.948 filas), datos de profesor `teacher` (53.699 filas) generados con `nextplus-local-llm` para dialogo, matematicas y tool calling, y un replay de GSM8K al 25 % de la fraccion objetivo de tokens. La fusion se realizo aplicando `W += (alpha/r)·B@A` directamente sobre los pesos BF16, el mismo merge usado en los scripts de evaluacion.

## Capacidades

- Generacion de texto conversacional en bahasa melayu e ingles.
- Conocimiento de la poblacion sintetica de personas malayas del dataset Nemotron-Personas-Malaysia.
- Razonamiento matematico (GSM8K) con respuestas en digitos arabigos de forma consistente (100/100 generaciones frente a 63/100 del base).
- Tool calling y function calling, con soporte de canal de pensamiento mediante `enable_thinking=True` en `apply_chat_template`.
- Capacidad de codigo y agentes heredada del modelo base.
- Respuestas abiertas sin volcar perfiles de persona (comportamiento verificado en chat probe).
- Salida con marcadores de canal de Gemma (`<|channel>thought`, `<|tool_call>`), no JSON; parada en `<turn|>` (token id 106).

## Casos de uso

- Atencion al cliente en bahasa melayu: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens, aunque en la practica el adaptador se entreno con 3.072, por lo que se recomienda ese rango para produccion.
- Asistente con tool calling en aplicaciones malayas: soporta function calling con canal de pensamiento activado, adecuado para integrar en pipelines que requieran invocar APIs externas.
- Generacion de codigo en produccion: conserva la capacidad de codigo del base y puede integrarse en flujos de CI/CD para sugerencias o revisiones.
- Razonamiento matematico asistido: su rendimiento en GSM8K (81 %) y su consistencia en formato de respuesta lo hacen util para tutoria o resolucion de problemas paso a paso.
- Sistemas de RAG sobre conocimiento malayo: el modelo esta pensado para combinarse con recuperacion, ya que las preguntas factuales sobre personas fuera del conjunto de entrenamiento deben pasar por RAG.
- Prototipado de asistentes personalizados: al conocer personas sinteticas, sirve para generar dialogos de prueba o simulaciones de usuario en entornos de desarrollo.
- Evaluacion de sesgos y comportamiento multilingue: util como banco de pruebas para estudiar el equilibrio entre especializacion cultural y capacidades generales en modelos pequenos.

## Benchmarks y rendimiento

| Benchmark | Base (Bolt-E4B) | Este modelo | Notas |
|---|---|---|---|
| GSM8K (n=100) | 79,0 % | 81,0 % | +2,0 puntos, no significativo con n=100 |
| Knowledge profile — closed ppl | 38,77 | 2,83 | in-sample, 40 personas |
| Knowledge profile — open_ctx ppl | 43,56 | 2,91 | cota superior, no metrica de conocimiento |
| Knowledge profile — reverse | 0/40 | 2/40 | maldicion de la inversion; 2/40 es nivel de azar |
| Knowledge profile — mc (estricto) | 17/40 | 3/40 | el modelo responde con nombre de opcion en 31/40 |
| Knowledge profile — mc (reevaluado) | 17/40 | 18/40 | aceptando digito o nombre de opcion |
| Chat probe (4 prompts) | pass | pass | 0 CJK, sin volcado de persona |

Caveat de multiple choice: el scorer comprueba `txt[:1] == gold_digit`, pero el modelo responde 31/40 items con el nombre de la opcion en lugar del digito. Reevaluado aceptando digito o nombre, obtiene 18/40 frente a 17/40 del base; el conocimiento no regresiono, cambio el formato de salida. Caveat de GSM8K: el base responde con digitos arabigos en 63/100 generaciones y este modelo en 100/100, por lo que parte de la mejora es de formato y no de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-10 GB para los 4.000 millones de parametros mas overhead de contexto.
- En cuantizacion 4-bit: aproximadamente 2,5-3,5 GB de VRAM, apto para GPUs consumer.
- GPUs recomendadas: A100, H100 o L40S para produccion en BF16; RTX 4090, RTX 3090 o RTX 4080 para BF16 con contexto moderado; GPUs de 8 GB o menos solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090/3090 en BF16 y en GPUs de 8 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers (carga directa sin PEFT ni `trust_remote_code`), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF a partir del safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| malaysia-personas-e4b | 4.000 M | 65.536 | OpenMDW-1.1 | Especializado en personas malayas, tool calling |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 4.000 M | 65.536 | OpenMDW-1.1 | Modelo base, sin especializacion malaya |
| Google Gemma-4-E4B-it | 4.000 M | no disponible | Apache-2.0 | Origen del linaje, sin ajuste malayo |

No se dispone de datos comparativos de benchmarks frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El conocimiento de personas proviene de un dataset sintetico: ninguna persona nombrada debe tratarse como real.
- Las preguntas factuales sobre personas fuera del conjunto de entrenamiento se responden con confianza pero de forma incorrecta (precision inversa 2/40); deben canalizarse por RAG.
- La perplejidad en closed ppl (2,83) es mas laxa que la del adaptador solo de personas (2,34) porque la mezcla incluye datos de agente, SWE y codigo; ajustarlo requeriria cambiar la proporcion de replay.
- El formato de salida en multiple choice deriva hacia nombres de opcion en lugar de digitos, lo que puede romper parsers estrictos.
- El entrenamiento se limito a 3.072 tokens pese a que el modelo soporta 65.536; el comportamiento en contextos largos no esta validado.
- La licencia OpenMDW-1.1 permite uso comercial, pero exige retener el acuerdo y los avisos de origen; no se puede relicenciar a Apache-2.0 o MIT.
- El repo figura con 0,0 GB, por lo que conviene verificar la disponibilidad real de los pesos antes de integrarlo en produccion.
- Riesgo de alucinacion inherente a modelos de 4.000 millones de parametros, especialmente en conocimiento factual.
- La salida usa marcadores de canal de Gemma y no JSON; los integradores deben adaptar el parseo y la parada en `<turn|>`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CHONGYOEYAT/malaysia-personas-e4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Dataset de personas: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Malaysia
- Modelo origen del linaje: https://huggingface.co/google/gemma-4-E4B-it
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
