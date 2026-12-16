# ggufvault/Prism-4B-Flare-1213-GGUF

## Resumen

Prism-4B-Flare-1213-GGUF es la version cuantizada en formato GGUF del modelo Prism-4B-Flare-1213, publicado por el usuario ggufvault a partir del modelo base de saurabh4269. Se trata de un modelo de generacion de texto de 4.022 millones de parametros construido sobre la arquitectura Qwen3ForCausalLM, heredera de Qwen/Qwen3-4B-Instruct-2507, con una ventana de contexto maxima de 262.144 tokens y licencia Apache 2.0.

El repositorio ofrece conversiones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La model card destaca su uso para extraccion de informacion en JSON y conversacion, con una plantilla ChatML personalizada que incluye instrucciones de sistema para devolver un unico objeto JSON compacto.

Su relevancia actual radica en que permite ejecutar un modelo de 4B con contexto muy largo en hardware de consumo, manteniendo compatibilidad con el ecosistema llama.cpp y con endpoints compatibles con la API de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 4.022 millones de parametros derivado de Qwen/Qwen3-4B-Instruct-2507 y ajustado posteriormente por saurabh4269 como Prism-4B-Flare-1213. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo base.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. La plantilla de chat es ChatML (33.920 caracteres, compatible con `--jinja`) con tokens de parada `<|im_end|>` y `<|im_start|>`. Los valores de muestreo por defecto en generation_config.json son temperature=0.0, top_p=1.0 y top_k=-1.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Extraccion de informacion estructurada en JSON, con instrucciones de sistema embebidas en la plantilla que fuerzan una salida JSON compacta con esquema y orden de claves.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Razonamiento de multiples pasos y chain-of-thought, segun el corpus de calibracion que incluye CoT y gsm8k.
- Generacion de codigo y resolucion de problemas matematicos, dado que el dataset de calibracion incluye instrucciones de codigo Python y problemas GSM8K.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados de facturas y documentos: la plantilla ChatML incluye macros Jinja para normalizar importes, tipos de IVA y fechas, y el modelo devuelve un unico objeto JSON con el esquema solicitado, lo que lo hace adecuado para pipelines de extraccion de informacion.
- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno largas y recordar el historial completo de un cliente sin truncar.
- Asistentes locales con tool calling: el formato `<tool_call>` permite integrar el modelo en agentes que invocan funciones externas (consultas a bases de datos, APIs) en entornos de escritorio con Ollama o LM Studio.
- Generacion de codigo asistida en IDE: al estar cuantizado en GGUF y ser compatible con llama.cpp, puede ejecutarse en portatiles con GPU consumer para autocompletado y explicacion de codigo.
- Analisis de documentos extensos: la ventana de 256K tokens permite resumir o responder preguntas sobre contratos, informes o expedientes completos sin chunking.
- Clasificacion y normalizacion de registros: el modelo puede recibir lotes de texto y devolver JSON normalizado (fechas YYYY-MM-DD, IDs como cadenas, numeros sin unidades), util para ETL y limpieza de datos.
- Despliegue en entornos sin conexion: al ser un GGUF estatico con licencia Apache 2.0, puede distribuirse en infraestructura on-premise o air-gapped sin dependencias de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parametros): aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M, sin contar la cache KV.
- La cache KV para 262.144 tokens es muy grande; en la practica conviene reducir el contexto efectivo o usar cuantizacion de cache KV para caber en GPU consumer.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo y alto throughput; RTX 4090 (24 GB) para contexto medio-alto; RTX 3060 12 GB o RTX 4060 Ti 16 GB para contexto moderado en Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas usando Q4_K_M o Q5_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags del repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prism-4B-Flare-1213-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF | Cuantizaciones Q8_0 a Q4_K_M, calibracion bartowski_v6 |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en esta ficha | Apache 2.0 (segun linaje) | safetensors | Modelo upstream del que deriva Prism |
| saurabh4269/Prism-4B-Flare-1213 | 4,02B | 262.144 | Apache 2.0 | safetensors | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo base, que no se documentan en esta ficha.
- Riesgo de alucinacion: propio de modelos de 4B; la plantilla fuerza JSON compacto pero no garantiza veracidad de los valores extraidos.
- Limitaciones de contexto o idioma: el contexto maximo es de 262.144 tokens, pero el uso practico en GPU consumer requiere reducirlo; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones de la licencia del modelo base y del upstream Qwen3-4B-Instruct-2507.
- La plantilla Jinja embebida incluye macros complejas para facturas (IVA, importes, fechas) que pueden comportarse de forma inesperada con documentos fuera de ese dominio; conviene validar la salida en produccion.
- Los valores de muestreo por defecto (temperature=0.0) favorecen salidas deterministas, lo que puede reducir la diversidad en tareas creativas.
- El repositorio tiene 829 descargas y 0 likes en el momento de la consulta; es un modelo poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
