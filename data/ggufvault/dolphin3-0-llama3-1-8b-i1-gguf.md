# ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF

## Resumen

Dolphin3.0-Llama3.1-8B-i1-GGUF es una redistribucion cuantizada en formato GGUF del modelo dphn/Dolphin3.0-Llama3.1-8B, publicada por el usuario ggufvault el 22 de diciembre de 2026. El modelo original es un fine-tuning conversacional de Llama 3.1 8B de Meta, orientado a generacion de texto, razonamiento, codigo, matematicas y uso de herramientas en entornos locales.

Esta version concreta emplea cuantizacion no lineal iMatrix (perfiles IQ4_NL e IQ4_XS) generada con llama.cpp y proteccion de tensores de salida y embeddings en Q8_0. El objetivo es ofrecer una alternativa compacta (entre 4,94 GB y 5,15 GB por fichero) a las cuantizaciones K-quants estaticas, manteniendo una calidad util para despliegues en GPU de consumo y CPU.

Es relevante porque permite ejecutar un modelo de 8.030 millones de parametros con 128K de contexto en equipos con 6 GB de VRAM o RAM, usando runtimes populares como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de infraestructura en la nube. La licencia llama3.1 del modelo base impone restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (decoder-only transformer) |
| Parametros totales | 8.030.277.696 (~8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw, 5,15 GB), IQ4_XS (~4,25 bpw, 4,94 GB); tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (tokenizer y plantilla ChatML embebidos) |

## Arquitectura y entrenamiento

El modelo base es un LlamaForCausalLM de 8.030 millones de parametros, la arquitectura transformer estandar de Llama 3.1 8B de Meta. Sobre esa base, el equipo de dphn (Dolphin) realizo un ajuste supervisado conversacional (SFT) usando una mezcla de datasets publicos: OpenCoder-LLM/opc-sft-stage1 y opc-sft-stage2 (codigo), microsoft/orca-agentinstruct-1M-v1 (instrucciones de agente y uso de herramientas), microsoft/orca-math-word-problems-200k y AI-MO/NuminaMath-CoT (matematicas con cadena de pensamiento) y NousResearch/hermes-function-calling-v1 (function calling). No consta informacion sobre RLHF, DPO u otras tecnicas de alineacion adicional en la informacion disponible.

La cuantizacion la realizo ggufvault con llama.cpp usando cuantizacion iMatrix no lineal, con un corpus de calibracion denominado bartowski_v6 (mezcla estratificada de chat multi-turno, tool calling, matematica CoT y codigo: calibracion de Bartowski v5, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca). Los perfiles IQ* usan niveles de cuantizacion no lineal por tensor, con proteccion de embeddings y capa de salida en Q8_0. El perfil de proteccion se identifica como "sota_protect".

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y etiquetas de parada `<|im_end|>` y `<|im_start|>`.
- Razonamiento y resolucion de problemas, con soporte de cadena de pensamiento (entrenado con NuminaMath-CoT).
- Generacion de codigo y explicaciones tecnicas, entrenado con datos de OpenCoder.
- Razonamiento matematico, entrenado con conjuntos de problemas y CoT.
- Soporte de function calling y tool calling, gracias al conjunto hermes-function-calling-v1 y a orca-agentinstruct.
- Habilidad para instrucciones de agente y tareas de varios pasos, segun orca-agentinstruct-1M-v1.
- Capacidad multilingue limitada: solo se declara ingles (`en`).
- Compatibilidad con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y con la plantilla Jinja2 embebida con `--jinja`.
- Sin decodificacion especulativa, vision, audio ni otros modos especiales declarados.

## Casos de uso

- Asistente de desarrollo local: para escribir, revisar y explicar codigo en ingles, ejecutando en un portatil con GPU de 8 GB usando IQ4_XS (4,94 GB). La mezcla OpenCoder en el SFT da soporte a tareas de programacion cotidianas.
- Automatizacion de agentes con tool calling: para integrar el modelo en un agente local via llama.cpp u Ollama que invoque APIs mediante function calling, apropiado por el entrenamiento con orca-agentinstruct y hermes-function-calling.
- Chat multi-turno con contexto largo: atender conversaciones extensas (hasta 128K tokens) en servidores locales, aprovechando la ventana de Llama 3.1.
- Generacion de soluciones matematicas paso a paso: para asistencia en problemas de matematicas o explicaciones didacticas, aprovechando el entrenamiento con NuminaMath-CoT y orca-math.
- Procesamiento de documentos largos en ingles: resumen, extraccion y preguntas sobre documentos contractuales o tecnicos de hasta 128K tokens en un equipo con ~6 GB de VRAM.
- Prototipado e investigacion offline: ejecutar experimentos de prompting, evaluacion de cuantizaciones i1-GGUF o pruebas de calidad en entornos sin conexion usando LM Studio o Jan.
- Inferencia en CPU sin GPU: desplegar el modelo con llama.cpp en portatiles o servidores sin GPU usando IQ4_XS, dado que solo requiere alrededor de 6 GB de RAM.

## Benchmarks y rendimiento

Los resultados siguientes son los reportados por el modelo base (dphn/Dolphin3.0-Llama3.1-8B) antes de la cuantizacion; no hay resultados especificos publicados para los ficheros IQ4_NL o IQ4_XS en la informacion disponible.

| Benchmark | Resultado (%) |
|---|---:|
| Average | 24,97 |
| IFEval (0-shot) | 76,21 |
| BBH (3-shot) | 27,63 |
| MATH Lvl 5 (4-shot) | 10,50 |
| GPQA (0-shot) | 4,36 |
| MuSR (0-shot) | 8,97 |
| MMLU-PRO (5-shot) | 22,13 |

No se han publicado resultados especificos de benchmarks para las cuantizaciones IQ4_NL e IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM o RAM minima: ~6,0 GB para IQ4_XS (4,94 GB de fichero) y ~6,2 GB para IQ4_NL (5,15 GB de fichero), segun la tabla del autor.
- GPU recomendadas: A100, H100, L40, RTX 4090, RTX A6000 o similar. En consolas de consumo, cabe en RTX 3060 12 GB, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en RTX 3060 de 8 GB o RTX 4060 8 GB es ajustado con contexto moderado.
- Cabe en GPU de consumo con 6 GB o mas de VRAM si se limita el contexto; a 128K de contexto se necesita adicionalmente memoria para la cache KV, no quantizada en esta ficha.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, Open WebUI y cualquier frontend compatible con endpoints GGUF. Compatible con plantilla Jinja2 (`--jinja`).
- Latencia y throughput estimados: no disponible; no hay numeros de tokens por segundo publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion disponible | Notas |
|---|---|---|---|---|---|
| Dolphin3.0-Llama3.1-8B-i1-GGUF (este) | 8,03B | 128K | llama3.1 | IQ4_NL, IQ4_XS | Cuantizacion iMatrix por ggufvault |
| ggufvault/Dolphin3.0-Llama3.1-8B-GGUF | 8,03B | 128K | llama3.1 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Variante K-quants estaticas del mismo modelo base |
| meta-llama/Llama-3.1-8B | 8,03B | 128K | llama3.1 | amplia disponibilidad GGUF de terceros | Modelo base de Meta sin SFT conversacional Dolphin |
| dphn/Dolphin3.0-Llama3.1-8B | 8,03B | 128K | llama3.1 | safetensors en BF16/FP16 | Modelo original sin cuantizar |

No se dispone de resultados comparativos de calidad entre IQ4_XS, IQ4_NL y Q4_K_M en la informacion proporcionada; el autor afirma que IQ4_NL supera a Q4_K_S a tamano similar, sin datos numericos.

## Limitaciones y advertencias

- Sesgos y alucinaciones: como modelo de 8B y con resultados medianos en benchmarks como GPQA (4,36%) y MMLU-PRO (22,13%), tiene un riesgo significativo de alucinacion en tareas que requieren conocimiento factual avanzado o razonamiento complejo.
- Idiomas: solo se declara ingles (`en`); el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: aunque soporta 128K tokens, la memoria requerida para cache KV a contextos muy largos puede superar los ~6 GB de caretoria indicados por el autor.
- Licencia llama3.1: impone restricciones de uso comercial (politica de uso aceptable y condiciones de atribucion); conviene revisar los terminos antes de desplegar en produccion.
- Cuantizacion 4-bit: IQ4_NL e IQ4_XS reducen precision numerica; en tareas sensibles (matematicas, codigo con sintaxis estricta, tool calling) puede haber degradacion frente al modelo base.
- Solo hay dos cuantizaciones disponibles en este repositorio; para K-quants tradicionales o precision mayor, el autor remite a ggufvault/Dolphin3.0-Llama3.1-8B-GGUF.
- Plantilla ChatML obligatoria; los tokens de parada `<|im_end|>` y `<|im_start|>` deben configurarse correctamente en el runtime.
- El modelo no tiene vision, audio ni modo de razonamiento explicito; no dispone de capacidades multimodales.

## Enlaces

- Repositorio de cuantizacion: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B.i1-IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B.i1-IQ4_XS.gguf
- Cuantizaciones K-quants del mismo modelo: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Linaje original: https://huggingface.co/meta-llama/Llama-3.1-8B
- Perfil del autor: https://huggingface.co/ggufvault
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
