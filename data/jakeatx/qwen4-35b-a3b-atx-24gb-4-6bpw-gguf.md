# jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jakeatx. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.900 millones de parametros totales y 3.000 millones activos por token, disenado para tareas multimodales de imagen-texto a texto. Esta version concreta emplea formatos de cuantizacion propietarios de llamAmpere (AI6.5NL, AmpInt+) y no es compatible con llama.cpp estandar.

La publicacion esta optimizada para tarjetas NVIDIA Ampere de 24 GB de VRAM (RTX 3090 y 3090 Ti), con un tamano de tronco de 20,47 GB y una ventana de contexto verificada de hasta 500.224 tokens usando cache KV de 4 bits. Incluye un drafter DFlash 2 para decodificacion especulativa automatica y un cabezal MTP (multi-token prediction) integrado.

Su relevancia radica en demostrar que un modelo MoE de 35B con contexto de 500K puede ejecutarse integramente en GPU en hardware de consumo de gama alta, aunque a costa de depender de un runtime no estandar y de una tabla de embeddings N-gram externa de entre 11,52 y 21,76 GB. El repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, cabezal MTP integrado y tabla N-gram por capa |
| Parametros totales | 35.900 millones (35,9B) en el tronco; 395.158.784 en safetensors del repo base |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 500.224 tokens verificados en 24 GB VRAM |
| Tipos de cuantizacion | 4,6 bpw mixto: AI6.5NL (6,5 bits), AmpInt+ 4/5 bits, Q8_0, BF16; tabla N-gram en q8_0, q5_1 o iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llamAmpere v0.8.1+), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), en la que solo 3B de los 35,9B parametros se activan por token. Incorpora atencion lineal (linear attention) junto con proyecciones de atencion sensibles, expertos compartidos y un cabezal de prediccion multi-token (MTP) integrado. Una caracteristica singular es la tabla de embeddings N-gram por capa de aproximadamente 20B de parametros, que el autor del modelo base separa del tronco principal y distribuye como fichero independiente.

La cuantizacion de jakeatx aplica formatos calibrados con ponderacion Hessiana para los expertos enrutados, preserva el cabezal MTP y mantiene normas y puertas de atencion lineal en BF16. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El drafter DFlash 2 es un modelo auxiliar de 5 capas cuantizado en Q5_K_M que habilita decodificacion especulativa automatica sin flags adicionales.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), con muestreo recomendado de temperature 1.0, top_p 0.95 y top_k 20.
- Procesamiento de imagen y video a texto mediante el proyector multimodal mmproj opcional (BF16).
- Razonamiento agentico multi-paso y tareas de recuperacion aumentada (RAG) con contexto muy largo.
- Generacion de codigo, evaluada en el conjunto de calibracion del autor con KLD de 0,022.
- Soporte de decodificacion especulativa mediante DFlash 2 y cabezal MTP para acelerar la inferencia.
- API compatible con OpenAI a traves de llama-server.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 500.224 tokens de contexto, el modelo puede ingerir manuales tecnicos, expedientes o bases de conocimiento completas en una sola pasada sin fragmentacion, lo que reduce la perdida de coherencia entre fragmentos.
- RAG de alta precision: la tabla N-gram externa y el contexto largo permiten mantener recuperacion densa sobre corpus grandes; el KLD de 0,011 en tareas RAG indica baja degradacion respecto a BF16.
- Asistentes de codigo en estacion de trabajo local: un desarrollador con RTX 3090 puede ejecutar el modelo con decodificacion especulativa para autocompletado, revision de parches y explicacion de repositorios, sin enviar codigo a la nube.
- Procesamiento de video e imagen a texto: con el proyector mmproj, el modelo describe escenas, extrae texto de capturas y resume grabaciones, util en monitorizacion o catalogacion de archivos multimedia.
- Agentes autonomos de multiples pasos: la ventana de 500K y el modo thinking permiten mantener el estado de una tarea agentica larga (planificacion, ejecucion de herramientas, correccion) sin truncar el historial.
- Analisis forense o de compliance: el modelo puede revisar lotes de comunicaciones o registros con contexto largo y generar informes estructurados, manteniendo los datos en hardware local por requisitos de confidencialidad.
- Prototipado de investigacion en MoE: investigadores pueden estudiar el comportamiento de un MoE de 35B con 3B activos en una unica GPU de 24 GB, comparando la cuantizacion ATX frente a alternativas como UD-IQ4_XS.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL frente a la referencia BF16 de Qwen4-35B-A3B, medidas sobre 48.600 tokens puntuados (16.200 de codigo, 16.200 agenticos, 16.200 de RAG), usando cache KV SJ-KVaRN de 4 bits en ambas ejecuciones.

| Modelo | Tamano tronco | Tabla N-gram | KLD medio | Mismo top token | KLD codigo | KLD agentico | KLD RAG |
|---|---|---:|---:|---:|---:|---:|---:|
| ATX 24 GB 4.6 bpw (este repo) | 20,47 GB | 8-bit | 0,017 | 95,8% | 0,022 | 0,018 | 0,011 |
| ATX 24 GB 4.6 bpw | 20,47 GB | 4-bit | 0,018 | 95,7% | 0,023 | 0,020 | 0,011 |
| Unsloth UD-IQ4_XS | 20,52 GB | 4-bit | 0,022 | 95,1% | 0,030 | 0,023 | 0,013 |
| Unsloth UD-IQ4_XS | 20,52 GB | BF16 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22.356 MiB de pico verificado con 500.224 tokens de contexto y 42/42 capas en GPU, sobre un limite de 23.552 MiB (1.196 MiB de margen).
- GPU objetivo: NVIDIA RTX 3090 y RTX 3090 Ti (Ampere, 24 GB). Los formatos AI6.5NL y AmpInt+ estan disenados especificamente para esta generacion.
- No cabe en GPU de consumo con menos de 24 GB (RTX 4080, 4090 con 16/24 GB segun modelo; el 4090 de 24 GB no es Ampere y no soporta los formatos ATX).
- Almacenamiento adicional obligatorio: tabla N-gram de 11,52 GB (iq4_nl), 15,36 GB (q5_1) o 21,76 GB (q8_0), mas el drafter DFlash 2 de 0,35 GB. El autor recomienda streaming desde NVMe SSD para no ocupar RAM del sistema.
- Despliegue: exclusivamente mediante llamAmpere v0.8.1 o superior (Linux y Windows). No funciona en llama.cpp estandar, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa DFlash 2 se activa automaticamente con -np 1 cuando hay VRAM suficiente y revierte al cabezal MTP si no la hay.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B ATX 24 GB 4.6 bpw | 35,9B (3B activos) | 500.224 | 0,017 | Apache 2.0 | llamAmpere |
| Qwen4-35B-A3B Unsloth UD-IQ4_XS | 35,9B (3B activos) | no disponible | 0,022 | Apache 2.0 | llama.cpp estandar |
| Qwen4-35B-A3B BF16 (referencia) | 35,9B (3B activos) | no disponible | 0 (referencia) | Apache 2.0 | vLLM, TGI, llama.cpp |

La ventaja de la cuantizacion ATX es su menor divergencia KL (0,017 frente a 0,022 de Unsloth UD-IQ4_XS) y su contexto verificado de 500K en 24 GB, a cambio de atarse a un runtime no estandar. La version BF16 requiere hardware de clase servidor (varias A100/H100) para su contexto completo.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los ficheros solo cargan en llamAmpere v0.8.1+, lo que limita la portabilidad y crea riesgo de mantenimiento si el proyecto cesa su desarrollo.
- Requiere descargar una tabla N-gram externa de entre 11,52 y 21,76 GB, ademas del modelo; sin ella el modelo no funciona correctamente.
- La tabla N-gram en 4 bits introduce un incremento de KLD de +0,0004 a +0,0008 frente a BF16, aceptable pero medible en tareas de recuperacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la model card; aplican las advertencias habituales de los LLM en tareas factuales.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla del modelo base.
- El modelo base tiene 395.158.784 parametros en safetensors segun los metadatos del repo, cifra que no coincide con los 35,9B declarados en la model card; conviene verificar la procedencia antes de uso en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de llamAmpere puede implicar condiciones adicionales del runtime que deben revisarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram y proyector multimodal: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
