# HyperionGrayAI/cybermodels-api-authz

## Resumen

HyperionGrayAI/cybermodels-api-authz (v0.4) es un adaptador LoRA de tipo PEFT especializado en seguridad defensiva, concretamente en autenticacion y autorizacion de APIs, OAuth2/JWT, prevencion de BOLA/IDOR, validacion de JWT, errores de configuracion en OAuth2/OIDC, fugas de CORS y suplantacion de webhooks. Lo desarrolla HyperionGrayAI sobre el modelo base Qwen/Qwen3-Coder-Next, un modelo orientado a codigo.

El adaptador se entrena mediante una tecnica denominada GPUless native averaged MeZO combinada con pTPU VNNI, con una adaptacion rala de rango 4 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. Se distribuye como pesos PEFT en safetensors junto con un indice de referencia SQLite FTS5 y resultados de evaluacion held-out.

Su relevancia radica en que ofrece una especializacion muy acotada en seguridad defensiva de APIs sobre un modelo de codigo, con evaluacion reproducible de mejora frente al modelo base. El repositorio tiene un tamano registrado de 0.0 GB, 26 descargas y 0 likes en el momento de la consulta, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-Coder-Next (transformer) |
| Parametros totales | No disponible (solo se publica el adaptador; rango 4 sobre `lm_head` segun la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-Coder-Next mediante PEFT/LoRA. Segun la model card, el entrenamiento utiliza una tecnica de optimizacion "GPUless native averaged MeZO" junto con pTPU VNNI y una adaptacion rala de rango 4 sobre `lm_head`, disenada para no filtrar pasajes entre los conjuntos de entrenamiento y de evaluacion held-out.

Incluye artefactos auxiliares como un indice de referencia offline SQLite FTS5 (`references.sqlite`), un fichero de puntuaciones exactas de evaluacion held-out (`eval/scores.json`) y metadatos de procedencia (`release.json`). El entrenamiento esta acotado estrictamente a conocimiento de seguridad defensiva e ingenieria de sistemas, enfocado en autenticacion y autorizacion de APIs. No se han publicado datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto especializada en seguridad defensiva y autenticacion/autorizacion de APIs.
- Conocimiento tecnico sobre OAuth2/OIDC, JWT, CORS y webhooks, orientado a prevencion de BOLA/IDOR, errores de validacion de JWT y suplantacion de webhooks.
- Integracion con recuperacion mediante indice offline SQLite FTS5, con ganancias documentadas en evaluacion con recuperacion (test-rag).
- Incluye resultados comparativos held-out frente al modelo base (Top-1 y NLL).
- Soporte idiomático limitado al ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicitamente en la informacion disponible.

## Casos de uso

- Revision de configuración de autenticación en APIs REST: el adaptador ayuda a detectar patrones de validación de JWT y errores de emisión/verificación de tokens, gracias a su especialización sobre Qwen3-Coder-Next y al índice de referencia FTS5.
- Auditoría de flujos OAuth2/OIDC: se usaría para señalar configuraciones incorrectas (redirect_uri, scopes, validación de claims) en revisiones de diseño o de código.
- Prevención de BOLA/IDOR: análisis de controladores y endpoints para identificar ausencias de comprobación de autorización por objeto, un patrón habitual y crítico en APIs.
- Revisión de políticas CORS: detección de cabeceras permisivas o fugas de información en respuestas y configuración de CORS.
- Validación de webhooks: identificación de ausencias de verificación de firma o de control de origen que permitan suplantación.
- Soporte a desarrolladores con RAG offline: consultas técnicas resueltas con el índice SQLite FTS5 incluido para recuperar referencias sin salida a la red, manteniendo el despliegue local y determinista.
- Evaluación comparativa de seguridad: uso de `eval/scores.json` y la metodología held-out para reproducir la ganancia frente al modelo base en tareas de respuesta.

## Benchmarks y rendimiento

La model card publica una evaluacion held-out sin fuga de pasajes entre entrenamiento y test, comparando el modelo base y el adaptador LoRA:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 234 | 44.02% | 46.15% | 3.812 | 3.638 |
| Con recuperacion FTS5 (`test-rag`) | 564 | 70.04% | 70.92% | 2.140 | 2.004 |

La ganancia frente al modelo base es de 2,13 puntos porcentuales en Top-1 en `test-closed` y de 0,88 puntos en `test-rag`, con reducciones de NLL de 0,174 y 0,136 respectivamente.

## Requisitos de hardware

- No se ha publicado información específica sobre VRAM para inferencia del adaptador; al ser un LoRA de rango 4, la memoria adicional frente al modelo base es mínima.
- El modelo base Qwen/Qwen3-Coder-Next determina los requisitos reales de memoria; no se dispone de cifras publicadas en la información proporcionada.
- La model card menciona entrenamiento "GPUless" (MeZO + pTPU VNNI), pero no detalla requisitos de despliegue en inferencia.
- No se indica soporte explícito de vLLM, llama.cpp, Ollama ni TGI en la información disponible; el formato PEFT en safetensors es compatible con las librerías estándar de PEFT/transformers sobre el modelo base.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos especializados en seguridad de APIs en la información disponible. La única referencia comparativa es frente a su propio modelo base (Qwen/Qwen3-Coder-Next), cuyos resultados aparecen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento (held-out Top-1 cerrado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-api-authz | Adaptador LoRA rango 4 sobre Qwen3-Coder-Next (total no disponible) | No disponible | 46.15% (46.15% solo pregunta; 70.92% con FTS5) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-Coder-Next (base) | No disponible | No disponible | 44.02% (44.02% solo pregunta; 70.04% con FTS5) | No disponible en la información proporcionada | Hugging Face |
| Otros adaptadores cybermodels de HyperionGrayAI | No disponible | No disponible | No disponible | No disponible | Catálogos `cybermodels-team` y `cybermodels-v0.4` |

## Limitaciones y advertencias

- Ámbito muy restringido: el adaptador está entrenado exclusivamente para seguridad defensiva y autenticación/autorización de APIs; su uso fuera de ese dominio no está garantizado.
- Solo inglés: la ficha de idiomas indica únicamente `en`.
- Riesgo de alucinación en materia de seguridad: aunque la evaluación held-out muestra mejoras, las recomendaciones sobre JWT, OAuth2 o CORS deben verificarse contra documentación oficial y pruebas en producción.
- La model card advierte de una metodología de entrenamiento sin fuga de pasajes, pero no detalla tamaño ni composición del dataset; la ausencia de esta información dificulta evaluar sesgos o cobertura.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso; debe revisarse el cumplimiento junto con las condiciones del modelo base Qwen3-Coder-Next.
- El repositorio es de tamaño 0.0 GB y no incluye los pesos del modelo base; es necesario descargar Qwen/Qwen3-Coder-Next por separado.
- Para obtener resultados óptimos en tareas de respuesta, la model card reporta mejor rendimiento con recuperación FTS5; sin el índice `references.sqlite`, el rendimiento cae apreciablemente (46.15% frente a 70.92% Top-1).
- No se documentan restricciones específicas de producción, latencias ni costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-api-authz
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset cybermodels v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
