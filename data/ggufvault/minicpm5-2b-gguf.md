# ggufvault/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-2B de OpenBMB, distribuida por el usuario ggufvault. Se trata de un modelo de generacion de texto de 2,52 mil millones de parametros con arquitectura LlamaForCausalLM, disenado para despliegue local en dispositivos con recursos limitados (edge AI, on-device) mediante llama.cpp, Ollama, LM Studio y otras herramientas compatibles con GGUF.

El modelo base destaca por su ventana de contexto de 131.072 tokens, soporte de tool calling y un template de chat ChatML compatible con modo de razonamiento (etiquetas think). Esta pensado para conversacion multi-turno, generacion de codigo, matematicas y tareas de agente en entornos donde no es viable ejecutar modelos de mayor tamano.

Esta variante cuantizada ofrece cuatro niveles de cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) calibrados con un corpus hibrido multi-dominio (chat, tool calling, CoT y codigo), lo que permite reducir el espacio en disco y la memoria necesaria manteniendo la fidelidad respecto al modelo original. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 2.516.756.480 (2,52B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ disponibles en repo separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo LlamaForCausalLM con 2,52B de parametros. El modelo base fue desarrollado por OpenBMB y entrenado sobre un conjunto de datasets propios: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. La model card del modelo base menciona mejoras derivadas de RL y OPD (on-policy distillation), aunque no se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion cuantitativa del dataset.

Esta version GGUF ha sido generada mediante conversion K-Quant estatica con llama.cpp. La calibracion se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, buscando una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico (chain-of-thought) y fragmentos de codigo. El template de chat ChatML se copia del modelo base (5.434 caracteres, compatible con `--jinja`) e incluye definiciones de herramientas en XML y soporte de multi-step tool calling.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 128K tokens.
- Razonamiento y modo "thinking" (el template ChatML es thinking-ready; la model card menciona etiquetas think).
- Soporte de tool calling / function calling con definiciones en XML y llamadas multi-paso.
- Soporte de agentes con razonamiento multi-step (el template gestiona tool responses y multiples llamadas encadenadas).
- Generacion de codigo (el dataset de entrenamiento incluye UltraData-Code y codigo Python).
- Razonamiento matematico (dataset UltraData-Math y GSM8K en la calibracion).
- Capacidades multilingues limitadas a ingles y chino.
- Optimizado para despliegue on-device y edge AI.

## Casos de uso

- Asistente conversacional local en dispositivos de escritorio: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, ejecutandose en CPU o GPU consumer mediante Ollama o LM Studio, sin necesidad de conexion a la nube.
- Agente de automatizacion con tool calling: gracias al soporte de function calling con formato XML y llamadas multi-paso, puede integrarse en flujos que consulten APIs, bases de datos o servicios externos, decidiendo cuando invocar cada herramienta.
- Generacion de codigo en entornos de desarrollo integrados: el modelo ha sido entrenado con datos de codigo y calibrado con instrucciones de Python, por lo que puede asistir en autocompletado, generacion de funciones y explicacion de fragmentos en editores locales.
- Razonamiento matematico asistido: su entrenamiento con UltraData-Math y GSM8K en la calibracion lo hace adecuado para resolver problemas aritmeticos paso a paso en aplicaciones educativas o de calculo asistido.
- Procesamiento de documentos largos en local: la ventana de 128K tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos (contratos, informes, articulos) sin dividirlos en fragmentos.
- Chatbot de atencion al cliente embebido: al ser un modelo de 2,52B con cuantizacion Q4_K_M, puede desplegarse en servidores modestos o incluso en dispositivos edge para gestionar conversaciones con contexto largo y derivar a herramientas cuando sea necesario.
- Prototipado rapido de aplicaciones de IA: su licencia Apache 2.0 y su compatibilidad con llama.cpp, Ollama y LM Studio permiten integrarlo en prototipos y pruebas de concepto sin coste de licencia ni infraestructura cloud.

## Benchmarks y rendimiento

La model card de esta version GGUF no incluye resultados numericos de benchmarks propios. Remite a las figuras del modelo base `openbmb/MiniCPM5-2B` (grafico de ganancias RL + OPD), pero no se proporcionan valores concretos de MMLU, HumanEval, GSM8K u otros en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q8_0: ~2,8-3,2 GB de pesos; con contexto de 128K el consumo de KV cache puede anadir varios GB.
  - Q6_K: ~2,1-2,5 GB.
  - Q5_K_M: ~1,8-2,1 GB.
  - Q4_K_M: ~1,5-1,8 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M; para Q8_0 y contextos muy largos se recomienda 6-8 GB (RTX 3060, RTX 4060, RTX 4090). En entornos de servidor, A100 o H100 no son necesarias pero permiten mayor throughput y contexto completo.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (Q4_K_M/Q5_K_M) y 6-8 GB para Q8_0 con contexto extendido. Tambien puede ejecutarse en CPU via llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier runtime compatible con GGUF. La libreria declarada en el Hub es transformers, pero el formato GGUF esta orientado a llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF (este) | 2,52B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Tool calling, thinking-ready, en/zh |
| openbmb/MiniCPM5-2B | 2,52B | 131.072 | Apache 2.0 | Pesos originales (transformers) | Modelo base sin cuantizar |
| ggufvault/MiniCPM5-2B-i1-GGUF | 2,52B | 131.072 | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Variante con cuantizacion iMatrix |
| Modelos de ~2-3B con contexto largo (p. ej. Qwen2.5-3B) | ~3B | 32.768-128K segun variante | Apache 2.0 / otras | GGUF y safetensors | Alternativa de tamano similar; datos concretos no disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de rendimiento con estas alternativas.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: como todo modelo de 2,52B, la probabilidad de generar informacion incorrecta o inventada es mayor que en modelos de mayor tamano, especialmente en tareas de conocimiento factual.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero el modelo hereda los sesgos de sus datos de entrenamiento (Ultra-FineWeb y datasets asociados).
- Contexto: aunque la ventana es de 131.072 tokens, el uso de contextos muy largos incrementa notablemente el consumo de memoria (KV cache) y puede degradar la calidad de la atencion en modelos de este tamano.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datasets de entrenamiento del modelo base por si existieran restricciones adicionales no reflejadas en la licencia del modelo.
- Cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision respecto al modelo original; para tareas sensibles a la exactitud se recomienda Q8_0 o Q6_K.
- Produccion: el modelo no incluye garantias de robustez frente a prompt injection ni filtros de seguridad integrados; en despliegues de produccion conviene anadir capas de moderacion y validacion.
- Tool calling: el formato de llamadas a herramientas depende del template ChatML y del soporte `--jinja` del runtime; no todos los clientes GGUF interpretan correctamente el formato XML de herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante iMatrix IQ: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Grafico de ganancias RL + OPD del modelo base: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/minicpm5_2b_rl_opd_score_gains.png
