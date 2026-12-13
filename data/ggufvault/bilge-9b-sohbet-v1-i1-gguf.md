# ggufvault/Bilge-9B-Sohbet-v1-i1-GGUF

## Resumen
Bilge-9B-Sohbet-v1-i1-GGUF es la version cuantizada en formato GGUF del modelo conversacional turco samet1192/Bilge-9B-Sohbet-v1, publicada por el usuario ggufvault. El modelo original parte de la linea upstream BILGEM-AI/Bilge-9B-base y ha sido ajustado mediante SFT sobre datasets de chat en turco (serhatkagans/turkish-chat-sft-v4 y MarulAI/Marul-SFT-TR) para tareas de conversacion. Esta publicacion no contiene pesos nuevos: es una conversion a llama.cpp con cuantizaciones no lineales IQ* calibradas con iMatrix.

La relevancia de esta ficha esta en que ofrece un modelo de 9.030 millones de parametros con arquitectura Qwen3ForCausalLM, ventana de contexto de 40.960 tokens y licencia Apache 2.0, empaquetado para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Frente a las cuantizaciones K-Quants estandar, que se distribuyen en un repositorio hermano, esta edicion i1 aplica proteccion de tensores de salida y embeddings en Q8_0 y calibracion por importancia, lo que permite bajar a 3-4 bits con menor perdida de calidad.

El modelo esta orientado exclusivamente al idioma turco (etiqueta de idioma `tr`) y a generacion de texto conversacional. No se han publicado resultados de benchmarks ni detalles sobre el proceso de entrenamiento del modelo base en la informacion disponible, por lo que las secciones tecnicas se limitan a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 9,03 mil millones (9.03B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); K-Quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en bfloat16 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only denso de 9.030 millones de parametros. El modelo base Bilge-9B-Sohbet-v1 deriva de BILGEM-AI/Bilge-9B-base y fue ajustado con SFT (supervised fine-tuning) sobre los datasets turcos serhatkagans/turkish-chat-sft-v4 y MarulAI/Marul-SFT-TR, segun los metadatos de la model card. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La contribucion tecnica de esta publicacion concreta es la cuantizacion. Se emplea el metodo iMatrix de llama.cpp con perfil de proteccion de tensores `sota_protect` y corpus de referencia `bartowski_v6`, manteniendo en Q8_0 los tensores de salida y de embeddings. El resultado son archivos IQ* de tipo no lineal que, segun la model card, superan a sus equivalentes K-Quants (Q4_K_S, Q3_K_M) con tamanos similares. El formato de prompt es ChatML (`<|im_start|>` / `<|im_end|>`), con soporte documentado para llamadas a herramientas mediante bloque `<tools>` y salida `<tool_call>`.

## Capacidades
- Generacion de texto conversacional multi-turno en turco, con formato ChatML.
- Razonamiento y respuesta a instrucciones derivadas del ajuste SFT.
- Soporte de tool calling / function calling segun el formato documentado en la model card (bloque `<tools>` y `<tool_call>`).
- Uso como backend OpenAI-compatible mediante llama-server, lo que habilita integracion en pipelines de agentes.
- Capacidades multilingues limitadas al turco; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso
- Asistente conversacional en turco para atencion al cliente: el modelo puede mantener dialogos multi-turno con hasta 40.960 tokens de contexto, suficiente para incorporar historial de conversacion e informacion de cuenta en un mismo prompt.
- Despliegue local en estaciones de trabajo sin GPU dedicada: la cuantizacion IQ3_M (~1,26 GB de archivo, ~1,9 GB de RAM/VRAM minimos) permite ejecutar el modelo en CPU con llama.cpp u Ollama para prototipos y demos internas.
- Chatbot integrado en aplicaciones de escritorio: al estar disponible en LM Studio, Jan y KoboldCpp, se puede empaquetar como asistente offline en turco dentro de herramientas locales sin dependencia de la nube.
- Backend de agentes con tool calling: el formato `<tools>` / `<tool_call>` y el servidor OpenAI-compatible de llama.cpp permiten conectarlo a frameworks de agentes que necesiten invocar funciones externas (consultas a bases de datos, APIs internas) en turco.
- Generacion de respuestas en soporte tecnico o FAQ: con contexto largo se puede inyectar documentacion de producto y generar respuestas contextualizadas en turco sin reentrenamiento.
- Investigacion sobre cuantizacion: los tres niveles IQ publicados permiten comparar la degradacion de calidad entre 3 y 4 bits sobre un mismo modelo base, util para estudiar el impacto de iMatrix en tareas conversacionales turcas.
- Fine-tuning adicional o evaluacion academica: al ser Apache 2.0 y estar disponible en GGUF, sirve como punto de partida para experimentos de ajuste o evaluacion en turco con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones en turco, ni comparaciones cuantitativas con el modelo base en bfloat16.

## Requisitos de hardware
- VRAM/RAM estimada: ~1,9 GB minimos para IQ4_NL, IQ4_XS e IQ3_M segun la model card; el tamano de archivo es de 1,26 GB en los tres casos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede alojar la cuantizacion de 4 bits con offload completo (`-ngl 99`); para contexto completo de 40.960 tokens conviene reservar memoria adicional para la cache KV.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (CLI y llama-server OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexion OpenAI-compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1-i1-GGUF (este) | 9,03B | 40.960 | Apache 2.0 | GGUF (IQ*) | Solo turco, SFT conversacional |
| Bilge-9B-Sohbet-v1 (base) | 9,03B | 40.960 | Apache 2.0 | bfloat16 | Pesos originales sin cuantizar |
| Bilge-9B-Sohbet-v1-GGUF (K-Quants) | 9,03B | 40.960 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Mismo modelo, cuantizacion estandar |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | no disponible | no disponible | Modelo base upstream sin ajuste conversacional |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo orientado exclusivamente al turco; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- Las cuantizaciones de 3 bits (IQ3_M) pueden degradar la coherencia en conversaciones largas; para produccion se recomienda IQ4_XS o IQ4_NL.
- El soporte de tool calling se describe en el formato de prompt, pero no se aportan tasas de exito ni pruebas de robustez.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del comportamiento del modelo.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base upstream (BILGEM-AI/Bilge-9B-base) antes de un uso comercial, ya que no se detalla en la informacion disponible.

## Enlaces
- Repositorio Hugging Face (este modelo): https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-i1-GGUF
- Modelo base: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Modelo upstream: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio hermano con K-Quants: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF
- Dataset de SFT: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset de SFT: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- llama.cpp: https://github.com/ggml-org/llama.cpp
