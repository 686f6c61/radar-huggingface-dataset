# ggufvault/granite-4.0-h-1b-i1-GGUF

## Resumen

`ggufvault/granite-4.0-h-1b-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `ibm-granite/granite-4.0-h-1b` de IBM, publicado por el usuario ggufvault. No es un modelo original, sino una reedición optimizada para inferencia local con llama.cpp y sus derivados (Ollama, LM Studio, Jan, Open WebUI), generada mediante cuantización no lineal con protección de tensores y una matriz de importancia (imatrix) calibrada sobre un corpus híbrido de chat, uso de herramientas, código y razonamiento matemático.

El modelo subyacente tiene 1.461.538.368 parámetros (1,46B) y emplea la arquitectura `GraniteMoeHybridForCausalLM`, una combinación híbrida MoE/Mamba-Transformer orientada a eficiencia con ventana de contexto de 131.072 tokens. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 3,4 GB e incluye cuantizaciones `IQ4_NL`, `IQ4_XS` e `IQ3_M`, pensadas para ejecución en GPU de consumo y sistemas con poca memoria.

La relevancia de esta ficha radica en que el modelo combina contexto de 128K con un perfil de parámetros muy reducido y cuantizaciones agresivas, una combinación poco frecuente que facilita despliegues edge y en portátiles. Para los desarrolladores que necesitemos ejecutar un modelo de IBM con plantilla de chat Jinja2 y soporte de tool calling en entornos locales, esta es una de las variantes más compactas disponibles en formato GGUF compatible con `--jinja`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `GraniteMoeHybridForCausalLM` (MoE híbrido, según etiquetas del autor) |
| Parámetros totales | 1.461.538.368 (1,46B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (i1-GGUF con imatrix y protección `sota_protect`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); el modelo base también en formato Transformers |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `GraniteMoeHybridForCausalLM`, una topología híbrida que combina capas de mezcla de expertos (MoE) con mecanismos de atención y capas recurrentes tipo estado-espacio (Mamba), según las etiquetas `granitemoehybrid` y la clase arquitectónica indicada. El número total de parámetros es 1,46B, si bien el autor no desglosa cuántos están activos por token, dato imprescindible para estimar el coste computacional real; por tanto, queda como no disponible.

En cuanto al entrenamiento, esta ficha se centra en la cuantización y no en el preentrenamiento del modelo base. La model card de la variante cuantizada indica que la calibración se realizó con el enfoque `sota_protect` sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus busca un perfil estratificado de chat multiturno, llamadas a funciones, razonamiento matemático y código. No se aportan datos sobre el proceso de RLHF, DPO o SFT del modelo original de IBM.

Como innovaciones técnicas del repositorio destacan la protección de los tensores de salida y de embeddings a `Q8_0`, lo que preserva la fidelidad numérica en las capas más sensibles, y el uso de una matriz de importancia específica para cuantizaciones `IQ*` de baja precisión. El repo también embebe la plantilla de chat Jinja2 original del modelo base (`6.418` caracteres, compatible con `--jinja`), incluyendo prefijos para herramientas en XML `<tools>…</tools>` y para documentos en `<documents>…</documents>`.

## Capacidades

- Generación de texto en modo conversacional, con plantilla de chat Jinja2 y stop token `<|end_of_text|>`.
- Razonamiento matemático y resolución de problemas de cadena de pensamiento, reforzado en la calibración mediante ejemplos de GSM8K.
- Generación y edición de código, apoyada por snippets de instrucciones Python en el corpus de calibración.
- Tool calling / function calling mediante el protocolo nativo de la plantilla, con salida JSON dentro de etiquetas `<tool_call>…</tool_call>`.
- Incorporación de documentos externos (RAG) mediante el formato `<documents>…</documents>` definido en la plantilla.
- Contexto largo de 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: no disponibles en la ficha; el autor no declara lista de idiomas.
- Modo de pensamiento extendido no declarado explícitamente.

## Casos de uso

- Atención al cliente automatizada: la plantilla soporta conversaciones multi-turno con hasta 131.072 tokens de contexto y un protocolo JSON nativo para invocación de funciones, lo que permite integrar el modelo como agente de primer nivel en un sistema de tickets o chats sin necesidad de wrappers complejos.
- Asistente de desarrollo local: las cuantizaciones `IQ4_NL`/`IQ4_XS` caben en GPU de consumo y, combinadas con llama.cpp, permiten autocompletar y revisar código en entornos offline donde no se puede enviar el repositorio a un servicio en la nube.
- RAG documental en dispositivo: el formato `<documents>` embebido en la plantilla hace que el modelo sea directamente usable para responder preguntas sobre un corpus local (por ejemplo, documentación interna de una empresa) con citas de los documentos inyectados en el prompt.
- Automatización de procesos con agentes: el soporte de `<tool_call>` con JSON en la respuesta permite encadenar llamadas a herramientas (búsquedas, ejecución de SQL, APIs HTTP) en flujos multi-paso, un escenario natural para un modelo de 1,46B que se ejecuta localmente.
- Clasificación y extracción de información estructurada: con una ventana de 128K, se pueden procesar contratos, correos o informes extensos en una sola pasada para extraer entidades y campos en JSON, sin fragmentar el documento.
- Prototipado educativo e investigación en inferencia: por su tamaño y las cuantizaciones publicadas, es un modelo adecuado para entrenar pipelines de evaluación con llama.cpp, analizar el efecto de matrices de importancia y comparar cuantizaciones en un banco de pruebas con un modelo base reconocido de IBM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor no publica valores de MMLU, HumanEval, GSM8K ni métricas de perplejidad para las cuantizaciones `IQ4_NL`, `IQ4_XS` o `IQ3_M`. Tampoco aporta datos comparativos frente al modelo base ni frente a la versión original full-precision.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,46B parámetros, las cuantizaciones de 4-bit (`IQ4_NL`, `IQ4_XS`) rondarían los 1,0–1,3 GB de pesos, y `IQ3_M` algo menos de 1 GB; hay que sumar el contexto KV. El tamaño total del repo (3,4 GB) incluye las tres variantes.
- GPU recomendadas: NVIDIA A100/H100 no son necesarias para un modelo de este tamaño; RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 y, en general, cualquier GPU con al menos 4–6 GB de VRAM pueden ejecutar las cuantizaciones locales de forma holgada.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas actuales con 4 GB o más; también en Apple Silicon gracias a llama.cpp y en CPU con AVX2/AVX512.
- Opciones de despliegue: llama.cpp (compatible con `--jinja`), Ollama, LM Studio, Jan y Open WebUI están listados en las etiquetas; el repositorio también incluye la plantilla Jinja2 incrustada en cada GGUF.
- Latencia y throughput estimados: no disponibles; no se aportan métricas de tokens por segundo ni de latencia. Dependerán del hardware, del tamaño de contexto efectivo y del cuantizado seleccionado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-h-1b-i1-GGUF (este repo) | 1,46B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face, Ollama, LM Studio, llama.cpp |
| ggufvault/granite-4.0-h-1b-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | 1,46B | 131.072 | Apache 2.0 | GGUF | Hugging Face |
| ibm-granite/granite-4.0-h-1b (modelo base) | 1,46B | 131.072 | Apache 2.0 | Transformers | Hugging Face |
| Alternativas de 1–2B con contexto comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La principal alternativa dentro del catálogo del autor es la familia de quants K completos (`Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`), que ofrece más opciones de precisión a costa de mayor tamaño y, en algunos casos, peor manejo de los tensores sensibles. El modelo base de IBM en formato Transformers es la referencia para capacidades exactas, pero requiere GPU con más VRAM y framework completo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la información disponible; el modelo base de IBM no publica aquí una evaluación de sesgos, por lo que debe tratarse con cautela en aplicaciones sensibles.
- Riesgo de alucinación: como cualquier modelo de 1,46B cuantizado a 3–4 bits, el riesgo es alto; la cuantización `IQ3_M` incrementa la probabilidad de errores de cálculo y de formato, especialmente en instrucciones complejas.
- Limitaciones de contexto: aunque la ventana declarada es de 131.072 tokens, no se aporta información sobre la degradación de atención en contextos muy largos; el coste del KV crece linealmente y puede superar la VRAM disponible mucho antes de agotar la ventana.
- Idiomas: no se especifica la lista de idiomas soportados; no es seguro asumir buen rendimiento en idiomas distintos del inglés.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no presenta restricciones adicionales de IA responsable.
- Caveat de producción: las cuantizaciones `IQ*` requieren un backend reciente de llama.cpp; versiones antiguas de Ollama o LM Studio pueden no soportar `IQ3_M` o la protección `sota_protect`. El uso de plantillas Jinja2 requiere `--jinja` y, en algunos entornos, extraerla explícitamente a un archivo.
- Al ser una conversión de terceros, la calidad de la cuantización puede variar frente al modelo base y no está avalada por IBM.

## Enlaces

- Repositorio HF (esta variante): https://huggingface.co/ggufvault/granite-4.0-h-1b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Linaje del modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- Variante K-quants completa del autor: https://huggingface.co/ggufvault/granite-4.0-h-1b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración y etiquetas: `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
