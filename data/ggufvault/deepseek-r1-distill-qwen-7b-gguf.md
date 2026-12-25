# ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-7B-GGUF es la version cuantizada en formato GGUF del modelo DeepSeek-R1-Distill-Qwen-7B, un modelo de lenguaje de 7.615.616.512 parametros (~7,62B) desarrollado originalmente por DeepSeek y destilado a partir de DeepSeek-R1 sobre la base de la arquitectura Qwen2 (Qwen2ForCausalLM). Esta publicacion corre a cargo del usuario ggufvault, que ofrece los pesos en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un modelo de razonamiento (chain-of-thought) de 7,62B en hardware de consumo sin necesidad de GPU dedicada, manteniendo una ventana de contexto de 131.072 tokens y una plantilla de chat ChatML compatible con el modo de pensamiento. Su relevancia actual radica en que combina un tamano manejable en cuantizacion de 4 a 8 bits con capacidades de razonamiento matematico y de codigo heredadas de la destilacion de DeepSeek-R1, todo bajo licencia MIT.

El repositorio ocupa 25,5 GB e incluye varias cuantizaciones del mismo modelo base; las variantes con cuantizacion ponderada iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) se distribuyen en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, familia Qwen2) |
| Parametros totales | 7.615.616.512 (~7,62B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas via llama.cpp) |
| Idiomas soportados | No disponible (la informacion de la model card no detalla idiomas; el modelo base es de origen chino-ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es Qwen2ForCausalLM, un transformer decoder-only denso de 7,62B parametros con ventana de contexto de hasta 131.072 tokens. Se trata de una destilacion de DeepSeek-R1 sobre Qwen2-7B: el modelo base original de DeepSeek fue entrenado para razonar en cadena (chain-of-thought) y posteriormente destilado en esta variante de 7B, lo que le permite generar trazas de razonamiento antes de la respuesta final. La plantilla de chat es ChatML (heredada de DeepSeek-R1-Distill-Qwen-7B), de 2.090 caracteres y compatible con el parametro --jinja, y esta preparada para el modo de pensamiento con etiquetas think en la salida.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp y un corpus de calibracion propio denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Esa mezcla estratifica multi-turno de chat, function/tool calling, razonamiento matematico con chain-of-thought y fragmentos de codigo. Los valores de muestreo por defecto del `generation_config.json` son temperature=0.6 y top_p=0.95. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO en el modelo base mas alla de la destilacion de DeepSeek-R1.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento en cadena de pensamiento (etiquetas think) antes de dar la respuesta final, heredado de la destilacion de DeepSeek-R1.
- Razonamiento matematico complejo, incluyendo problemas competitivos y aritmetica de varios pasos (referencia del modelo base: MATH-500 pass@1 97,3 en DeepSeek R1 completo; en la destilacion de 7B el modelo base publica sus propias cifras).
- Generacion de codigo y resolucion de problemas de programacion (referencia del modelo base: LiveCodeBench y Codeforces del modelo R1 completo).
- Soporte de tool calling / function calling, cubierto explicitamente en el corpus de calibracion (OpenHermes-2.5).
- Capacidades multilingues, incluido chino e ingles (el modelo base reporta resultados en C-Eval, CLUEWSC y C-SimpleQA), aunque la model card de esta cuantizacion no detalla la lista de idiomas.
- Modo de pensamiento activado mediante etiquetas think, con la plantilla de chat preparada para ello.

## Casos de uso

- Asistencia matematica local: ejecutar el modelo en un portatil con GPU de consumo (RTX 4060/Laptop) mediante Q4_K_M para resolver problemas de algebra, calculo o probabilidad con trazas de razonamiento visibles, aprovechando la destilacion de DeepSeek-R1 y sin enviar datos a la nube.
- Generacion y revision de codigo en el IDE: integracion via llamafile/llama.cpp en extensiones tipo Continue o Jan, aprovechando el soporte de ChatML y el corpus de calibracion orientado a codigo y tool calling, para autocompletar, explicar o refactorizar funciones en maquinas sin GPU dedicada o con GPU modesta.
- Agente de razonamiento multi-paso en pipelines locales: con la ventana de 131.072 tokens, el modelo puede mantener el contexto de un flujo agentico (herramientas, documentos intermedios, resultados) en entornos de prototipado y pruebas sin depender de APIs externas.
- Chat de atencion al cliente autoalojado: despliegue con Ollama detras de una API OpenAI-compatible y contexto largo para mantener conversaciones multi-turno con historial extenso de tickets o documentacion de producto.
- Educacion y tutoria: generar explicaciones paso a paso con razonamiento visible para estudiantes (la salida con etiquetas think se puede mostrar o filtrar segun audiencia) en un entorno sin conexion, util en centros educativos con politicas de privacidad estrictas.
- Analisis de codigo y documentacion tecnica en local: resumir, explicar o buscar incoherencias en repositorios o manuales largos gracias a la ventana de 128K tokens y a la cuantizacion Q8_0 para maxima fidelidad numerica.
- Prototipado de function calling y agentes: el corpus de calibracion incluye ejemplos de tool calling, lo cual facilita que el modelo mantenga formato JSON/estructurado en llamadas a herramientas dentro de frameworks como LangChain o LlamaIndex en fase de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye Q8_0, Q6_K, Q5_K_M y Q4_K_M para medir la degradacion de calidad frente al tamano del archivo en cargas de trabajo reales (matematicas, codigo, chat).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de esta cuantizacion GGUF en la informacion disponible. La model card copia las cifras del modelo base DeepSeek-R1 (completo, 671B) y la referencia a DeepSeek-R1-Distill-Qwen-7B, que son cifras pre-cuantizacion y no del 7B destilado.

Referencia de los modelos comparados en la model card (extracto relevante, incluye el modelo R1 completo, no el 7B destilado):

| Benchmark (metrica) | GPT-4o 0513 | OpenAI o1-mini | OpenAI o1-1217 | DeepSeek R1 (671B MoE) |
|---|---|---|---|---|
| MMLU (Pass@1) | 87,2 | 85,2 | 91,8 | 90,8 |
| MMLU-Pro (EM) | 72,6 | 80,3 | no disponible | 84,0 |
| GPQA-Diamond (Pass@1) | 49,9 | 60,0 | 75,7 | 71,5 |
| LiveCodeBench (Pass@1-COT) | 34,2 | 53,8 | 63,4 | 65,9 |
| Codeforces (Percentil) | 23,6 | 93,4 | 96,6 | 96,3 |
| AIME 2024 (Pass@1) | 9,3 | 63,6 | 79,2 | 79,8 |
| MATH-500 (Pass@1) | 74,6 | 90,0 | 96,4 | 97,3 |
| IF-Eval (Prompt Strict) | 84,3 | 84,8 | no disponible | 83,3 |
| AlpacaEval 2.0 (LC-winrate) | 51,1 | 57,8 | no disponible | 87,6 |

Modelos de razonamiento comparados en la model card del modelo base (distill de DeepSeek-R1 sobre Qwen-7B):

| Modelo | AIME 2024 pass@1 | AIME 2024 cons@64 | MATH-500 pass@1 | GPQA Diamond pass@1 | LiveCodeBench pass@1 | Codeforces rating |
|---|---|---|---|---|---|---|
| GPT-4o-0513 | 9,3 | 13,4 | 74,6 | 49,9 | 32,9 | no disponible |

Nota: la informacion proporcionada corta la tabla en este punto; no se dispone de las filas correspondientes a DeepSeek-R1-Distill-Qwen-7B en la model card de esta cuantizacion, ni de benchmarks propios de las cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia (7,62B parametros, sin contar KV cache):
  - Q8_0: aproximadamente 8,1 GB de pesos; en torno a 9-10 GB con contexto moderado (4K-8K tokens).
  - Q6_K: aproximadamente 6,3 GB de pesos; ~7-8 GB con contexto moderado.
  - Q5_K_M: aproximadamente 5,4 GB de pesos; ~6-7 GB con contexto moderado.
  - Q4_K_M: aproximadamente 4,7 GB de pesos; ~5-6 GB con contexto moderado.
  - Con contextos largos (32K-128K) la KV cache anade varios GB adicionales proporcionalmente a la longitud; el requisito practico crece con el contexto activo.
- GPU recomendadas: H100/A100 (sobradas, utiles para contexto de 128K con batching), RTX 4090 (24 GB, comodidad para Q8_0 con contexto largo), RTX 4080/4070 Ti (16 GB, Q8_0/Q6_K con contexto moderado).
- Cabe en consumer GPU: si. RTX 4090 (24 GB) soporta cualquier cuantizacion con contexto amplio; RTX 4060 Ti 16 GB y RTX 3080 12 GB soportan Q8_0 con contexto moderado; RTX 4060 8 GB y GTX 1660/RTX 3060 12 GB ejecutan Q4_K_M y Q5_K_M con contexto reducido. En CPU con RAM >= 8-10 GB (Q4_K_M/Q5_K_M) es viable a velocidad baja.
- Opciones de despliegue: llama.cpp (libreria de referencia con la que se generaron los GGUF), Ollama (etiquetas `ollama`, `lmstudio`, `conversational` presentes en la model card), LM Studio, Jan, Open WebUI; la model card menciona `endpoints_compatible` y el pipeline `text-generation` de transformers, aunque el uso principal es GGUF via llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia general no verificada, un 7B Q4_K_M suele ir en decenas de tokens/s en una RTX 4090 y en unidades a decenas en GPU de gama media, pero esta cifra no procede de la fuente.

## Comparativa con modelos similares

| Aspecto | DeepSeek-R1-Distill-Qwen-7B GGUF (esta ficha) | DeepSeek-R1-Distill-Qwen-7B original | DeepSeek-R1-Distill-Qwen-1.5B GGUF |
|---|---|---|---|
| Parametros | ~7,62B | ~7,62B | no disponible en la fuente |
| Contexto | 131.072 tokens | 131.072 tokens | 131.072 tokens (segun model card de la familia) |
| Formato | GGUF (Q8_0 / Q6_K / Q5_K_M / Q4_K_M) | Safetensors (transformers) | GGUF |
| Licencia | MIT | MIT | MIT |
| Uso local sin GPU dedicada | Si (llama.cpp/Ollama/LM Studio) | No practico sin conversión | Si, y mas ligero |
| Benchmarks propios de la cuantizacion | no disponible | Cifras publicadas en la model card del modelo base | no disponible |

Alternativas de categoria 7B de razonamiento (no detalladas en la informacion proporcionada): no disponible. La model card solo referencia el modelo base y la familia DeepSeek-R1 en general, sin comparativas con otros modelos de 7B.

## Limitaciones y advertencias

- La cuantizacion GGUF K-Quant introduce una degradacion de calidad respecto a los pesos en bf16/fp16; los benchmarks del modelo base no son directamente extrapolables a las versiones Q4_K_M o Q5_K_M. No se han publicado evaluaciones de esta cuantizacion.
- Riesgo de alucinacion: como todo modelo de razonamiento destilado, puede producir cadenas de pensamiento plausibles pero incorrectas, especialmente en matematicas de varios pasos, derecho, medicina o afirmaciones facturadas sin fuente.
- El modo de pensamiento genera trazas extensas (etiquetas think) que consumen tokens de contexto y latencia; en produccion conviene decidir si se filtran o se muestran al usuario final.
- La model card no detalla la lista de idiomas soportados; el soporte multilingue se infiere del modelo base (chino e ingles) y no hay garantia de calidad en otros idiomas, incluido el castellano especificamente.
- El contexto de 131.072 tokens es nominal; el rendimiento en contextos muy largos puede degradarse en funcion de la cuantizacion y del tamano de la KV cache, y la memoria necesaria crece de forma notable.
- La licencia es MIT, lo que permite uso comercial sin restricciones por parte del autor de la cuantizacion, pero la model card no incluye un descargo de responsabilidad sobre el uso de la cuantizacion; conviene verificar la licencia del modelo base (MIT) y del conjunto de datos de calibracion (bartowski/OpenHermes/gsm8k/python_code_instructions), que ya tienen sus propias condiciones.
- El repositorio tiene 25,5 GB porque incluye cuatro cuantizaciones; al descargar conviene seleccionar solo el archivo deseado para no consumir disco.
- La fecha de creacion (2026-12-21) y el bajo numero de descargas (2.256) y likes (0) apuntan a un lanzamiento reciente y poco validado por la comunidad.
- La plantilla de chat ChatML debe usarse con `--jinja` para el modo de pensamiento; un uso incorrecto de la plantilla degrada la calidad de las respuestas.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de cuantizaciones iMatrix (IQ): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de instrucciones de Python usado en calibracion: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
