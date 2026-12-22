# ggufvault/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de 8.840.069.624 parámetros (etiquetado como 9,51B en la model card del cuantizador) desarrollado originalmente por Zyphra, distribuido aquí como cuantizaciones GGUF estáticas por el usuario ggufvault. El modelo emplea la arquitectura `ZayaForCausalLM`, con una ventana de contexto de 131.072 tokens y una licencia Apache 2.0 permisiva para uso comercial. La model card lo asocia a técnicas de decodificación especulativa y a una arquitectura de mezcla de expertos (MoE), si bien no se detalla el número de parámetros activos.

Este repositorio concreto no contiene los pesos originales, sino conversiones GGUF en cuatro niveles de cuantización (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp y calibradas con un corpus híbrido de chat, tool calling, código y razonamiento matemático. Su relevancia práctica radica en que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI, algo especialmente útil para desarrolladores que necesitan un modelo conversacional con soporte de function calling y contexto largo sin depender de infraestructura en la nube.

El modelo está etiquetado únicamente para inglés (`en`), con plantilla de chat ChatML compatible con etiquetas think, y su repositorio ocupa 46,5 GB en total, lo que refleja la suma de los cuatro archivos de cuantización disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal; la model card menciona mixture-of-experts y diffusion, sin detallar) |
| Parámetros totales | 8.840.069.624 (metadatos Hub) / 9,51B (model card del cuantizador) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La información proporcionada identifica la arquitectura como `ZayaForCausalLM`, un transformer causal con ventana de 131.072 tokens. Los tags del repositorio incluyen `mixture-of-experts`, `diffusion` y `speculative-decoding`, lo que sugiere que el modelo base incorpora alguna forma de mezcla de expertos y técnicas de decodificación especulativa o de difusión, pero la model card del cuantizador no detalla la composición de expertos, el número de parámetros activos ni la naturaleza exacta del mecanismo de difusión. Tampoco se especifica el número de tokens de entrenamiento, la composición del dataset original ni si se aplicó RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: conversión estática K-Quant mediante llama.cpp con el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). Esta mezcla estratificada cubre chat multi-turno, function calling, razonamiento matemático y código. La plantilla de chat es ChatML con soporte de modo thinking híbrido y preservación de bloques de razonamiento, lista para `--jinja`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Modo thinking híbrido (etiquetas think) configurable mediante la variable `enable_thinking` de la plantilla Jinja.
- Razonamiento de varios pasos y cadenas de pensamiento, reforzado por la calibración con GSM8K.
- Generación de código, con calibración específica sobre instrucciones de Python.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües limitadas al inglés según la metadata del modelo.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con memoria extensa gracias a su ventana de 131.072 tokens, manteniendo el hilo de una incidencia larga sin truncar el historial.
- Agentes con herramientas en local: el soporte nativo de function calling con bloques `<tool_call>` permite integrarlo en flujos que consultan APIs, bases de datos o sistemas internos sin salir del entorno del desarrollador.
- Asistente de programación en IDE: la calibración con instrucciones de Python y su formato ChatML lo hacen adecuado para autocompletado y generación de funciones dentro de herramientas como LM Studio o Jan.
- Razonamiento matemático asistido: la inclusión de GSM8K en la calibración y el modo thinking híbrido permiten usarlo para resolver problemas paso a paso en cuadernos o pipelines de análisis.
- Procesamiento de documentos largos en local: con 128K de contexto puede resumir contratos, informes o expedientes completos en una sola pasada en equipos con GPU de consumo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama sobre hardware propio, permite procesar datos sensibles sin enviarlos a servicios externos.
- Prototipado de chatbots con Open WebUI: la compatibilidad con Open WebUI y la plantilla embebida en el GGUF facilitan montar una interfaz conversacional en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador solo documenta el corpus de calibración y los parámetros de conversión, sin métricas de evaluación como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización y overhead de contexto): Q8_0 en torno a 9-10 GB; Q6_K en torno a 7-8 GB; Q5_K_M en torno a 6-7 GB; Q4_K_M en torno a 5-6 GB. Estas cifras son estimaciones a partir del tamaño de parámetros y no aparecen publicadas en la información proporcionada.
- GPU recomendadas: A100 o H100 para despliegues de producción con contexto completo de 128K; RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 4080/4070 Ti (16 GB) para Q6_K o Q5_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con Q4_K_M y contexto moderado; en 12-16 GB con cuantizaciones superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); el repositorio también indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (esta ficha, GGUF) | 8,84B / 9,51B | 131.072 | Apache 2.0 | GGUF | Cuantizaciones K-Quant, tool calling, modo thinking |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 8,84B | 131.072 | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF | 8,84B | 131.072 | Apache 2.0 | GGUF (iQuant) | Variante con cuantizaciones IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la metadata; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La model card no detalla la composición de expertos ni los parámetros activos, por lo que el coste real de inferencia puede diferir de las estimaciones por tamaño total.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto a los pesos originales; para tareas sensibles conviene usar Q8_0 o el modelo base en safetensors.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a Zyphra y conviene verificar términos adicionales del repositorio original.
- El repositorio ocupa 46,5 GB en total; descargar solo el archivo de cuantización deseado para evitar consumo innecesario de disco.
- El modelo está etiquetado con `diffusion` y `speculative-decoding`, pero la documentación no explica cómo afectan estos mecanismos al despliegue con llama.cpp.
- No hay benchmarks publicados que permitan comparar su rendimiento con alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variante iQuant: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
