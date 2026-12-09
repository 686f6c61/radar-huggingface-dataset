# 0xemkey/qwen3-0.6b-robotics-dapt

## Resumen

Qwen3-0.6B Robotics DAPT es un checkpoint de preentrenamiento adaptado al dominio (Domain-Adaptive Pretraining, DAPT) construido por el desarrollador independiente Mehmet Kara (0xemkey) a partir del modelo base Qwen/Qwen3-0.6B de Alibaba. El modelo parte de la arquitectura Qwen3 de 0,6 mil millones de parametros y ha sido sometido a un preentrenamiento continuado sobre un corpus privado de contenido relacionado con robotica, sin una fase posterior de ajuste por instrucciones verificadas por ejecucion.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de estudio poco habitual: un resultado negativo publicado de forma explicita. El autor reporta que el DAPT sin ajuste de instrucciones degrada la capacidad de seguir instrucciones del modelo base, pasando de un 4,2 por ciento de Pass@1 en el benchmark propio ART v1 a un 0,0 por ciento. Por otro lado, sirve de advertencia practica sobre los riesgos de aplicar preentrenamiento de dominio sin una etapa de alineamiento posterior.

Se trata de un modelo de 596.049.920 parametros reales (segun los pesos en safetensors), con un repositorio de 1,2 GB, licencia restrictiva no comercial y sin datos publicados sobre longitud de contexto, idiomas o composicion del dataset de entrenamiento. No debe confundirse con un modelo listo para produccion: es un artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | all-rights-reserved-non-commercial (uso solo para investigacion no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-0.6B original: un transformer decoder-only denso de aproximadamente 0,6 mil millones de parametros. Sobre esa base, el autor aplica una fase de preentrenamiento adaptado al dominio (DAPT) con un corpus de robotica que, segun la model card, permanece privado por defecto y solo se comparte en colaboraciones de investigacion verificadas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La innovacion metodologica no esta en la arquitectura, sino en la transparencia del experimento: el autor conserva y publica un resultado negativo. El checkpoint no incluye ajuste por instrucciones verificado por ejecucion, lo que, segun sus propias mediciones, provoca una perdida de capacidad de seguimiento de instrucciones respecto al modelo base. El benchmark empleado es ART v1 (Agentic Robotics Tasks, version 1), un conjunto de 24 tareas definido por el propio autor dentro de su harness de evaluacion.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3-0.6B.
- Exposicion a vocabulario y patrones propios del dominio de robotica tras el preentrenamiento continuado.
- Compatibilidad con el pipeline de transformers y con text-generation-inference (etiquetas del repositorio).
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- No dispone de ajuste por instrucciones verificado: el rendimiento en tareas instruccionales es inferior al del modelo base.
- Soporte de tool calling: no disponible de forma fiable tras el DAPT.
- Capacidades de agente y razonamiento multi-paso: no acreditadas; el benchmark propio arroja 0/24.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre DAPT y olvido catastrofico: el checkpoint sirve como referencia empirica para estudiar como el preentrenamiento de dominio sin alineamiento posterior degrada el seguimiento de instrucciones (de 4,2 a 0,0 por ciento de Pass@1 en ART v1).
- Reproduccion de resultados negativos: util para equipos que quieran replicar el protocolo ART v1 y contrastar la caida de rendimiento frente al Qwen3-0.6B base.
- Analisis de dominio en robotica: permite inspeccionar que vocabulario y patrones adquiere un modelo pequeno tras preentrenamiento continuado sobre corpus tecnico del sector.
- Punto de partida para ajuste supervisado: un equipo de investigacion podria tomar este checkpoint y aplicar despues SFT o DPO con datos verificados por ejecucion, comparando si recupera o supera la linea base.
- Estudio de eficiencia en modelos pequenos: con 596 millones de parametros, es adecuado para experimentos de bajo coste en una sola GPU consumer, sin necesidad de infraestructura distribuida.
- Docencia y formacion: ejemplo didactico de por que el preentrenamiento de dominio no sustituye al alineamiento, con metricas publicadas y reproducibles.
- Evaluacion de harness de robotica: el modelo y su benchmark ART v1 pueden integrarse en pipelines de evaluacion de agentes roboticos como caso limite de bajo rendimiento.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor corresponden al protocolo A (ART v1 original):

| Modelo | ART v1 Pass@1 | Sintaxis valida |
|---|---:|---:|
| Qwen/Qwen3-0.6B (base) | 4,2 % (1/24) | 87,5 % (21/24) |
| 0xemkey/qwen3-0.6b-robotics-dapt | 0,0 % (0/24) | 83,3 % (20/24) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,6-0,8 GB para pesos; en 4 bits, en torno a 0,3-0,4 GB. No se publican ficheros GGUF oficiales, por lo que habria que generarlos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien cabe en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos anos e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference; llama.cpp u Ollama requeririan conversion previa a GGUF, no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0xemkey/qwen3-0.6b-robotics-dapt | 596 M | no disponible | ART v1: 0,0 % | No comercial (all rights reserved) | Hugging Face, 51 descargas |
| Qwen/Qwen3-0.6B | 596 M | no disponible en esta ficha | ART v1: 4,2 % | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen3-1.7B | 1,7 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion directa mas relevante es con su propio modelo base: el DAPT reduce el Pass@1 en ART v1 y la validez sintactica (de 87,5 a 83,3 por ciento) sin aportar mejoras medibles en el benchmark publicado. Frente a alternativas de mayor tamano de la misma familia, este checkpoint no ofrece ventajas de rendimiento y anade restricciones de licencia.

## Limitaciones y advertencias

- Resultado negativo documentado: el modelo obtiene 0/24 en ART v1, por debajo del modelo base (1/24). No es apto para tareas de seguimiento de instrucciones sin un ajuste posterior.
- Licencia restrictiva: todos los derechos reservados, solo permitido el uso para investigacion no comercial, visualizacion y evaluacion. Prohibido el uso comercial, el despliegue de pago y la redistribucion de pesos sin licencia escrita del autor.
- Inconsistencia en la model card: se menciona Apache 2.0 como herencia del modelo base y, a la vez, una licencia "all rights reserved non commercial". En caso de uso comercial, debe aclararse por escrito con el autor.
- Dataset de entrenamiento privado: no es posible auditar la composicion, el volumen de tokens ni la procedencia de los datos, lo que impide evaluar sesgos de dominio.
- Riesgo de alucinacion: no cuantificado; al no haber ajuste por instrucciones, la fidelidad factual no esta garantizada.
- Idiomas y contexto: sin documentar; no se debe asumir el contexto nativo de Qwen3 sin verificacion empirica.
- Sin cuantizaciones oficiales ni variantes GGUF: el despliegue en entornos ligeros requiere trabajo adicional de conversion.
- Madurez baja: 51 descargas y 0 likes en el momento de la ficha; sin comunidad ni soporte.
- No apto para produccion: es un artefacto de investigacion, no un modelo alineado ni evaluado con protocolos estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xemkey/qwen3-0.6b-robotics-dapt
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio GitHub del harness: https://github.com/0xemkey/robotics-llm-tuning-harness
- Demostracion en vivo: https://0xemkey.github.io/robotics-llm-tuning-and-harness/
- Perfil GitHub del autor: https://github.com/0xemkey
- Perfil Hugging Face del autor: https://huggingface.co/0xemkey
- Perfil X del autor: https://x.com/0xemkey
