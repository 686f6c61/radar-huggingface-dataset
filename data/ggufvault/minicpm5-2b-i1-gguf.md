# ggufvault/MiniCPM5-2B-i1-GGUF

## Resumen

MiniCPM5-2B-i1-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-2B, un modelo de lenguaje de 2,52 mil millones de parametros desarrollado por OpenBMB. Esta ficha corresponde a la cuantizacion i1-GGUF realizada por ggufvault con la tecnica de calibracion iMatrix, pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base es un transformer de tipo LlamaForCausalLM con una ventana de contexto de 131.072 tokens, orientado a generacion de texto conversacional, llamada a herramientas (tool calling) y ejecucion en dispositivos de borde (edge AI). Su tamano reducido (2,52B) y su contexto largo lo hacen especialmente atractivo para entornos con VRAM limitada donde se necesita mantener conversaciones extensas o procesar documentos largos sin recurrir a modelos de mayor tamano.

La relevancia actual de esta cuantizacion radica en que ofrece variantes de 4 y 3 bits (IQ4_NL, IQ4_XS, IQ3_M) con proteccion de tensores de salida y embedding en Q8_0, lo que permite reducir la huella de memoria manteniendo la calidad del modelo base. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer) |
| Parametros totales | 2.516.756.480 (2,52B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | openbmb/MiniCPM5-2B |
| Tamano del repositorio | 4,8 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 5.434 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=1.0, top_p=0.95 |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B emplea una arquitectura transformer de tipo LlamaForCausalLM con 2,52 mil millones de parametros. La cuantizacion i1-GGUF se ha construido con llama.cpp aplicando cuantizacion no lineal compacta de tipo IQ* con proteccion de tensores de salida y embedding en Q8_0 (perfil `sota_protect`). El corpus de calibracion es `bartowski_v6`, un mix hibrido de chat, tool calling, codigo y cadena de pensamiento (CoT) que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

El modelo base se entreno sobre datasets de OpenBMB, entre los que figuran Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. La model card del modelo base referencia mejoras obtenidas mediante RL y OPD (on-policy distillation), si bien no se proporcionan cifras concretas de tokens de entrenamiento ni detalles sobre la composicion exacta del dataset en la informacion disponible. La plantilla de chat es ChatML con soporte para modo thinking y tool calling mediante etiquetas XML `<function>` y `<param>`.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 131.072 tokens.
- Razonamiento y cadena de pensamiento (modo thinking mediante etiquetas think en la plantilla ChatML).
- Soporte de tool calling / function calling con formato XML (`<function name="...">`) y guias de uso embebidas en el system prompt.
- Soporte de agentes y razonamiento multi-paso, con manejo de respuestas de herramienta (`<tool_response>`) en la plantilla Jinja.
- Capacidades multilingues limitadas a ingles (en) y chino (zh).
- Generacion de codigo y resolucion de problemas matematicos (segun los datasets de entrenamiento del modelo base: UltraData-Code, UltraData-Math).
- Ejecucion en dispositivos de borde y entornos con recursos limitados gracias a las cuantizaciones IQ de 4 y 3 bits.
- Compatibilidad con ecosistema llama.cpp: Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 131.072 tokens) en aplicaciones como LM Studio u Open WebUI, sin necesidad de GPU de gama alta gracias a las cuantizaciones IQ4_XS e IQ3_M.
- Agente con tool calling en flujos de automatizacion: la plantilla ChatML con soporte de `<tools>` y `<function>` permite integrar el modelo en pipelines donde deba invocar APIs externas, consultar bases de datos o ejecutar acciones estructuradas.
- Procesamiento de documentos largos en dispositivo: con 128K de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en entornos sin conexion.
- Generacion de codigo asistida en IDE local: el modelo base se entreno con UltraData-Code y la cuantizacion mantiene los tensores criticos en Q8_0, lo que permite usarlo como asistente de autocompletado o explicacion de codigo en herramientas locales.
- Chatbot de atencion al cliente en ingles o chino: el soporte nativo de ambos idiomas y el contexto largo permiten mantener historiales extensos de conversacion con conocimiento del cliente.
- Prototipado rapido de agentes en edge AI: al caber en GPUs de consumo y en CPU con llama.cpp, es adecuado para validar flujos de agentes multi-paso antes de escalar a modelos mayores.
- Educacion y tutoria matematica: el entrenamiento con UltraData-Math y gsm8k en la calibracion favorece respuestas razonadas paso a paso en problemas aritmeticos y algebraicos basicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card del repositorio incluye una imagen de ganancias de RL + OPD del modelo base (`minicpm5_2b_rl_opd_score_gains.png`) pero sin cifras textuales asociadas. No se dispone de resultados comparativos de MMLU, HumanEval, GSM8K u otros benchmarks en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (2,52B parametros):
  - IQ3_M: aproximadamente 1,3-1,6 GB de pesos, mas overhead de contexto KV cache.
  - IQ4_XS: aproximadamente 1,5-1,8 GB de pesos.
  - IQ4_NL: aproximadamente 1,6-1,9 GB de pesos.
  - Q8_0 (repo separado): aproximadamente 2,7 GB de pesos.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones IQ4/IQ3; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). Tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. La plantilla ChatML con `--jinja` es compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El contexto de 131.072 tokens incrementa significativamente el consumo de KV cache, por lo que en GPU de 4-6 GB conviene limitar la longitud efectiva de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-2B-i1-GGUF (este) | 2,52B | 131.072 | en, zh | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 (nativo, ampliable) | multilingue | Apache 2.0 | GGUF, safetensors |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | multilingue (8 idiomas oficiales) | Llama 3.2 Community License | GGUF, safetensors |
| Gemma 2 2B | 2,6B | 8.192 | multilingue | Gemma Terms of Use | GGUF, safetensors |

Nota: los datos de los modelos comparativos proceden de conocimiento general y no de la informacion proporcionada en esta busqueda; deben verificarse antes de usarse en produccion. La ventaja diferencial de MiniCPM5-2B-i1-GGUF es la combinacion de contexto de 128K con licencia Apache 2.0 y cuantizaciones IQ con proteccion de tensores, frente a contextos mas cortos en Gemma 2 2B o licencias mas restrictivas en Llama 3.2 3B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datasets web (Ultra-FineWeb) es probable que herede sesgos presentes en esos corpus.
- Riesgo de alucinacion: presente como en cualquier modelo de 2,5B parametros; la cuantizacion a 3-4 bits puede incrementar ligeramente la tasa de errores en tareas de razonamiento complejo.
- Limitaciones de contexto: aunque la ventana es de 131.072 tokens, el KV cache crece proporcionalmente y puede agotar VRAM en GPUs de 4-6 GB; conviene limitar el contexto efectivo en esos entornos.
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Caveats para produccion: las cuantizaciones IQ3_M e IQ4_XS sacrifican precision frente a Q8_0; para tareas criticas se recomienda validar con Q5_K_M o Q6_K del repositorio separado. La model card no publica benchmarks de la version cuantizada, por lo que la degradacion real no esta cuantificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de cuantizaciones estandar K-Quants: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
