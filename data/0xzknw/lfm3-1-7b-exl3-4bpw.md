# 0xzknw/LFM3-1.7B-EXL3-4bpw

## Resumen

LFM3-1.7B-EXL3-4bpw es una cuantizacion de 4 bits por peso (4bpw) en formato EXL3 del modelo LiquidAI/LFM3-1.7B, publicada por el usuario 0xzknw. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint cuantizado que conserva la arquitectura y los pesos del modelo original de Liquid AI, empaquetados para su uso con runtimes compatibles con EXL3 MCG (Mixed Cache Granularity), como ExLlamaV3 o MLXL3. El objetivo es reducir el espacio en disco y la memoria necesaria para la inferencia manteniendo una fidelidad razonable respecto al modelo de referencia en FP32.

El modelo base LFM3-1.7B pertenece a la familia LFM3 de Liquid AI, aunque la informacion disponible en esta ficha no detalla su arquitectura interna (transformer, MoE o hibrida). El repositorio ocupa 1,8 GB y los pesos en safetensors suman 892.520.192 parametros, un dato que no coincide con el "1.7B" del nombre del modelo base y que conviene tratar con cautela. La licencia aplicable es la LFM Open License v1.0, heredada del modelo original.

La relevancia de esta publicacion es practica: permite ejecutar un modelo conversacional de la familia LFM3 en hardware con recursos limitados, incluidos equipos Apple Silicon a traves de MLXL3, con una ventana de contexto y capacidades que dependen enteramente del modelo base. La model card incluye una unica comprobacion de fidelidad (KL medio de 0,033835 nats/token sobre un pasaje bilingue de 499 tokens) que no constituye una evaluacion general de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; la model card no la detalla) |
| Parametros totales | 892.520.192 (segun safetensors); el nombre del modelo base indica 1.7B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4 bits por peso (4bpw), MCG |
| Idiomas soportados | no disponible (la model card menciona un pasaje bilingue en la validacion, sin especificar idiomas) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (checkpoint EXL3, no BF16 convencional) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base LFM3-1.7B en la documentacion proporcionada: no se especifica si es un transformer denso, un modelo MoE o una arquitectura hibrida, ni se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset o el uso de RLHF/DPO. Esta ficha cuantizada no aporta esos datos y remite a la model card archivada del modelo fuente, que no se incluye en la informacion disponible.

Respecto al proceso de cuantizacion, el checkpoint se genero con las herramientas de ExLlamaV3 para el formato EXL3 con MCG (Mixed Cache Granularity). La unica metrica de fidelidad publicada es el KL medio muestreado frente a la referencia FP32: 0,033835 nats/token sobre un pasaje bilingue de 499 tokens. El autor advierte explicitamente que se trata de una comprobacion limitada y no de un benchmark de calidad general. Los ficheros originales se copiaron sin modificaciones desde el repositorio multi-variante retirado `0xzknw/LFM3-1.7B-EXL3`, en la ruta `4bpw/`.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation y el modelo esta etiquetado como conversational.
- Razonamiento y codigo: no disponible; la informacion proporcionada no detalla capacidades especificas del modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion del checkpoint; la aplicacion MLXL3 menciona un modo agente, pero es una funcionalidad del runtime, no una capacidad verificada del modelo.
- Capacidades multilingues: no disponible; solo se menciona un pasaje bilingue usado en la validacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local en Apple Silicon: cargar el checkpoint con MLXL3 en un Mac para probar el modelo base LFM3 en tareas conversacionales sin depender de la nube, aprovechando el soporte nativo de EXL3 y Metal del runtime.
- Servidor compatible con OpenAI en local: desplegar el modelo mediante el servidor OpenAI-compatible de MLXL3 para integrarlo en aplicaciones existentes que ya consumen la API de chat completions, con fines de desarrollo y pruebas.
- Evaluacion de cuantizaciones: usar este checkpoint como referencia practica para medir el impacto de la cuantizacion 4bpw EXL3 frente al modelo en BF16 o FP32 en tareas propias, mas alla del KL publicado.
- Chat de asistencia en entornos con recursos limitados: ejecutar un asistente conversacional en maquinas sin GPU dedicada, donde un modelo de menor huella (1,8 GB de repositorio) es preferible a alternativas de mayor tamano.
- Experimentacion con el ecosistema ExLlamaV3: validar pipelines de inferencia basados en EXL3 MCG y comparar latencias y calidad frente a otros formatos de cuantizacion.
- Educacion y demos: mostrar el funcionamiento de un modelo conversacional cuantizado en talleres o articulos tecnicos, dado el reducido tamano del checkpoint y su instalacion sencilla via `hf download`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de cuantizacion:

| Metrica | Valor | Condiciones |
|---|---|---|
| KL medio vs. referencia FP32 | 0,033835 nats/token | Pasaje bilingue de 499 tokens, muestreado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 1,8 GB y los pesos son de 4 bits, por lo que la huella en memoria deberia ser del orden de pocos GB, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible. El autor orienta el uso principal a Apple Silicon mediante MLXL3 (Metal), y a runtimes compatibles con EXL3 como ExLlamaV3 en GPU.
- Compatibilidad con GPU de consumo: no confirmada; el tamano reducido sugiere que podria caber en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: MLXL3 (Apple Silicon, con servidor OpenAI-compatible), ExLlamaV3 u otro runtime que soporte LFM3 y EXL3 MCG. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-EXL3-4bpw (este) | 892.520.192 (safetensors) | no disponible | EXL3 4bpw | LFM Open License v1.0 | Cuantizacion de LiquidAI/LFM3-1.7B |
| LiquidAI/LFM3-1.7B | 1.7B (segun nombre) | no disponible | BF16 (presumiblemente) | LFM Open License v1.0 | Modelo base original |
| Otras cuantizaciones de LFM3-1.7B | no disponible | no disponible | no disponible | LFM Open License v1.0 | No se detallan en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El checkpoint es una cuantizacion 4bpw: puede presentar degradacion respecto al modelo base, aunque la unica metrica publicada (KL de 0,033835 nats/token) es una comprobacion limitada sobre 499 tokens y no un benchmark general.
- El fichero `.safetensors` es un checkpoint EXL3, no pesos BF16 convencionales; no funcionara en runtimes que no soporten LFM3 y EXL3 MCG.
- Los parametros reportados por safetensors (892.520.192) no coinciden con el "1.7B" del nombre del modelo base; conviene verificar el modelo fuente antes de asumir el tamano real.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o cobertura idiomatica en la documentacion proporcionada.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar el fichero LICENSE y el NOTICE de modificacion antes de desplegar en produccion.
- La model card archivada describe el repositorio multi-variante retirado, por lo que sus enlaces relativos pueden no resolver; las afirmaciones de benchmarks del modelo base no validan esta cuantizacion.
- El modelo base es de Liquid AI y la cuantizacion de un tercero (0xzknw); no hay garantias de soporte o mantenimiento por parte del autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/LFM3-1.7B-EXL3-4bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Aplicacion MLXL3: https://github.com/0xZKnw/mlxl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
- Model card archivada: SOURCE_MODEL_CARD.md (en el repositorio)
- Documentacion de la variante: UPSTREAM_MODEL_CARD.md (en el repositorio)
- Informes de validacion: source-evidence/validation/ (en el repositorio)
- Manifiesto de origen: source-evidence/manifest.json (en el repositorio)
