# Navanjana/Detective-Qwen3-4B-Reasoner-v1

## Resumen

Detective-Qwen3-4B-Reasoner-v1 es un modelo de lenguaje de 4.022 millones de parametros (4B) desarrollado por Navanjana mediante ajuste fino supervisado (SFT) y rejection-sampling fine-tuning (RFT) sobre el modelo base Qwen/Qwen3-4B-Thinking-2507. El modelo esta especializado en razonamiento estructurado aplicado a la resolucion de casos detectivescos ficticios, verificacion de afirmaciones y QA multi-documento, con un enfasis explicito en separar evidencia de suposiciones y en declarar cuando la informacion disponible es insuficiente.

La relevancia del modelo reside en su enfoque de "razonamiento transparente": genera cadenas de pensamiento internas mediante etiquetas think y las acompania de una respuesta final corta y verificable. Segun la model card, el ajuste eleva la precision global en un conjunto de evaluacion interno del 0,200 (modelo base) al 0,715 (modelo final con RFT), lo que supone una mejora sustancial en la tarea especifica para la que fue entrenado.

El modelo esta disenado exclusivamente para ingles, tiene una licencia Apache-2.0 y se distribuye en formato safetensors con pesos bf16 completamente fusionados (LoRA mergeado). No obstante, su autor lo posiciona explicitamente como herramienta de investigacion y educacion, no apta para decisiones sobre personas reales ni para ambitos medicos, legales o de vigilancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 3.072 tokens en entrenamiento; la model card recomienda hasta 4.096 tokens nuevos en generacion (contexto nativo del base no especificado en la informacion disponible) |
| Tipos de cuantizacion | No especificados en la informacion disponible; pesos publicados en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (modelo base); las licencias de los datasets upstream pueden imponer restricciones adicionales |
| Formato de pesos | safetensors (LoRA bf16 completamente fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Thinking-2507, un transformer decoder-only denso de aproximadamente 4B parametros perteneciente a la familia Qwen3, que incorpora un modo de razonamiento explicito (thinking). Sobre esta base, el autor aplico un pipeline de dos etapas: primero SFT (supervised fine-tuning) y despues RFT (rejection-sampling fine-tuning). El ajuste se realizo con LoRA de rango 64 y alpha 128, dropout 0,05, optimizador AdamW con schedule coseno y learning rate minimo, gradient checkpointing, batch de 8 secuencias por dispositivo con 4 pasos de acumulacion (32 secuencias por paso de optimizador) y longitud maxima de secuencia de 3.072 tokens.

Los pesos finales se publican como LoRA completamente fusionado en bf16, de modo que el modelo se carga directamente con transformers sin necesidad de aplicar adaptadores. La innovacion principal no es arquitectonica sino de comportamiento: el modelo fue entrenado para producir razonamiento estructurado dentro de etiquetas think, separando hechos de suposiciones, identificando contradicciones y huecos de evidencia, y emitiendo una respuesta final concisa o, cuando procede, una declaracion explicita de evidencia insuficiente. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de indicar que combina datos de casos detectivescos, QA multi-documento, verificacion de afirmaciones y ciencia.

## Capacidades

- Generacion de texto con razonamiento estructurado en cuatro modos definidos por system prompt: DETECTIVE, INTEL, SCIENCE y GENERAL.
- Resolucion de casos detectivescos ficticios y deduccion logica con cadenas de pistas, hipotesis y eliminacion de contradicciones.
- QA multi-documento y verificacion de afirmaciones (fact-checking) con seguimiento de fuentes y evaluacion de fiabilidad.
- Razonamiento cientifico basado en evidencia: observaciones, principios, hipotesis y conclusion soportada.
- Razonamiento paso a paso en logica cotidiana y matematicas basicas (modo GENERAL).
- Generacion de razonamiento interno con etiquetas think y respuesta final corta y verificable.
- Declaracion explicita de evidencia insuficiente cuando no es posible concluir.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de casos ficticios para formacion: el modelo puede recibir un caso con pistas y generar una cadena de deduccion estructurada, util en entornos educativos de logica y derecho simulado.
- Verificacion de afirmaciones en corpus documentales: en modo INTEL, compara multiples documentos, rastrea fuentes y senala contradicciones, adecuado para prototipos de fact-checking interno.
- Auditoria de informes con evidencia dispersa: dado un conjunto de documentos, identifica que conclusiones estan soportadas y cuales carecen de respaldo, gracias a su entrenamiento en deteccion de huecos de evidencia.
- Asistente de razonamiento cientifico en educacion: en modo SCIENCE, analiza observaciones y principios para proponer hipotesis y descartar explicaciones alternativas, con respuesta final solo si esta soportada.
- Generacion de explicaciones trazables para revision humana: la separacion entre razonamiento interno (etiquetas think) y respuesta final facilita la auditoria del proceso, util en pipelines de revision de calidad.
- Prototipado de sistemas de soporte a la decision con contexto moderado: con ventana de entrenamiento de 3.072 tokens, encaja en tareas de analisis de documentos cortos o medianos donde se requiere justificar cada conclusion.
- Evaluacion comparativa de tecnicas de ajuste: al publicarse los tres estados (base, SFT, RFT) con metricas internas, sirve como referencia para investigar el impacto de RFT en modelos de 4B.

## Benchmarks y rendimiento

La model card reporta unicamente precision global en el conjunto de evaluacion interno del proyecto (held-out), no benchmarks publicos estandar:

| Modelo | Precision global (evaluacion interna) |
|---|---|
| Modelo base (Qwen3-4B-Thinking-2507) | 0,200 |
| Modelo SFT fusionado | 0,662 |
| Modelo RFT fusionado (este modelo) | 0,715 |

Estos resultados corresponden a un protocolo interno y no han sido verificados de forma independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB (las cuantizaciones no estan publicadas oficialmente y requeririan conversion propia).
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con throughput alto; RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso en bf16 sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag text-generation-inference), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados oficialmente para este modelo, aunque al ser un transformer Qwen3 estandar deberian ser viables previa conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detective-Qwen3-4B-Reasoner-v1 | 4B | 3.072 tokens (entrenamiento) | Razonamiento detective/verificacion (SFT+RFT) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 | 4B | No disponible en la informacion | Razonamiento general con modo thinking | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en la informacion | Razonamiento destilado | MIT | Hugging Face |

La comparativa se limita a alternativas de la misma categoria (modelos densos de 1,5-4B orientados a razonamiento). No se dispone de datos de benchmarks publicos comparables para este modelo, por lo que la comparacion de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es solo para investigacion y educacion, y que no debe usarse para decisiones medicas, legales, de vigilancia, seguridad, empleo ni sobre personas reales.
- Riesgo de alucinacion: la model card advierte que puede producir conclusiones seguras pero incorrectas.
- Idiomas: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Contexto limitado: el entrenamiento se realizo con secuencias de 3.072 tokens, lo que restringe el volumen de evidencia que el modelo maneja de forma fiable.
- Los resultados de evaluacion son internos y no verificados de forma independiente; el autor recomienda reevaluar en un entorno limpio antes de cualquier uso en produccion.
- Restricciones de licencia: aunque el modelo base es Apache-2.0, las licencias de los datasets upstream pueden imponer condiciones adicionales.
- Requiere system prompt especifico por modo (DETECTIVE, INTEL, SCIENCE, GENERAL); fuera de esos modos el comportamiento puede degradarse.
- No se documenta soporte de tool calling, agentes, vision ni audio, lo que limita su integracion en pipelines agenticos.
- Modelo con 0 likes y 272 descargas en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navanjana/Detective-Qwen3-4B-Reasoner-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
