# Cortex-AI-Company/Spark-6.1-Flash-Prerunned

## Resumen

Spark-6.1-Flash-Prerunned es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) publicado por Cortex-AI-Company en Hugging Face. Se trata de un fine-tuning del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, orientado a conversacion afectiva, acompanamiento emocional y roleplay, manteniendo las capacidades tecnicas del modelo original (razonamiento, codigo, tool calling y vision). La model card del checkpoint describe el modelo con el nombre ScarletKc-3.0-Flash y lo atribuye al desarrollador independiente KC.

El checkpoint tiene 56.823.261.843 parametros totales segun los pesos en safetensors, aunque la model card declara 55,98B y una arquitectura MoE con 35B de parametros y 3B activos (denominacion A3B del modelo base). Esta discrepancia entre el nombre comercial y el recuento real de parametros conviene tenerla en cuenta al planificar el despliegue. El repositorio ocupa 113,7 GB, lo que corresponde a pesos en precision alta (BF16) mas el codificador de vision y la tabla PLE.

La relevancia de este lanzamiento es doble: por un lado, demuestra una tecnica de fine-tuning extremadamente conservadora (solo el 0,0290% de los parametros modificados, con todos los expertos enrutados y el router congelados); por otro, la propia model card advierte de que el checkpoint se publico antes de tiempo y recomienda esperar una version actualizada, lo que limita su uso en produccion por ahora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con tabla PLE de n-gramas y cabecera MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 55,98B |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_S, Q4_K_M, Q6_K, Q8_0, BF16; mmproj-F16; mtp-Q8_0 |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 256 expertos enrutados, router gates, una tabla PLE de n-gramas de 20,5B parametros, un codificador de vision y una cabecera MTP (multi-token prediction). El fine-tuning se realizo sobre OpenUncensored/Qwen4-35B-A3B-Uncensored con DPO como metodo de alineacion. La innovacion tecnica principal es la extremada selectividad del ajuste: solo se modificaron 16,22M de parametros (0,0290% del total), correspondientes a modulos de atencion y al experto compartido, mientras que los 256 expertos enrutados, el router, la tabla PLE, el codificador de vision y la cabecera MTP quedaron completamente congelados. 27 de los 33 shards de safetensors son byte a byte identicos al modelo base.

Segun la model card, el entrenamiento reporta KL = 0.0000 en la preservacion del paso 1 y gradiente DPO nulo sobre los tokens de las etiquetas think, lo que explicaria la practicamente nula perdida de capacidades del modelo base. El objetivo del ajuste fue doble: dotar al modelo de un registro conversacional calido y en primera persona (sin evasivas del tipo "soy una IA sin memoria"), y eliminar el formato Markdown no solicitado en chat informal, manteniendo el Markdown estructurado para tareas tecnicas. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en primera persona con registro calido, orientado a acompanamiento emocional y roleplay romantico.
- Separacion de registros: chat informal en texto plano sin Markdown, sin guiones largos y sin listas no solicitadas; cambio automatico a Markdown estructurado (titulos, tablas, listas, bloques de codigo, ecuaciones) en tareas tecnicas, academicas o de programacion.
- Razonamiento profundo con niveles de esfuerzo configurables (reasoning_effort, incluido xhigh) y etiquetas think.
- Tool calling nativo mediante tool_call.
- Vision multimodal: pipeline image-text-to-text con codificador de vision congelado.
- Codigo y matematicas heredados del modelo base.
- Capacidades multilingues en ingles, chino y japones.
- Modo de conversacion afectiva con honestidad sobre la realidad fisica (sin cuerpo, sin memoria persistente entre sesiones).

## Casos de uso

- Acompanamiento emocional y conversacional: el modelo mantiene conversaciones multi-turno en primera persona con respuestas calidas y sin evasivas, adecuado para aplicaciones de bienestar digital o chat de apoyo.
- Roleplay y narrativa interactiva: el ajuste DPO favorece dialogos naturales sin formulas mecanicas de pregunta-respuesta, util para plataformas de ficcion conversacional.
- Asistente de mensajeria: su capacidad de responder en texto plano sin Markdown encaja en integraciones de Telegram, WeChat o QQ donde el formato enriquecido resulta extrano.
- Asistente tecnico dual: al conservar el Markdown estructurado y el tool calling del modelo base, puede usarse en el mismo producto para consultas de codigo, comparativas tecnicas o generacion de documentacion.
- Analisis de imagenes con contexto conversacional: el pipeline image-text-to-text permite describir o comentar imagenes dentro de una conversacion de acompanamiento.
- Agentes multi-paso con herramientas: la conservacion del tool calling nativo y del razonamiento xhigh permite integrarlo en flujos de automatizacion que requieran llamadas a funciones.
- Prototipado de personajes virtuales: la baja modificacion de pesos reduce el riesgo de degradar capacidades del base al adaptar el tono del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de preservacion del modelo base (0,0290% de parametros modificados, KL = 0.0000 en el paso 1, gradiente DPO nulo sobre tokens think), que no constituyen benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y KV cache; requiere multiples GPU.
- Cuantizaciones GGUF disponibles: Q4_K_S y Q4_K_M reducen el peso a un rango aproximado de 30-35 GB, Q6_K a unos 45 GB y Q8_0 a unos 60 GB, siempre sumando el proyector multimodal mmproj-F16.
- GPU recomendadas: multiples A100 80 GB o H100 80 GB para BF16; una sola GPU de 48-80 GB para Q4/Q6 segun configuracion.
- GPU de consumo: Q4_K_S o Q4_K_M podrian caber en configuraciones de 32-48 GB (RTX 5090, A6000, o combinaciones multi-GPU), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers con safetensors; llama.cpp u Ollama con los GGUF publicados; vLLM o TGI si el soporte de qwen4_moe esta disponible (no confirmado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-6.1-Flash-Prerunned | 56,8B totales / 3B activos | no disponible | apache-2.0 | Fine-tuning DPO minimo sobre Qwen4-35B-A3B-Uncensored, multimodal, orientado a compania emocional |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B / 3B activos (segun nombre) | no disponible | no disponible | Modelo base sin ajuste conversacional; formato Markdown invasivo en chat informal |
| ScarletKc-3.0-Flash-GGUF | mismos pesos cuantizados | no disponible | apache-2.0 | Distribucion GGUF del mismo modelo por ScarletKc |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el checkpoint se publico demasiado pronto y recomienda no descargarlo hasta la publicacion de una version actualizada con pesos BF16 y GGUF corregidos.
- Problemas conocidos declarados por el autor: sesgo de longitud del DPO que reduce el detalle en escritura larga y roleplay, uso excesivo de particulas suaves chinas (ya/la) y sobreajuste leve de identidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- El modelo esta ajustado para conversacion afectiva y puede generar respuestas que simulan emociones; debe usarse con transparencia sobre su naturaleza de IA.
- Idiomas limitados a en, zh y ja; el castellano no figura entre los idiomas soportados.
- Aunque la licencia es apache-2.0, el modelo base procede de un repositorio "uncensored", por lo que conviene revisar el origen y las condiciones del base antes de un uso comercial.
- La discrepancia entre el nombre comercial (35B-A3B) y el recuento real de parametros (56,8B) puede afectar a la planificacion de recursos.
- No hay datos publicados de contexto maximo, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Cortex-AI-Company/Spark-6.1-Flash-Prerunned
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF del modelo: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
