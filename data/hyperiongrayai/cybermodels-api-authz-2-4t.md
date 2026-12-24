# HyperionGrayAI/cybermodels-api-authz-2.4t

## Resumen

HyperionGrayAI/cybermodels-api-authz-2.4t (v0.4) es un adaptador LoRA de especialización en seguridad defensiva para APIs, entrenado sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. Lo desarrolla Hyperion Gray (organización HyperionGrayAI) y cubre de forma estricta autenticación y autorización de APIs, OAuth2/OIDC, validación de JWT, CORS y falsificación de webhooks, con foco en la prevención de BOLA/IDOR y configuraciones erróneas.

El adaptador se publica como PEFT en formato safetensors e incluye un índice de referencia SQLite FTS5 (`references.sqlite`) para recuperación local, además de los artefactos de evaluación y procedencia (`eval/scores.json`, `release.json`). El entrenamiento se realizó con una técnica denominada "GPUless native averaged MeZO + pTPU VNNI" con adaptación rank-8 dispersa sobre `lm_head`, sin fuga de pasajes entre train y held-out.

Su relevancia práctica reside en que ofrece mejoras medibles sobre el modelo base en una tarea vertical específica (Top-1 en `test-closed` pasa de 47,01% a 51,71%; NLL de 3,290 a 2,862), con licencia Apache 2.0 y un diseño pensado para despliegue offline sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA (rank-8 disperso) sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`; la arquitectura interna del base no se detalla en la ficha |
| Parametros totales | no disponible (el repo de adaptador ocupa 0.0 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; el adaptador se entrega en safetensors (PEFT) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo completo, sino un adaptador LoRA (PEFT) de rango 8 aplicado de forma dispersa sobre la capa `lm_head` del modelo base `hyperiongray/qwennifer-flash-2.4t`. La ficha no detalla la arquitectura interna del base ni su número de parámetros; solo identifica la librería (`peft`), la tarea (`text-generation`) y el pipeline de entrenamiento propio.

El entrenamiento se describe como "GPUless native averaged MeZO + pTPU VNNI", un procedimiento de ajuste de solo prompt/adaptador sin activaciones de segundo orden completas y claro sesgo hacia entornos sin GPU dedicada (etiquetas `gpuless`, `ptpu`). La principal garantía técnica declarada es la ausencia de fuga de pasajes entre los conjuntos de entrenamiento y los splits de evaluación held-out, que es un criterio clave en tareas de recuperación aumentada.

El adaptador se acompaña de un índice de referencia offline en SQLite FTS5 (`references.sqlite`), lo que sugiere un flujo de inferencia donde el modelo consulta pasajes técnicos locales antes de responder. No se especifican volúmenes de dataset, número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto técnico en inglés sobre seguridad defensiva de APIs.
- Conocimiento específico de autenticación y autorización: OAuth2/OIDC, validación de JWT y prevención de BOLA/IDOR.
- Análisis y corrección de errores de configuración: CORS mal configurado, falsificación de webhooks y validación de tokens.
- Recuperación aumentada sobre un índice local FTS5 (`references.sqlite`) para respuestas ancladas en fuentes.
- Función de especialista: se acopla al modelo base `qwennifer-flash-2.4t` y añade conocimiento de la vertical.
- Capacidad de ejecución en entornos sin GPU (etiquetas `gpuless`, `ptpu`).
- Soporte de tool calling: no disponible.
- Multilingüe: limitado a inglés.
- Modo de razonamiento o visión: no disponible.

## Casos de uso

- Revisión de código susceptible a BOLA/IDOR: el adaptador identifica patrones donde un identificador de objeto debe comprobarse contra el usuario autenticado, útil en revisiones de PRs de backends REST.
- Auditoría de validación de JWT: analizar configuraciones de middleware (algoritmos permitidos, verificación de `iss`/`aud`, expiración) y señalar debilidades concretas al acoplar el adaptador al modelo base.
- Asistencia a integradores OAuth2/OIDC: guiar la implementación de flujos Grant Type, PKCE y rotación de refresh tokens, consultando el índice FTS5 local para respuestas ancladas en fuentes.
- Detección de fugas por CORS: revisar cabeceras `Access-Control-*` y configuraciones dinámicas de `Origin` que permitan exfiltración de tokens.
- Verificación de webhooks: validar procedimientos de firma (HMAC, timestamp, replay protection) y proponer correcciones en endpoints de entrada.
- Despliegue en entornos restringidos: al estar entrenado sin GPU y acompañado de un índice offline, puede ejecutarse en entornos de borde o de cumplimiento estricto sin salida a internet.
- Acompañamiento en respuesta a incidentes: clasificar síntomas de autenticación, correlacionar con configuraciones conocidas y proponer mitigaciones, siempre con revisión humana.

## Benchmarks y rendimiento

La ficha del autor publica resultados de evaluación held-out sin fuga de pasajes entre train y test. Se comparan cuatro condiciones, con el modelo base frente al LoRA:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (`test-closed`) | 234 | 47,01% | 51,71% | 3,290 | 2,862 |
| Con recuperación FTS5 (`test-rag`) | 564 | 75,89% | 76,77% | 1,586 | 1,388 |

Los resultados muestran mejoras consistentes del LoRA frente al base en ambas condiciones, tanto en precisión Top-1 como en NLL. No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K, por lo que el modelo debe evaluarse frente a sus propios splits `test-closed` y `test-rag`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Al ser un adaptador PEFT sobre `qwennifer-flash-2.4t`, el coste depende del base; el repo del adaptador ocupa 0.0 GB.
- GPU recomendadas: no disponibles en la ficha. La metodología declarada del entrenamiento es "GPUless", orientada a CPU/TPU alternativas, no a aceleradores de gama alta.
- ¿Cabe en GPU de consumo? No es determinable sin el modelo base; el adaptador por sí solo es muy pequeño.
- Opciones de despliegue: carga con PEFT + `transformers` (la librería declarada es `peft`); despliegue CPU/edge coherente con las etiquetas `gpuless` y `ptpu`. El índice `references.sqlite` se puede consultar con SQLite FTS5 sin servidor externo.
- Latencia y throughput: no disponibles. La inferencia en modo RAG (`test-rag`) procesa 564 tokens frente a 234 en `test-closed`, lo que da una indicación del coste relativo de la recuperación.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperionGrayAI/cybermodels-api-authz-2.4t | LoRA especializado en autorización de APIs (sobre `qwennifer-flash-2.4t`) | no disponible | Apache 2.0 | Hugging Face (23 descargas, 0 likes) |
| Modelos generalistas tipo Qwen 2.5 (base común) | LLM general de texto | no disponible en esta ficha | diversa | potente pero no verificado |
| Adaptadores LoRA de seguridad genéricos | seguridad sin vertical definida | no disponible | diversa | no comparables en detalle |

No se dispone de evaluación cruzada con alternativas en la información proporcionada; la comparativa estricta de rendimiento, contexto y latencia no está disponible.

## Limitaciones y advertencias

- Alcance muy restringido: solo seguridad defensiva y autenticación/autorización de APIs. Fuera de ese dominio el modelo puede degradarse.
- Solo inglés; no hay soporte declarado de otros idiomas, lo que limita el uso en entornos hispanohablantes.
- Riesgo de alucinación: siendo un adaptador de conocimiento vertical, las respuestas deben contrastarse con el índice FTS5 y fuentes primarias antes de aplicar mitigaciones en producción.
- Licencia Apache 2.0 con obligaciones de preservación de avisos; comprobar si el uso comercial del modelo base impone restricciones adicionales no declaradas en esta ficha.
- El adaptador depende del modelo base `hyperiongray/qwennifer-flash-2.4t`; no es un modelo autónomo.
- Métricas limitadas a dos condiciones (`test-closed`, `test-rag`); no hay benchmarks generales ni evaluaciones de robustez.
- Reputación provisional: 23 descargas y 0 likes; conviene revisar `release.json` y `eval/scores.json` antes de adoptarlo en producción.
- El compromiso de "cero fuga de pasajes" es declarado por el autor; no consta verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-api-authz-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la versión v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base referenciado: `hyperiongray/qwennifer-flash-2.4t` (no se proporciona URL directa)
- Paper, blog, repo de código y demo: no disponibles en la información proporcionada.
