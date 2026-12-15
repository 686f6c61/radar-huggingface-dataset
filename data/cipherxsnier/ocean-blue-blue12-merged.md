# cipherxsnier/ocean-blue-blue12-merged

## Resumen

Ocean Blue Blue-12 (merged bf16) es un modelo de lenguaje de 14.770 millones de parámetros derivado de Qwen/Qwen2.5-14B-Instruct mediante la fusión de un LoRA (adaptador de bajo rango) en los pesos completos del modelo base. Lo publica el usuario cipherxsnier bajo licencia Apache 2.0, y se presenta como el "campeón" de la serie Blue-12 y punto de partida para una futura iteración denominada Blue-14.

El modelo se distribuye en formato safetensors con pesos bf16 completos (29,6 GB en el repositorio) y está orientado a generación de texto conversacional y a servir como motor de un agente de programación en terminal llamado Ocean Code. La model card incluye además un sistema de verificación criptográfica denominado AgentProof, que ancla el hash SHA-256 de la propia tarjeta en un registro público firmado.

Su relevancia es limitada pero concreta: se trata de un fine-tuning ligero sobre una base sólida y ampliamente conocida (Qwen2.5-14B-Instruct), con licencia permisiva y compatibilidad con el ecosistema transformers y text-generation-inference. No obstante, la documentación técnica publicada es muy escasa y no incluye datos de entrenamiento, benchmarks ni detalles del LoRA fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, derivada de Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta hasta 131.072 tokens, pero no se confirma para este merge) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se listan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, obtenido al fusionar un LoRA sobre Qwen/Qwen2.5-14B-Instruct. El repositorio contiene los pesos completos resultantes de esa fusión en precisión bf16, con 14.770.033.664 parámetros y un tamaño de 29,6 GB. No se publica información sobre el rango del LoRA, el dataset utilizado, el número de tokens de entrenamiento, la composición de los datos ni si hubo etapas de RLHF, DPO o SFT adicionales más allá del ajuste del adaptador.

La model card menciona que este checkpoint es el punto de partida para "Blue-14" y remite a otro repositorio (cipherxsnier/ocean-blue-blue12) para consultar las puntuaciones del modelo. No se documentan innovaciones técnicas propias como decodificación especulativa, atención lineal ni arquitecturas híbridas; las capacidades heredadas provienen íntegramente del modelo base Qwen2.5-14B-Instruct.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y resolución de problemas de complejidad media, heredados del modelo base Qwen2.5-14B-Instruct.
- Generación de código, orientada explícitamente a un agente de programación en terminal (Ocean Code).
- Soporte de tool calling y function calling: no confirmado en la documentación del merge, aunque el modelo base Qwen2.5-14B-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: el autor lo posiciona como motor de un agente de código, pero no se detallan mecanismos específicos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión y audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente de programación en terminal: el modelo se integra en Ocean Code, un agente de código de línea de comandos distribuido por el mismo autor, y puede generar funciones, explicar código y proponer refactorizaciones a partir de instrucciones en lenguaje natural.
- Generación de código en pipelines de desarrollo: al estar basado en Qwen2.5-14B-Instruct, puede utilizarse para autocompletar fragmentos, generar tests unitarios o documentar funciones dentro de flujos de CI/CD, siempre que se valide la salida antes de aplicarla.
- Chat conversacional multi-turno: su formato de chat y su tamaño de 14B lo hacen adecuado para asistentes internos con conversaciones de varios turnos, aunque la longitud de contexto efectiva del merge no está documentada.
- Base para fine-tuning posterior: al publicarse los pesos completos en bf16 con licencia Apache 2.0, sirve como punto de partida para ajustes adicionales con LoRA o QLoRA en dominios específicos.
- Evaluación comparativa de merges: investigadores interesados en estudiar el efecto de fusionar LoRA sobre Qwen2.5-14B-Instruct pueden usar este checkpoint como referencia reproducible, dado que el autor publica el hash SHA-256 de la tarjeta en un registro firmado.
- Prototipado de agentes con verificación de procedencia: el sistema AgentProof permite comprobar la integridad de la model card, lo que puede resultar útil en entornos donde se requiere trazabilidad del artefacto desplegado.
- Despliegue en infraestructura propia con TGI o transformers: el modelo es compatible con text-generation-inference y con la librería transformers, lo que facilita su servicio en clústeres con GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio cipherxsnier/ocean-blue-blue12 para consultar las puntuaciones del modelo, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 30 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 40 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 16-18 GB, viable en GPUs consumer de gama alta como RTX 4090 (24 GB).
- VRAM estimada en cuantización de 4 bits: alrededor de 9-10 GB, viable en RTX 3090, RTX 4080 o RTX 4090; no se distribuyen versiones GGUF oficiales, por lo que habría que generarlas.
- GPU recomendadas para bf16: A100 40/80 GB, H100 80 GB, L40S 48 GB, o configuraciones multi-GPU con tensor parallelism.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con cuantización de 8 o 4 bits; en bf16 completo no cabe en una única GPU consumer.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta `text-generation-inference` presente en el repositorio), endpoints compatibles; no se documentan versiones para llama.cpp, Ollama ni vLLM, aunque vLLM debería funcionar al ser una arquitectura Qwen2 estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ocean Blue Blue-12 (merged) | 14,77B | No disponible | Apache 2.0 | Hugging Face, 119 descargas | Merge de LoRA sobre Qwen2.5-14B-Instruct |
| Qwen2.5-14B-Instruct | 14,77B | Hasta 131.072 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial de Alibaba |
| Qwen2.5-14B | 14,77B | Hasta 131.072 tokens | Apache 2.0 | Hugging Face | Variante base sin instrucciones |
| Mistral-Nemo-Instruct-2407 | 12B | 128.000 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con contexto largo |

La comparación directa con el modelo base es la más relevante: Ocean Blue Blue-12 añade un ajuste LoRA no documentado sobre Qwen2.5-14B-Instruct, con la misma licencia y arquitectura, pero sin datos públicos sobre mejoras de rendimiento ni sobre la longitud de contexto efectiva tras el merge.

## Limitaciones y advertencias

- Documentación técnica muy escasa: no se detallan datos de entrenamiento, hiperparámetros del LoRA, composición del dataset ni metodología de evaluación.
- Ausencia de benchmarks públicos en la información disponible: no es posible comparar objetivamente su rendimiento frente al modelo base.
- Riesgo de alucinación: inherente a los modelos de 14B, especialmente en tareas de razonamiento complejo o generación de código sin verificación.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5-14B-Instruct, que no se detallan en la tarjeta.
- Longitud de contexto no confirmada: aunque el modelo base soporta hasta 131.072 tokens, no se especifica si el merge preserva esa ventana.
- Idiomas soportados no documentados: se desconoce si el ajuste LoRA alteró el equilibrio multilingüe del modelo base.
- La model card incluye llamadas a servicios de pago (pilot de AgentProof por 998 USD y suscripción Pro de Ocean Code por 15 USD/mes); conviene separar la evaluación técnica del modelo de la promoción comercial del autor.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Qwen2.5-14B-Instruct conviene revisar también las condiciones del modelo base (también Apache 2.0).
- El autor publica el hash de la tarjeta en un registro firmado propio (AgentProof); la verificación depende de la infraestructura de terceros del propio autor, no de un estándar independiente.
- No se distribuyen cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que obliga a generarlas localmente si se quiere desplegar en hardware limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue12-merged
- Repositorio con puntuaciones del modelo: https://huggingface.co/cipherxsnier/ocean-blue-blue12
- Agente Ocean Code: https://huggingface.co/cipherxsnier/ocean-code
- Verificación AgentProof del modelo: https://aioceanblue.com/agentproof/log/fujauw32i5pxm
- Información sobre AgentProof: https://aioceanblue.com/agentproof/
- Prueba gratuita de AgentProof: https://aioceanblue.com/agentproof/prove/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
