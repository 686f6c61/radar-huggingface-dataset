# mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF

## Resumen

Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored, publicada por mradermacher. Se trata de una variante "uncensored" (sin las capas de rechazo y alineamiento tipicas del modelo base) del supuesto Gemma 4 de Google, con aproximadamente 19.520 millones de parametros totales segun los safetensors del repositorio original. El sufijo A4.20B sugiere una arquitectura de mezcla de expertos (MoE) con unos 4.200 millones de parametros activos por token, aunque esta informacion no se confirma en la documentacion disponible.

El interes de esta ficha radica en que es una compilacion de cuantizaciones GGUF (desde IQ1_S hasta Q6_K) generada con imatrix, lo que permite ejecutar un modelo de ~20B en hardware de consumo con perdida de calidad controlada. El repositorio ocupa 141 GB en total porque incluye todos los niveles de cuantizacion disponibles.

La model card es extremadamente escueta: solo indica que son "weighted/imatrix quants" del modelo de Nitral-AI y lista los tipos de cuantizacion producidos. No hay informacion sobre licencia, idiomas, contexto, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE con ~4.2B activos; sin confirmar) |
| Parametros totales | 19.520.941.406 (~19,5B) |
| Parametros activos | ~4.200.000.000 (inferido del sufijo A4.20B, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (conversion desde safetensors HF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la documentacion proporcionada. El nombre del modelo (Gemma-4-20B-A4.20B) sigue la convencion de nomenclatura de modelos MoE (Mixture of Experts), donde "A4.20B" indicaria los parametros activos por token. Esto es coherente con una arquitectura transformer con capas de mezcla de expertos dispersas, pero no se confirma en la informacion disponible.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO), ni si el modelo "uncensored" fue producido mediante fine-tuning sobre el modelo base, abliteration (ablacion de direcciones de rechazo) u otra tecnica. El modelo original es Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored, y esta publicacion es unicamente una conversion y cuantizacion del mismo. Las cuantizaciones se han generado con imatrix (importance matrix), lo que mejora la calidad respecto a cuantizaciones naive a igual tamano.

## Capacidades

- Generacion de texto conversacional (el tag "conversational" aparece en el repositorio).
- Se asume capacidad de razonamiento, codigo y matematicas por su naturaleza de modelo tipo Gemma 4, aunque no se documenta explicitamente.
- Comportamiento "uncensored": se espera menor tendencia a rechazar peticiones, aunque no se detalla el alcance.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Compatibilidad con endpoints (tag "endpoints_compatible"): compatible con despliegue via Hugging Face Inference Endpoints en formato GGUF.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo de ~19,5B en GPUs con 12-16 GB de VRAM o incluso en CPU con suficiente RAM, gracias a la reduccion de tamano del formato GGUF.
- Prototipado de aplicaciones conversacionales: el tag "conversational" y la naturaleza "it" (instruction-tuned) permiten usar el modelo en chatbots de prueba con llama.cpp u Ollama sin necesidad de infraestructura cloud.
- Investigacion sobre alineamiento y censura: al ser una variante "uncensored", sirve para estudiar diferencias de comportamiento respecto al modelo base en tareas de rechazo, sesgo y seguridad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del equipo, adecuado para prototipos con informacion sensible.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de 20 niveles de cuantizacion, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K en tareas concretas.
- Fine-tuning ligero o destilacion: los pesos GGUF no son ideales para entrenamiento, pero el modelo original en safetensors (Nitral-AI) puede servir como base para LoRA sobre el que luego generar nuevas cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y ~19,5B parametros):
  - IQ1_S / IQ2_XXS: ~4-6 GB, calidad muy degradada.
  - Q3_K_M / IQ3_M: ~9-10 GB, cabe en GPUs de 12 GB.
  - Q4_K_M / IQ4_XS: ~12-13 GB, cabe en RTX 4070 Ti / 4080 / 4090.
  - Q5_K_M: ~14-15 GB, requiere 16 GB o descarga parcial a RAM.
  - Q6_K: ~16-17 GB, requiere 24 GB (RTX 3090/4090, A10, L4).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K; RTX 4080/4070 Ti (16 GB) para Q5_K_M; RTX 3060 12 GB para Q3_K_M; A100/H100 solo si se necesita alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de modelos con 12 GB o mas segun cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama (previa importacion del GGUF), LM Studio, text-generation-webui, vLLM (soporte GGUF limitado), Hugging Face Inference Endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles; dependen fuertemente del hardware y de si se usa offload a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF (este) | ~19,5B (MoE ~4,2B activos, sin confirmar) | No disponible | No disponible | GGUF | Variante uncensored, cuantizaciones imatrix |
| Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored | ~19,5B | No disponible | No disponible | Safetensors | Modelo fuente de esta cuantizacion |
| Gemma 3 27B (referencia publica de Google) | 27B | 128K | Gemma license | Safetensors, GGUF | Modelo denso, no MoE, con licencia conocida |
| Mistral Small 3 (24B) | 24B | 32K | Apache 2.0 | Safetensors, GGUF | Alternativa densa con licencia permisiva |

La comparativa con Gemma 3 27B y Mistral Small 3 se ofrece como referencia de categoria (modelos de ~20-30B), ya que no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no se puede garantizar uso comercial sin consultar la licencia del modelo base (Gemma 4) y del modelo de Nitral-AI.
- Al ser una variante "uncensored", es probable que el modelo genere contenido que el modelo base rechazaria; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion desconocido pero esperable en modelos de este tamano; no hay evaluaciones publicadas.
- La informacion sobre arquitectura, contexto e idiomas es incompleta; se recomienda validar el modelo en tareas concretas antes de produccion.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- El repositorio ocupa 141 GB; descargar solo el archivo de la cuantizacion deseada, no el repo completo.
- El modelo original (Gemma 4) tiene terminos de uso de Google que pueden aplicar en cascada; verificar antes de redistribuir.
- No hay garantia de soporte de tool calling ni de agentes; probar antes de integrar en pipelines.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF
- Modelo fuente: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- Repositorio de llama.cpp (runtime recomendado para GGUF): https://github.com/ggerganov/llama.cpp
- Documentacion de Ollama: https://github.com/ollama/ollama
