# HyperionGrayAI/cybermodels-api-authz-2.4t

## Resumen

HyperionGrayAI/cybermodels-api-authz-2.4t es un adaptador LoRA de especialización en seguridad defensiva publicado por Hyperion Gray, orientado concretamente a autenticación y autorización de APIs (OAuth2, JWT, prevención de BOLA/IDOR, CORS y webhooks). Se distribuye como adaptador PEFT sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, con un índice de referencia SQLite FTS5 empaquetado para recuperación offline.

El adaptador se entrenó con una técnica poco habitual: ajuste con MeZO (zeroth-order optimization) ejecutado en modo "GPUless", es decir, sin GPUs dedicadas, apoyándose en pTPU con instrucciones VNNI. La adaptación se limita a un `lm_head` disperso de rango 4, lo que implica un coste de almacenamiento mínimo (el repositorio ocupa 0.0 GB según Hugging Face) y facilita el despliegue en entornos con recursos limitados.

Su relevancia es acotada pero clara: demuestra que es posible obtener mejoras medibles en un dominio técnico estrecho (seguridad defensiva de APIs) mediante adaptadores LoRA de rango muy bajo entrenados sin GPU, con una evaluación de retención estricta que evita fuga de pasajes entre entrenamiento y test. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y la documentación pública es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `hyperiongray/qwennifer-flash-2.4t`; adaptación dispersa de `lm_head` de rango 4 |
| Parametros totales | No disponible (solo se indica rango 4 en `lm_head`; el modelo base no detalla su tamaño) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se indican cuantizaciones soportadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json`; indice SQLite FTS5 (`references.sqlite`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (PEFT) de rango 4 aplicado de forma dispersa sobre la capa `lm_head` del modelo base `hyperiongray/qwennifer-flash-2.4t`. El entrenamiento se realizó con MeZO (zeroth-order optimization, que estima gradientes sin retropropagación completa) en un esquema denominado "GPUless native averaged MeZO", apoyado en pTPU con instrucciones VNNI. Este enfoque reduce drásticamente los requisitos de memoria de entrenamiento, aunque el autor no publica detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

El autor afirma que la evaluación se realizó con "zero train/test passage leakage", es decir, sin que ninguno de los pasajes usados en entrenamiento aparezca en los conjuntos de evaluación. El repositorio incluye además `eval/scores.json` con las puntuaciones exactas y `release.json` con la procedencia del artefacto, lo que facilita la trazabilidad. El índice `references.sqlite` permite recuperación FTS5 totalmente offline, sin dependencias de servicios externos.

## Capacidades

- Generación de texto en inglés orientada a conocimiento técnico de seguridad defensiva.
- Especialización en autenticación y autorización de APIs: OAuth2, OIDC, validación de JWT, prevención de BOLA/IDOR, configuraciones erróneas de CORS y suplantación de webhooks.
- Recuperación aumentada (RAG) offline mediante el índice SQLite FTS5 incluido en el repositorio.
- Integración con el ecosistema PEFT: el adaptador se carga sobre el modelo base mediante la librería `peft`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Revisión de configuración de OAuth2/OIDC: el adaptador puede responder preguntas sobre flujos de autorización, scopes y validación de tokens, apoyándose en el índice FTS5 para citar referencias concretas en entornos sin conexión.
- Auditoría de validación de JWT: útil para consultar buenas prácticas sobre verificación de firma, algoritmo (`alg`), expiración y claims antes de integrar comprobaciones en un pipeline de revisión de código.
- Prevención de BOLA/IDOR en diseño de APIs: el modelo sirve como asistente de consulta para identificar patrones de autorización a nivel de objeto y proponer controles en revisiones de arquitectura.
- Formación y concienciación en seguridad: generación de explicaciones técnicas en inglés sobre CORS, webhooks y errores comunes de autenticación, con el índice de referencias como respaldo documental.
- Asistente interno de documentación de seguridad: despliegue en un entorno aislado (sin GPU, dado el origen "GPUless" del entrenamiento) para responder consultas del equipo de desarrollo sobre políticas de autenticación.
- Generación de checklists de hardening: a partir de preguntas concretas sobre configuración de API gateways, CORS y validación de tokens, el modelo puede producir listas de comprobación técnicas en inglés.
- Evaluación comparativa de proveedores de identidad: consulta sobre diferencias de configuración entre OIDC providers usando el modo RAG con `references.sqlite`.

## Benchmarks y rendimiento

El autor publica una evaluación held-out propia (sin fuga de pasajes entre train y test). Los resultados disponibles son:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 234 | 47.01% | 49.57% | 3.290 | 2.898 |
| Con recuperacion FTS5 (`test-rag`) | 564 | 75.89% | 77.13% | 1.586 | 1.411 |

La mejora del adaptador sobre el modelo base es modesta pero consistente: +2.56 puntos de Top-1 en modo cerrado y +1.24 puntos con recuperación, con reducción de NLL en ambos casos (de 3.290 a 2.898 y de 1.586 a 1.411). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador LoRA en sí es de tamaño mínimo (el repositorio ocupa 0.0 GB), pero el requisito real depende del modelo base `qwennifer-flash-2.4t`, cuyas especificaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor destaca que el entrenamiento fue "GPUless", pero no indica requisitos de inferencia.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base; el índice `references.sqlite` requiere SQLite con FTS5 habilitado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador pertenece a una familia propia (`cybermodels` de Hyperion Gray, versión v0.3) con otros adaptadores especializados por tema, pero no se han facilitado datos de esos otros artefactos ni de alternativas de terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-api-authz-2.4t | No disponible (LoRA rango 4) | No disponible | Top-1 49.57% closed / 77.13% RAG (eval propia) | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado únicamente en inglés y en un dominio muy estrecho, el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: el autor no publica tasas de alucinación; en un dominio de seguridad, las respuestas incorrectas sobre validación de JWT u OAuth2 pueden tener consecuencias graves, por lo que se recomienda verificación humana.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `qwennifer-flash-2.4t` tiene su propia licencia que debe verificarse antes de producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad. La evaluación se limita a 234 y 564 tokens de test, muestras muy pequeñas para extraer conclusiones robustas. El adaptador depende del modelo base exacto indicado en la model card.
- El índice `references.sqlite` debe mantenerse actualizado manualmente; no se indica proceso de actualización.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-api-authz-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
