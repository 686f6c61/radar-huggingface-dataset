# ggufvault/Bienenelfe-Mini-i1-GGUF

## Resumen

Bienenelfe-Mini-i1-GGUF es la edicion cuantizada en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de arquitectura MoE (Mixture of Experts) con 11.924.513.024 parametros totales y una ventana de contexto maxima de 262.144 tokens, disenado para despliegue local en entornos como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que ofrece cuantizaciones no lineales compactas (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp mediante calibracion iMatrix, lo que permite reducir el peso del modelo manteniendo la calidad de los tensores criticos (salida y embeddings protegidos en Q8_0). El modelo base esta orientado a conversacion y soporta etiquetas think, tool calling y un template ChatML compatible con Qwen.

La licencia Apache 2.0 y el soporte para aleman e ingles lo hacen util para aplicaciones multilingues en esos idiomas, aunque no se dispone de informacion detallada sobre el entrenamiento, los parametros activos del MoE ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (MoE) |
| Parametros totales | 11.924.513.024 (11,92 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Bienenelfe1ForCausalLM`, identificada en los metadatos como MoE (Mixture of Experts). Los parametros totales ascienden a 11,92 B, aunque no se especifica en la informacion disponible cuantos parametros se activan por token ni el numero de expertos. La ventana de contexto maxima es de 262.144 tokens, lo que permite manejar conversaciones y documentos muy extensos.

Las cuantizaciones i1-GGUF se han generado con llama.cpp aplicando calibracion iMatrix sobre el corpus `bartowski_v6`, una mezcla hibrida de chat, tool calling, codigo y chain-of-thought. La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parametros de paso `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Los tensores de salida y embeddings se protegen en Q8_0 para preservar la calidad. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento con modo thinking configurable mediante `reasoning_effort` (minimal, low, medium, high, xhigh, max) o desactivable con `enable_thinking=false`.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` y el bloque `<tools>` en el prompt.
- Compatibilidad con agentes y razonamiento multi-paso gracias a la ventana de contexto de 262.144 tokens.
- Capacidades multilingues limitadas a aleman e ingles.
- Compatibilidad con el template ChatML de Qwen (etiquetas `<|im_start|>` y `<|im_end|>`).
- No se documentan capacidades de vision, audio ni generacion de imagenes en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas externas mediante el formato `<tool_call>`.
- Asistentes locales en escritorio: al estar disponible en GGUF cuantizado (IQ4_NL, IQ4_XS, IQ3_M), puede ejecutarse en Ollama, LM Studio o Jan en equipos de consumo, ofreciendo un asistente conversacional privado sin dependencia de la nube.
- Analisis de documentos extensos en aleman o ingles: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o manuales tecnicos completos.
- Razonamiento matematico asistido: el modo thinking configurable permite ajustar el esfuerzo de razonamiento segun la complejidad del problema, desde respuestas directas hasta cadenas de razonamiento detalladas.
- Agentes autonomos multi-paso: la combinacion de tool calling, contexto largo y modo thinking lo hace adecuado para tareas que requieren planificacion y ejecucion de acciones encadenadas.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3_M e IQ4_XS reducen el peso del modelo para servidores con VRAM moderada, manteniendo la proteccion de tensores criticos en Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 22,8 GB e incluye varias cuantizaciones. Como referencia orientativa, un modelo de 11,92 B en IQ4 ronda los 6-7 GB de pesos, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; las cuantizaciones IQ3_M e IQ4_XS estan disenadas para reducir el peso y facilitar el despliegue local, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La unica referencia disponible es el modelo base Aleph-Alpha/Bienenelfe-Mini, del que esta ficha es una cuantizacion GGUF, y el repositorio hermano ggufvault/Bienenelfe-Mini-GGUF con cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M).

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ggufvault/Bienenelfe-Mini-i1-GGUF | 11,92 B | 262.144 | Apache 2.0 | GGUF (IQ*) |
| ggufvault/Bienenelfe-Mini-GGUF | 11,92 B | 262.144 | Apache 2.0 | GGUF (K-Quants) |
| Aleph-Alpha/Bienenelfe-Mini | 11,92 B | 262.144 | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como cualquier modelo generativo, puede producir contenido incorrecto.
- Limitaciones de idioma: solo se declaran aleman e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Aleph-Alpha/Bienenelfe-Mini.
- Caveats para produccion: los parametros de muestreo por defecto (`temperature=1.0`, `top_p=0.99`, `top_k=128`, `min_p=0.0`) pueden no ser optimos para todas las tareas y conviene ajustarlos.
- Las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision; para tareas sensibles se recomienda evaluar IQ4_NL o las K-Quants del repositorio separado.
- No se dispone de informacion sobre parametros activos del MoE, lo que dificulta estimar el coste computacional real por token.
- El template ChatML y el formato de tool calling son especificos del modelo; integrarlos en frameworks externos requiere adaptacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
