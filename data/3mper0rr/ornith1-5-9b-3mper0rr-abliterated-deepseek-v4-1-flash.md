# 3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash

## Resumen

Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash es un ajuste fino por QLoRA del checkpoint abliterated de Ornith 1.5 9B, publicado por el usuario 3MPER0RR. El modelo combina destilacion de razonamiento general desde DeepSeek V4 y de programacion competitiva desde DeepSeek V4.1 Flash, con el objetivo de mejorar las capacidades de cadena de pensamiento y resolucion de problemas algorítmicos en un modelo de 9.000 millones de parametros.

El autor parte de una checkpoint previa "abliterated" (orientada a reducir rechazos en la generacion) y aplica un entrenamiento supervisado de una epoca sobre 13.721 muestras (13.035 de entrenamiento y 686 de validacion), fusionando despues el adaptador QLoRA en los pesos BF16 para producir un modelo autonomo. La ficha se publica con pesos Safetensors y cuantizaciones GGUF (BF16, Q8_0 y Q4_K_M), ademas de un proyector de vision separado (`mmproj`), lo que sugiere soporte multimodal de imagen y texto, aunque la model card no detalla la arquitectura multimodal.

La relevancia actual reside en que ofrece una alternativa local de tamano medio, con licencia Apache 2.0, orientada a tareas de razonamiento y programacion competitiva, y con cuantizaciones listas para desplegar en hardware de consumo. No obstante, se trata de una publicacion de investigacion con informacion tecnica incompleta: no se detalla la arquitectura exacta, los datos de benchmarks ni el comportamiento multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Ornith 1.5 9B; el entrenamiento menciona atencion completa, Gated DeltaNet y proyecciones MLP) |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens durante el ajuste fino; contexto nativo no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); Safetensors BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Ornith 1.5 9B en su version abliterated, un backbone del que solo se indica que el ajuste fino afecto a proyecciones de atencion completa, Gated DeltaNet y MLP. La mencion a Gated DeltaNet sugiere una arquitectura hibrida con capas de estado recurrente o atencion lineal junto a atencion completa, pero la model card no ofrece una descripcion arquitectonica completa ni el numero de capas, dimensiones o cabezas.

El ajuste fino se realizo con QLoRA en una sola epoca: rango 16, alpha 32, tasa de aprendizaje 1e-4, batch efectivo de 8 y longitud maxima de secuencia de 4.096 tokens. El conjunto de datos consta de 13.721 muestras (13.035 de entrenamiento y 686 de validacion) procedentes de dos datasets destilados de DeepSeek: `Jackrong/DeepSeek-V4-Distill-8000x` (razonamiento general e instrucciones) y `Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill` (programacion competitiva). El adaptador QLoRA se fusiono en los pesos BF16 base para producir un checkpoint autonimo. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en ingles.
- Razonamiento y cadena de pensamiento (chain-of-thought) segun las etiquetas y el entrenamiento destilado.
- Programacion, con enfasis en programacion competitiva y razonamiento algoritmico.
- Capacidad multimodal de imagen y texto: la pipeline declarada es `image-text-to-text` y se publica un proyector de vision `mmproj` en GGUF, aunque no se detalla su funcionamiento.
- Compatibilidad con endpoints del hub (`endpoints_compatible`).
- No se documenta explicitamente soporte de tool calling, function calling, agentes, modo pensamiento con etiquetas think ni audio.

## Casos de uso

- Asistente de programacion competitiva: el modelo se ha ajustado sobre problemas de CodeContests y Codeforces, por lo que puede plantear soluciones y razonamientos algorítmicos paso a paso en un entorno local.
- Generacion de codigo en entornos de desarrollo: puede integrarse en asistentes o plugins de edicion para proponer funciones y explicar su logica, siempre que el contexto se mantenga dentro de los 4.096 tokens del ajuste fino.
- Tutor de razonamiento matematico y logico: la destilacion de DeepSeek V4 aporta ejemplos de cadenas de pensamiento que pueden usarse para explicar soluciones de forma estructurada.
- Prototipado de aplicaciones conversacionales en ingles: con licencia Apache 2.0 y cuantizaciones GGUF, se puede desplegar un chatbot local para pruebas internas sin coste de API.
- Evaluacion de modelos abliterated: util para investigadores que estudian el efecto de la abliteracion sobre el comportamiento y la seguridad del modelo, comparando con el checkpoint base.
- Clasificacion o asistencia sobre imagenes en flujos de texto: el proyector de vision permite experimentar con entradas imagen-texto en tareas como descripcion o respuesta a preguntas visuales simples, aunque el soporte no esta documentado en detalle.
- Generacion de explicaciones tecnicas para documentacion: el modelo puede redactar resumenes y explicaciones de conceptos de programacion en ingles, con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 18 GB para los pesos (16,690 GiB en GGUF BF16) mas overhead de contexto.
- VRAM estimada en Q8_0: aproximadamente 9 GB para los pesos (8,873 GiB) mas overhead.
- VRAM estimada en Q4_K_M: aproximadamente 5,3 GB para los pesos (5,291 GiB) mas overhead.
- Proyector de vision BF16 adicional: 0,858 GiB.
- GPU recomendadas: A100 40 GB o H100 para BF16; RTX 4090 (24 GB) para BF16 o Q8_0; GPUs de 8-12 GB para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8 GB o superiores; Q8_0 en 12 GB o superiores; BF16 en 24 GB.
- Opciones de despliegue: Transformers con `attn_implementation="sdpa"`, llama.cpp y Ollama para GGUF; vLLM y TGI no estan verificados con este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash | 9B (no verificado) | 4.096 tokens en ajuste fino; nativo no disponible | Apache 2.0 | Hugging Face (Safetensors y GGUF) |
| Ornith1.5-9B-3MPER0RR-abliterated (base) | 9B (no verificado) | No disponible | No disponible | Hugging Face |
| Ornith 1.5 9B (original) | 9B | No disponible | No disponible | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo parte de una checkpoint abliterated, lo que puede reducir los mecanismos de rechazo y aumentar la probabilidad de respuestas inapropiadas o inseguras.
- No hay evaluaciones publicadas de sesgos, toxicidad ni alucinacion; el riesgo de alucinacion en tareas fuera del dominio de entrenamiento es desconocido.
- El soporte de idiomas se limita al ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto utilizada en el ajuste fino es de 4.096 tokens; no se garantiza el comportamiento con contextos mayores aunque el modelo base los soporte.
- La capacidad multimodal (imagen-texto) se insinua por la pipeline y el proyector `mmproj`, pero no hay documentacion sobre su funcionamiento ni su calidad.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se presenta como investigacion y experimentacion; se recomienda revisar la procedencia de los datasets destilados y sus licencias (MIT, CC-BY-SA-4.0/Apache-2.0) antes de usarlo en produccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash
- Modelo base (abliterated): https://huggingface.co/3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated
- Ornith 1.5 9B original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset DeepSeek-V4-Distill-8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Dataset GLM-5.1-Reasoning-1M-Cleaned: https://huggingface.co/datasets/Jackrong/GLM-5.1-Reasoning-1M-Cleaned
- Dataset GLM-5.1-1000000x: https://huggingface.co/datasets/Kassadin88/GLM-5.1-1000000x
- Dataset KIMI-K2.5-1000000x: https://huggingface.co/datasets/ianncity/KIMI-K2.5-1000000x
- Dataset NVIDIA Nemotron-RL-coding-competitive_coding: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Dataset DeepMind CodeContests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset Open-R1 Codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Aviso de investigacion: https://huggingface.co/3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash/blob/main/Disclaimer.md
