# ggufvault/Prism-4B-Torchlight-1213-i1-GGUF

## Resumen

Prism-4B-Torchlight-1213-i1-GGUF es un repositorio de cuantizaciones GGUF publicadas por ggufvault a partir del modelo base saurabh4269/Prism-4B-Torchlight-1213, que a su vez desciende de Qwen/Qwen3-4B-Instruct-2507. Se trata, por tanto, de una variante cuantizada de un modelo de 4.022 millones de parametros con arquitectura Qwen3ForCausalLM y una ventana de contexto maxima declarada de 262.144 tokens, orientada a generacion de texto conversacional y extraccion estructurada de informacion en formato JSON.

La relevancia de esta publicacion reside en el metodo de cuantizacion: en lugar de los K-quants estaticos habituales, ofrece variantes no lineales de la familia IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp e imatrix, calibradas sobre un corpus hibrido de chat, tool calling, codigo y razonamiento matematico (bartowski_v6, aproximadamente 20.480 tokens de calibracion en 40 fragmentos de 512). Esto permite ejecutar un modelo de 4B con contexto muy largo en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, con proteccion de tensores de salida y embedding en Q8_0.

El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 6,9 GB. La plantilla de chat es ChatML, heredada del modelo base, con soporte de tool calling mediante bloques de herramienta en el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado), compatible con llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3ForCausalLM, un transformer causal de la familia Qwen3, con 4,02B de parametros y una ventana de contexto declarada de 262.144 tokens. El modelo base inmediato es saurabh4269/Prism-4B-Torchlight-1213, y la linea ascendente es Qwen/Qwen3-4B-Instruct-2507. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni si se aplicaron fases de RLHF o DPO en el modelo base; la model card del repositorio cuantizado no los detalla.

La innovacion tecnica de esta publicacion es la cuantizacion: se emplean cuantizaciones no lineales IQ* con proteccion de los tensores de salida y embedding en Q8_0 (perfil sota_protect), calibradas con imatrix sobre el corpus bartowski_v6, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se ejecuto con --chunks 40 y --chunk 512, es decir, unos 20.480 tokens de calibracion. El modelo base declara una configuracion de muestreo por defecto de temperature=0.0, top_p=1.0 y top_k=-1, coherente con tareas de extraccion determinista.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Extraccion de informacion estructurada en JSON: la plantilla Jinja embebida incluye instrucciones y macros para normalizar importes, fechas (YYYY-MM-DD) e identificadores, y para devolver un unico valor JSON compacto con el esquema exacto.
- Soporte de tool calling / function calling mediante bloques de herramienta en el prompt y respuestas con llamada a herramienta en formato JSON.
- Razonamiento matematico y aritmetico, reforzado por la inclusion de gsm8k en el corpus de calibracion.
- Generacion de codigo, con python_code_instructions_18k_alpaca como parte del corpus de calibracion.
- Capacidades multilingues: no disponibles en los metadatos del repositorio.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Extraccion de datos de facturas y documentos financieros: el modelo puede recibir el texto de una factura y devolver un JSON con importes, tipos de IVA, subtotales y fechas normalizadas, aprovechando la plantilla Jinja incluida que define el esquema y las reglas de normalizacion.
- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentacion adjunta, usando ChatML y los tokens de parada de la plantilla.
- Automatizacion de agentes con tool calling: integrado en flujos donde el modelo decide que herramienta invocar y emite la llamada en JSON, adecuado para orquestadores ligeros en local.
- Asistente de codigo en local: generacion y explicacion de fragmentos de Python en entornos sin conexion, ejecutandose con Ollama o llama.cpp en estaciones de trabajo.
- Resolucion de problemas matematicos paso a paso: util como componente de pipelines de razonamiento donde se necesita un modelo pequeno y determinista (temperature=0.0 por defecto).
- Clasificacion y etiquetado de texto a escala: al ser un modelo de 4B cuantizado a IQ4, puede desplegarse en multiples instancias para procesar lotes de documentos con coste de infraestructura bajo.
- Rellenado de formularios y validacion de esquemas: la instruccion de sistema embebida exige claves en orden, sin claves extra y con null para valores ausentes, lo que facilita la validacion automatica posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3-2,6 GB con IQ3_M, 2,7-3,0 GB con IQ4_XS y 2,9-3,2 GB con IQ4_NL, sumando overhead de contexto KV; el repo completo ocupa 6,9 GB porque incluye todas las variantes.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para las cuantizaciones IQ; para contextos cercanos a 256K se requiere VRAM adicional por la cache KV.
- Cabe en GPU consumer: si, en tarjetas de 6-8 GB con cuantizaciones IQ4 o IQ3; en CPU con llama.cpp tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien declara compatibilidad con vLLM y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213-i1-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion imatrix de un derivado de Qwen3-4B-Instruct-2507 |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | no disponible en esta ficha | safetensors | Modelo ascendente declarado |
| saurabh4269/Prism-4B-Torchlight-1213 | 4,02B | 262.144 | Apache 2.0 | safetensors | Modelo base inmediato del que se cuantiza |
| ggufvault/Prism-4B-Torchlight-1213-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante con K-quants estaticos del mismo autor |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo ascendente, que no se detallan.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; la configuracion por defecto temperature=0.0 reduce la variabilidad pero no elimina errores factuales.
- Limitaciones de contexto o idioma: el contexto maximo declarado es 262.144 tokens, pero el rendimiento efectivo en ventanas muy largas no esta documentado; los idiomas soportados no se especifican en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo ascendente Qwen3-4B-Instruct-2507.
- Caveats para produccion: las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision frente a Q8_0; para tareas de extraccion JSON estricta se recomienda validar el esquema en el cliente. La plantilla Jinja embebida es compleja (33.920 caracteres) y requiere --jinja en llama.cpp para funcionar correctamente. El modelo es una cuantizacion de terceros (ggufvault), no una publicacion oficial del autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Modelo ascendente: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio con K-quants estaticos: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
