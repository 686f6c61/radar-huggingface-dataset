# HyperionGrayAI/cybermodels-crypto-tls-8b

## Resumen

HyperionGrayAI/cybermodels-crypto-tls-8b (v0.4) es un adaptador LoRA de especializacion en seguridad defensiva sobre el modelo base Qwen/Qwen3-8B, desarrollado por HyperionGrayAI. Su tematica concreta es la criptografia aplicada y el endurecimiento de TLS 1.3: disciplina de nonces en esquemas AEAD, hashing de contrasenas, verificacion en tiempo constante, configuracion de TLS 1.3 y gestion de claves. No es un modelo independiente, sino un PEFT que se aplica sobre los pesos de Qwen3-8B.

El adaptador se entreno con una tecnica denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", con adaptacion rank-8 sparse en `lm_head`, y se distribuye acompanado de un indice offline de recuperacion SQLite FTS5 (`references.sqlite`), puntuaciones de evaluacion held-out y un LoRA en formato GGUF v3 para `llama.cpp`. La relevancia actual radica en que demuestra un flujo de especializacion de bajo coste (sin GPU dedicada) sobre un modelo de 8B con licencia Apache-2.0, con evaluacion publicada y trazabilidad de datos.

El alcance es estrictamente defensivo y tecnico, y la evaluacion comparativa base vs. LoRA muestra ganancias moderadas pero medibles: +2,68 puntos de Top-1 sin recuperacion (48,47% a 51,15%) y NLL a la baja en ambos regimenes. El modelo esta orientado a texto en ingles y a un unico dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B, con adaptacion rank-8 sparse en `lm_head` |
| Parametros totales | No disponible (repo de 0.0 GB; el tamano del recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador GGUF v3 se distribuye como `adapter.gguf`; no se detallan niveles de cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT `adapter_model.safetensors`), GGUF v3 (`adapter.gguf`) |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | peft |
| Etiquetas | peft, safetensors, gguf, cybersecurity, defensive-security, lora, gpuless, ptpu, cybermodels, qwen3-8b, text-generation |
| Descargas / likes | 101 descargas, 0 likes |
| Fechas | Creado 2026-12-21, actualizado 2026-12-22 |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT aplicado sobre Qwen/Qwen3-8B. Segun la model card, la adaptacion se realiza con rango 8 y de forma sparse sobre la capa `lm_head`. El metodo de entrenamiento es el denominado por el autor "GPUless native averaged MeZO + pTPU VNNI": un esquema de optimizacion Zero-Order (MeZO) con promediado de parametros, ejecutado sin GPU mediante unidades pTPU con instrucciones VNNI. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La model card afirma que el dataset y la evaluacion estan disenados para evitar fuga de pasajes entre las particiones de entrenamiento y de evaluacion held-out, con cuantificacion explicita de tokens consumidos (262 en `test-closed` y 665 en `test-rag`). Se incluye un indice de referencia offline SQLite FTS5 (`references.sqlite`) que permite recuperacion local sin servicios externos, y artefactos de procedencia (`release.json`) y puntuaciones exactas (`eval/scores.json`). No se documentan innovaciones de arquitectura del transformer base, solo la metodologia de adaptacion y el pipeline de evaluacion.

## Capacidades

- Generacion de texto en ingles sobre conocimiento tecnico de criptografia defensiva y TLS 1.3: AEAD y disciplina de nonces, hashing de contrasenas, verificacion en tiempo constante, configuracion de TLS 1.3 y gestion de claves.
- Integracion con recuperacion aumentada (RAG) mediante un indice SQLite FTS5 local incluido en el repositorio.
- Evaluacion reproducible con particiones held-out y metricas Top-1 y NLL publicadas.
- Adaptador ligero aplicable sobre Qwen3-8B, combinable con cuantizacion del modelo base.
- Distribucion en dos formatos: PEFT safetensors y LoRA GGUF v3 para `llama.cpp`.
- No consta soporte de tool calling, function calling, razonamiento en modo thinking, vision, audio ni agentes multi-paso en la informacion proporcionada.
- No consta capacidad multilingue: el modelo esta declarado solo en ingles.

## Casos de uso

- Revision de configurabilidad TLS 1.3: el modelo puede ayudarse del indice FTS5 para proponer listas de cifrados AEAD, versiones minimas y directivas de `ssl.conf`, partiendo de un contexto recuperado localmente sin llamadas a servicios externos.
- Auditoria de gestion de nonces AEAD: responde a consultas sobre reutilizacion de nonces, contadores y longitudes maximas en AES-GCM y ChaCha20-Poly1305, apoyandose en la recuperacion para reducir respuestas inventadas.
- Seleccion y revision de hashing de contrasenas: ayuda a evaluar parametros de Argon2, bcrypt y scrypt y a detectar configuraciones debiles en politicas internas, con el indice de referencias en el mismo host.
- Verificacion en tiempo constante: explica y revisa patrones de comparacion de macs y tokens en codigo, un caso donde el alcance defensivo evita cruzar hacia contenido ofensivo.
- Despliegue en entornos sin GPU: dado el entrenamiento gpuless y la distribucion en LoRA GGUF v3, el adaptador puede anadirse a un Qwen3-8B cuantizado ejecutado en CPU en portatiles o entornos de desarrollo con `llama.cpp`.
- Asistente de documentacion interna de seguridad: responde preguntas frecuentes sobre rotacion de claves, certificados y parametros TLS en ingles, con la referencia local adjunta para citar fuentes.
- Banco de pruebas de RAG: sirve como caso de estudio para comparar un dominio cerrado con y sin recuperacion, dado que el autor publica las metricas de ambas condiciones.

## Benchmarks y rendimiento

La model card proporciona una evaluacion held-out propia (no benchmarks estandar como MMLU o HumanEval), comparando el modelo base con el adaptador LoRA en dos condiciones:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (`test-closed`) | 262 | 48,47% | **51,15%** | 5,521 | **5,447** |
| Con recuperacion FTS5 (`test-rag`) | 665 | 76,54% | **76,54%** | 2,874 | **2,831** |

Lectura de los datos: sin recuperacion, el LoRA mejora Top-1 en 2,68 puntos y reduce NLL de 5,521 a 5,447; con recuperacion, el Top-1 no cambia (76,54% en ambos) aunque el NLL baja de 2,874 a 2,831. El salto principal en precision se debe a la condicion con recuperacion, no al adaptador. No hay resultados en benchmarks estandar publicados en la informacion disponible.

## Requisitos de hardware

- El adaptador se entreno en modo gpuless (MeZO + pTPU VNNI), por lo que no se documentan requisitos de GPU para reproduccion del entrenamiento.
- La inferencia depende del modelo base Qwen3-8B, cuyos requisitos no se detallan en la model card. Como referencia general para un transformer denso de 8B, los pesos en pesado completo ocupan aproximadamente 16 GB en fp16/bf16 y alrededor de 5 GB en cuantizacion de 4 bits; esto se deduce del tamano del modelo base, no de datos publicados en la ficha.
- Opciones de despliegue confirmadas: `llama.cpp` mediante el adaptador en GGUF v3 (`adapter.gguf`), y pipelines PEFT/Hugging Face con `adapter_model.safetensors`.
- Latencia y throughput: no disponibles.
- GPUs recomendadas: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-crypto-tls-8b (v0.4) | LoRA sobre Qwen3-8B (tamano propio no disponible) | No disponible | Seguridad defensiva y TLS 1.3, con indice FTS5 propio | Apache-2.0 | Hugging Face, 101 descargas |
| Qwen/Qwen3-8B (modelo base) | 8B | No disponible en esta ficha | Generico multilingue | Apache-2.0 | Hugging Face |
| Otros especialistas de seguridad de 7B-8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible no permite construir una comparativa con alternativas especializadas equivalentes: no se identifican en la model card modelos comparables de seguridad defensiva de 8B ni resultados frente a ellos. La comparacion principal es frente a su propio modelo base, con los resultados de la tabla de evaluacion anterior.

## Limitaciones y advertencias

- El adaptador es un LoRA: requiere los pesos de Qwen/Qwen3-8B para funcionar; no es un modelo autonomo descargable y ejecutable por si solo.
- El dominio es estrictamente defensivo y tecnico; no debe emplearse para solicitar contenidos ofensivos y no se garantiza cobertura fuera de criptografia aplicada y TLS 1.3.
- Solo ingles: no consta soporte de castellano ni de otros idiomas.
- El tamano de pesos y el recuento de parametros no estan verificados en la ficha; no se deben inferir de las etiquetas.
- La evaluacion se realizo sobre 262 y 665 tokens, un conjunto muy reducido que no permite conclusiones robustas sobre rendimiento general; los resultados son los del autor y no estan replicados de forma independiente.
- Riesgo de alucinacion: con NLL de 5,447 en `test-closed` y un Top-1 de 51,15% sin recuperacion, la precision es cercana a dos tercios de acierto en tarea cerrada, y la mejora dependencia de la calidad del indice de recuperacion.
- En la condicion con RAG, el LoRA no aporta mejora en Top-1 (76,54% igual que la base); la ventaja directa del adaptador es limitada cuando hay recuperacion.
- No se documentan sesgos conocidos, pero al tratarse de un modelo solo en ingles hereda los del modelo base en el resto de idiomas y contextos.
- Licencia Apache-2.0, compatible con uso comercial, aunque conviene verificar las condiciones del modelo base por separado.
- No consta soporte de tool calling, agentes ni vision, por lo que no es adecuado para flujos que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-crypto-tls-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la release v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
