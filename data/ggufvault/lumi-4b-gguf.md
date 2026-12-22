# ggufvault/lumi-4b-GGUF

## Resumen

lumi-4b-GGUF es la distribucion cuantizada en formato GGUF del modelo ceia-research/lumi-4b, un modelo de lenguaje de 3,97 mil millones de parametros especializado en portugues y desarrollado por CEIA Research. La cuantizacion la realiza ggufvault mediante llama.cpp, ofreciendo variantes estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de la linea NVIDIA Nemotron-3-Nano-4B y emplea la arquitectura NemotronHForCausalLM (nemotron_h), con una ventana de contexto maxima de 262.144 tokens. Su entrenamiento combina preentrenamiento continuado y destilacion de conocimiento sobre corpus en portugues (fineweb-2, gigaverbo-v2, finepdfs-edu) y datasets de NVIDIA (Nemotron-CC v2.1, Nemotron-Pretraining-Specialized v1.1, Nemotron-Pretraining-SFT v1).

Su relevancia actual radica en que ofrece un modelo de casi 4B con contexto de 256K tokens, plantilla ChatML compatible con modo thinking y soporte de tool calling, todo en un paquete GGUF ejecutable en hardware de consumo. Es una opcion practica para aplicaciones en portugues que necesitan razonamiento, conversacion multi-turno y llamadas a herramientas sin depender de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (nemotron_h) |
| Parametros totales | 3.973.556.832 (3,97B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes dinamicas IQ4_NL, IQ4_XS, IQ3_M en repo separado) |
| Idiomas soportados | portugues (pt) |
| Licencia | other |
| Formato de pesos | GGUF (original en safetensors via transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NemotronHForCausalLM, una arquitectura hibrida de la familia Nemotron H de NVIDIA, que combina capas de atencion con capas de estado recurrente (SSM) para reducir el coste computacional en contextos largos. El modelo base ceia-research/lumi-4b parte de NVIDIA-Nemotron-3-Nano-4B-BF16 y ha sido adaptado mediante preentrenamiento continuado y destilacion de conocimiento, segun indican las etiquetas del repositorio.

El corpus de entrenamiento incluye datasets en portugues (HuggingFaceFW/finepdfs-edu, HuggingFaceFW/fineweb-2, Polygl0t/gigaverbo-v2) y datasets de NVIDIA (Nemotron-CC-v2.1, Nemotron-Pretraining-Specialized-v1.1, Nemotron-Pretraining-SFT-v1). No se especifica el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO. La cuantizacion se realiza con llama.cpp usando un corpus de calibracion hibrido (Bartowski calibration_datav5, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca) orientado a chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional en portugues con plantilla ChatML.
- Modo thinking (etiquetas think) habilitado por defecto en la plantilla de chat.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` y bloque `<tools>` en el prompt.
- Razonamiento multi-paso y cadenas de pensamiento (CoT) segun la calibracion empleada.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos.
- Capacidades de codigo y matematicas derivadas de la calibracion (gsm8k, python_code_instructions).
- Capacidades multilingues limitadas: el modelo esta etiquetado solo para portugues, aunque su base Nemotron-3-Nano es multilingue.

## Casos de uso

- Atencion al cliente en portugues: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales extensos de cliente y documentacion de producto sin truncar.
- Asistente de documentacion tecnica: con contexto de 256K tokens, puede procesar manuales o documentacion extensa en portugues y responder preguntas concretas sobre ellos.
- Generacion de codigo asistida: soporta tool calling, por lo que puede integrarse en pipelines de desarrollo para invocar funciones, ejecutar consultas y devolver resultados estructurados.
- Agentes conversacionales con herramientas: la plantilla ChatML con bloque `<tools>` y salida `<tool_call>` permite construir agentes que consulten APIs o bases de datos en aplicaciones en portugues.
- Razonamiento matematico y resolucion de problemas: el modo thinking y la calibracion con gsm8k lo hacen adecuado para tutoria o resolucion paso a paso de ejercicios.
- Despliegue local en escritorio: al estar en GGUF con cuantizaciones Q4_K_M a Q8_0, puede ejecutarse en portatiles o estaciones con GPU de consumo mediante Ollama o LM Studio.
- Procesamiento de documentos largos en portugues: resumen, extraccion de entidades y clasificacion sobre textos extensos aprovechando la ventana de 262K tokens.

## Benchmarks y rendimiento

La model card incluye graficas de rendimiento del modelo base (pt_benchmarks.svg y en_benchmarks.svg) copiadas de ceia-research/lumi-4b, pero no se proporcionan valores numericos en texto.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (3,97B parametros): aproximadamente 2,5-3 GB en Q4_K_M, 3-3,5 GB en Q5_K_M, 3,5-4 GB en Q6_K y 4,5-5 GB en Q8_0, mas overhead de contexto KV (crece con los 262K tokens).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100/H100 solo si se necesita contexto completo de 256K o alto throughput.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas para cuantizaciones Q4_K_M/Q5_K_M; el contexto completo de 262K requiere mas VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumi-4b-GGUF | 3,97B | 262.144 | pt | other | GGUF en Hugging Face |
| NVIDIA-Nemotron-3-Nano-4B | ~4B | no disponible | multilingue | no disponible | BF16 en Hugging Face |
| ceia-research/lumi-4b | 3,97B | 262.144 | pt | other | safetensors en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre corpus web en portugues, es esperable sesgo de dominio.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; la cuantizacion Q4_K_M puede degradar ligeramente la precision frente al BF16 original.
- Limitaciones de idioma: etiquetado solo para portugues; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia es "other"; es necesario consultar los terminos de ceia-research/lumi-4b y de NVIDIA-Nemotron-3-Nano-4B antes de uso comercial.
- Caveats de produccion: la plantilla ChatML requiere `--jinja` en llama.cpp; el modo thinking esta activado por defecto y puede aumentar la latencia; el contexto de 262K tokens exige gestion cuidadosa de memoria KV.
- La cuantizacion GGUF es una conversion de terceros (ggufvault), no oficial del autor del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/lumi-4b-GGUF
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Linea upstream: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variantes iQuant: https://huggingface.co/ggufvault/lumi-4b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
