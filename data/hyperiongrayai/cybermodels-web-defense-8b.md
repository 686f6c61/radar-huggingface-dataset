# HyperionGrayAI/cybermodels-web-defense-8b

## Resumen

HyperionGrayAI/cybermodels-web-defense-8b (v0.4) es un adaptador LoRA de PEFT sobre Qwen/Qwen3-8B, desarrollado por HyperionGrayAI y especializado en seguridad defensiva aplicada a defensa de aplicaciones web (politicas de respuesta HTTP en navegador, cookies de sesion, cache, privacidad y configuracion de transporte). Forma parte del catalogo "Cybermodels" de Hyperion Gray y se distribuye junto con un indice de referencia offline en SQLite FTS5 y una evaluacion held-out reproducible.

El entrenamiento se realizo con una metodologia denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptacion rank-8 sparse del `lm_head` y sin filtracion de pasajes entre los conjuntos de entrenamiento y evaluacion. El resultado es un modelo orientado a generacion de texto en ingles, centrado en conocimiento tecnico de seguridad defensiva y sistemas.

Su relevancia actual radica en dos aspectos: por un lado, ofrece una especializacion vertical sobre un modelo base abierto de 8B parametros con licencia Apache 2.0; por otro, su despliegue no requiere GPU para el entrenamiento ni para la inferencia en la modalidad "gpuless" mencionada por el autor, y se proporciona el adaptador en formato GGUF v3 para `llama.cpp`. El tamano del repositorio aparece como 0.0 GB en la informacion disponible, por lo que no se pueden inferir pesos ni requisitos de VRAM a partir de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptacion rank-8 sparse de `lm_head` |
| Parametros totales | No disponible (modelo base de 8B; el adaptador LoRA no declara numero de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors y GGUF v3 LoRA; no se detallan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json`, GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA rank-8 con adaptacion sparse sobre la capa `lm_head` de Qwen/Qwen3-8B, un transformer de 8B parametros con licencia Apache 2.0. El adaptador se expone mediante la libreria PEFT y se acompaña de un indice de referencia offline en SQLite FTS5 (`references.sqlite`) que permite realizar recuperacion aumentada (RAG) sin conexion.

El metodo de entrenamiento indicado por el autor es "GPUless native averaged MeZO + pTPU VNNI", una variante de optimizacion sin memoria de estados (MeZO) con promediado nativo y soporte de instrucciones VNNI en pTPU. La model card afirma que no existe filtracion de pasajes entre los splits de entrenamiento y evaluacion held-out, lo que refuerza la validez de la evaluacion publicada. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El dominio de entrenamiento es estrictamente defensivo: politicas HTTP de respuesta orientadas al navegador, atributos de cookies de sesion, cabeceras de cache, controles de privacidad y configuracion de transporte (por ejemplo, TLS y HSTS segun la descripcion del tema). El alcance declarado excluye usos ofensivos.

## Capacidades

- Generacion de texto en ingles sobre conocimiento tecnico de seguridad defensiva y sistemas.
- Respuesta a preguntas cerradas sobre configuracion segura de respuestas HTTP, cookies, cache y transporte.
- Recuperacion aumentada con el indice SQLite FTS5 incluido (`references.sqlite`) para mejorar la precision en consultas con RAG (76,09% Top-1 frente a 48,76% sin recuperacion).
- Soporte de despliegue mediante adaptador PEFT y mediante LoRA en GGUF v3 para `llama.cpp`.
- Capacidad de ejecucion en entornos sin GPU ("gpuless") segun el autor.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.
- Capacidad de pensamiento extendido: no disponible.

## Casos de uso

- Revision de cabeceras HTTP en produccion: el modelo puede evaluar y proponer politicas de respuesta (CSP, HSTS, X-Frame-Options, cache) para endpoints web, usando el indice FTS5 como fuente de referencia para justificar cada recomendacion.
- Endurecimiento de configuracion de cookies de sesion: generacion de atributos seguros (Secure, HttpOnly, SameSite, expiracion) y deteccion de configuraciones debiles en codigo o configuracion de aplicaciones.
- Asistente interno de seguridad para desarrolladores: integrado en una wiki o chat corporativo, responde consultas sobre defensa web con respuestas groundeadas en el indice incluido.
- Auditoria de cache y privacidad: analisis de directivas de almacenamiento en cache y politicas de privacidad en aplicaciones browser-facing, con recomendaciones alineadas con practicas defensivas.
- Generacion de guias y documentacion interna: redaccion de runbooks y checklists de defensa web a partir de consultas estructuradas.
- Soporte RAG en entornos air-gapped: al incluir un indice SQLite offline, puede desplegarse sin acceso a internet en redes aisladas para consultas sobre configuracion segura.
- Evaluacion educational/CTF defensivo: explicacion de conceptos de seguridad defensiva en contextos de formacion, con la advertencia de que el alcance es estrictamente defensivo.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin filtracion de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 121 | 48,76% | 48,76% | 6,255 | 6,199 |
| Con recuperacion FTS5 (`test-rag`) | 322 | 75,47% | 76,09% | 2,843 | 2,797 |

Observacion: la mejora del adaptador respecto al base es marginal en Top-1 (0 puntos en cerrado; +0,62 puntos con RAG) y pequena en NLL (reduccion de 0,056 en cerrado y 0,046 con RAG). La mayor parte de la mejora aparente proviene de la recuperacion FTS5, no del LoRA. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El autor no publica estimaciones ni detalles de cuantizacion del modelo base.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con Qwen/Qwen3-8B como base; `llama.cpp` mediante el adaptador GGUF v3 incluido (`adapter.gguf`). Se menciona soporte "gpuless" segun el autor, sin detalle tecnico de rendimiento.
- Latencia y throughput: no disponibles.
- Nota: el tamano del repo figura como 0.0 GB, dato que no refleja los pesos y no debe usarse para estimar requisitos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-web-defense-8b | Adaptador LoRA sobre Qwen3-8B (8B base) | No disponible | Top-1 76,09% con RAG FTS5 (eval propio) | Apache 2.0 | Hugging Face (124 descargas) |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Top-1 75,47% con RAG FTS5 (misma eval) | Apache 2.0 | Hugging Face |
| Especialistas genericos de ciberseguridad y modelos base de 7-8B | No disponible | No disponible | No disponible | Variable | Variable |

La comparativa con alternativas externas no esta disponible en la informacion proporcionada. La unica comparacion directa publicada es frente al modelo base Qwen/Qwen3-8B, frente al cual el adaptador ofrece mejoras marginales en NLL y Top-1 dentro del dominio de defensa web.

## Limitaciones y advertencias

- El rendimiento publicado es sobre un conjunto de evaluacion propio y pequeno (121 tokens en cerrado, 322 en RAG); los datos no son directamente comparables con benchmarks generales.
- La mejora del adaptador sobre el base es muy pequena en Top-1 (0 puntos en `test-closed`, +0,62 puntos en `test-rag`); la mayor parte del rendimiento proviene del indice FTS5.
- El alcance es estrictamente defensivo y de defensa web; no debe usarse para usos ofensivos ni como asesor general de seguridad fuera de ese dominio.
- Solo ingles; no se declara soporte multilingue.
- No se proporcionan datos de sesgos, alucinacion, contexto maximo ni cuantizacion; en consecuencia, no se pueden evaluar riesgos especificos de alucinacion fuera del dominio.
- No se declara soporte de tool calling ni de agentes, lo que limita su integracion en pipelines autonomos.
- La licencia Apache 2.0 permite uso comercial, pero el alcance declarado por el autor es defensivo y se recomienda revisar la model card y `release.json` para confirmar restricciones adicionales.
- El tamano del repo (0.0 GB) no es consistente con la existencia de artefactos del adaptador; conviene verificar los archivos en la pagina de HF antes de integrar en produccion.
- El recuento de parametros no ha sido verificado por el autor segun la metadata de Hugging Face; no inferir requisitos de VRAM de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-web-defense-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset del catalogo v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
