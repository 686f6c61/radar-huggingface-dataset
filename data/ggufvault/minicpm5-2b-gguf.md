# ggufvault/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-2B, desarrollado originalmente por OpenBMB. Se trata de un modelo de lenguaje de 2.516.756.480 parametros (aproximadamente 2,52B) con arquitectura LlamaForCausalLM y una ventana de contexto de 131.072 tokens, disenado para despliegue en dispositivo (on-device) y entornos de borde (edge AI). Esta version concreta ha sido cuantizada por ggufvault mediante llama.cpp en los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite ejecutarlo en CPU, GPU de consumo y runtimes como Ollama, LM Studio, Jan o Open WebUI.

El modelo resuelve el problema de disponer de un LLM conversacional con soporte de tool calling y contexto largo (128K) en hardware modesto. Su relevancia actual radica en la combinacion de tamano reducido (2,5B parametros), licencia Apache 2.0 permisiva y compatibilidad con el ecosistema llama.cpp, lo que facilita su integracion en aplicaciones locales, agentes y flujos de automatizacion sin depender de infraestructura en la nube.

El modelo base fue entrenado sobre datasets de OpenBMB (Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605) y soporta ingles y chino. La model card menciona tecnicas de RL y OPD (on-policy distillation) aplicadas durante el entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 2.516.756.480 (aproximadamente 2,52B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 8,6 GB con multiples archivos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo LlamaForCausalLM con 2,52B parametros y contexto maximo de 131.072 tokens. La plantilla de chat es ChatML (compatible con Qwen y con modo thinking, segun la model card), con tokens de parada `<|im_end|>` y `<|im_start|>`. Incluye una plantilla Jinja2 embebida en el GGUF que soporta definiciones de herramientas en XML (`<tools>`, `<function>`, `<param>`) y llamadas multi-paso.

El entrenamiento del modelo base empleo los datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. La model card del modelo base referencia tecnicas de RL y OPD (on-policy distillation) con graficas de ganancias. La cuantizacion se realizo con llama.cpp usando un corpus de calibracion hibrido `bartowski_v6` (chat multi-turno, tool calling, chain-of-thought matematico y codigo), combinando `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los valores por defecto de muestreo son `temperature=1.0` y `top_p=0.95`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y modo thinking (la model card indica "Thinking-Ready").
- Tool calling / function calling con formato XML embebido en la plantilla Jinja2.
- Razonamiento multi-paso y soporte de agentes (multi-step tool use con `<tool_response>`).
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos.
- Capacidades matematicas y de codigo (datasets UltraData-Math y UltraData-Code en el entrenamiento base).
- Multilingue limitado a ingles y chino.
- Optimizado para despliegue on-device y edge AI con llama.cpp, Ollama y LM Studio.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede gestionar conversaciones multi-turno con 128K tokens de contexto ejecutandose en Ollama o LM Studio sobre CPU o GPU de consumo, sin enviar datos a la nube.
- Agente con tool calling en automatizacion personal: gracias a la plantilla Jinja2 con definiciones XML de herramientas, se puede integrar en flujos que invocan APIs o funciones locales (calendario, busqueda, scripts) mediante llama.cpp.
- Analisis de documentos largos en dispositivo: con 131.072 tokens de ventana, es adecuado para resumir o consultar contratos, informes o codigo extenso en un portatil con cuantizacion Q4_K_M.
- Generacion y asistencia de codigo en IDE local: el entrenamiento con UltraData-Code y la calibracion con instrucciones Python permiten autocompletado y explicacion de codigo en entornos sin conexion.
- Atencion al cliente bilingue (en/zh) en entornos embebidos: el soporte de ingles y chino y el bajo requisito de VRAM lo hacen apto para cajas de borde o kioscos.
- Prototipado rapido de agentes en investigacion: la licencia Apache 2.0 y el formato GGUF facilitan experimentar con RL, prompting y evaluacion de tool calling sin coste de licencia.
- Razonamiento matematico asistido en entornos educativos offline: el modelo base se entreno con UltraData-Math y la calibracion incluyo GSM8K, lo que permite resolver problemas paso a paso localmente.

## Benchmarks y rendimiento

La model card del repo GGUF no publica resultados numericos de benchmarks propios; solo referencia graficas del modelo base (`minicpm5_2b_rl_opd_score_gains.png`) sin cifras textuales. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (2,52B parametros): aproximadamente 2,7 GB en Q8_0, 2,1 GB en Q6_K, 1,8 GB en Q5_K_M y 1,6 GB en Q4_K_M, mas overhead de contexto KV (crece con los 131.072 tokens).
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para contexto corto; A100 o H100 solo si se necesita contexto muy largo o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas para cuantizaciones Q4_K_M/Q5_K_M; en Q8_0 se recomienda 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo tambien declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B-GGUF (este) | 2,52B | 131.072 | Apache 2.0 | GGUF en Hugging Face (llama.cpp, Ollama, LM Studio) |
| Qwen2.5-3B | 3B | 32.768 (128K en variantes) | Apache 2.0 | GGUF y safetensors |
| Llama 3.2 3B | 3,2B | 128.000 | Llama 3.2 Community License | GGUF y safetensors |
| Gemma 2 2B | 2,6B | 8.192 | Gemma Terms of Use | GGUF y safetensors |

Nota: los datos de Qwen2.5-3B, Llama 3.2 3B y Gemma 2 2B se incluyen como referencia de categoria; no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con corpus web (Ultra-FineWeb) es previsible la presencia de sesgos de dominio, aunque no se documentan.
- Riesgo de alucinacion: presente como en cualquier LLM de 2,5B; la cuantizacion Q4_K_M puede incrementar ligeramente la degradacion en tareas de razonamiento.
- Limitaciones de contexto o idioma: solo ingles y chino; no hay soporte declarado de espanol. El contexto de 131.072 tokens requiere memoria KV significativa y puede degradar la calidad en ventanas muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales declaradas.
- Caveats para produccion: la cuantizacion K-Quant introduce perdida de precision frente al modelo base; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa. La model card indica que las variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M) estan en un repositorio separado (`ggufvault/MiniCPM5-2B-i1-GGUF`). El soporte de tool calling depende de que el runtime respete la plantilla Jinja2 embebida (`--jinja` en llama.cpp).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variantes iMatrix: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Grafica de ganancias RL+OPD del modelo base: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/minicpm5_2b_rl_opd_score_gains.png
