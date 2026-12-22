# ggufvault/Prism-4B-Flare-1213-i1-GGUF

## Resumen

Prism-4B-Flare-1213-i1-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario ggufvault a partir del modelo base saurabh4269/Prism-4B-Flare-1213, un ajuste de Qwen/Qwen3-4B-Instruct-2507 con arquitectura Qwen3ForCausalLM y 4.022.468.096 paramentos. El repositorio no contiene el modelo original, sino ficheros derivados en formatos IQ4_NL, IQ4_XS e IQ3_M generados con llama.cpp mediante cuantizacion iMatrix (perfil tensor-protected sobre el corpus de calibracion bartowski_v6), pensados para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia radica en que permite desplegar un modelo de 4B con ventana de contexto de hasta 262.144 tokens en hardware de consumo, manteniendo los tensores de salida y embeddings en Q8_0 para preservar calidad numerica. El modelo esta orientado a generacion de texto conversacional y extraccion de informacion estructurada en JSON, con soporte de plantilla ChatML y tool calling, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal de tipo decoder-only con arquitectura Qwen3ForCausalLM, derivado de Qwen/Qwen3-4B-Instruct-2507 y ajustado posteriormente por saurabh4269 en el checkpoint Prism-4B-Flare-1213. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion i1-GGUF se ha realizado con llama.cpp usando cuantizacion no lineal compacta IQ* con proteccion de tensores de salida y embeddings en Q8_0 (perfil sota_protect, corpus de referencia bartowski_v6). El corpus de calibracion es un mix hibrido de chat multi-turno, tool calling, razonamiento matematico de tipo chain-of-thought y codigo, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parametros de calibracion --chunks 40 y --chunk 512 (aproximadamente 20.480 tokens). La plantilla de chat es ChatML (heredada del modelo base, 33.920 caracteres, compatible con --jinja) con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Extraccion de informacion estructurada y salida en JSON compacto (la plantilla incluye macros Jinja para normalizacion de importes, fechas y facturas).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con payload JSON.
- Razonamiento de tipo chain-of-thought y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Ventana de contexto larga de hasta 262.144 tokens.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, vLLM).
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y documentos: el modelo puede recibir texto de facturas y devolver un JSON compacto con importes, fechas normalizadas a YYYY-MM-DD e IDs como cadenas, gracias a la plantilla Jinja incluida que define el esquema de salida y las reglas de normalizacion.
- Atencion al cliente automatizada en local: con 262.144 tokens de contexto puede mantener conversaciones multi-turno extensas y recordar historial largo sin salir del entorno del usuario, lo que encaja en despliegues con requisitos de privacidad.
- Agentes con tool calling: el soporte de bloques `<tool_call>` y el formato ChatML con seccion `# Tools` permiten integrar el modelo en pipelines de agentes que invocan funciones externas (APIs, bases de datos, calculadoras).
- Asistente de codigo en IDE o CI/CD: el modelo ha sido calibrado con instrucciones de Python y puede generar y revisar fragmentos de codigo en pipelines locales mediante llama.cpp u Ollama.
- Razonamiento matematico asistido: el modelo puede resolver problemas aritmeticos paso a paso y calcular cifras no impresas explicitamente en el material de entrada, segun las instrucciones de la plantilla.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4_XS e IQ3_M reducen el peso del modelo a un rango manejable por CPU y GPUs de consumo, permitiendo ejecutar un modelo de 4B en portatiles o equipos de sobremesa.
- Clasificacion y normalizacion de documentos estructurados: la combinacion de contexto largo y salida JSON estricta permite procesar lotes de documentos y emitir registros normalizados para ingesta en bases de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para IQ3_M, 3-3,5 GB para IQ4_XS e IQ4_NL, mas overhead de contexto KV (que crece con la longitud de contexto utilizada; a 262.144 tokens el coste de KV puede superar ampliamente el peso de los parametros).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para contexto largo; A100/H100 solo si se necesita contexto completo de 256K con alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para cuantizaciones IQ4/IQ3 con contexto moderado; en CPU con llama.cpp tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags del repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prism-4B-Flare-1213-i1-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | GGUF en HF, cuantizaciones IQ* |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Apache 2.0 | Pesos originales en HF |
| saurabh4269/Prism-4B-Flare-1213 | 4,02B | 262.144 | Apache 2.0 | Pesos originales en HF |
| ggufvault/Prism-4B-Flare-1213-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF con K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para este checkpoint; las cuantizaciones IQ3_M pueden degradar la fidelidad en tareas de extraccion estricta de JSON.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados en la ficha; la plantilla ChatML tiene instrucciones en ingles, lo que puede sesgar el comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (Qwen3-4B-Instruct-2507) y del ajuste intermedio.
- Caveat de produccion: este repositorio es una cuantizacion de terceros (ggufvault), no el modelo oficial; para uso en produccion se recomienda validar la calidad frente al checkpoint original y fijar la version del fichero GGUF.
- La plantilla Jinja embebida incluye macros complejas de normalizacion de facturas; un uso fuera de ese dominio puede producir salidas menos predecibles que con una plantilla generica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Linea upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
