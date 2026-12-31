# ggufvault/Dolphin3.0-Llama3.1-8B-GGUF

## Resumen

Dolphin3.0-Llama3.1-8B-GGUF es la version cuantizada en formato GGUF del modelo Dolphin3.0-Llama3.1-8B, publicado por el usuario ggufvault a partir del modelo original de dphn. Se trata de un modelo de generacion de texto de 8.030 millones de parametros, afinado sobre Llama-3.1-8B de Meta, orientado a conversacion, razonamiento, codigo y uso de herramientas. Su relevancia practica reside en que permite desplegar localmente un asistente conversacional de 8B con ventana de contexto de 128K tokens en hardware de consumo, mediante llama.cpp, Ollama o LM Studio.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, con una plantilla de chat ChatML heredada del modelo base. El modelo esta etiquetado exclusivamente en ingles y se distribuye bajo la licencia llama3.1, lo que condiciona su uso comercial a los terminos de la licencia de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.277.696 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (tambien disponible en transformers/safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo LlamaForCausalLM, el mismo esquema de Llama-3.1-8B, con 8,03B de parametros densos y una ventana de contexto maxima de 131.072 tokens. El modelo original dphn/Dolphin3.0-Llama3.1-8B se afino sobre Llama-3.1-8B; los datasets declarados en la model card incluyen OpenCoder-LLM/opc-sft-stage1 y opc-sft-stage2, microsoft/orca-agentinstruct-1M-v1, microsoft/orca-math-word-problems-200k, NousResearch/hermes-function-calling-v1 y AI-MO/NuminaMath-CoT, lo que indica un ajuste supervisado (SFT) orientado a codigo, agentes, matematicas y llamadas a funciones. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant, usando un corpus de calibracion denominado bartowski_v6 (mezcla hibrida de chat, tool calling, codigo y chain-of-thought compuesta por Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). La plantilla de chat es ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`, y la configuracion de muestreo por defecto es temperature=0.6 y top_p=0.9.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento y chain-of-thought, con datos de entrenamiento especificos de matematicas (NuminaMath-CoT, orca-math).
- Generacion y comprension de codigo, con datasets de instrucciones de codigo (opc-sft-stage1/2, python_code_instructions_18k_alpaca).
- Soporte de tool calling / function calling, con datos de hermes-function-calling-v1 y orca-agentinstruct-1M.
- Capacidades de agente y razonamiento multi-paso derivadas de orca-agentinstruct.
- Seguimiento de instrucciones (IFEval reportado en 76,21 en el modelo base).
- Capacidad multilingue: limitada al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Asistencia conversacional local: el modelo puede gestionar dialogos multi-turno en ingles con contexto de hasta 128K tokens, adecuado para asistentes personales ejecutados en un portatil con GPU de 8-12 GB usando Q4_K_M o Q5_K_M.
- Generacion de codigo en desarrollo: con soporte de tool calling y entrenamiento en datasets de codigo, se puede integrar en editores (por ejemplo, via Ollama o LM Studio) para autocompletado, explicacion y refactorizacion de funciones.
- Agentes con llamadas a funciones: los datos de orca-agentinstruct y hermes-function-calling permiten construir agentes que invocan APIs mediante function calling en pipelines locales.
- Resolucion de problemas matematicos paso a paso: el entrenamiento con NuminaMath-CoT y orca-math lo hace util para tutoria o generacion de explicaciones matematicas en ingles.
- Analisis de documentos largos: la ventana de 128K tokens permite resumir o consultar documentos extensos (informes, codigo fuente) en una sola pasada, siempre que el hardware soporte el contexto completo.
- Prototipado offline y entornos con privacidad: al ejecutarse con llama.cpp u Ollama sin conexion, es adecuado para procesar datos sensibles que no deben salir de la maquina.
- Evaluacion y benchmarking de cuantizaciones: el repositorio ofrece cuatro niveles de cuantizacion para comparar calidad y velocidad en un mismo modelo, util en estudios de compromiso precision/rendimiento.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden al modelo base dphn/Dolphin3.0-Llama3.1-8B (antes de cuantizar), copiados en la model card:

| Benchmark | Resultado |
|---|---:|
| Media | 24,97 |
| IFEval (0-shot, accuracy media) | 76,21 |
| BBH (3-shot, accuracy normalizada) | 27,63 |
| MATH Lvl 5 (4-shot, exact match) | 10,50 |
| GPQA (0-shot, acc_norm) | 4,36 |
| MuSR (0-shot, acc_norm) | 8,97 |
| MMLU-PRO (5-shot, accuracy) | 22,13 |

No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima segun cuantizacion (datos de la model card): Q8_0 ~10,4 GB (archivo de 8,54 GB); Q6_K ~8,4 GB (6,88 GB); Q5_K_M no indicado explicitamente (archivo de ~5,7 GB segun el patron de la tabla, tamano exacto no disponible); Q4_K_M ~5,36 GB de archivo, recomendado como equilibrio calidad/velocidad/memoria.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo con 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), mientras que Q8_0 requiere aproximadamente 10-11 GB y encaja en RTX 4080/4090 o GPUs de datacenter como A100/H100.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el formato GGUF no es directamente compatible con vLLM o TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dolphin3.0-Llama3.1-8B-GGUF (este) | 8,03B | 128K | llama3.1 | GGUF | Cuantizaciones Q8_0 a Q4_K_M, solo ingles |
| dphn/Dolphin3.0-Llama3.1-8B | 8,03B | 128K | llama3.1 | safetensors | Modelo base sin cuantizar |
| meta-llama/Llama-3.1-8B | 8,03B | 128K | llama3.1 | safetensors | Modelo preentrenado original, sin afinado conversacional |
| Llama-3.1-8B-Instruct | 8,03B | 128K | llama3.1 | safetensors | Version instruct oficial de Meta; comparativa de rendimiento no disponible en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Llama-3.1 y de datasets mayoritariamente en ingles, es previsible sesgo hacia contenido anglosajon.
- Riesgo de alucinacion: presente como en cualquier modelo de 8B; los resultados bajos en BBH (27,63), GPQA (4,36) y MuSR (8,97) indican poca fiabilidad en tareas de razonamiento complejo y scientific QA.
- Limitacion de idioma: el modelo esta etiquetado solo en ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: licencia llama3.1 de Meta, que impone condiciones al uso comercial (incluida la politica de uso aceptable de Llama) y obligaciones de atribucion.
- Contexto: aunque la ventana es de 128K tokens, el uso de contexto completo exige memoria adicional en KV cache, no incluida en los requisitos minimos de la tabla.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M pueden degradar ligeramente el rendimiento respecto al modelo base; no hay benchmarks publicados de las versiones cuantizadas.
- Produccion: el modelo no es multimodal ni soporta audio/vision; para tareas criticas de razonamiento conviene validar con evaluaciones propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Linaje original: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de iQuants: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M recomendado: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B-Q4_K_M.gguf
