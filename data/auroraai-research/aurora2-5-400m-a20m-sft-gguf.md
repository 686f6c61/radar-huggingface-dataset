# AuroraAI-Research/Aurora2.5-400M-A20M-SFT-GGUF

## Resumen

Aurora2.5-400M-A20M-SFT-GGUF es la distribucion en formato GGUF del modelo Aurora2.5-400M-A20M-SFT, desarrollado por AuroraAI-Research. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) de pequeno tamano: 399.325.182 parametros totales (aproximadamente 400M) de los que solo 20M estan activos por token, segun indica el sufijo A20M del nombre. Esta pensado como "small language model" post-entrenado mediante SFT para generacion de texto conversacional en ingles.

La relevancia de esta publicacion es doble. Por un lado, demuestra que la arquitectura MoE puede aplicarse a escalas muy reducidas (400M totales, 20M activos), lo que reduce drasticamente el coste computacional por token frente a un modelo denso equivalente. Por otro lado, el repo GGUF incluye unicamente dos cuantizaciones, Q8_0 y F16, ambas descritas por el autor como practicamente sin perdida.

Un caveat importante: los ficheros GGUF requieren un fork propio de llama.cpp (ThatHungarian/llama.cpp-aurora) y no funcionan con el llama.cpp upstream estandar. Esto limita la portabilidad del modelo fuera del ecosistema del autor y condiciona cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer |
| Parametros totales | 399.325.182 (aproximadamente 400M) |
| Parametros activos | 20M (segun el sufijo A20M del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) y F16 (media precision) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); pesos originales presumiblemente safetensors en el repo base |
| Entrenamiento | Post-entrenamiento con SFT (supervised fine-tuning) |
| Optimizador mencionado | Muon (tag "muon") |
| Tamano del repo | 1.3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 400M parametros totales y 20M activos por token, lo que implica un ratio de activacion del 5 %. El tag "muon" sugiere que el entrenamiento utilizo el optimizador Muon, una alternativa a AdamW popularizada en entrenamientos recientes de modelos de gran escala por su eficiencia en la actualizacion de matrices de pesos. El modelo ha pasado por una fase de post-entrenamiento mediante SFT, lo que indica que parte de una base pre-entrenada (Aurora2.5-400M-A20M) y se ha ajustado para comportamiento conversacional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). La model card del repo GGUF remite al repositorio original para mas informacion sobre capacidades y uso previsto.

## Capacidades

- Generacion de texto conversacional en ingles, tras el ajuste SFT.
- Razonamiento basico y respuesta a instrucciones, propio de un modelo pequeno post-entrenado.
- No hay evidencia en la informacion disponible de soporte de tool calling o function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- Multilingue: limitado a ingles segun el campo language de la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: con 20M parametros activos por token, el coste de inferencia es muy bajo, lo que permite iterar sobre prompts y flujos conversacionales en local sin GPU dedicada.
- Clasificacion y etiquetado de texto ligero: tareas de categorizacion de mensajes, deteccion de intencion o extraccion simple pueden resolverse con un modelo de este tamano embebido en un pipeline.
- Generacion de respuestas en entornos con recursos limitados: al caber en cuantizacion Q8_0 en menos de 1 GB, es viable en dispositivos edge, contenedores pequenos o CPUs.
- Filtrado y preprocesado de datos: generacion de resumenes cortos, reescrituras o normalizacion de texto antes de pasarlo a un modelo mayor.
- Educacion e investigacion sobre MoE de baja escala: sirve como banco de pruebas para estudiar el comportamiento de un MoE con 5 % de activacion en tareas controladas.
- Experimentacion con el fork llama.cpp-aurora: util para equipos que quieran evaluar el ecosistema del autor o comparar el rendimiento del fork frente a llama.cpp estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en F16, aproximadamente 0,8 GB para los pesos (400M parametros a 2 bytes); en Q8_0, aproximadamente 0,4 GB. El repo completo ocupa 1,3 GB, lo que incluye ambos formatos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien cabe en iGPU y en CPU.
- Cabe en GPU consumer: si, con margen amplio, incluso en GPUs de 4 GB o menos.
- Opciones de despliegue: exclusivamente el fork ThatHungarian/llama.cpp-aurora; el llama.cpp upstream no esta soportado. No hay evidencia de soporte en vLLM, TGI, Ollama u otros motores.
- Latencia y throughput: no disponibles. Por el ratio de activacion (20M de 400M), se espera un throughput alto por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Aurora2.5-400M-A20M-SFT-GGUF | 400M | 20M | no disponible | Apache 2.0 | GGUF (fork propio) |
| Qwen2.5-0.5B | 500M | denso | 32K | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 360M | denso | 8K | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1.1B | denso | 2K | Apache 2.0 | safetensors, GGUF |

La ventaja teorica de Aurora2.5-400M-A20M es su bajo numero de parametros activos (20M), que reduce el coste por token frente a modelos densos de tamano similar. Sin embargo, la falta de benchmarks publicados y la dependencia de un fork no estandar de llama.cpp dificultan una comparacion rigurosa con alternativas como Qwen2.5-0.5B o SmolLM2-360M, que cuentan con ecosistema estandar y datos de evaluacion publicos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Modelo de 400M parametros: riesgo elevado de alucinacion y de razonamiento limitado en tareas complejas.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados, lo que limita la trazabilidad.
- Dependencia critica del fork llama.cpp-aurora: no funciona con llama.cpp upstream, lo que complica el despliegue estandar y la integracion en pipelines existentes.
- Solo dos cuantizaciones disponibles (Q8_0 y F16); no hay opciones de menor precision (Q4, Q5) para entornos mas restringidos.
- Sin benchmarks publicados: no es posible validar el rendimiento real frente a alternativas antes de desplegar.
- Longitud de contexto no documentada: no recomendable para tareas que requieran ventanas largas sin verificacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AuroraAI-Research/Aurora2.5-400M-A20M-SFT-GGUF
- Modelo base: https://huggingface.co/AuroraAI-Research/Aurora2.5-400M-A20M-SFT
- Fork de llama.cpp requerido: https://github.com/ThatHungarian/llama.cpp-aurora
