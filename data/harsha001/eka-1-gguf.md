# Harsha001/EKA-1-GGUF

## Resumen

EKA-1 GGUF es la cuantización en formato GGUF del modelo EKA-1, desarrollado por Soket AI en el marco del proyecto EKA con apoyo de la IndiaAI Mission. EKA-1 es un modelo híbrido de 26.300 millones de parámetros totales con 3.600 millones de parámetros activos por token, diseñado para matemáticas, código y razonamiento, con especial énfasis en lenguas de la India mediante un vocabulario Unigram de 256.000 entradas.

La arquitectura combina capas Mamba-2, Multi-head Latent Attention (MLA) y un mixture of experts latente con 128 expertos y 6 activos por token. Esta combinación de atención lineal y atención latente reduce el coste computacional en contextos largos, mientras que el MoE mantiene la calidad de un modelo denso con un coste de inferencia cercano al de un modelo de 3.600 millones de parámetros.

Esta build concreta, publicada por Harsha001, ofrece una única cuantización IQ4_NL de 15,5 GB pensada para portátiles y máquinas con memoria limitada. Es relevante porque permite ejecutar un modelo de razonamiento de 26.300 millones de parámetros en hardware de consumo, algo que el checkpoint original en BF16 (26,9 GB en Q8_0) no permite. La licencia es Apache 2.0, igual que los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-2 + Multi-head Latent Attention (MLA) + MoE latente |
| Parametros totales | 26.300 millones (25.272.149.184 según metadatos del Hub) |
| Parametros activos | 3.600 millones por token |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de ejecución usan `-c 16384`) |
| Tipos de cuantizacion | IQ4_NL (expertos IQ4_NL, resto Q8_0, embeddings Q4_0) |
| Idiomas soportados | en, hi, bn, ta, te, mr, kn, ml, gu, pa |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 15,5 GB) |

## Arquitectura y entrenamiento

EKA-1 es un modelo híbrido que intercala capas Mamba-2 (atención lineal con estado recurrente) con capas de Multi-head Latent Attention, una variante de atención de bajo rango que comprime las claves y valores en un espacio latente. El bloque de mezcla de expertos es un MoE latente con 128 expertos y 6 activos por token, lo que explica la relación entre los 26.300 millones de parámetros totales y los 3.600 millones activos.

El vocabulario Unigram de 256.000 entradas está optimizado para lenguas de la India, lo que se traduce en una tokenización más eficiente para hindi, tamil, bengalí, telugu y el resto de idiomas listados. La model card indica que el checkpoint original incluye una capa de predicción multi-token que no se ha incluido en esta build GGUF porque llama.cpp no la utiliza para este modelo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La cuantización se generó con una imatrix calculada sobre texto general en inglés más texto generado por el propio modelo en lenguas de la India, matemáticas y código, de modo que los expertos especializados en idiomas indios también se calibraron. La model card documenta que las anchuras de matriz del modelo (2688, 1344, 1856, 3712) no son múltiplos de 256, por lo que los K-quants e IQ-quants estándar de 2 y 3 bits caen silenciosamente a Q4_0/IQ4_NL y no producen ahorros reales; por eso no existe todavía una build de 2 o 3 bits.

## Capacidades

- Generación de texto en inglés y en nueve lenguas de la India (hindi, bengalí, tamil, telugu, maratí, canarés, malabar, guyaratí y panyabí).
- Razonamiento en modo extendido: la plantilla de chat arranca en modo razonamiento con esfuerzo MAX y permite desactivarlo con `enable_thinking: false` o `reasoning_effort: low`.
- Matemáticas y código: el modelo está orientado a math, code y reasoning según la model card; se han verificado respuestas correctas en hindi, inglés y Python.
- Conversación multi-turno con plantilla de chat embebida y tokens de chat y de herramientas.
- Soporte de tool calling a través de la plantilla de chat (`--jinja` en llama.cpp).
- Compatible con endpoints estilo OpenAI mediante `llama-server`.
- Generación en CPU viable gracias a que solo 3.600 millones de parámetros están activos por token.

## Casos de uso

- Asistente de código en portátil: con la build IQ4_NL de 15,5 GB y `-ngl` parcial o `-ngl 0`, el modelo puede generar y revisar código Python en una máquina sin GPU dedicada, aprovechando que solo se activan 3.600 millones de parámetros por token.
- Atención al cliente multilingüe en la India: el vocabulario Unigram de 256.000 entradas y el entrenamiento en nueve lenguas indias permiten gestionar conversaciones multi-turno en hindi, tamil o bengalí con una sola instancia del modelo.
- Razonamiento matemático con modo extendido: activando el modo razonamiento (por defecto con esfuerzo MAX) el modelo puede resolver problemas paso a paso; para consultas rápidas se desactiva con `enable_thinking: false`.
- Servidor interno compatible con OpenAI: `llama-server --jinja` expone una API OpenAI-compatible que se puede integrar en pipelines existentes sin cambiar el código cliente.
- Generación de texto en idiomas de la India de bajos recursos: el calibrado de la imatrix incluye texto en hindi, tamil, bengalí y telugu, por lo que los expertos de esas lenguas conservan calidad tras la cuantización (KLD de 0,010 frente al BF16).
- Prototipado de agentes con tool calling: la plantilla de chat embebida incluye tokens de herramientas y el modelo soporta function calling, lo que permite construir agentes multi-paso en local antes de escalar a infraestructura mayor.
- Evaluación de arquitecturas híbridas Mamba-2 + MLA: investigadores pueden ejecutar el modelo en llama.cpp con el fork ROCmFPX para estudiar el comportamiento de atención lineal y MoE latente en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de fidelidad de la cuantización frente al modelo BF16:

| Build | Tamano | KLD wiki | KLD Indic + math/code | Mismo top token wiki / Indic + math/code |
|---|---|---|---|---|
| stock Q8_0 | 26,9 GB | 0,004 | 0,002 | 97,2 % / 98,4 % |
| stock Q4_K_M | 19,0 GB | 0,030 | 0,019 | 92,0 % / 94,9 % |
| esta build (IQ4_NL) | 15,5 GB | 0,017 | 0,010 | 93,4 % / 96,0 % |

KLD es la divergencia KL media de la distribución del siguiente token frente al modelo BF16, medida sobre 40 fragmentos de 512 tokens de Wikipedia en inglés y de texto generado por el modelo en hindi, tamil, bengalí y telugu más respuestas de matemáticas y código. Cuanto menor, mejor. La build IQ4_NL queda entre Q4_K_M y Q8_0 en tamaño y mejora a Q4_K_M en fidelidad pese a ocupar 3,5 GB menos.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 15,5 GB para cargar el fichero IQ4_NL completo en GPU; con offload parcial o `-ngl 0` se puede ejecutar en CPU con RAM suficiente para el fichero más el contexto.
- GPU recomendadas: no hay datos específicos en la información proporcionada; el fork ROCmFPX soporta CPU, CUDA, Vulkan y Metal. Por tamaño de fichero, encaja en GPU de 16 GB o más (por ejemplo RTX 4090 de 24 GB) con todos los layers offloaded, y en GPUs de 8-12 GB con offload parcial.
- Cabe en GPU de consumo: sí, con 16 GB o más de VRAM para carga completa; con menos VRAM requiere offload parcial o CPU.
- Opciones de despliegue: llama.cpp desde el fork ROCmFPX, rama `eka-1` (CPU, CUDA, Vulkan y Metal). Stock llama.cpp, LM Studio y Ollama no cargan todavía esta arquitectura según la model card. Para API OpenAI-compatible, `llama-server --jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card señala que la generación en CPU es usable porque solo 3.600 millones de parámetros están activos por token.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de EKA-1 frente a modelos comparables en la información proporcionada. A modo de referencia estructural:

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| EKA-1 (esta build) | 26,3B / 3,6B | No disponible | Apache 2.0 | Sí (IQ4_NL, 15,5 GB) |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Arquitectura nueva: stock llama.cpp, LM Studio y Ollama no cargan EKA-1 todavía; es obligatorio compilar el fork ROCmFPX en la rama `eka-1`.
- No existen builds de 2 o 3 bits funcionales: las anchuras de matriz no son múltiplos de 256 y los K-quants/IQ-quants de baja precisión caen a Q4_0/IQ4_NL, por lo que no ahorran tamaño real. Una build más pequeña está en desarrollo.
- La capa de predicción multi-token del checkpoint original no está incluida en esta build GGUF.
- Riesgo de alucinación: no hay datos publicados de evaluación de fidelidad factual; el modo razonamiento por defecto con esfuerzo MAX puede aumentar la latencia y el consumo de tokens.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Cobertura de idiomas limitada a inglés y nueve lenguas de la India; no hay datos de rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos del proyecto EKA y de la IndiaAI Mission por si hubiera condiciones adicionales no reflejadas en la model card.
- La build es de un tercero (Harsha001) sobre los pesos de Soket AI; la model card reporta verificaciones de port (top-5 idénticos, KL ≤ 0,0008 en BF16) y de tokenizador (20 de 21 textos idénticos), pero no sustituyen a una evaluación propia en producción.
- El contexto máximo real no está documentado en la información disponible; los ejemplos usan 16.384 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Harsha001/EKA-1-GGUF
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Proyecto EKA (Soket AI): https://soket.ai/project-eka
- Informe técnico: https://soket.ai/reports/eka-1-technical-report.pdf
- Fork de llama.cpp para EKA-1: https://github.com/HarshaVardhan3002/ROCmFPX (rama `eka-1`)
- Build relacionada del autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
