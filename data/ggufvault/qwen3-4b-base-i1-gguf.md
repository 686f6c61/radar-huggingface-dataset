# ggufvault/Qwen3-4B-Base-i1-GGUF

## Resumen

ggufvault/Qwen3-4B-Base-i1-GGUF es un repositorio de cuantizaciones GGUF en formato i1 (basadas en iMatrix) del modelo Qwen/Qwen3-4B-Base, publicado por el usuario ggufvault el 23 de diciembre de 2026. No es un modelo entrenado desde cero: reproduce los pesos del base Qwen3-4B-Base (4.022.468.096 parametros, arquitectura Qwen3ForCausalLM) en versiones cuantizadas de baja precision (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp para su ejecucion local.

El problema que resuelve es el despliegue de un modelo de 4.000 millones de parametros con ventana de contexto de 32.768 tokens en hardware modesto. Las cuantizaciones no lineales IQ* reducen la huella en disco y VRAM frente a los K-quants clasicos, y el perfil de proteccion de tensores (Q8_0 en embeddings y tensores de salida) busca limitar la degradacion de calidad, un detalle relevante cuando el modelo se usa como base para fine-tuning o para generacion larga.

Su relevancia practica reside en la compatibilidad inmediata con el ecosistema de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ademas de transformers. El repositorio incluye la plantilla de chat ChatML de Qwen (con soporte de etiquetas think y de tool calling) embebida en los metadatos del GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1 con iMatrix); proteccion de tensores con Q8_0 en embeddings y salida |
| Idiomas soportados | no disponible en la informacion del repositorio (heredados del base Qwen/Qwen3-4B-Base, no declarados explicitamente) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 7,0 GB; multiples ficheros de cuantizacion) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3ForCausalLM, un transformer causal decoder-only denso de 4,02B parametros, con ventana maxima de 32.768 tokens. Este repositorio no ha realizado entrenamiento: aplica cuantizacion post-entrenamiento con llama.cpp sobre los pesos de Qwen/Qwen3-4B-Base. El proceso usa calibracion con un corpus hibrido denominado GGUFVault v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, lo que introduce mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico y codigo.

La edicion i1 se caracteriza por matrices de importancia (iMatrix) que guian la asignacion de bits por tensor, mas un perfil de proteccion ("sota_protect", corpus de referencia bartowski_v6) que mantiene los tensores de embedding y de salida en Q8_0. No se documentan datos de preentrenamiento ni de alineacion (RLHF/DPO) propios de este repositorio: proceden, si existen, del modelo base original y no se detallan en la informacion disponible. El GGUF embebe la plantilla Jinja2 de chat de Qwen (ChatML), lista para `--jinja` en llama.cpp.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 32.768 tokens.
- Conversacion multi-turno mediante plantilla ChatML (`<|im_start|>` / `<|im_end|>`), apta para system prompts.
- Soporte de tool calling / function calling segun la plantilla incluida, con llamadas serializadas en etiquetas `tool_call` y respuestas en etiquetas `tool_response`, orientado a flujos multi-paso.
- Modo de razonamiento en la plantilla: el chat template maneja `reasoning_content` y etiquetas think, por lo que puede separar razonamiento interno de la respuesta final.
- Generacion de codigo y resolucion de problemas matematicos, favorecidos por la composicion del corpus de calibracion (gsm8k y Alpaca Python).
- Capacidad multilingue: no declarada en el repositorio; depende de las capacidades del base Qwen3-4B-Base, no documentadas aqui.
- Inferencia local en CPU y GPU via llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y carga mediante transformers.

## Casos de uso

- Asistente de desarrollo en estacion de trabajo: con IQ4_NL o IQ4_XS cabe en GPU de consumo de 8-12 GB; se integra en LM Studio o Ollama como autocompletado y generacion de codigo con hasta 32.768 tokens de contexto para ficheros completos.
- Atencion al cliente automatizada en local: la plantilla ChatML y el soporte de tool calling permiten orquestar consultas a APIs internas (pedidos, estado de cuentas) sin enviar datos a terceros, con contexto largo para historicos de conversacion.
- Agente de automatizacion con llamadas a herramientas: la plantilla contempla multi-step tool calling con `tool_response`, adecuada para pipelines que encadenan varias funciones (busqueda, calculo, escritura de ficheros).
- Razonamiento matematico y analisis de datos en scripts: clasificar y resolver problemas intermedios con modo de razonamiento; util en notebooks y entornos sin conexion a servicios en la nube.
- Base para fine-tuning o adaptaciones ligeras: al partir de un modelo base (no instruct) con cuantizaciones i1, resulta util para evaluar degradacion de calidad antes de un QLoRA sobre los pesos originales.
- Despliegue en servidores sin GPU: las variantes IQ3_M e IQ4_XS permiten ejecutar inferencia en CPU con llama.cpp para tareas de clasificacion, extraccion de entidades y generacion de texto de baja concurrencia.
- Prototipado en entornos de investigacion con presupuesto limitado: la licencia Apache 2.0 y la disponibilidad en GGUF facilitan experimentos reproducibles en una sola GPU T4, RTX 3060 o similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio describe el corpus de calibracion (bartowski_v6), pero no aporta cifras de perplejidad ni de evaluaciones sobre MMLU, HumanEval o GSM8K para las cuantizaciones IQ4_NL, IQ4_XS o IQ3_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,0 GB para IQ4_NL e IQ4_XS (4,02B parametros a ~4-4,5 bits mas embeddings Q8_0 y overhead de cache KV) y aproximadamente 2,0-2,5 GB para IQ3_M; la cache KV para 32.768 tokens anade entre 1 y 2 GB segun precision.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para IQ4_NL/IQ4_XS; NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090 (holgadisima), A10G y, para servidor, L4, A100 u H100 si se requiere mucho throughput o batching.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4-6 GB o mas (GTX 1660, RTX 3050, RTX 3060, RTX 4060), y en Apple Silicon con 8-16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y transformers para carga del GGUF; no se documenta vLLM ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponible; dependen de cuantizacion, hardware y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Base-i1-GGUF (este) | 4,02B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Hub de Hugging Face, 1698 descargas |
| ggufvault/Qwen3-4B-Base-GGUF | 4,02B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hub de Hugging Face |
| Qwen/Qwen3-4B-Base | 4,02B | 32.768 | Apache 2.0 | safetensors | Hub de Hugging Face |

Los tres son variantes del mismo modelo base; la diferencia es el metodo y el nivel de cuantizacion (IQ* con iMatrix frente a K-quants clasicos, y pesos sin cuantizar originales). No se dispone de comparativa de rendimiento frente a modelos de otras familias de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no de instrucciones: sin fine-tuning instruccional puede no seguir instrucciones complejas de forma fiable, aunque el repositorio lo etiqueta como "conversational" y usa plantilla ChatML.
- La cuantizacion IQ3_M e IQ4_XS introduce degradacion frente a los pesos originales; para tareas sensitivas conviene usar IQ4_NL o los K-quants de ggufvault/Qwen3-4B-Base-GGUF.
- Riesgo de alucinacion inherente a modelos de 4B parametros, especialmente en contexto largo con informacion densa.
- Los idiomas soportados no se declaran en el repositorio; la cobertura multilingue depende del base y debe verificarse antes de uso en produccion.
- No se han publicado evaluaciones numericas de calidad de las cuantizaciones en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar si el modelo base Qwen3-4B-Base anade terminos propios no reflejados en los metadatos de este repo.
- La plantilla de chat incluye etiquetas think y de tool calling; un parseo incorrecto de `tool_call` o de las etiquetas think puede romper flujos agente en produccion.
- El repositorio fue creado el 23 de diciembre de 2026 con 0 likes y una actualizacion el 24 de diciembre de 2026; es un proyecto reciente y poco auditable por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base Qwen/Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/Qwen3-4B-Base-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski calibration_datav5.txt: https://huggingface.co/datasets/bartowski/calibration_datav5 (referencia citada en la model card)
- Datasets de calibracion mencionados: https://huggingface.co/datasets/teknium/OpenHermes-2.5 , https://huggingface.co/datasets/openai/gsm8k , https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
