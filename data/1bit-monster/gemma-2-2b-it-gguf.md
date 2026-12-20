# 1bit-MONSTER/gemma-2-2b-it-GGUF

## Resumen

Repositorio de cuantizacion GGUF del modelo Google Gemma 2 2B en su variante instruction-tuned (`google/gemma-2-2b-it`), publicado por el usuario 1bit-MONSTER. No es una cuantizacion nueva: se trata de un re-host sin modificaciones del fichero Q4_K_M producido por bartowski en la revision `855f67caed130e1befc571b52bd181be2e858883`, empaquetado junto con mediciones de rendimiento para el motor 1bit sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S).

El valor anadido de este repositorio no es el modelo en si, sino la documentacion de rendimiento medida (prefill y generacion en tokens por segundo) y una advertencia explicita de calidad: el Q4_K_M alcanza un 92,6 % de coincidencia top-1 y una KLD media de 0,0207 frente al BF16 del modelo original, por debajo del umbral del 95 % que el propio autor considera aceptable para una cuantizacion anunciada. El autor recomienda usar Q8_0 o superior si se prioriza la fidelidad.

El modelo base Gemma 2 2B es un transformer decoder-only de 2,6 mil millones de parametros con 8.192 tokens de contexto y licencia Gemma Terms of Use. Su relevancia practica radica en que cabe en GPU de consumo y en equipos con memoria unificada, lo que permite ejecucion local en portatiles y mini-PCs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 2 2B) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 2B declara 8.192 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Google con 2,6 mil millones de parametros, entrenado sobre datos web, codigo y matematicas, con ajuste posterior de instrucciones (instruction tuning) y tecnicas de alineacion. La informacion proporcionada en este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos corresponden a la model card de `google/gemma-2-2b-it`, no a este mirror.

El fichero distribuido es una cuantizacion de 4 bits en formato K-quant (Q4_K_M) generada por bartowski, con uso de matriz de importancia (tag `imatrix`). El autor indica que no ha recuantizado, convertido ni reescrito la model card original de la cuantizacion: se limita a re-hostear los bytes y anadir mediciones. El repo ocupa 1,7 GB.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned.
- Razonamiento y respuesta a preguntas de proposito general.
- Generacion y explicacion de codigo (capacidad heredada del modelo base; no se documenta en esta ficha).
- Matematicas basicas y problemas de varios pasos (heredado del modelo base).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (el modelo base Gemma 2 2B es solo texto).

## Casos de uso

- Ejecucion local en portatiles y mini-PCs con memoria unificada: el fichero Q4_K_M de 1,7 GB cabe holgadamente en equipos como el Ryzen AI Max+ 395 con 64-128 GB de memoria compartida, permitiendo asistentes conversacionales sin conexion a la nube.
- Prototipado rapido de chatbots: el modelo instruction-tuned responde a instrucciones en castellano e ingles con latencia baja (30 tok/s de generacion en Strix Halo), adecuado para validar flujos conversacionales antes de pasar a modelos mayores.
- Clasificacion y extraccion de informacion en pipelines ligeros: con 2,6B parametros y cuantizacion de 4 bits, se puede desplegar en CPU o GPU integrada para tareas de etiquetado, resumen corto y reescritura.
- Generacion de codigo asistida en entornos con recursos limitados: util como autocompletado o explicacion de fragmentos en IDE, aunque el autor advierte que la calidad del Q4_K_M es inferior al umbral recomendado.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KLD y coincidencia top-1 frente a BF16, lo que lo convierte en referencia para medir el impacto de Q4_K_M en modelos de 2B.
- Despliegue en el motor 1bit: el autor documenta el comando `1bit serve -m gemma-2-2b-it-Q4_K_M.gguf --device hrx` para ejecutar el modelo sobre backend HRX (llama.cpp en el motor 1bit).
- Educacion e investigacion: modelo pequeno y de licencia permisiva para experimentos de fine-tuning, evaluacion de sesgos o estudios de eficiencia energetica en inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion y de throughput:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 92,6 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0207 | Mismo experimento |
| Umbral de calidad del autor | 95 % | Por debajo del cual no se recomienda como cuantizacion "anunciada" |
| Prefill pp512 (HRX, Strix Halo) | 1.235 ± 14 tok/s | llama-bench -p 512 -n 128 -r 3, 2026-11-27 |
| Generacion tg128 (HRX, Strix Halo) | 30 ± 2,7 tok/s | Mismo experimento |
| Prefill pp512 (Vulkan, retirado) | 2.429 tok/s | Medicion de 2026-09, backend eliminado |
| Generacion tg128 (Vulkan, retirado) | 39,4 tok/s | Mismo experimento |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB para el fichero Q4_K_M, mas overhead de contexto KV; en la practica entre 2 y 3 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). El autor ha medido sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, el motor 1bit (`1bit serve --device hrx`), y cualquier runtime compatible con GGUF (kobold.cpp, LM Studio). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: 30 tok/s de generacion y 1.235 tok/s de prefill medidos en Strix Halo con el backend HRX; 39,4 tok/s de generacion con el antiguo backend Vulkan. En GPU dedicada de gama alta el rendimiento sera sustancialmente mayor, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-2-2b-it-GGUF (1bit-MONSTER) | 2,6B | no disponible (8.192 en el base) | GGUF Q4_K_M | Gemma Terms of Use | Mirror de bartowski con metricas de calidad y rendimiento |
| bartowski/gemma-2-2b-it-GGUF | 2,6B | 8.192 | GGUF (multiples quants) | Gemma Terms of Use | Origen del fichero; ofrece Q8_0 y superiores recomendados por el autor |
| google/gemma-2-2b-it | 2,6B | 8.192 | safetensors (BF16) | Gemma Terms of Use | Modelo original; referencia de calidad |
| Llama 3.2 1B / 3B Instruct | 1,2B / 3,2B | 128K | GGUF, safetensors | Llama Community License | Alternativa de tamano similar con contexto mucho mayor |

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 92,6 % de coincidencia top-1 y KLD 0,0207 frente a BF16, por debajo del 95 % que el propio repositorio considera aceptable. Para uso en produccion se recomienda Q8_0 o superior.
- Licencia Gemma Terms of Use: uso comercial permitido con obligaciones de atribucion y sujeta a la Gemma Prohibited Use Policy; no es una licencia open source permisiva tipo Apache 2.0.
- Riesgo de alucinacion: modelo de 2,6B parametros, con tendencia a inventar datos en preguntas factuales o de conocimiento especializado.
- Contexto limitado: 8.192 tokens en el modelo base, insuficiente para documentos largos o conversaciones extensas sin tecnicas de recuperacion.
- Idiomas: no se documenta el conjunto de idiomas soportados en este repositorio; el modelo base esta orientado principalmente a ingles, con soporte multilingue limitado.
- Sesgos: hereda los sesgos de los datos de entrenamiento de Gemma 2; no hay evaluaciones de sesgo publicadas en esta informacion.
- Mirror sin garantias: el autor declara que no ha modificado los bytes de bartowski, pero no ofrece verificacion de integridad mas alla de la revision citada.
- Backend Vulkan retirado: las mediciones de 2.429 tok/s de prefill corresponden a un backend ya eliminado del motor 1bit; no son reproducibles en la version actual.
- Sin soporte de tool calling ni agentes documentado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-2-2b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Cuantizacion original: https://huggingface.co/bartowski/gemma-2-2b-it-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
