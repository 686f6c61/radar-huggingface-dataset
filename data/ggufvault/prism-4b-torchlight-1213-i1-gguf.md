# ggufvault/Prism-4B-Torchlight-1213-i1-GGUF

## Resumen

Prism-4B-Torchlight-1213-i1-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo Prism-4B-Torchlight-1213, publicado por el usuario ggufvault. El modelo base fue desarrollado por saurabh4269 y deriva, segun la model card, de Qwen/Qwen3-4B-Instruct-2507, por lo que hereda la arquitectura Qwen3ForCausalLM con 4.022.468.096 parametros (aproximadamente 4,02 mil millones). Esta pensado para inferencia local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con iMatrix y una proteccion especial de los tensores de salida y embeddings en Q8_0. Esto permite reducir el peso en disco y la memoria necesaria manteniendo una calidad razonable para un modelo de 4B, algo especialmente util en GPUs de consumo. El contexto maximo declarado es de 262.144 tokens (256K), lo que habilita casos de uso con ventanas muy largas en un modelo de este tamano.

El modelo base esta orientado a generacion de texto conversacional, extraccion de informacion en JSON y llamadas a herramientas, con plantilla de chat ChatML y soporte de tool calling. La licencia es Apache 2.0, lo que facilita su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 6,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de la familia Qwen3. La model card indica que el modelo base es saurabh4269/Prism-4B-Torchlight-1213, cuya linea ascendente es Qwen/Qwen3-4B-Instruct-2507. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron tecnicas de RLHF, DPO o similares; esos datos no estan disponibles en la informacion proporcionada.

Lo que si se documenta es el proceso de cuantizacion: se emplea el metodo iMatrix (i1-GGUF) con cuantizaciones no lineales IQ, proteccion de tensores de salida y embeddings en Q8_0 (perfil `sota_protect`), y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parametros de calibracion `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). La plantilla de chat es ChatML, copiada del modelo base, con 33.920 caracteres y compatible con `--jinja`. Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo en `generation_config.json` son `temperature=0.0`, `top_p=1.0` y `top_k=-1`.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con soporte de system prompt, turnos de usuario y respuestas de asistente.
- Extraccion de informacion estructurada: la plantilla incluye instrucciones para devolver un unico valor JSON compacto con un esquema exacto, normalizacion de fechas a YYYY-MM-DD, IDs como cadenas y `null` para valores ausentes.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos, segun la plantilla documentada.
- Razonamiento de tipo chain-of-thought, presente en el corpus de calibracion (mezcla de CoT y matematicas).
- Generacion de codigo, ya que el corpus de calibracion incluye instrucciones de codigo Python.
- Capacidades matematicas basicas, con `openai/gsm8k` como parte del corpus de calibracion.
- Ventana de contexto muy amplia (256K tokens), adecuada para documentos largos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados de documentos: el modelo puede recibir texto de facturas, contratos o formularios y devolver un JSON compacto con el esquema solicitado, gracias a las instrucciones de extraccion incluidas en la plantilla y a la ventana de 256K tokens para documentos extensos.
- Atencion al cliente automatizada: gestion de conversaciones multi-turno con contexto largo, usando ChatML y el system prompt para definir el rol y las reglas de negocio.
- Agentes con tool calling: integracion en flujos donde el modelo debe invocar funciones externas (APIs, consultas a bases de datos) mediante bloques `<tool_call>` con argumentos JSON.
- Generacion de codigo asistida en local: al estar calibrado con instrucciones de codigo Python y soportar tool calling, puede usarse en asistentes de programacion desplegados con Ollama o llama.cpp en estaciones de trabajo.
- Resolucion de problemas matematicos paso a paso: el modelo base y el corpus de calibracion incluyen GSM8K, por lo que es adecuado para tareas de razonamiento aritmetico con explicacion intermedia.
- Procesamiento de documentos largos en local: con 256K tokens de contexto, permite resumir, extraer o consultar contratos, informes o expedientes sin dividir el texto en fragmentos, en entornos con GPU de consumo.
- Pipelines de CI/CD para validacion de salidas JSON: al estar orientado a devolver JSON estricto, puede integrarse en automatizaciones que requieran respuestas parseables y verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con IQ4_NL o IQ4_XS (aproximadamente 4 bits por peso) se estiman en torno a 2,5-3 GB para los pesos, mas overhead de contexto KV; con IQ3_M (aproximadamente 3 bits) se reduce a unos 2-2,5 GB. Estas cifras son estimaciones basadas en el tamano de 4,02B parametros y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponibles de forma explicita en la model card. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y tambien en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6-8 GB o mas de VRAM para cuantizaciones IQ4/IQ3, aunque el contexto de 256K incrementa mucho el uso de memoria KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags del repositorio). El repositorio hermano ggufvault/Prism-4B-Torchlight-1213-GGUF ofrece cuantizaciones K-quant estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213-i1-GGUF (este) | 4,02B | 256K | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con proteccion Q8_0 en salida/embeddings |
| Qwen/Qwen3-4B-Instruct-2507 | 4B (no confirmado en detalle) | no disponible | no disponible en la informacion | safetensors (previsible) | Modelo upstream de la linea Qwen3 |
| saurabh4269/Prism-4B-Torchlight-1213 | 4,02B | 256K (heredado) | Apache 2.0 (segun este repo) | no disponible | Modelo base sin cuantizar |
| ggufvault/Prism-4B-Torchlight-1213-GGUF | 4,02B | 256K | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante con K-quants estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3, hereda los sesgos del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; la plantilla de extraccion JSON reduce el riesgo en tareas estructuradas, pero no lo elimina.
- Limitaciones de contexto o idioma: el contexto maximo es de 256K tokens, pero el uso de ventanas muy largas incrementa el consumo de memoria KV y puede degradar la calidad; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion con atribucion; deben respetarse las condiciones de la licencia del modelo base y de Qwen3.
- Caveat para produccion: las cuantizaciones IQ3_M e IQ4 introducen perdida de precision frente al modelo original; para tareas sensibles conviene validar con Q4_K_M o superiores. La plantilla de chat incluye logica Jinja compleja (macros de extraccion de facturas) que puede comportarse de forma inesperada con entradas fuera de dominio.
- La model card no documenta el proceso de entrenamiento del modelo base ni sus datos, por lo que no se puede evaluar su procedencia con el detalle habitual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Variante con K-quants estandar: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Linea ascendente Qwen3: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
