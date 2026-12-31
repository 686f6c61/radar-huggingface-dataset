# fjordcoder/printforge-cad-3b-sft-x2d

## Resumen

printforge-cad-3b-sft-x2d es un modelo de lenguaje de 3.000 millones de parámetros obtenido mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen2.5-Coder-3B-Instruct. Lo publica el usuario fjordcoder en Hugging Face y su nombre sugiere que está orientado a tareas de CAD e impresión 3D, aunque la model card no documenta el conjunto de datos de entrenamiento ni el objetivo declarado. El repositorio se creó el 27 de diciembre de 2026 y ocupa 0,4 GB.

El modelo se ha entrenado con TRL 1.20.0 sobre hardware a100-large mediante Hugging Face Jobs, lo que confirma un ajuste fino de una sola etapa (SFT) sobre el checkpoint instructivo de la familia Qwen2.5-Coder. Al heredar la arquitectura de Qwen2.5, se espera que mantenga las capacidades de generación de código y seguir instrucciones del modelo base, pero no hay información verificable sobre la composición de su dataset ni sobre su rendimiento en tareas específicas.

Es relevante ahora por su carácter de experimento ciudadano de ajuste fino en un nicho muy concreto (diseño asistido por ordenador), publicado de forma abierta con los pesos completos en safetensors. Al carecer de benchmarks, licencia explícita y documentación detallada, debe tratarse como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct); no disponible el detalle de cambios por SFT |
| Parametros totales | 3.000 millones (identificador con sufijo 3b; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (la del modelo base no se documenta aquí) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no hay GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card declara un campo "licence: license" sin concretar) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Qwen/Qwen2.5-Coder-3B-Instruct |
| Tecnica de ajuste | SFT con TRL 1.20.0 |
| Framework | Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0, Tokenizers 0.23.3 |
| Hardware de entrenamiento | Hugging Face Jobs, a100-large |

## Arquitectura y entrenamiento

La model card no describe cambios de arquitectura: el modelo es un ajuste fino SFT del checkpoint Qwen/Qwen2.5-Coder-3B-Instruct, por lo que hereda la arquitectura transformer decoder-only con atención causal de Qwen2.5. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o mezcla de expertos; el tamaño del repo (0,4 GB) es coherente con un checkpoint denso de 3B en bf16.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si existió una etapa de RLHF o DPO adicional. Solo se indica que se usó SFT (supervisión directa de respuestas) con TRL y que el entrenamiento se ejecutó en Hugging Face Jobs sobre a100-large. La etiqueta "x2d" del nombre, junto con "cad" y "printforge", apunta a un corpus orientado a CAD o impresión 3D, pero es una inferencia del nombre, no un dato confirmado por la model card.

## Capacidades

- Generación de texto y de código heredada del modelo base Qwen2.5-Coder: en principio puede producir código en lenguajes habituales (Python, C++, JavaScript, etc.), aunque no hay evaluación publicada.
- Seguimiento de instrucciones por chat: la model card incluye un ejemplo de `pipeline` con formato de mensajes conversacionales.
- Posible especialización en tareas de CAD e impresión 3D (sugerida por el nombre "printforge-cad-3b-sft-x2d"), no confirmada experimentalmente.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es una capacidad esperable del base, no verificada en este ajuste).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia a la programación en código de ingeniería: si el corpus de ajuste está bien construido, el modelo puede usarse para sugerir fragmentos de código numérico o de manipulación de mallas y geometrías en entornos como OpenSCAD, CadQuery o scripts de FreeCAD. Adecuado por el bajo coste computacional de un modelo de 3B, no por rendimiento demostrado.
- Generación de scripts paramétricos para impresión 3D: el modelo podría traducir descripciones en lenguaje natural a parámetros de impresión o a scripts de slicing, gracias a la base Coder; conviene validar la salida con un pipeline determinista.
- Laboratorio de investigación sobre ajuste fino SFT: el repo sirve como referencia reproducible de un pipeline TRL completo (versiones, hardware, script de uso) para que otros desarrolladores reproduzcan experimentos de doma de dominio con 3B en una A100.
- Prototipado académico en nichos técnicos: para investigadores que quieren comprobar hasta qué punto un SFT pequeño sobre un coder de 3B mejora el modelado de dominios como CAD, sin necesidad de un modelo de 70B.
- Integración en endpoints compatible con OpenAI: la etiqueta "endpoints_compatible" permite desplegarlo con un contrato de API estándar, útil para hacer pruebas de concepto en servicios internos con coste mínimo.
- Asistente conversacional de bajo coste en local: con cuantización int4/GGUF (a generar por el usuario a partir de los safetensors), puede correr en una GPU de consumo y servir como chat de apoyo sobre temas técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de CAD o impresión 3D.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6-8 GB en bf16 para pesos + overrides de KV cache (un modelo de 3B en bf16 ocupa ~6 GB de pesos). En fp8/int8 ~3,5 GB. En cuantización 4 bits (nativa no disponible en el repo, requiere convertir a GGUF) ~2-2,5 GB.
- GPU recomendadas: NVIDIA A100/H100 (adecuadas para servir con vLLM/TGI en producción experimental); NVIDIA RTX 4090, RTX 3090 o L40S en bf16; RTX 3060 Ti / L4 en int8.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más mediante GGUF Q4/Q5 (RTX 3070, RTX 4060, Apple Silicon M1 8 GB o superior).
- Opciones de despliegue: `transformers` con `pipeline` (tal como muestra la model card), Hugging Face Inference Endpoints (etiqueta endpoints_compatible), vLLM, TGI y llama.cpp/Ollama tras convertir a GGUF (no hay GGUF publicado).
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas. Esperable, a título orientativo a partir del tamaño, decenas de tokens por segundo en una RTX 4090 con bf16 en generación de un solo stream.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento | Notas |
|---|---|---|---|---|---|---|
| fjordcoder/printforge-cad-3b-sft-x2d | 3B | no disponible | no disponible | Hugging Face (safetensors) | sin benchmarks | SFT específico de CAD sugerido por el nombre |
| Qwen/Qwen2.5-Coder-3B-Instruct (base) | 3B | 32.768 tokens (según documentación pública de Qwen2.5) | Apache 2.0 (según documentación pública) | Hugging Face | benchmarks oficiales publicados por Qwen | Modelo base sobre el que se ajusta; más documentado |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 tokens (según documentación pública) | modelo abierto (según DeepSeek) | Hugging Face | benchmarks publicados | Alternativa más pequeña para código |
| Codestral-22B | 22B | 32.000 tokens (según documentación pública) | licencia propia no comercial/limitada | Hugging Face | benchmarks publicados | Alternativa de mayor tamaño y mayor calidad de código |

## Limitaciones y advertencias

- Documentación mínima: no hay licencia explícita (solo "licence: license"), ni idiomas, ni tamaño de dataset, ni número de epochs. No se debe asumir uso comercial sin consultar al autor.
- Riesgo de alucinación heredado del base: sin evaluación posterior al SFT, no hay evidencia de que haya mejorado la fidelidad factual; los scripts generados (por ejemplo, de CAD o impresoras 3D) deben revisarse antes de ejecutarse.
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden identificar sesgos específicos introducidos por el fine-tuning.
- Contexto e idiomas no documentados: conviene validar la ventana de contexto real del base antes de usarlo en casos con contexto largo.
- Posible sobreajuste o degradación del modelo base: un SFT de un solo dominio puede reducir capacidades generales si el dataset es muy estrecho; no hay evaluación en benchmarks para comprobarlo.
- Estado experimental: 0 descargas y 0 likes en el momento de la consulta; repo creado hace pocos días (27/12/2026) y actualizado un día después. No está validado por la comunidad.
- No hay versiones GGUF publicadas: para usar en llama.cpp/Ollama será necesario convertir y cuantizar los safetensors a partir de la librería `transformers` o de scripts de conversión, con los errores de fidelidad que eso conlleva.
- Los avisos de hardware de A100 para entrenamiento no implican requisitos de inferencia: para inferencia el modelo es de 3B y puede ejecutarse en GPUs de consumo tras cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/fjordcoder/printforge-cad-3b-sft-x2d
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
