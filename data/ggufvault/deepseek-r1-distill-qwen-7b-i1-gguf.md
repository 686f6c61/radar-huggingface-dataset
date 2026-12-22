# ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-7B-i1-GGUF es una redistribucion cuantizada en formato GGUF del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicada por el usuario ggufvault. El modelo base es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2 (Qwen2ForCausalLM) con 7.615.616.512 parametros (7,62B), pensado para ejecucion local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales compactas (IQ4_NL e IQ4_XS) generadas con iMatrix y una corpus de calibracion hibrido (bartowski_v6) que mezcla chat multi-turno, tool calling, codigo y razonamiento matemático. El resultado es un modelo de 7,62B con ventana de contexto de 131.072 tokens y licencia MIT, adecuado para despliegue en GPU de consumo.

El modelo conserva la plantilla de chat ChatML de Qwen con soporte para modo de razonamiento (etiquetas think) y los valores de muestreo por defecto del modelo original (temperature=0,6, top_p=0,95). El repositorio ocupa 9,6 GB e incluye unicamente las variantes IQ4_NL e IQ4_XS; las cuantizaciones K-quant estandar se distribuyen en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, proteccion de tensores de salida/embeddings en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 7,62B de parametros, destilado a partir de DeepSeek-R1. La destilacion transfiere capacidades de razonamiento en cadena (chain-of-thought) del modelo profesor R1 al estudiante Qwen2-7B, de modo que el modelo genera trazas de razonamiento antes de la respuesta final (etiquetas think). La ventana de contexto alcanza 131.072 tokens.

Esta publicacion concreta no reentrena el modelo, sino que aplica cuantizacion GGUF con llama.cpp usando iMatrix y una corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid). El dataset de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multi-turno, function/tool calling, matematicas con chain-of-thought y fragmentos de codigo. Se protegen los tensores de salida y de embeddings en Q8_0 (perfil sota_protect) para reducir la degradacion en cuantizaciones de 4 bits.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML (Qwen / thinking-ready).
- Razonamiento en cadena de pensamiento (modo thinking, etiquetas think) heredado de DeepSeek-R1.
- Razonamiento matematico y resolucion de problemas (destilado sobre datos tipo GSM8K y MATH).
- Generacion y comprension de codigo, con soporte para instrucciones de programacion.
- Soporte de function/tool calling segun la plantilla y el calibrado (mezcla de datos de tool calling).
- Razonamiento multi-paso y uso en flujos de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen2 suele ser multilingue, pero no se confirma aqui).
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente de razonamiento local en portatil o estacion de trabajo: el modelo puede ejecutarse en cuantizacion IQ4_XS con llama.cpp u Ollama y resolver problemas matematicos o logicos mostrando su cadena de razonamiento, sin depender de la nube.
- Generacion de codigo asistida en IDE: integrado via LM Studio o llama.cpp con plantilla ChatML, el modelo completa funciones y explica el razonamiento; su tamano de 7,62B permite respuestas interactivas en GPU de consumo.
- Automatizacion de pipelines de agentes con tool calling: la mezcla de calibracion incluye datos de function calling, por lo que el modelo puede invocar herramientas en flujos multi-paso dentro de frameworks compatibles con OpenAI endpoints.
- Analisis de documentos largos: con 131.072 tokens de contexto, el modelo puede resumir o responder preguntas sobre contratos, informes o repositorios extensos en una sola pasada (sujeto a la memoria disponible en el runtime).
- Tutoria educativa de matematicas: el modo thinking permite mostrar el desarrollo paso a paso de problemas de algebra, calculo o estadistica, util en plataformas de aprendizaje offline.
- Prototipado y evaluacion de investigacion: al ser un destilado de R1 en 7B con licencia MIT, sirve como banco de pruebas para estudiar tecnicas de cuantizacion, destilacion o evaluacion de razonamiento en entornos academicos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local (Ollama, llama.cpp), permite procesar datos sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

La model card de esta publicacion no incluye resultados de benchmarks propios del modelo cuantizado. Incluye, como referencia, tablas del modelo base DeepSeek-R1-Distill-Qwen-7B y de DeepSeek-R1, pero la tabla de comparativa del destilado 7B aparece truncada en la informacion disponible, por lo que no se pueden extraer cifras fiables del 7B. Las cifras completas de la tabla de DeepSeek-R1 (671B) no son representativas del modelo 7B y no se reproducen aqui para evitar confusiones.

No se han publicado resultados de benchmarks especificos de esta cuantizacion IQ4_NL / IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4-5 GB para IQ4_NL / IQ4_XS (pesos de ~4 bits para 7,62B), mas overhead de contexto KV; con contexto largo (hasta 131.072 tokens) el consumo de KV cache crece notablemente y puede requerir decenas de GB si se usa la ventana completa.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 / 4080 / 4090 para contexto medio; A100 o H100 para contexto muy largo o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para contexto corto/medio en cuantizacion IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B-i1-GGUF (esta ficha) | 7,62B | 131.072 | MIT | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix, calibracion hibrida |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,62B | 131.072 | MIT | safetensors | Modelo base sin cuantizar |
| ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF | 7,62B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estandar del mismo autor |
| Otros destilados R1 (p. ej. Llama-8B) | ~8B | no disponible | MIT | safetensors/GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un destilado de R1 sobre Qwen2, puede heredar sesgos de ambos modelos.
- Riesgo de alucinacion: presente, como en cualquier LLM; el modo thinking no elimina las alucinaciones y puede alargar las respuestas.
- Limitaciones de contexto o idioma: el contexto maximo es de 131.072 tokens, pero el uso practico depende de la VRAM disponible para la KV cache; los idiomas soportados no estan confirmados en la informacion disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; debe conservarse el aviso de copyright.
- Caveats para produccion: las cuantizaciones de 4 bits (IQ4_NL, IQ4_XS) introducen perdida de calidad respecto al modelo en safetensors, especialmente en tareas de razonamiento y codigo; conviene validar en el caso de uso concreto. La model card no reporta evaluaciones del impacto de la cuantizacion.
- El repositorio solo contiene IQ4_NL e IQ4_XS; si se necesita mayor fidelidad hay que acudir al repositorio de K-quants o al modelo base.
- Los valores de muestreo recomendados (temperature=0,6, top_p=0,95) deben respetarse para reproducir el comportamiento esperado del modelo destilado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski_v6: no disponible como enlace directo en la informacion proporcionada
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
