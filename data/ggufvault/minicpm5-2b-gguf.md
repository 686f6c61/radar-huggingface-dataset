# ggufvault/MiniCPM5-2B-GGUF

## Resumen
MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-2B, desarrollado originalmente por OpenBMB y convertido a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) por ggufvault mediante llama.cpp. Se trata de un modelo de lenguaje de 2,52 mil millones de parametros con arquitectura LlamaForCausalLM y una ventana de contexto de 131.072 tokens, pensado para despliegue local en dispositivos de borde y hardware de consumo.

El modelo aborda el problema de ejecutar inferencia de un LLM con contexto largo y capacidades de tool calling en entornos sin GPU de datacenter, ofreciendo pesos cuantizados listos para Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia actual radica en la combinacion de un tamano reducido (2,52B), contexto de 128K y plantilla ChatML compatible con modo de razonamiento (etiquetas think) y function calling.

El repositorio tiene 8,6 GB de tamano total, 1.223 descargas y licencia Apache 2.0, lo que facilita su adopcion comercial y su integracion en pipelines de IA local. Los pesos completos del modelo base suman 2.516.756.480 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 2,52B (2.516.756.480 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix en repo separado i1-GGUF |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 5.434 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=1.0, top_p=0.95 |
| Tamano del repo | 8,6 GB |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only de tipo LlamaForCausalLM con 2,52B de parametros, sin mezcla de expertos. La ventana de contexto alcanza los 131.072 tokens, lo que habilita tareas de contexto largo como resumen de documentos extensos o conversaciones multi-turno prolongadas. La plantilla de chat es ChatML heredada de openbmb/MiniCPM5-2B, con soporte para tool calling mediante bloques XML `<tools>` y `<function>` y con compatibilidad con modo de razonamiento (etiquetas think).

Los datasets de entrenamiento declarados en la model card del modelo base son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605, lo que indica una mezcla de web general, matematicas, codigo y datos de ajuste supervisado. La model card del repositorio cuantizado menciona ganancias de RL + OPD (on-policy distillation) en el modelo base, aunque no se detallan hiperparametros ni numero total de tokens de entrenamiento, por lo que esos datos quedan como no disponibles.

La cuantizacion se realizo con llama.cpp en modalidad K-Quant estatico y un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientado a chat multiturno, tool calling, razonamiento matematico y codigo.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento de cadena de pensamiento (modo thinking, con etiquetas think en la plantilla).
- Tool calling y function calling estructurado en XML dentro de bloques `<tools>` y `<function>`.
- Razonamiento multi-paso con historial de herramientas (`<tool_response>`).
- Capacidades de matematicas y codigo, reflejadas en los datasets UltraData-Math y UltraData-Code y en la calibracion con gsm8k y codigo Python.
- Procesamiento de contexto largo de hasta 131.072 tokens.
- Compatibilidad con modo Jinja (`--jinja`) para plantillas dinamicas en llama.cpp.
- Sin capacidades declaradas de vision ni audio.

## Casos de uso
- Asistente conversacional local en portatil o mini-PC: con Q4_K_M el modelo ronda los 2,5-3 GB en disco, lo que permite ejecutar chat multiturno en CPU o en una GPU integrada mediante llama.cpp u Ollama.
- Atencion al cliente automatizada en el borde: la ventana de 131.072 tokens permite mantener historiales largos de conversacion y, combinada con tool calling, consultar bases de conocimiento o sistemas de tickets sin salir del dispositivo.
- Agente de automatizacion con function calling: la plantilla ChatML con bloques `<tools>` y `<function>` posibilita orquestar llamadas a APIs locales o servicios externos en flujos multi-paso.
- Generacion y revision de codigo en IDE local: la calibracion con instrucciones de codigo Python y el entrenamiento en UltraData-Code lo hacen adecuado para autocompletado y asistencia de programacion en entornos sin conexion.
- Resolucion de problemas matematicos de nivel escolar: el modelo se entrena sobre gsm8k y UltraData-Math, por lo que es util en aplicaciones educativas con modo thinking para mostrar el razonamiento intermedio.
- Resumen y analisis de documentos largos: el contexto de 128K permite procesar contratos, informes o transcripciones extensas en una sola pasada en hardware modesto.
- Despliegue en LM Studio, Jan u Open WebUI para prototipado rapido: los GGUF estan listos para cargar en estas interfaces sin conversion adicional.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card referencia una grafica de ganancias RL + OPD del modelo base (minicpm5_2b_rl_opd_score_gains.png) en el repositorio OpenBMB/MiniCPM, pero no se incluyen cifras concretas de MMLU, HumanEval o GSM8K en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,5 GB en Q4_K_M, 2 GB en Q5_K_M, 2,5 GB en Q6_K y 3 GB en Q8_0 (sin contar la cache KV, que crece con la longitud de contexto).
- En consumer GPU cabe holgadamente en tarjetas de 4 GB o mas (RTX 3050, RTX 4060, RTX 4090), y en GPUs integradas o Apple Silicon con memoria unificada a partir de 8 GB.
- GPU recomendadas: RTX 3060 o superior para inferencia comoda; A100/H100 no son necesarias dado el tamano, aunque pueden usarse para maximizar throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- La cuantizacion Q4_K_M es la mas adecuada para ejecucion en CPU o en dispositivos de borde; Q8_0 es la opcion recomendada cuando hay VRAM suficiente para preservar calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF (este) | 2,52B | 131.072 | Apache 2.0 | GGUF | Repo GGUF de ggufvault |
| openbmb/MiniCPM5-2B | 2,52B | 131.072 | Apache 2.0 | Safetensors (base) | HF, modelo original |
| ggufvault/MiniCPM5-2B-i1-GGUF | 2,52B | 131.072 | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | HF, repo hermano |
| Otras alternativas de ~2-3B (p. ej. Qwen2.5-3B) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparativa solo puede establecerse con los datos disponibles en el autor y en el repositorio hermano i1-GGUF; para modelos de otros fabricantes no se ha dispuesto de informacion verificada en las fuentes consultadas.

## Limitaciones y advertencias
- Solo soporta ingles y chino; no declara cobertura de castellano, por lo que el rendimiento en espanol puede ser deficiente y no esta evaluado.
- Riesgo de alucinacion inherente a un modelo de 2,52B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La cuantizacion K-Quant introduce perdida de precision respecto al modelo base en safetensors; la degradacion no se cuantifica en la informacion disponible.
- No hay resultados publicados de benchmarks verificables en la informacion disponible, por lo que la comparacion con otros modelos no puede respaldarse empiricamente aqui.
- El tamano de 2,52B limita la profundidad de razonamiento frente a modelos de 7B o mayores en tareas complejas.
- La licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base openbmb/MiniCPM5-2B antes de produccion.
- Aunque la ventana de contexto es de 131.072 tokens, la calidad en el extremo del rango no esta documentada en la informacion proporcionada.
- El repositorio depende de la compatibilidad del runtime (llama.cpp, Ollama, LM Studio); las variantes iMatrix requieren el soporte i-quant adecuado.
- La model card no detalla sesgos especificos conocidos ni datos de seguridad, por lo que se recomienda evaluacion adicional en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de ganancias RL + OPD del modelo base: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/minicpm5_2b_rl_opd_score_gains.png
- Datasets: https://huggingface.co/datasets/openbmb/Ultra-FineWeb, https://huggingface.co/datasets/openbmb/UltraX-Preview, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3, https://huggingface.co/datasets/openbmb/UltraData-Math, https://huggingface.co/datasets/openbmb/UltraData-Code, https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
