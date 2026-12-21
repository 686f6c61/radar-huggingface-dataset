# HyperionGrayAI/cybermodels-api-authz-8b

## Resumen

HyperionGrayAI/cybermodels-api-authz-8b es un adaptador LoRA (PEFT) de rango 4 sobre el modelo base Qwen/Qwen3-8B, especializado en seguridad defensiva aplicada a autenticacion y autorizacion de APIs. Lo desarrolla Hyperion Gray dentro de su familia Cybermodels (version v0.3) y cubre de forma estricta temas como prevencion de BOLA/IDOR, validacion de JWT, configuraciones erroneas de OAuth2/OIDC, fugas por CORS y suplantacion de webhooks.

El adaptador se ha entrenado con una tecnica poco habitual: MeZO nativo promediado sin GPU (GPUless) combinado con pTPU VNNI, lo que permite ajustar el modelo sin acceso a aceleradores dedicados. El repositorio incluye artefactos completos para despliegue: `adapter_model.safetensors`, `adapter_config.json`, un indice SQLite FTS5 de referencia offline (`references.sqlite`), resultados de evaluacion (`eval/scores.json`) y un LoRA en formato GGUF v3 para llama.cpp.

Su relevancia radica en que demuestra un flujo de especializacion vertical (dominio muy concreto de seguridad defensiva) sobre un modelo de 8B con licencia Apache 2.0, con evaluacion held-out verificable y sin fuga de pasajes entre entrenamiento y test. La mejora sobre el base es modesta pero consistente en las dos condiciones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 4 sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; tamano del repo 0.0 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors y LoRA GGUF v3) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter) y GGUF v3 (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 con adaptacion dispersa en `lm_head`, montado sobre Qwen/Qwen3-8B. El entrenamiento se realizo con MeZO (zeroth-order optimization) nativo promediado en modo GPUless y pTPU con instrucciones VNNI, una combinacion orientada a reducir requisitos de hardware durante el ajuste. El autor declara explicitamente ausencia de fuga de pasajes entre los splits de entrenamiento y held-out.

El conjunto de datos de entrenamiento es de dominio cerrado: conocimiento tecnico de seguridad defensiva centrado en autenticacion, autorizacion, OAuth2/JWT, BOLA/IDOR, CORS y webhooks. El repositorio incluye un indice SQLite FTS5 de referencia offline que se usa en la condicion de evaluacion con recuperacion (RAG). No se detallan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva de APIs.
- Razonamiento y explicacion de vulnerabilidades de autenticacion y autorizacion (BOLA/IDOR, JWT, OAuth2/OIDC, CORS, webhooks).
- Integracion con recuperacion documental mediante el indice FTS5 incluido (modo RAG offline).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo de autorizacion en APIs: el adaptador puede analizar controladores y middlewares para detectar patrones de BOLA/IDOR y sugerir comprobaciones de propiedad de recurso antes de exponer endpoints.
- Auditoria de validacion de JWT: se emplea para revisar configuraciones de verificacion de firma, algoritmo, expiracion y claims, señalando practicas inseguras como aceptar `alg: none` o no validar `aud`/`iss`.
- Revision de flujos OAuth2/OIDC: ayuda a identificar configuraciones erroneas como redirect URIs permisivas, ausencia de PKCE o scopes excesivos en aplicaciones cliente.
- Analisis de politicas CORS: el modelo puede evaluar cabeceras `Access-Control-Allow-Origin` y credenciales para detectar fugas de origen cruzado.
- Verificacion de webhooks: asistencia para disenar y revisar mecanismos de firma HMAC, control de replay y validacion de origen en endpoints de webhook.
- Formacion y documentacion interna: generacion de guias y checklists de seguridad defensiva apoyadas en el indice FTS5 incluido, con respuestas ancladas a referencias sin salida a red.
- Asistente offline en entornos sin GPU: gracias al flujo GPUless del autor y al LoRA GGUF v3, puede desplegarse en CPU con llama.cpp para consultas de seguridad en redes aisladas.

## Benchmarks y rendimiento

Evaluacion held-out del autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 234 | 43.16% | 44.44% | 6.150 | 6.081 |
| Con recuperacion FTS5 (`test-rag`) | 564 | 73.58% | 73.76% | 2.929 | 2.871 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3-8B y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: llama.cpp con el LoRA GGUF v3 incluido (`adapter.gguf`) sobre el base Qwen3-8B; PEFT con `adapter_model.safetensors` sobre el base en frameworks compatibles con Hugging Face Transformers. El autor enfatiza un flujo GPUless (CPU) para el ajuste.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3-8B (Apache 2.0, 8B, ingles y multilingue), pero no hay cifras publicadas que permitan compararlo con otros especialistas de seguridad defensiva.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-api-authz-8b | No disponible (LoRA r4 sobre Qwen3-8B) | No disponible | Top-1 44.44% closed / 73.76% RAG (held-out propio) | Apache 2.0 | Hugging Face |
| Alternativas de seguridad defensiva | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre seguridad defensiva de autenticacion/autorizacion de APIs; fuera de ese ambito el adaptador no aporta ventaja sobre el base.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta evaluado.
- Mejora modesta sobre el base: +1.28 puntos de Top-1 en `test-closed` y +0.18 en `test-rag`; el valor principal esta en el anclaje documental (FTS5) mas que en el ajuste.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir recomendaciones de seguridad incorrectas; debe validarse con revision humana.
- Recuento de parametros sin verificar y tamano de repo 0.0 GB: no se deben inferir requisitos de VRAM a partir de esos metadatos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B impone sus propios terminos que deben respetarse.
- Sin datos publicados de tool calling, agentes, contexto maximo ni cuantizaciones soportadas; conviene verificar antes de integrarlo en produccion.
- El indice `references.sqlite` es offline y de dominio cerrado: las respuestas RAG quedan limitadas a las referencias incluidas.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-api-authz-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
