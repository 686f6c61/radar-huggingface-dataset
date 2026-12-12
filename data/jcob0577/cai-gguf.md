# JCob0577/CAI-gguf

## Resumen

CAI es un ajuste fino (fine-tuning) mediante LoRA sobre el modelo base Qwen/Qwen3-8B-Base, desarrollado por el usuario JCob0577 y publicado en Hugging Face como pesos cuantizados en formato GGUF para su uso con llama.cpp. Se trata de una "research preview" etiquetada como v0.0.1, es decir, un sistema experimental y no un producto terminado ni listo para producción. El modelo conserva la arquitectura y el tamaño del Qwen3-8B original: 8.190.735.360 parámetros totales.

El propósito declarado del modelo es ofrecer respuestas en el ámbito de la fe y la doctrina católica, aunque el propio autor advierte explícitamente que CAI no es una fuente de autoridad doctrinal ni sustituye al magisterio de la Iglesia. El repositorio contiene únicamente los pesos cuantizados (5,0 GB), no los pesos en precisión completa ni los safetensors del adaptador LoRA original.

Su relevancia actual es limitada: se publica como experimento de ajuste fino sobre Qwen3 con licencia Apache 2.0, sin métricas de evaluación publicadas, sin datos de idiomas declarados y sin descargas ni interacciones registradas. Resulta útil como ejemplo de pipeline de fine-tuning con PEFT y TRL sobre una base Qwen3 y de conversión a GGUF, más que como modelo listo para integrar en un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF; se menciona explicitamente q4_k_m (cai-merged.q4_k_m.gguf) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base (revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4`), un transformer decoder-only de aproximadamente 8,19 mil millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA segun la informacion de procedencia de la model card: 1 epoca, 85.266 pasos, con un `val_loss` final de 3,0134. El entrenamiento se ejecuto entre el 15 de noviembre de 2026 y el 12 de diciembre de 2026, utilizando PEFT 0.21.3, TRL 0.29.1 y Torch 2.6.0+cu124.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectonicas propias: el modelo hereda las caracteristicas del Qwen3-8B-Base. La unica particularidad tecnica documentada es la publicacion de los pesos fusionados y cuantizados a GGUF (q4_k_m) para inferencia con llama.cpp y Ollama.

## Capacidades

- Generacion de texto en ingles (la model card esta redactada en ese idioma), orientada a contenido de tematica catolica.
- Conversacion y respuesta a preguntas sobre fe y doctrina, con la advertencia explicita del autor de que no constituye autoridad doctrinal.
- Inferencia local mediante llama.cpp (`llama-cli`) y Ollama, segun los ejemplos de la model card.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento en la informacion disponible.
- El soporte multilingue no esta declarado; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Experimentacion con fine-tuning sobre Qwen3: sirve como referencia de un pipeline completo (LoRA con PEFT y TRL, fusion de pesos y conversion a GGUF) para desarrolladores que quieran replicar el proceso con su propio dataset.
- Pruebas de inferencia local en hardware de consumo: al estar cuantizado en q4_k_m y ocupar unos 5 GB, puede ejecutarse con llama.cpp u Ollama en equipos con GPU modesta o incluso solo CPU, lo que facilita la evaluacion sin infraestructura dedicada.
- Prototipado de asistentes tematicos de nicho: permite explorar la viabilidad de un asistente conversacional especializado en un dominio concreto (en este caso, tematica catolica) antes de invertir en un ajuste fino mas maduro.
- Evaluacion comparativa de calidad de ajustes finos: al derivar de un base conocido (Qwen3-8B-Base), permite medir cuanto aporta el ajuste LoRA frente al modelo original en tareas del dominio.
- Docencia y demostraciones: util para ilustrar en clase o talleres las limitaciones de un modelo en fase de research preview y la importancia de las advertencias de uso.
- Integracion en entornos de prueba con API compatible: gracias al tag `endpoints_compatible`, puede desplegarse en infraestructura de inferencia que acepte el formato de endpoints para validar flujos de integracion, siempre en contexto de pruebas y no de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en q4_k_m: aproximadamente 5-6 GB para los pesos, mas overhead de contexto KV; en la practica, unos 6-8 GB para ventanas de contexto moderadas.
- GPU recomendadas: tarjetas consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para la cuantizacion q4_k_m; para precisiones mayores o contextos largos, GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM usando q4_k_m; tambien puede ejecutarse en CPU con llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante Modelfile, segun la model card) y, por el tag `endpoints_compatible`, servidores de inferencia compatibles con endpoints. No se documenta soporte especifico de vLLM o TGI para este repositorio GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CAI (este modelo) | 8,19 B | No disponible | Apache 2.0 | GGUF (q4_k_m) | Fine-tuning LoRA de Qwen3-8B-Base, research preview, sin benchmarks |
| Qwen/Qwen3-8B-Base | 8,19 B | No disponible en esta ficha | Apache 2.0 | Safetensors y otros | Modelo base original; CAI deriva de el |
| Qwen3-8B (instruct, si existe publicacion oficial) | 8,19 B aprox. | No disponible en esta ficha | Apache 2.0 | Safetensors, GGUF | Variante instruida del mismo tamano; no se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo verificables en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El propio autor la califica como "research preview" (v0.0.1): no es un sistema terminado ni apto para produccion.
- Riesgo de alucinacion reconocido explicitamente, incluido en materias doctrinales; el autor indica que las respuestas no son consejo pastoral ni autoridad doctrinal.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base.
- No se declaran idiomas soportados; la model card esta en ingles y no hay garantia de calidad en castellano u otros idiomas.
- No se documenta la composicion del dataset de entrenamiento, lo que impide evaluar sesgos potenciales; cabe esperar sesgos derivados tanto de Qwen3-8B-Base como de los datos de ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y desaconseja su uso en produccion en el estado actual.
- Solo se distribuyen pesos GGUF cuantizados (q4_k_m); no hay safetensors ni adaptador LoRA publicados en este repositorio, lo que limita la reutilizacion y el reentrenamiento.
- El repositorio no registra descargas ni interacciones, por lo que no hay senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JCob0577/CAI-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Revision del modelo base: 49e3418fbbbca6ecbdf9608b4d22e5a407081db4
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
