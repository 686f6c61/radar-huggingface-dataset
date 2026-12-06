# MinkWungNe/Qwen2.5-7B-Vinallaw-GGUF

## Resumen

Qwen2.5-7B-Vinallaw-GGUF es un ajuste fino del modelo Qwen2.5-7B-Instruct de Alibaba, especializado en consultas sobre el derecho de trafico vial de Vietnam y en la generacion de salidas JSON estructuradas de cinco claves para sistemas de generacion aumentada por recuperacion (RAG). Lo desarrolla el usuario MinkWungNe y se distribuye unicamente en formato GGUF cuantizado Q4_K_M, pensado para su uso con Ollama.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros, y se ha adaptado mediante QLoRA al dominio legal del trafico en Vietnam. Su proposito es servir como componente generativo de un chatbot de consulta legal que combina recuperacion documental con respuestas estructuradas en JSON.

Es relevante dentro de un nicho muy concreto: aplicaciones de asistencia legal en vietnamita que necesitan respuestas consistentes y parseables por maquina. No es un modelo de proposito general ni un modelo multilingue amplio; su alcance esta deliberadamente restringido al dominio y al idioma indicados. La licencia Apache 2.0 facilita su integracion en productos comerciales, aunque el rendimiento real fuera del dominio no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-7B-Instruct, un transformer denso de 7.615.616.512 parametros con atencion causal estandar. Sobre esa base se aplico un ajuste fino con QLoRA, es decir, adaptacion de bajo rango sobre pesos cuantizados, orientado a dos tareas: la consulta de normativa de trafico vial vietnamita y la generacion de una salida JSON estructurada de cinco claves que alimenta el pipeline RAG del sistema Traffic-Law-Chatbot.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste QLoRA. Los pesos publicados corresponden a la version cuantizada Q4_K_M del modelo ajustado, no a los pesos completos en precision original.

## Capacidades

- Generacion de texto en vietnamita centrada en derecho de trafico vial.
- Generacion de salidas JSON estructuradas de cinco claves, disenadas para integrarse en un pipeline RAG.
- Consulta legal asistida sobre normativa de trafico de Vietnam.
- Despliegue local mediante Ollama con el nombre de modelo `vinallaw-qwen`.
- Compatibilidad con endpoints (segun los tags del repositorio).
- Soporte de tool calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo declara unicamente vietnamita.

## Casos de uso

- Consulta de normativa de trafico para ciudadanos: el modelo responde en vietnamita a preguntas sobre sanciones, limites de velocidad o procedimientos, apoyandose en el contexto recuperado por el sistema RAG.
- Asistente legal integrado en un chatbot web: al devolver JSON de cinco claves, la respuesta se puede renderizar en interfaces estructuradas (por ejemplo, articulo, infraccion, sancion, procedimiento y referencia) sin postprocesado complejo.
- Backend de recuperacion aumentada: el modelo actua como generador final del pipeline, consumiendo los fragmentos recuperados y produciendo una respuesta trazable y parseable.
- Prototipado local para desarrolladores: al estar en GGUF Q4_K_M, se puede ejecutar en estaciones de trabajo sin GPU dedicada mediante Ollama, lo que acelera la iteracion sobre el sistema de chatbot.
- Formacion y divulgacion juridica: respuestas guiadas sobre normativa de trafico para uso interno de despachos o administraciones, siempre con supervision humana.
- Evaluacion de pipelines RAG legales: sirve como referencia para comparar estrategias de recuperacion y de formato de salida en un dominio acotado y con salida JSON verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con la cuantizacion Q4_K_M publicada (archivo de unos 4,7 GB en el repositorio).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son viables, con mayor margen de contexto en las de mayor memoria.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU mediante Ollama con rendimiento reducido.
- Opciones de despliegue: Ollama (soporte oficial documentado en la model card), llama.cpp y otros runners compatibles con GGUF; vLLM y TGI no estan confirmados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-7B-Vinallaw-GGUF | 7,6 B | no disponible | vietnamita (dominio legal) | Apache 2.0 | GGUF Q4_K_M |
| Qwen2.5-7B-Instruct | 7,6 B | no disponible en esta ficha | multilingue | Apache 2.0 | safetensors, GGUF |
| Otros ajustes legales en vietnamita | no disponible | no disponible | vietnamita | no disponible | no disponible |

La comparacion con el modelo base es la mas directa: Vinallaw hereda el tamano y la licencia de Qwen2.5-7B-Instruct, pero restringe el idioma y el dominio y solo publica pesos cuantizados. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo esta especializado en derecho de trafico de Vietnam; su comportamiento fuera de ese dominio no esta documentado y probablemente degrade.
- Solo declara soporte de vietnamita; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinacion legal: al ser un modelo generativo ajustado, puede producir referencias normativas inexistentes o desactualizadas; requiere verificacion humana en cualquier uso real.
- Solo se publica la cuantizacion Q4_K_M, lo que limita la precision maxima alcanzable y la posibilidad de reajustar o fusionar pesos.
- No se documentan sesgos conocidos, volumen de datos de entrenamiento ni evaluaciones de seguridad.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de benchmarks y de documentacion sobre el dataset de ajuste supone un riesgo para despliegues en produccion sin evaluacion propia.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MinkWungNe/Qwen2.5-7B-Vinallaw-GGUF
- Codigo y sistema RAG: https://github.com/MinkWungNe/Traffic-Law-Chatbot
- Modelfile para Ollama: https://github.com/MinkWungNe/Traffic-Law-Chatbot/blob/main/models/Modelfile.llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
