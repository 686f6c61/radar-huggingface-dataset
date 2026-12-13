# ggufvault/Prism-4B-Torchlight-1213-GGUF

## Resumen

Prism-4B-Torchlight-1213-GGUF es la version cuantizada en formato GGUF del modelo saurabh4269/Prism-4B-Torchlight-1213, un ajuste fino de Qwen/Qwen3-4B-Instruct-2507. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, generando cuatro variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El objetivo es ofrecer un modelo de 4.022 millones de parametros con una ventana de contexto de 262.144 tokens ejecutable en hardware de consumo.

El modelo base pertenece a la familia Qwen3 (arquitectura Qwen3ForCausalLM) y esta orientado a generacion de texto conversacional, extraccion de informacion y salida estructurada en JSON, segun las etiquetas del repositorio. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El repositorio ocupa 20,2 GB en total, aunque cada archivo individual es mucho mas pequeno (el Q4_K_M pesa 2,59 GB).

La relevancia de esta ficha reside en que combina un contexto muy largo (256K tokens) con un tamano reducido y cuantizaciones que caben en GPUs de gama media e incluso en equipos con poca VRAM. No obstante, la informacion publicada por el autor es escasa: no se detallan datos de entrenamiento, benchmarks ni composicion del dataset, por lo que muchos apartados de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible (hereda el soporte multilingue de Qwen3, sin confirmar por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3, concretamente la clase Qwen3ForCausalLM, con 4.022 millones de parametros. El modelo base es Qwen/Qwen3-4B-Instruct-2507, sobre el que saurabh4269 ha aplicado un ajuste fino (fine-tuning) cuyo dataset, numero de tokens y metodologia (SFT, RLHF o DPO) no se documentan en la informacion disponible. Tampoco se especifica si se empleo decodificacion especulativa, atencion lineal u otras optimizaciones propias de Qwen3.

La contribucion de este repositorio es exclusivamente la cuantizacion: ggufvault ha convertido los pesos originales a GGUF mediante llama.cpp con cuantizaciones estaticas K-Quant. No hay innovacion arquitectonica anadida respecto al modelo base. El formato de prompt es ChatML (con tokens im_start e im_end), e incluye una plantilla especifica para tool calling con bloques de herramientas y tool_call en JSON.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Extraccion de informacion y salida estructurada en JSON (etiquetas json e information-extraction del repositorio).
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque de herramientas y tool_call en JSON.
- Razonamiento multi-paso y uso como agente, heredado de la linea Qwen3-Instruct.
- Capacidades multilingues: no confirmadas explicitamente por el autor, aunque Qwen3-Instruct soporta varios idiomas.
- Contexto largo de hasta 262.144 tokens para documentos extensos o conversaciones prolongadas.
- Sin capacidades de vision ni audio documentadas.

## Casos de uso

- Extraccion de informacion estructurada: el modelo puede recibir documentos largos (hasta 256K tokens) y devolver JSON con campos definidos, aprovechando su orientacion a information-extraction y su plantilla de salida estructurada.
- Atencion al cliente automatizada: con 256K tokens de contexto puede mantener conversaciones multi-turno extensas y recordar el historial completo sin truncar, desplegado en Ollama o llama.cpp.
- Asistente local en el puesto de trabajo: la variante Q4_K_M (2,59 GB) cabe en GPUs de consumo y permite ejecutar un chatbot privado sin conexion a servicios en la nube.
- Pipelines de agentes con tool calling: la plantilla ChatML con bloque de herramientas permite integrarlo en flujos que invocan APIs, bases de datos o funciones externas.
- Procesamiento de documentos y resumenes largos: su ventana de 262.144 tokens permite analizar contratos, informes o transcripciones completas en una sola pasada.
- Prototipado rapido en LM Studio o Jan: al estar en GGUF, un desarrollador puede probar el modelo en local sin escribir codigo, con offload completo a GPU.
- Servidor compatible con OpenAI: mediante llama-server se expone una API compatible con OpenAI para integrarla en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion (segun la model card):
  - Q8_0: 4,28 GB de archivo, ~5,2 GB minimos.
  - Q6_K: 3,40 GB de archivo, ~4,1 GB minimos.
  - Q5_K_M: 2,98 GB de archivo, ~3,7 GB minimos.
  - Q4_K_M: 2,59 GB de archivo, ~3,2 GB minimos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones bajas (RTX 3060, RTX 4060, RTX 4090, A100, H100). Las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo de gama media.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 8 GB o superiores, con offload completo (-ngl 99).
- Opciones de despliegue: llama.cpp (CLI y servidor compatible con OpenAI), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap. Tambien se menciona vLLM en las etiquetas, aunque vLLM requiere el modelo base en safetensors, no GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213 (este) | 4,02B | 262.144 | Apache 2.0 | GGUF | Ajuste fino de Qwen3-4B-Instruct-2507 |
| Qwen3-4B-Instruct-2507 | 4B | 262.144 | Apache 2.0 | safetensors, GGUF | Modelo base de referencia |
| Qwen3-4B (original) | 4B | 32.768 (ampliable) | Apache 2.0 | safetensors, GGUF | Version previa de la familia |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community | safetensors, GGUF | Alternativa de tamano similar |

La comparativa se limita a datos publicos de los modelos citados; no hay benchmarks del ajuste fino Prism-4B que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- No se documentan datos de entrenamiento, dataset ni metodologia del ajuste fino, lo que impide evaluar sesgos introducidos.
- Riesgo de alucinacion inherente a los modelos de 4B; no hay evaluaciones publicadas que lo cuantifiquen.
- El soporte multilingue no esta confirmado por el autor; hereda el de Qwen3 pero sin validacion especifica.
- La ventana de 262.144 tokens es el maximo teorico; el rendimiento real con contextos muy largos puede degradarse y depende del runtime (llama.cpp suele requerir configuracion adicional de RoPE scaling).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Las cuantizaciones iQuant estan en un repositorio separado; no deben confundirse con las de este.
- El modelo base original esta en safetensors; para vLLM hay que usar ese formato, no los GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Modelo upstream (Qwen3-4B-Instruct-2507): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio iQuant separado: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
