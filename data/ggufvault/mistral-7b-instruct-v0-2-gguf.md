# ggufvault/Mistral-7B-Instruct-v0.2-GGUF

## Resumen

Mistral-7B-Instruct-v0.2-GGUF es la version cuantizada en formato GGUF del modelo Mistral-7B-Instruct-v0.2 de Mistral AI, publicada por el usuario ggufvault. Se trata de un transformer decoder-only de 7.241.732.096 parametros (7,24B) con una ventana de contexto de 32.768 tokens, disenado para generacion de texto conversacional y ajustado mediante instrucciones. La cuantizacion se ha realizado con llama.cpp mediante el metodo de K-Quants estaticos en cuatro variantes: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El interes de esta publicacion radica en que permite ejecutar el modelo en hardware de consumo mediante runtimes como llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter. El repositorio ocupa 23,4 GB e incluye la plantilla de chat de Mistral con soporte para system prompt y tool calling, lista para usar con la opcion --jinja de llama.cpp.

La licencia Apache 2.0 del modelo base facilita el uso comercial, lo que convierte a esta cuantizacion en una opcion practica para despliegues locales de asistentes conversacionales, generacion de codigo y pipelines de agentes con presupuesto de VRAM reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.2, un transformer decoder-only de 7,24B parametros con atencion por ventanas deslizantes y ventana de contexto de 32.768 tokens. La cuantizacion de esta ficha se ha generado con llama.cpp mediante K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M), que reducen el peso en disco y en memoria manteniendo la estructura de la arquitectura original.

El proceso de calibracion emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid), una mezcla estratificada multidominio compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se ejecuto con --chunks 40 y --chunk 512, aproximadamente 20.480 tokens de calibracion. Esta mezcla cubre conversacion multiturno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla de chat Mistral (system prompt, roles user/assistant).
- Razonamiento y matematicas, reforzado en la calibracion con ejemplos de GSM8K y cadena de pensamiento.
- Generacion y edicion de codigo, con ejemplos de instrucciones Python en la calibracion.
- Soporte de tool calling y function calling mediante la plantilla de chat Mistral con secciones AVAILABLE_TOOLS y TOOL_CALLS, compatible con --jinja en llama.cpp.
- Soporte de agentes y razonamiento multi-paso a traves de la ventana de contexto de 32.768 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible (no consta en la informacion proporcionada).
- Vision y audio: no disponibles (modelo exclusivamente de texto).
- Tokens de parada/EOS: [/INST] y </s>.

## Casos de uso

- Asistente conversacional local: el modelo gestiona conversaciones multiturno con system prompt y hasta 32.768 tokens de contexto, adecuado para ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada usando la variante Q4_K_M.
- Generacion de codigo en local: con la variante Q5_K_M o Q6_K se obtiene fidelidad cercana al modelo original para autocompletado, explicacion de codigo y generacion de scripts en entornos de desarrollo sin conexion.
- Agentes con tool calling: la plantilla de chat incluye secciones para herramientas y llamadas a funciones, lo que permite integrar el modelo en pipelines de agentes que consultan APIs o bases de datos.
- Atencion al cliente automatizada: la ventana de 32.768 tokens permite mantener historial largo de conversacion y contexto de producto, con despliegue via Ollama o LM Studio en servidores modestos.
- Procesamiento de documentos largos: resumen, extraccion de entidades y preguntas y respuestas sobre documentos de hasta decenas de miles de tokens, gracias a la ventana extendida de 32K.
- Razonamiento matematico asistido: la calibracion con GSM8K y CoT favorece la resolucion de problemas aritmeticos paso a paso en entornos educativos o de prototipado.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp u Ollama, los datos no salen de la maquina, lo que encaja en sectores con restricciones de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta eval-results y describe el corpus de calibracion, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q8_0: en torno a 7,7-8,5 GB.
  - Q6_K: en torno a 6,0-6,5 GB.
  - Q5_K_M: en torno a 5,1-5,5 GB.
  - Q4_K_M: en torno a 4,4-4,8 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual con Q8_0 o Q6_K.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; 12 GB o mas para Q6_K; 16 GB o mas para Q8_0. Tambien es viable en CPU con llama.cpp, aunque con menor throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI mediante llama.cpp server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.2-GGUF (esta ficha) | 7,24B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion K-Quants con calibracion bartowski_v6 |
| mistralai/Mistral-7B-Instruct-v0.2 (base) | 7,24B | 32.768 | Apache 2.0 | safetensors/PyTorch | Modelo original sin cuantizar; requiere mas VRAM |
| Mistral-7B-Instruct-v0.2-i1-GGUF (ggufvault) | 7,24B | 32.768 | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Variantes iQuant ponderadas del mismo autor |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 | Apache 2.0 | safetensors/GGUF | Version posterior con vocabulario ampliado y tool calling nativo; no disponible en la informacion proporcionada para comparar cifras |

No se dispone de datos de benchmarks para comparar el rendimiento numerico frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 7B; conviene validar salidas en aplicaciones criticas.
- Limitaciones de contexto o idioma: el contexto maximo es de 32.768 tokens; no se especifican idiomas soportados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; revisar los terminos del modelo base mistralai/Mistral-7B-Instruct-v0.2.
- La cuantizacion introduce perdida de precision frente al modelo original, mas acusada en Q4_K_M que en Q8_0; para tareas sensibles a la precision conviene usar Q6_K o Q8_0.
- El repositorio tiene 23,4 GB, por lo que la descarga completa requiere espacio en disco considerable; se pueden descargar solo los ficheros de la cuantizacion deseada.
- El modelo es exclusivamente de texto: no soporta vision ni audio.
- La plantilla de chat requiere usar --jinja en llama.cpp para aprovechar el soporte completo de system prompt y tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Variantes iMatrix del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
