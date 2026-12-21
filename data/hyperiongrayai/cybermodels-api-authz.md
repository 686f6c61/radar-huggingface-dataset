# HyperionGrayAI/cybermodels-api-authz

## Resumen

HyperionGrayAI/cybermodels-api-authz (v0.3) es un adaptador LoRA de seguridad defensiva especializado en autenticacion, autorizacion y proteccion de APIs (OAuth2, JWT, BOLA/IDOR, CORS, webhooks). Lo desarrolla Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next, y se distribuye como adaptador PEFT con pesos en safetensors bajo licencia Apache 2.0.

El adaptador se entrena con una tecnica propietaria que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", con adaptacion rank-4 sparse sobre `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluacion. El repositorio incluye artefactos adicionales: `adapter_model.safetensors`, `adapter_config.json`, un indice de referencia SQLite FTS5 offline (`references.sqlite`), resultados de evaluacion (`eval/scores.json`) y metadatos de procedencia (`release.json`).

Su relevancia radica en que es un ejemplo de especializacion vertical de bajo coste sobre un modelo de codigo grande: un adaptador de rango muy bajo (rank-4) que mejora ligeramente el rendimiento en un dominio concreto sin reentrenar el modelo base, y con un esquema de evaluacion que separa el modo cerrado (sin recuperacion) del modo RAG con FTS5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptacion sparse rank-4 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3-Coder-Next, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT, no un modelo completo. Se aplica sobre Qwen/Qwen3-Coder-Next y, segun la model card, utiliza una adaptacion sparse de rango 4 sobre la cabeza `lm_head`. El entrenamiento se describe como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin gradientes (MeZO, zeroth-order) con promediado nativo y aceleracion VNNI sobre pTPU, sin necesidad de GPU dedicada. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

El autor declara que no existe fuga de pasajes entre los splits de entrenamiento y de evaluacion ("zero passage leakage"). El repositorio incluye un indice de referencia SQLite FTS5 para recuperacion offline, lo que sugiere un flujo de inferencia aumentada por recuperacion (RAG) sobre documentacion de seguridad. El alcance declarado es estrictamente seguridad defensiva e ingenieria de sistemas.

## Capacidades

- Generacion de texto tecnico en el dominio de seguridad defensiva y APIs.
- Conocimiento especializado en autenticacion y autorizacion de APIs: OAuth2, OIDC, JWT, prevencion de BOLA/IDOR, validacion de JWT, configuraciones erroneas de CORS y suplantacion de webhooks.
- Integracion con recuperacion offline mediante indice SQLite FTS5 (`references.sqlite`), con modo RAG documentado en la evaluacion.
- Soporte de razonamiento tecnico sobre sistemas de codigo (heredado del modelo base Qwen3-Coder-Next, orientado a codigo).
- Capacidad multilingue limitada al ingles segun la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo de autenticacion en pipelines de CI/CD: el adaptador puede analizar handlers de login, middleware de autorizacion y validadores de JWT para detectar patrones de BOLA/IDOR antes de fusionar un pull request, aprovechando su especializacion en OAuth2/JWT.
- Auditoria de configuracion de OAuth2/OIDC: revisar configuraciones de proveedores de identidad (redirect URIs, scopes, flujos implicit vs. authorization code) y senalar configuraciones erroneas.
- Asistente de respuesta a incidentes: consultar el indice FTS5 offline (`references.sqlite`) para recuperar documentacion relevante y generar recomendaciones de mitigacion en un entorno sin conexion.
- Formacion y concienciacion de desarrolladores: generar explicaciones y ejemplos de vulnerabilidades comunes en APIs (CORS permisivo, validacion insuficiente de JWT) con material de referencia trazable.
- Analisis de politicas de CORS y cabeceras de seguridad: revisar configuraciones de CORS y cabeceras HTTP en aplicaciones web para detectar fugas de origen.
- Verificacion de firmas y antirreplay en webhooks: asistir en la implementacion y revision de validacion de firmas HMAC y proteccion frente a suplantacion de webhooks.
- Base para un asistente interno de seguridad: desplegar el adaptador sobre Qwen3-Coder-Next con un indice de referencia propio del equipo para responder preguntas tecnicas de seguridad defensiva con citas.

## Benchmarks y rendimiento

Resultados de evaluacion held-out publicados en la model card (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 234 | 44.02% | **46.15%** | 3.812 | **3.638** |
| Con recuperacion FTS5 (`test-rag`) | 564 | 70.04% | **70.92%** | 2.140 | **2.004** |

La mejora del adaptador sobre el base es modesta en Top-1 (+2,13 puntos en modo cerrado, +0,88 en modo RAG) y algo mayor en NLL (reduccion de 0,174 y 0,136 respectivamente). El salto principal proviene de la recuperacion FTS5, que eleva el Top-1 de ~44-46% a ~70-71%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador es de rango 4 y ocupa un espacio minimo; el requisito real depende del modelo base Qwen/Qwen3-Coder-Next, cuyas dimensiones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base. El entrenamiento se realizo sin GPU ("gpuless", MeZO + pTPU VNNI), pero la inferencia requiere cargar el modelo base completo.
- Cabe en GPU de consumo: no disponible (depende del modelo base y de la cuantizacion elegida).
- Opciones de despliegue: PEFT con la libreria `peft` sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, este adaptador comparte categoria con otros LoRA de especializacion vertical sobre modelos de codigo (por ejemplo, adaptadores PEFT sobre bases Qwen-Coder), pero no se han encontrado cifras comparativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-api-authz (este) | Adaptador LoRA rank-4 sobre Qwen3-Coder-Next | No disponible | Top-1 46,15% cerrado / 70,92% RAG | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada. Al estar entrenado solo en ingles y en un dominio muy acotado, el rendimiento fuera de ese dominio sera limitado.
- Riesgo de alucinacion: el modo cerrado (`test-closed`) alcanza solo un 46,15% de Top-1, lo que indica una precision limitada sin recuperacion; en produccion conviene usar el modo RAG con el indice FTS5 para reducir respuestas incorrectas.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no se especifica y depende del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-Coder-Next tiene su propia licencia que debe verificarse por separado.
- Caveat de produccion: es un adaptador PEFT, no un modelo autonomo; requiere cargar el modelo base y aplicar el adaptador. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- El indice `references.sqlite` es offline y fijo; su cobertura determina la calidad del modo RAG.
- El alcance declarado es estrictamente defensivo; el uso ofensivo queda fuera del proposito del modelo y no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-api-authz
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
