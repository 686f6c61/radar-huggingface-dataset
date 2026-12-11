# Kaenon/furkanoguzay-Bilge-9B-base-GGUF

## Resumen

furkanoguzay-Bilge-9B-base-GGUF es una cuantizacion comunitaria en formato GGUF del modelo BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica y matematicas aplicadas del consejo cientifico y tecnologico de Turquia). El modelo original es un transformer decoder-only de tipo Qwen3ForCausalLM con 9.030 millones de parametros y un vocabulario BPE de 144.000 tokens orientado prioritariamente al turco. Esta version GGUF, empaquetada por el usuario Kaenon (furkanoguzay), aplica una cuantizacion Q4_K_M que reduce el peso a 5,75 GB, permitiendo ejecutar el modelo integramente en GPUs de 8 GB de VRAM.

El modelo base es un modelo preentrenado de completacion (base, no instruction-tuned), lo que significa que no sigue instrucciones de forma nativa y esta pensado para generacion de texto autoregresiva, fine-tuning posterior o tareas de continuacion de texto. La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 9B en hardware de consumo mediante Ollama o llama.cpp, algo especialmente interesante para la comunidad turca de IA open source y para investigadores que necesitan un modelo con fuerte cobertura del turco sin infraestructura de datacenter.

La cuantizacion ha sido verificada por el autor en Ollama 0.40.21 (runner llamacpp, CUDA) con offload completo en una RTX 5060 Laptop de 8 GB. No obstante, se trata de un empaquetado independiente no oficial, no respaldado ni certificado por TÜBİTAK BİLGEM, y sujeto a la licencia Bilge Community 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 9,03B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (mayoritariamente Q4_K, con Q6_K en token_embd, output y capas alternas; F32 en RMSNorm y QK-norm) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Bilge Community License Agreement de TÜBİTAK) |
| Formato de pesos | GGUF (archivo furkanoguzay-bilge-9b-base-q4_k_m.gguf, 5,75 GB) |
| Vocabulario | BPE de 144.000 tokens, orientado a turco |
| Modelo base | BILGEM-AI/Bilge-9B-base (BF16 safetensors) |
| Precisión original | BF16 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atencion por cabezas y normalizacion RMSNorm y QK-norm. El repositorio GGUF no documenta el numero de capas, dimensiones ocultas ni numero de cabezas de atencion, por lo que esos datos no estan disponibles en la informacion proporcionada. El vocabulario BPE de 144.000 tokens esta disenado con prioridad al turco, lo que reduce el numero de tokens necesarios para representar texto en ese idioma en comparacion con vocabularios multilingues genericos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Al tratarse de un modelo base (no chat), no se espera un ajuste por preferencias humanas orientado a seguir instrucciones. La innovacion tecnica destacable de este repositorio concreto es el proceso de conversion: se uso un conversor GGUF personalizado en Node.js que implementa los layouts de bloque de ggml y la pre-tokenizacion llama-bpe, partiendo de los safetensors BF16 oficiales, con verificacion funcional en Ollama.

## Capacidades

- Generacion de texto autoregresiva y completacion de texto en turco e ingles.
- Continuacion de prompts y finalizacion de frases, parrafos y documentos.
- Base solida para fine-tuning supervisado y ajuste de instrucciones posterior.
- Cobertura linguistica prioritaria del turco gracias a su vocabulario de 144.000 tokens.
- Soporte de tool calling / function calling: no disponible de forma nativa (modelo base sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Fine-tuning para tareas especificas en turco: al ser un modelo base, sirve como punto de partida para ajuste supervisado en clasificacion, resumen o extraccion de informacion en turco, aprovechando su vocabulario especializado.
- Generacion de texto asistida en local: escritura de borradores, continuacion de articulos y generacion de contenido en turco en equipos con GPU de 8 GB mediante Ollama.
- Prototipado de investigacion en PLN turca: evaluacion de modelos de 9B en tareas de lenguaje sin depender de infraestructura cloud, con la ventaja de ejecucion 100% local.
- Completacion de codigo y texto tecnico bilingue: aunque no esta especializado en codigo, puede usarse para autocompletar documentacion o comentarios en turco e ingles.
- Base para pipelines de generacion en produccion ligera: integracion via API de Ollama (/api/generate) en servicios internos que requieran generacion de texto en turco con baja latencia y sin coste de API externa.
- Educacion y demostraciones: despliegue en portatiles con GPU consumer para ensenar conceptos de LLM y cuantizacion a estudiantes, gracias a su tamano manejable y su formato GGUF.
- Investigacion sobre cuantizacion: comparacion del rendimiento del modelo en Q4_K_M frente al BF16 original para estudiar la degradacion por cuantizacion en modelos centrados en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,75 GB para el archivo Q4_K_M, mas overhead de contexto y KV cache; viables en GPUs de 8 GB.
- GPU recomendadas: RTX 5060 Laptop 8 GB (verificada por el autor con offload 100% en CUDA), RTX 4060/4070 8 GB, RTX 3060 12 GB, RTX 4090 24 GB, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM.
- Opciones de despliegue: Ollama (verificado en 0.40.21), llama.cpp, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; el autor solo confirma ejecucion con offload completo en GPU, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| furkanoguzay-Bilge-9B-base-GGUF | 9,03B | no disponible | tr, en | bilge-community-1.0 | GGUF Q4_K_M |
| BILGEM-AI/Bilge-9B-base (original) | 9,03B | no disponible | tr, en | bilge-community-1.0 | safetensors BF16 |
| Qwen3 8B (referencia de arquitectura) | ~8B | no disponible | multilingue | Apache 2.0 (segun modelo original) | safetensors, GGUF |
| Modelos turcos de 7-9B de la comunidad | ~7-9B | no disponible | tr, en | variable | variable |

La comparativa con alternativas de la misma categoria queda limitada porque la informacion proporcionada no incluye datos de rendimiento ni de contexto del modelo base. La principal diferencia frente al original es el formato y tamano (5,75 GB frente a BF16), con la contrapartida de una posible perdida de precision por cuantizacion.

## Limitaciones y advertencias

- Modelo base, no instruction-tuned: no sigue instrucciones de forma fiable; el Modelfile incluido anade una plantilla few-shot de dialogo en turco, pero no convierte el modelo en un asistente entrenado.
- Riesgo de alucinacion: como todo modelo generativo preentrenado, puede producir texto plausible pero factualmente incorrecto.
- Sesgos conocidos: no documentados en la informacion disponible; el sesgo dependera del corpus de entrenamiento del modelo base, no descrito.
- Limitaciones de idioma: aunque soporta ingles, esta optimizado para turco; el rendimiento en otros idiomas no esta garantizado.
- Longitud de contexto: no documentada; conviene verificar el valor real antes de usarlo en produccion con prompts largos.
- Licencia restrictiva: bilge-community-1.0 y la politica de marcas de TÜBİTAK Bilge pueden limitar el uso comercial y el uso del nombre; es necesario revisar LICENSE, NOTICE y TRADEMARK.md.
- Empaquetado no oficial: no esta respaldado ni certificado por TÜBİTAK BİLGEM; para produccion critica conviene validar frente al modelo original en BF16.
- Cuantizacion Q4_K_M: introduce degradacion respecto al BF16 original; no se han publicado evaluaciones comparativas de calidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaenon/furkanoguzay-Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
