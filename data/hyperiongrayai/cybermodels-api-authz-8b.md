# HyperionGrayAI/cybermodels-api-authz-8b

## Resumen

HyperionGrayAI/cybermodels-api-authz-8b es un adaptador LoRA de rango 8 especializado en seguridad defensiva de APIs, desarrollado por Hyperion Gray y publicado sobre el modelo base Qwen/Qwen3-8B. Su ámbito concreto es la autenticación, autorización y defensa de OAuth2 y JWT, cubriendo brechas de autorización a nivel de objeto (BOLA/IDOR), validación incorrecta de JWT, configuraciones erróneas de OAuth2/OIDC, fugas de CORS y suplantación de webhooks. El adaptador se ha entrenado con una técnica denominada GPUless native averaged MeZO + pTPU VNNI, sin ajuste completo de pesos, y se distribuye junto con un índice SQLite FTS5 de referencias para recuperación en inferencia.

La relevancia del modelo reside en su carácter acotado y verificable: el autor incluye un conjunto de evaluación con cero solapamiento de pasajes entre entrenamiento y test, y publica resultados de Top-1 y NLL en condiciones sin recuperación y con recuperación FTS5. El adaptador es compatible con PEFT y también se ofrece en formato GGUF v3 de llama.cpp, lo que permite aplicarlo sobre Qwen3-8B en despliegues locales. No se trata de un modelo autónomo, sino de un delta que debe combinarse con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer Qwen/Qwen3-8B |
| Parametros totales | No disponible; el adaptador es de rango 8 sobre `lm_head` y el tamaño del repositorio es 0.0 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; heredada del modelo base Qwen/Qwen3-8B |
| Tipos de cuantizacion | No disponible; se distribuye adaptador en safetensors y GGUF v3 |
| Idiomas soportados | Inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), GGUF v3 (`adapter.gguf`) y SQLite FTS5 de referencias (`references.sqlite`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre la capa `lm_head` de Qwen/Qwen3-8B. La model card indica que el entrenamiento se realizó con una aproximación de optimización sin memoria de gradiente (GPUless native averaged MeZO) combinada con pTPU VNNI, lo que sugiere un enfoque de ajuste de bajo consumo de hardware y sin almacenar estados de activación completos. El adaptador se exporta como artefacto PEFT estándar y como LoRA GGUF para llama.cpp.

Los datos de entrenamiento son específicos de seguridad defensiva de APIs y se acompañan de un índice de referencias offline (FTS5), lo que permite una condición de inferencia aumentada por recuperación (RAG). El autor declara ausencia de fuga de pasajes entre las particiones de entrenamiento y evaluación. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible.

## Capacidades

- Generación de texto sobre el dominio de seguridad defensiva en APIs.
- Conocimiento aplicado sobre autenticación y autorización: BOLA/IDOR, validación de JWT, configuración de OAuth2/OIDC, CORS y webhooks.
- Recuperación aumentada mediante el índice SQLite FTS5 incluido (`references.sqlite`), que mejora notablemente la precisión en evaluación (`test-rag`).
- Compatibilidad con PEFT para cargar el adaptador sobre Qwen/Qwen3-8B.
- Exportación GGUF v3 LoRA para integración en llama.cpp.
- Hereda del modelo base capacidades de generación y razonamiento, aunque no se documentan capacidades adicionales específicas (tool calling, agentes, visión) en la información disponible.
- No se documenta soporte de actualización en múltiples idiomas; el adaptador se declara solo en inglés.

## Casos de uso

- Revisión de código backend de autenticación: el modelo puede analizar implementaciones de validación de JWT y proponer correcciones concretas sobre comprobaciones de `aud`, `iss`, `exp` y algoritmos permitidos, apoyándose en una ventana de contexto heredada de Qwen3-8B.
- Auditoría de flujos OAuth2/OIDC: se usa para identificar configuraciones erróneas como redirecciones abiertas, scopes excesivos o falta de PKCE, consultando el índice FTS5 de referencias para fundamentar cada hallazgo.
- Detección de BOLA/IDOR en APIs REST: el modelo puede razonar sobre identificadores de objeto y controles de autorización por recurso, generando listas de comprobación y ejemplos de pruebas seguras en entornos de desarrollo.
- Revisión de políticas CORS: se emplea para señalar configuraciones permisivas (`Access-Control-Allow-Origin: *` combinado con credenciales) y sugerir alternativas restrictivas.
- Endurecimiento de verificación de webhooks: el modelo puede redactar recomendaciones sobre firmas HMAC, validación de timestamps y protección frente a reenvíos maliciosos.
- Asistencia en documentación y formación: genera notas de defensa y guías internas sobre buenas prácticas de autorización, con recuperación de referencias para reducir errores factuales.
- Análisis de hallazgos en un canal de seguridad: se integra como paso de enriquecimiento en pipelines de triaje, donde el adaptador aporta explicación técnica sobre fallos de autorización.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a una evaluación held-out sin fuga de pasajes entre entrenamiento y test:

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 234 | 43.16% | 44.44% | 6.148 | 6.107 |
| Con recuperación FTS5 (`test-rag`) | 564 | 73.58% | 73.94% | 2.922 | 2.866 |

La mejora del adaptador frente al base es modesta pero consistente en ambas condiciones, y el salto principal proviene de la recuperación FTS5 (de ~43–44% a ~74% Top-1). No se han publicado resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El repositorio del adaptador mide 0.0 GB; la VRAM real la determina el modelo base Qwen/Qwen3-8B, no el LoRA.
- En inferencia con el adaptador, la memoria requerida es la del modelo base en la cuantización elegida más una sobrecarga mínima por el adaptador de rango 8.
- El entrenamiento se realizó sin GPUs (GPUless MeZO + pTPU VNNI), según la model card, lo que indica un diseño de bajo requisito para ajuste.
- GPU recomendadas: no especificadas por el autor; por el tamaño del base (8B), caben en GPUs de consumo como RTX 4090 con cuantizaciones de 4 bits, y en GPUs de datacenter como A100 y H100 sin cuantizar.
- Opciones de despliegue: llama.cpp (con el LoRA GGUF v3 `adapter.gguf`), frameworks PEFT en Python sobre Qwen3-8B, y por extensión vLLM o TGI si soportan adaptadores LoRA sobre el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables específicos de adaptadores LoRA para seguridad defensiva de APIs en la información proporcionada. Como referencia de categoría, el propio autor publica una colección de adaptadores cybermodels v0.4, pero no se detallan alternativas con cifras para comparar.

| Modelo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperionGrayAI/cybermodels-api-authz-8b | Qwen/Qwen3-8B | No disponible | apache-2.0 | Hugging Face, PEFT y GGUF |
| Otros Cybermodels v0.4 | Qwen3-8B (según colección) | No disponible | apache-2.0 (según filtro) | Hugging Face |
| Qwen/Qwen3-8B (base) | — | No disponible en esta ficha | Según el base | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere cargar Qwen/Qwen3-8B y aplicar el LoRA; no funciona de forma aislada.
- El alcance está estrictamente limitado a seguridad defensiva e ingeniería de sistemas; fuera de ese dominio el comportamiento es el del modelo base y no debe asumirse especialización.
- El adaptador está entrenado solo en inglés; el rendimiento en castellano no está documentado.
- La mejora sin recuperación es pequeña (44.44% frente a 43.16% Top-1); el uso en producción sin el índice FTS5 tiene una precisión limitada en preguntas cerradas.
- Riesgo de alucinación inherente al modelo base; se recomienda usar la recuperación FTS5 y revisar las salidas técnicas.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar también la licencia del modelo base Qwen/Qwen3-8B y los términos de los datos de referencia incluidos.
- El número de parámetros del adaptador es muy reducido (rango 8 sobre `lm_head`), lo que limita la magnitud del ajuste; cualquier claim de rendimiento debe validarse en el propio conjunto de evaluación.
- El recuento de parámetros no está verificado y el tamaño del repositorio es 0.0 GB, por lo que no debe inferirse VRAM a partir de esa cifra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-api-authz-8b
- Dataset del equipo y catálogo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset cybermodels v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
