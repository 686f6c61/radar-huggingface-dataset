# ggufvault/VibeThinker-3B-GGUF

## Resumen

VibeThinker-3B-GGUF es la version cuantizada en formato GGUF del modelo VibeThinker-3B, desarrollado por WeiboAI y distribuida por el usuario ggufvault. Se trata de un modelo de lenguaje de 3.085.938.688 parametros (aproximadamente 3,09B) orientado a generacion de texto con enfasis en razonamiento matematico, generacion de codigo y seguimiento de instrucciones. Su linaje se remonta a Qwen2.5-Coder-3B de Qwen, sobre el que WeiboAI aplico un ajuste fino especifico.

El modelo emplea la arquitectura Qwen2ForCausalLM con una ventana de contexto de 131.072 tokens (128K), lo que lo hace adecuado para tareas que requieren manejar documentos extensos o conversaciones multi-turno largas. Esta version GGUF ha sido convertida mediante llama.cpp con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite su despliegue local en herramientas como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia actual radica en que ofrece capacidades de razonamiento y codigo en un tamano compacto de 3B parametros, con licencia MIT, lo que facilita su uso comercial y su ejecucion en hardware de consumo. La cuantizacion a 4 bits reduce el peso a aproximadamente 1,8-2 GB, haciendolo viable en GPUs consumer de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

VibeThinker-3B se basa en la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion completa y mecanismos de RoPE (Rotary Position Embedding) heredados de la familia Qwen2. El modelo base fue ajustado por WeiboAI a partir de Qwen2.5-Coder-3B, lo que le otorga una base solida en tareas de codigo y matemáticas. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

La version GGUF ha sido generada por ggufvault mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion utilizado es `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se realizo con `--chunks 40` y `--chunk 512`, lo que equivale a aproximadamente 20.480 tokens de calibracion. Esta mezcla estratificada cubre chat multi-turno, tool calling, razonamiento matematico y fragmentos de codigo, lo que busca preservar el rendimiento en esos dominios tras la cuantizacion.

El template de chat es ChatML, copiado del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`. El template Jinja2 embebido en el GGUF soporta tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tool_response>`.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones.
- Razonamiento matematico y resolucion de problemas (el tag `math` y `gpqa` sugiere entrenamiento en tareas de razonamiento cientifico y matematico).
- Generacion y asistencia de codigo, heredada del linaje Qwen2.5-Coder-3B.
- Razonamiento multi-paso y cadenas de pensamiento (chain-of-thought), segun la calibracion y los tags del modelo.
- Soporte de tool calling y function calling mediante el formato ChatML con etiquetas `<tool_call>` y `<tool_response>`.
- Conversacion multi-turno con ventana de contexto de 128K tokens.
- Capacidades de agente y razonamiento iterativo, facilitadas por el soporte de tool calling y el contexto extendido.
- Capacidades multilingues limitadas: el modelo esta declarado unicamente para ingles (`language: en`).

## Casos de uso

- Asistencia en programacion local: el modelo puede generar, revisar y depurar codigo en un entorno de desarrollo integrado o editor local (por ejemplo, con Ollama o LM Studio), aprovechando su linaje Qwen2.5-Coder-3B y su tamano reducido para ejecutarse en una GPU consumer.
- Resolucion de problemas matematicos y cientificos: su entrenamiento orientado a `math` y `gpqa` lo hace adecuado para tutoria automatizada o generacion de explicaciones paso a paso en plataformas educativas.
- Agentes con tool calling: mediante el template ChatML con soporte de `<tool_call>`, el modelo puede integrarse en pipelines de agentes que invocan funciones externas (APIs, busqueda, calculadoras) en flujos multi-paso.
- Atencion al cliente automatizada en ingles: la ventana de 128K tokens permite gestionar conversaciones multi-turno con historial extenso y contexto de documentos adjuntos.
- Procesamiento de documentos largos: con 131.072 tokens de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos extensos en ingles.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en GGUF Q4_K_M (aproximadamente 2 GB), puede ejecutarse en portatiles, Raspberry Pi de gama alta o servidores sin GPU dedicada, ideal para prototipado rapido y aplicaciones edge.
- Generacion de codigo en pipelines de CI/CD: su soporte de function calling y su tamano permiten integrarlo en tareas de revision automatica de codigo o generacion de tests en entornos con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye tags que mencionan `gpqa`, `math` y `code`, pero no se proporcionan cifras concretas de evaluacion (MMLU, HumanEval, GSM8K, GPQA, etc.) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto KV):
  - Q8_0: aproximadamente 3,3-3,5 GB.
  - Q6_K: aproximadamente 2,6-2,8 GB.
  - Q5_K_M: aproximadamente 2,3-2,5 GB.
  - Q4_K_M: aproximadamente 1,9-2,1 GB.
  - El overhead de la cache KV para 128K tokens puede anadir varios GB adicionales segun la configuracion; para contextos cortos (4K-8K) el consumo adicional es minimo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M en contextos cortos (GTX 1650, RTX 3050, RTX 4060). Para Q8_0 y contextos largos, se recomienda RTX 3060 12 GB o superior. En entornos de servidor, A100, H100 o L40S permiten mayor throughput y contextos largos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando Q4_K_M. Tambien es viable en CPU con llama.cpp (rendimiento dependiente del numero de nucleos y RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio incluye template Jinja2 compatible con `--jinja` en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VibeThinker-3B-GGUF | 3,09B | 128K | MIT | GGUF (Hugging Face) | Base Qwen2.5-Coder-3B, orientado a math/code/reasoning |
| Qwen2.5-Coder-3B | 3,09B | 32K (version base) | Apache 2.0 | Safetensors, GGUF | Modelo original de Qwen, enfocado en codigo |
| Llama-3.2-3B-Instruct | 3,21B | 128K | Llama 3.2 Community License | Safetensors, GGUF | Modelo generalista de Meta, multilingue |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Safetensors, GGUF | Modelo de Microsoft, fuerte en razonamiento |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de los datos en ese idioma.
- Riesgo de alucinacion: como todo modelo de lenguaje de 3B parametros, puede generar informacion incorrecta o inventada, especialmente en tareas de razonamiento complejo o fuera de su dominio de entrenamiento.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para ingles (`language: en`). No se garantiza un rendimiento adecuado en castellano u otros idiomas. Aunque la ventana es de 128K tokens, el rendimiento efectivo en contextos muy largos puede degradarse.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, modificacion y distribucion, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el modelo es una cuantizacion GGUF de terceros (ggufvault), no el modelo oficial de WeiboAI; la cuantizacion puede introducir degradacion en tareas sensibles a la precision numerica. No se han publicado benchmarks que validen el rendimiento tras la cuantizacion. El modelo base tiene 3,09B parametros, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Repo de cuantizaciones i1 (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Linaje upstream (Qwen2.5-Coder-3B): https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
