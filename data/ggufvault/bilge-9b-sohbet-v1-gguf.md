# ggufvault/Bilge-9B-Sohbet-v1-GGUF

## Resumen

Bilge-9B-Sohbet-v1-GGUF es la version cuantizada en formato GGUF del modelo samet1192/Bilge-9B-Sohbet-v1, un modelo de lenguaje conversacional de 9.031.693.312 parametros (9,03B) afinado mediante SFT sobre la base BILGEM-AI/Bilge-9B-base. La cuantizacion la realiza ggufvault con llama.cpp, generando ficheros estaticos K-Quant en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 40.960 tokens y esta orientado a conversacion en turco (idioma `tr`), con soporte de plantilla ChatML y tool calling. Su relevancia practica reside en que permite ejecutar un modelo de 9B con contexto largo en hardware de consumo (a partir de ~7,3 GB de VRAM con Q4_K_M), algo especialmente util para desarrolladores que necesitan inferencia local en turco sin depender de APIs externas.

La licencia Apache 2.0 y la disponibilidad de pesos GGUF pre-cuantizados con corpus de calibracion multi-dominio (chat, herramientas, codigo y razonamiento matematico) lo convierten en una opcion razonable para prototipado y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de 9,03B parametros. El modelo base es BILGEM-AI/Bilge-9B-base, sobre el que samet1192 realizo un ajuste supervisado (SFT) para obtener Bilge-9B-Sohbet-v1, orientado a conversacion en turco. Los datasets empleados en el SFT son `serhatkagans/turkish-chat-sft-v4` y `MarulAI/Marul-SFT-TR`.

La version GGUF no modifica la arquitectura: ggufvault aplica una conversion K-Quant estatica mediante llama.cpp con un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion usa `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibracion, con una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo. La plantilla de chat es ChatML (193 caracteres, compatible con `--jinja`), con tokens de parada `<|im_end|>` y `<|im_start|>`. Los parametros de muestreo por defecto del fichero `generation_config.json` son temperature=0.6, top_p=0.9, top_k=40 y repetition_penalty=1.0.

## Capacidades

- Generacion de texto conversacional multi-turno en turco con plantilla ChatML.
- Razonamiento y matematicas basicas: el corpus de calibracion incluye GSM8K, lo que sugiere cierta capacidad de resolucion de problemas aritmeticos, aunque no se publican metricas.
- Generacion de codigo: la calibracion incluye `python_code_instructions_18k_alpaca`, por lo que el modelo mantiene capacidad de generacion de codigo, sin benchmarks publicados que la cuantifiquen.
- Soporte de tool calling / function calling mediante el formato `<tools>` y `<tool_call>` documentado en la model card.
- Capacidad de agentes y razonamiento multi-paso: la plantilla incluye secciones de herramientas y el corpus de calibracion incorpora chain-of-thought, aunque no hay evaluacion publicada de tareas agenticas.
- Capacidades multilingues: limitadas al turco segun los metadatos (`language: tr`); no se declara soporte de otros idiomas.
- Modo thinking: no se documenta de forma explicita en la informacion disponible; la model card no menciona etiquetas think.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, suficiente para mantener historiales largos de cliente y documentacion de producto en una misma sesion.
- Asistente local de escritorio para usuarios turcohablantes: al caber en GPU de consumo con Q4_K_M (5,97 GB), puede ejecutarse en Ollama o LM Studio sin conexion a Internet, lo que resulta adecuado para entornos con requisitos de privacidad.
- Integracion en pipelines de tool calling: el formato `<tool_call>` documentado permite conectar el modelo a funciones externas (consultas a bases de datos, APIs REST) en flujos de automatizacion de back-office.
- Generacion de codigo asistida en IDE: la inclusion de instrucciones Python en el corpus de calibracion permite usar el modelo como autocompletado o generador de fragmentos en editores con integracion llama.cpp.
- Prototipado de chatbots de dominio especifico: al ser un modelo SFT sobre datos de chat turcos, sirve como punto de partida para fine-tuning adicional en sectores como educacion o comercio electronico en Turquia.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles (Q8_0 a Q4_K_M) con tamanos y requisitos de VRAM documentados, lo que facilita medir el impacto de la cuantizacion en calidad y latencia antes de decidir el despliegue en produccion.
- Despliegue en entornos edge o sin GPU dedicada: con Q4_K_M (~7,3 GB de RAM/VRAM minimos) puede ejecutarse en CPU con llama.cpp en equipos de 16 GB de RAM, util para demos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (datos de la model card):
  - Q8_0: 9,60 GB de fichero, ~11,7 GB minimos de RAM/VRAM.
  - Q6_K: 7,70 GB de fichero, ~9,4 GB minimos.
  - Q5_K_M: 6,81 GB de fichero, ~8,3 GB minimos.
  - Q4_K_M: 5,97 GB de fichero, ~7,3 GB minimos.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por los requisitos de VRAM, Q4_K_M cabe en GPUs de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060) y Q8_0 requiere GPUs de 12 GB o superiores (RTX 3060 12GB, RTX 4070, RTX 4080, A100, H100).
- Cabe en GPU de consumo: si, con Q4_K_M, Q5_K_M y Q6_K en GPUs de 8-12 GB; Q8_0 en GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp (incluido `llama.cpp serve`), Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1-GGUF | 9,03B | 40.960 | Turco | Apache 2.0 | GGUF (Q4_K_M a Q8_0) | SFT conversacional en turco, tool calling, calibracion multi-dominio |
| samet1192/Bilge-9B-Sohbet-v1 | 9,03B | 40.960 | Turco | Apache 2.0 | bfloat16 (safetensors) | Modelo base sin cuantizar del que deriva esta ficha |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | no disponible | no disponible | no disponible | Modelo base previo al SFT |
| Qwen3-8B (referencia de arquitectura) | ~8B | no disponible | Multilingue | no disponible | safetensors / GGUF | Misma familia arquitectonica (Qwen3ForCausalLM); no se dispone de comparativa de rendimiento publicada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Bilge-9B-Sohbet-v1-GGUF frente a alternativas de la misma categoria. La comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar afinado sobre datasets de chat turcos, puede heredar sesgos de dichos corpus.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo SFT de 9B, es probable que alucine en tareas factuales o de razonamiento complejo.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de turco (`language: tr`); el rendimiento en castellano u otros idiomas no esta garantizado. El contexto maximo es de 40.960 tokens, pero no hay datos sobre degradacion de calidad a longitudes cercanas al limite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar las condiciones de los datasets de SFT (`serhatkagans/turkish-chat-sft-v4`, `MarulAI/Marul-SFT-TR`) y del modelo base BILGEM-AI/Bilge-9B-base, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision respecto a bfloat16; para tareas sensibles a exactitud (codigo, matematicas) se recomienda Q6_K o Q8_0. La calibracion se realizo con ~20.480 tokens, un volumen relativamente bajo, lo que puede afectar la calidad de las cuantizaciones en dominios poco representados. No hay benchmarks publicados que respalden afirmaciones de calidad.
- El repositorio tiene un tamano de 30,1 GB, por lo que la descarga completa de todas las cuantizaciones requiere espacio en disco considerable; se recomienda descargar solo el fichero deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF
- Modelo base (SFT): https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de SFT turco: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset de SFT turco (Marul): https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
