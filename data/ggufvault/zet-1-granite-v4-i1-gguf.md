# ggufvault/zet-1-granite-v4-i1-GGUF

## Resumen

zet-1-granite-v4-i1-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo dryson/zet-1-granite-v4, una variante derivada del linaje IBM Granite 4.2 3B. Lo publica el usuario ggufvault el 21 de diciembre de 2026 y ofrece cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp y calibradas con iMatrix, pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 3.659.737.600 parámetros (3,66 B), arquitectura GraniteForCausalLM y una ventana de contexto de 131.072 tokens (128K). Su orientación declarada por los tags es conversacional con especial atención a revisión de código y corrección de errores (code-review, bugfix), con plantilla de chat ChatML compatible con modo de razonamiento y con tool calling.

Es relevante ahora porque demuestra que un modelo de ~3,7 B con 128K de contexto puede distribuirse en cuantizaciones de 2-4 bits con protección de tensores de salida y de embeddings a Q8_0, lo que permite ejecutarlo en GPUs de consumo y en CPU con llama.cpp manteniendo un perfil de calidad razonable para asistentes de código y chat local. La licencia Apache 2.0 facilita su uso comercial y su integración en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (decoder-only transformer) |
| Parametros totales | 3.659.737.600 (3,66 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF / iMatrix); los K-quants estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repositorio base se publica tambien como safetensors via transformers |

## Arquitectura y entrenamiento

La arquitectura es GraniteForCausalLM, un transformer decoder-only de la familia IBM Granite, con 3,66 B de parametros y una ventana maxima de 131.072 tokens. El autor de la cuantizacion no detalla en la model card la composicion exacta del conjunto de entrenamiento del modelo base mas alla del linaje ibm-granite/granite-4.2-3b y de la indicacion de que es un modelo fusionado (merged-model). Tampoco se documentan fases de RLHF, DPO u otras tecnicas de alineacion en la informacion proporcionada.

La contribucion tecnica del repositorio es el proceso de cuantizacion: se aplica iMatrix con una mezcla de calibracion denominada bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool, codigo y cadena de pensamiento), compuesta por el archivo calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Ademas se protegen los tensores de salida y de embeddings en Q8_0 (perfil sota_protect), tactic que reduce el deterioro de calidad típico en cuantizaciones de 3-4 bits. La plantilla de chat ChatML con soporte de razonamiento y tool calling viene heredada del modelo base.

## Capacidades

- Generacion de texto conversacional multturno con contexto de hasta 131.072 tokens.
- Razonamiento con modo de pensamiento (plantilla ChatML "thinking-ready"), con control de esfuerzo via "reasoning_effort" y trazas historicas truncables.
- Soporte de tool calling y function calling en formato JSON (bloque tool_call con nombre y argumentos).
- Capacidad de agentes y razonamiento multi-paso, al menos en cuanto a formato de plantilla: el modelo puede encadenar llamadas a herramientas y observar resultados.
- Enfoque declarado en revisión de código y corrección de errores (code-review, bugfix), reforzado por el dataset de calibracion con instrucciones de código Python.
- Generacion de codigo general y matematicas, apoyada por la inclusion de gsm8k en la mezcla de calibracion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Asistente de revision de codigo en pull requests: integrar el GGUF en un slack bot o en un pipeline de CI que reciba diffs y genere comentarios de revisión, aprovechando la ventana de 128K para incluir varios archivos de contexto.
- Autocompletado y corrección de errores en local: usar Ollama o LM Studio para ejecutar IQ4_XS/IQ4_NL en un portatil con GPU discreta de 8 GB y corregir errores de código sin enviar código a la nube.
- Chat conversacional local con privacidad: despliegue con Open WebUI para equipos que no pueden exfiltrar datos y necesitan conversaciones de varias vueltas largas gracias al contexto de 128K.
- Agente que consulta herramientas: utilizar la plantilla ChatML con bloque de tools para exponer APIs internas (búsqueda, ticketing, base de datos) y ejecutar llamadas encadenadas con el formato tool_call.
- Razonamiento paso a paso con control de esfuerzo: desplegar con "reasoning_effort" bajo para consultas rapidas y con esfuerzo alto en tareas de depuración compleja, ajustando el coste de tokens generados.
- Generación de documentación técnica a partir de fragmentos largos: usar la ventana extendida para resumir varios archivos y producir changelogs o documentación de APIs.
- Tutor de ejercicios de programación y matemáticas: el modelo ha sido calibrado con datos de gsm8k y código Python, lo que lo hace adecuado para entornos educativos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para IQ3_M aproximadamente 1,7-2,0 GB de pesos (mas KV cache y overhead de llama.cpp); para IQ4_XS en torno a 2,1-2,4 GB; para IQ4_NL alrededor de 2,2-2,5 GB. Con 128K de contexto el KV cache anade varios GB adicionales, por lo que debe dimensionarse según la ventana efectiva usada.
- GPU recomendadas: placas de consumo con 8 GB o mas (RTX 3060 8GB, RTX 4060 Ti, RTX 4070/4090) son suficientes para cuantizaciones IQ4 y contextos moderados; A100, H100 y L40S permiten ventanas completas de 128K con throughput alto.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de 4-6 GB con IQ3_M y contexto reducido, y en GPUs de 8-12 GB con IQ4_XS/IQ4_NL y contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados por el autor), y compatibilidad con el formato GGUF; vLLM y TGI no se documentan en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibles | Notas |
|---|---|---|---|---|---|
| zet-1-granite-v4-i1-GGUF | 3,66 B | 131.072 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizado iMatrix; enriquecido con tool calling y code-review |
| dryson/zet-1-granite-v4 | 3,66 B | 131.072 segun la card | no disponible (hereda apache-2.0 del linaje) | safetensors, transformers | Modelo base fusionado |
| ibm-granite/granite-4.2-3b | ~3 B (no confirmado) | no disponible | apache-2.0 | safetensors | Modelo upstream de IBM |
| ggufvault/zet-1-granite-v4-GGUF | 3,66 B | 131.072 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante estándar K-quants del mismo autor |

No hay datos de benchmarks publicados para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de seguridad en la informacion disponible.
- Riesgo de alucinación propio de modelos de 3-4 B: al ser un modelo pequeño, la fiabilidad en tareas de razonamiento largo es menor que en modelos de mayor tamaño.
- Las cuantizaciones de 3-4 bits (especialmente IQ3_M) introducen pérdida de calidad medible frente a FP16; conviene validar tareas críticas con IQ4_XS o con la versión K-quant Q6_K/Q8_0 del repositorio separat.
- La ventana nominal de 128K depende del runtime: con llama.cpp el KV cache puede consumir mucha VRAM y obligar a reducir el contexto efectivo.
- Idiomas soportados no declarados: aunque el modelo base es probablemente multilingüe, no hay garantía explícita.
- Restricciones de licencia: licencia Apache 2.0, permite uso comercial con atribución y sin copyleft; el repositorio de cuantización hereda esta licencia, pero el modelo base fusionado conviene verificar su procedencia antes de producción.
- Modelo fusionado: la fusión de pesos puede introducir comportamientos inesperados no evaluados.
- La model card no proporciona datos de benchmarks ni de evaluación, por lo que la calidad debe validarse empíricamente antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/zet-1-granite-v4-i1-GGUF
- Repositorio con K-quants estándar: https://huggingface.co/ggufvault/zet-1-granite-v4-GGUF
- Modelo base dryson: https://huggingface.co/dryson/zet-1-granite-v4
- Linaje IBM Granite 4.2 3B: https://huggingface.co/ibm-granite/granite-4.2-3b
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
