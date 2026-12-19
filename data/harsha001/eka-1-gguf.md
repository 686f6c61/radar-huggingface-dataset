# Harsha001/EKA-1-GGUF

## Resumen

EKA-1 es un modelo de lenguaje híbrido de 26.300 millones de parámetros (3.600 millones activos por token) desarrollado por Soket AI en el marco del proyecto EKA, con el apoyo de la IndiaAI Mission. Está diseñado específicamente para matemáticas, código y razonamiento, con especial énfasis en los idiomas de la India mediante un vocabulario Unigram de 256.000 tokens. Su arquitectura combina capas Mamba-2, Multi-head Latent Attention (MLA) y una mezcla de expertos latente con 128 expertos (6 activos por token).

Esta ficha corresponde a la cuantización GGUF publicada por Harsha001, pensada para ejecutarse en llama.cpp en equipos con memoria limitada, como portátiles. El archivo principal, `EKA-1-IQ4_NL.gguf`, ocupa 15,5 GB y mantiene una divergencia KL media de 0,017 frente al modelo BF16 en texto de Wikipedia en inglés y de 0,010 en texto en hindi, tamil, bengalí y telugu junto con respuestas de matemáticas y código.

La relevancia del modelo radica en su combinación poco habitual de arquitectura híbrida SSM/attention, mezcla de expertos de gran granularidad y cobertura de diez idiomas (inglés y nueve idiomas indios) bajo licencia Apache-2.0. No obstante, al tratarse de una arquitectura nueva, requiere una bifurcación específica de llama.cpp para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Mamba-2 + Multi-head Latent Attention (MLA) + mezcla de expertos latente (MoE) |
| Parametros totales | 26.300 millones (25.272.149.184 según metadatos del Hub) |
| Parametros activos | 3.600 millones por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `-c 16384`) |
| Tipos de cuantizacion | IQ4_NL (expertos), Q8_0 (resto de pesos), Q4_0 (embeddings); no existen builds 2-bit o 3-bit funcionales todavía |
| Idiomas soportados | Inglés, hindi, bengalí, tamil, telugu, maratí, canarés, malabar, guyaratí y panyabí |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16) |

## Arquitectura y entrenamiento

EKA-1 emplea una arquitectura híbrida que mezcla capas Mamba-2 (modelo de espacio de estados) con Multi-head Latent Attention y una mezcla de expertos latente de 128 expertos con 6 activos por token. El vocabulario es Unigram de 256.000 tokens, diseñado para cubrir con eficiencia los idiomas indios. Las anchuras de matriz del modelo son 2688, 1344, 1856 y 3712, ninguna múltiplo de 256, lo que impide el uso de cuantizaciones K-quant e IQ de bloques grandes en llama.cpp.

El checkpoint original incluye una capa de predicción multi-token que no se incluye en esta conversión GGUF porque llama.cpp no la utiliza. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La matriz de importancia (imatrix) usada para la cuantización se calculó con texto de calibración en inglés general junto con texto en idiomas indios, matemáticas y código generado por el propio modelo, de modo que los expertos especializados en idiomas indios quedan medidos correctamente.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat embebida.
- Razonamiento explícito mediante modo de pensamiento activado por defecto (etiquetas think, con esfuerzo MAX configurable a `low` o desactivable con `enable_thinking: false`).
- Razonamiento matemático y resolución de problemas.
- Generación y comprensión de código (validado con respuestas correctas en Python).
- Soporte multilingüe en diez idiomas: inglés y nueve idiomas indios (hindi, bengalí, tamil, telugu, maratí, canarés, malabar, guyaratí y panyabí).
- Compatibilidad con API compatible con OpenAI a través de `llama-server`.
- Soporte de tokens de chat y de herramientas en el tokenizador (verificado en las pruebas del tokenizador).
- No se mencionan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Asistencia en idiomas indios: el modelo puede atender consultas y generar respuestas en hindi, tamil, bengalí, telugu y otros seis idiomas indios gracias a su vocabulario Unigram de 256.000 tokens, lo que reduce el número de tokens necesarios frente a tokenizadores occidentales.
- Razonamiento matemático asistido: con el modo de pensamiento activado por defecto, el modelo puede resolver problemas paso a paso; es adecuado para tutores educativos o validación de ejercicios en entornos con recursos limitados.
- Generación de código en portátiles: con solo 3.600 millones de parámetros activos por token, la generación en CPU es viable, lo que permite usar el modelo como asistente de código local sin GPU dedicada.
- Atención al cliente multilingüe: la plantilla de chat embebida y la API compatible con OpenAI permiten desplegar un servidor conversacional que gestione conversaciones multi-turno en inglés e idiomas indios.
- Procesamiento de documentos largos: aunque la longitud de contexto no está confirmada en la información disponible, el ejemplo de ejecución con `-c 16384` sugiere soporte de al menos 16.000 tokens, útil para resumir o analizar documentos extensos.
- Investigación sobre arquitecturas híbridas SSM/attention: el modelo sirve como caso de estudio reproducible para evaluar Mamba-2 combinado con MLA y MoE latente en entornos de recursos moderados.
- Despliegue en equipos con memoria limitada: el archivo IQ4_NL de 15,5 GB cabe en máquinas con 16-24 GB de RAM o VRAM, lo que facilita prototipado local sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son métricas de fidelidad de la cuantización frente al modelo BF16:

| Build | Tamano | KLD wiki | KLD Indic + math/code | Mismo token top wiki / Indic + math/code |
|---|---|---|---|---|
| Q8_0 de referencia | 26,9 GB | 0,004 | 0,002 | 97,2 % / 98,4 % |
| Q4_K_M de referencia | 19,0 GB | 0,030 | 0,019 | 92,0 % / 94,9 % |
| Este archivo (IQ4_NL) | 15,5 GB | 0,017 | 0,010 | 93,4 % / 96,0 % |

La KLD es la divergencia KL media de la distribución del siguiente token frente al modelo BF16, medida sobre 40 fragmentos de 512 tokens. Además, la implementación en llama.cpp se comparó con la referencia de Hugging Face en fp32 sobre cuatro prompts (inglés, código, hindi y una historia de 935 tokens): los cinco tokens siguientes más probables son idénticos y la divergencia KL es como máximo 0,0008 en BF16.

## Requisitos de hardware

- VRAM/RAM estimada: 15,5 GB para el archivo IQ4_NL; el modelo BF16 original ronda los 26,9 GB en Q8_0.
- GPU recomendadas: no se especifican modelos concretos; la bifurcación ROCmFPX soporta CPU, CUDA, Vulkan y Metal.
- Compatibilidad con GPU de consumo: el archivo de 15,5 GB cabe en GPUs de 16-24 GB (por ejemplo, RTX 4090 de 24 GB) y en portátiles con 16 GB de RAM usando descarga parcial de capas (`-ngl`).
- Ejecución solo en CPU: viable gracias a los 3.600 millones de parámetros activos por token; se recomienda `-ngl 0`.
- Opciones de despliegue: llama.cpp desde la bifurcación ROCmFPX (rama `eka-1`), con `llama-cli` y `llama-server` (API compatible con OpenAI). Stock llama.cpp, LM Studio y Ollama no cargan aún esta arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, EKA-1 comparte categoría con modelos MoE de tamaño similar (alrededor de 25-30.000 millones de parámetros totales y 3-4.000 millones activos), pero se distingue por su combinación de Mamba-2 con MLA y por su enfoque en idiomas indios.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EKA-1 (este) | 26,3B | 3,6B | No disponible | Apache-2.0 | GGUF (rama eka-1 de llama.cpp) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Arquitectura nueva: stock llama.cpp, LM Studio y Ollama no la cargan; es obligatorio compilar la bifurcación ROCmFPX (rama `eka-1`).
- No existen cuantizaciones 2-bit o 3-bit funcionales: las anchuras de matriz no son múltiplos de 256, por lo que los K-quants e IQ-quants caen silenciosamente a Q4_0/IQ4_NL; un archivo etiquetado como Q2_K sería en realidad de unos 4,6 bits por peso.
- El tipo Q2_0 pierde demasiada calidad en los expertos (KLD superior a 0,9).
- La capa de predicción multi-token del checkpoint original no está incluida en esta conversión.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual en la información disponible.
- Sesgos conocidos: no disponibles.
- Cobertura lingüística limitada a diez idiomas; no se menciona soporte para otros.
- Longitud de contexto máxima no confirmada en la documentación; el ejemplo usa 16.384 tokens.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- La plantilla de chat arranca en modo de razonamiento con esfuerzo MAX por defecto, lo que incrementa el consumo de tokens si no se ajusta.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/Harsha001/EKA-1-GGUF
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Proyecto EKA (Soket AI): https://soket.ai/project-eka
- Informe técnico: https://soket.ai/reports/eka-1-technical-report.pdf
- Bifurcación de llama.cpp (rama `eka-1`): https://github.com/HV3002/ROCmFPX
- Modelo relacionado mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
