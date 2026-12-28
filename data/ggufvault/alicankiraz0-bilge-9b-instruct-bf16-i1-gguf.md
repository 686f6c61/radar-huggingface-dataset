# ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF

## Resumen

AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF es la version cuantizada en formato GGUF del modelo instructivo AlicanKiraz0-Bilge-9B-Instruct-BF16, publicada por el usuario ggufvault. El modelo original deriva de la linea BILGEM-AI/Bilge-9B-base y emplea la arquitectura Qwen3ForCausalLM con 9.031.693.312 parametros (aproximadamente 9,03B). Esta pensado para generacion de texto conversacional en turco, segun el unico idioma declarado en los metadatos (tr).

La aportacion concreta de este repositorio es ofrecer una cuantizacion IQ4_XS generada con iMatrix (perfil tensor-protected, corpus de calibracion bartowski_v6) optimizada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El archivo IQ4_XS ocupa 5,49 GB y requiere aproximadamente 6,7 GB de RAM o VRAM, lo que permite desplegar un modelo de 9B en GPU de consumo con 8 GB de memoria.

Es relevante para desarrolladores que necesiten un asistente conversacional en turco con ventana de contexto de 40.960 tokens y deseo de ejecucion local sin depender de API en la nube. La licencia es "other", por lo que las condiciones de uso comercial deben consultarse en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix, ~4,25 bpw, perfil kaggle_27b_q8 con proteccion Q8_0 en embeddings y salida) |
| Idiomas soportados | turco (tr) |
| Licencia | other |
| Formato de pesos | GGUF (archivo unico de 5,49 GB); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Qwen3ForCausalLM, un transformer causal estandar con atencion de contexto largo hasta 40.960 tokens. Al tratarse de un modelo denso de 9,03B, todos los parametros se activan en cada token generado, sin mecanismo de mezcla de expertos.

Sobre el entrenamiento del modelo base (AlicanKiraz0-Bilge-9B-Instruct-BF16, descendiente de BILGEM-AI/Bilge-9B-base) la informacion disponible no detalla numero de tokens de preentrenamiento, composicion del dataset ni si se aplicaron fases de RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: ggufvault genero los pesos IQ4_XS mediante llama.cpp con calibracion iMatrix usando el corpus bartowski_v6, un mix estratificado que combina bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientado a cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. La plantilla de chat es ChatML, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`, compatible con la opcion `--jinja` de llama.cpp.

## Capacidades

- Generacion de texto conversacional en turco con plantilla ChatML.
- Razonamiento multi-turno con ventana de contexto de hasta 40.960 tokens.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` incluido en la plantilla de chat del autor.
- Capacidad de codigo y matematicas heredada del modelo base, cuyo entrenamiento instructivo incluye datos de gsm8k y Python (segun la calibracion y las cifras del modelo base).
- Uso como endpoint compatible con la API de Hugging Face (etiqueta endpoints_compatible) y despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad multimodal: no disponible.
- Capacidad de audio: no disponible.

## Casos de uso

- Atencion al cliente en turco: el modelo puede mantener conversaciones multi-turno con hasta 40.960 tokens de contexto, suficiente para incluir politicas de empresa, historial de tickets y datos del pedido en el prompt de sistema.
- Asistente de soporte tecnico local en el portatil del desarrollador: con 6,7 GB de RAM/VRAM minimos y el formato GGUF IQ4_XS, se ejecuta en una GPU de consumo de 8 GB mediante Ollama o LM Studio sin conexion a internet.
- Integracion en pipelines de automatizacion con tool calling: la plantilla ChatML admite llamadas a funciones en formato JSON, lo que permite conectar el modelo con APIs internas (calendario, busqueda, bases de datos) desde Open WebUI o llama.cpp.
- Generacion y explicacion de codigo en Python: el modelo base se entreno con datos instructivos que incluyen code_instructions_18k_alpaca y gsm8k, lo que ayuda a tareas de scripting y explicacion de fragmentos.
- Prototipado de asistentes conversacionales de bajo coste: el archivo unico de 5,49 GB facilita distribuciones reproducibles en equipos de desarrollo sin infraestructura de GPU de datacenter.
- Evaluacion de modelos cuantizados como referencia: el repositorio documenta el perfil de calibracion (bartowski_v6) y las cifras del modelo base, lo que permite usar esta cuantizacion para medir la perdida de calidad frente al BF16 en tareas de chat y matematicas.

## Benchmarks y rendimiento

El autor publica en el modelo base (BF16) una imagen con dos cifras agregadas: Instruct 69,55 % y Base 59,29 %. No se detalla en la informacion disponible a que benchmark corresponde cada porcentaje ni se ofrecen resultados desglosados por tarea (MMLU, HumanEval, GSM8K u otros) ni mediciones de la version IQ4_XS.

| Modelo | Metrica publicada | Valor |
|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-BF16 (instruct) | Agregado (benchmark no especificado) | 69,55 % |
| AlicanKiraz0-Bilge-9B-Instruct-BF16 (base) | Agregado (benchmark no especificado) | 59,29 % |
| Version IQ4_XS (este repo) | no disponible | no disponible |

No se han publicado resultados de benchmarks desglosados en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima para la cuantizacion IQ4_XS: aproximadamente 6,7 GB (el archivo pesa 5,49 GB).
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); modelos de datacenter A100 y H100 sobradamente capaces, aunque el modelo es de 9B y suele ejecutarse en GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con IQ4_XS. En tarjetas de 6 GB solo con cuantizaciones de menor bit-depth no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos los tags del repo lo confirman) y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Descarga: `hf download ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF --include "AlicanKiraz0-Bilge-9B-Instruct-BF16.i1-IQ4_XS.gguf" --local-dir ./`

## Comparativa con modelos similares

La informacion disponible no incluye tablas comparativas con alternativas, por lo que no se pueden aportar cifras de otros modelos. Se indica "no disponible" en lugar de estimar datos.

| Aspecto | Este modelo (IQ4_XS) | Alternativas |
|---|---|---|
| Parametros | 9,03B | no disponible |
| Contexto | 40.960 tokens | no disponible |
| Licencia | other | no disponible |
| Disponibilidad | GGUF en Hugging Face; versiones Q8_0/Q6_K/Q5_K_M/Q4_K_M en ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF | no disponible |

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial no se detallan en el README y deben revisarse en el modelo base (AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16).
- Idioma unico declarado: turco. El rendimiento en castellano, ingles u otros idiomas no esta documentado y debe evaluarse empiricamente.
- La cuantizacion IQ4_XS a ~4,25 bpw introduce perdida de precision frente al BF16; no se han publicado comparaciones cuantitativas del impacto en calidad.
- Riesgo de alucinacion inherente al modelo base; no se documentan tecnicas de mitigacion.
- El modelo base tiene muy poca traccion en el Hub (0 descargas, 0 likes en el momento de la consulta) y no hay evaluaciones independientes publicadas.
- Sesgos conocidos: no disponibles.
- Capacidades multimodales y de audio: no disponibles; solo genera texto.
- Aunque la ficha del modelo base menciona un modo de razonamiento tipo "thinking" en los tags (por la arquitectura Qwen3), la informacion proporcionada no detalla su comportamiento tras la cuantizacion; verifique el formato de prompt en el repo base antes de usarlo en produccion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF
- Archivo IQ4_XS: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF/blob/main/AlicanKiraz0-Bilge-9B-Instruct-BF16.i1-IQ4_XS.gguf
- Version estandar K-Quants: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF
- Modelo base: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16
- Modelo upstream: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
