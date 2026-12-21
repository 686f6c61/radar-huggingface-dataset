# HyperionGrayAI/cybermodels-cloud-iam-8b

## Resumen

HyperionGrayAI/cybermodels-cloud-iam-8b (v0.3) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-8B, especializado en seguridad defensiva aplicada a Cloud IAM, higiene de credenciales y defensa de infraestructura. Lo desarrolla HyperionGrayAI dentro de su familia "Cybermodels" y se publica bajo licencia Apache 2.0, con soporte exclusivo para inglés.

El adaptador se ha entrenado con una técnica poco habitual: "GPUless native averaged MeZO + pTPU VNNI", con una adaptación rank-4 sparse sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. El alcance declarado es estrictamente defensivo: políticas IAM de mínimo privilegio, federación OIDC/STS, IMDSv2, prevención de confused deputy y guardrails de almacenamiento.

Su relevancia radica en que demuestra un patrón de especialización de bajo coste (LoRA de rango muy bajo, entrenamiento sin GPU) sobre un modelo de 8B con ventana de contexto amplia, orientado a conocimiento técnico verificable y con un índice de referencia offline en SQLite FTS5 incluido en el repositorio. El repositorio ocupa 0.0 GB según los metadatos, por lo que el tamaño real de los pesos no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptación rank-4 sparse en `lm_head` |
| Parametros totales | No disponible (el modelo base Qwen3-8B tiene 8B; el adaptador no declara su recuento verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se publica adaptador en safetensors y GGUF v3 LoRA para llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json`, GGUF v3 LoRA (`adapter.gguf`), indice `references.sqlite` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-8B mediante PEFT/LoRA con rango 4 y una adaptación sparse específica en la cabeza de salida (`lm_head`). El entrenamiento se realizó con "GPUless native averaged MeZO + pTPU VNNI", es decir, optimización zeroth-order (MeZO) con promediado nativo y aceleración VNNI sobre pTPU, sin GPU. Se declara ausencia de fuga de pasajes entre los splits de entrenamiento y de evaluación ("zero passage leakage").

El repositorio incluye además un índice de referencia offline en SQLite FTS5 (`references.sqlite`), lo que permite un flujo de recuperación (RAG) local y reproducible, y un archivo `release.json` con procedencia. El dataset de equipo y el catálogo se publican en HyperionGrayAI/cybermodels-team y HyperionGrayAI/cybermodels-v0.3. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con conocimiento técnico de seguridad defensiva.
- Conocimiento especializado en Cloud IAM: diseño de políticas de mínimo privilegio, federación OIDC/STS, IMDSv2, prevención de confused deputy y guardrails de almacenamiento.
- Higiene de credenciales y defensa de infraestructura.
- Flujo de recuperación aumentada mediante el índice FTS5 incluido (`references.sqlite`), con respuestas ancladas a referencias.
- Integración como adaptador LoRA sobre Qwen3-8B, lo que permite reutilizar las capacidades generales del base (razonamiento, código, matemáticas) y añadir la especialización.
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Revisión de políticas IAM: el modelo puede analizar documentos de política de AWS/GCP/Azure y señalar permisos excesivos, wildcards o rutas de escalada de privilegios, apoyándose en el índice FTS5 para citar referencias concretas.
- Auditoría de federación OIDC/STS: generar y revisar configuraciones de confianza entre proveedores de identidad y cuentas cloud, detectando condiciones de confianza demasiado amplias.
- Endurecimiento de metadatos de instancia: producir guías y comprobaciones para forzar IMDSv2 y evitar la exposición de credenciales temporales en instancias EC2.
- Prevención de confused deputy: asistir en la redacción de condiciones `aws:SourceAccount`/`aws:SourceArn` y validar plantillas de roles cross-account.
- Guardrails de almacenamiento: proponer políticas de bucket y de cifrado, y revisar configuraciones de acceso público en S3/GCS.
- Formación interna de equipos de seguridad: generar explicaciones técnicas con referencias verificables para materiales de onboarding, aprovechando la indexación offline.
- Asistente de documentación defensiva en pipelines internos: integrar el adaptador en un flujo de consulta con recuperación local para responder preguntas sobre IAM sin depender de servicios externos.

## Benchmarks y rendimiento

Evaluación held-out declarada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 265 | 37.74% | 40.00% | 6.823 | 6.774 |
| Con recuperacion FTS5 (`test-rag`) | 613 | 70.64% | 70.47% | 3.534 | 3.473 |

La mejora del adaptador es moderada en Top-1 (+2.26 puntos en cerrado, -0.17 en RAG) y consistente en NLL (reducción de 0.049 en cerrado y 0.061 en RAG). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio declara 0.0 GB y el recuento de parámetros no está verificado. Como referencia, un adaptador LoRA sobre un base de 8B suele requerir cargar el base completo (aproximadamente 16 GB en fp16, 8-10 GB en cuantización de 8 bits, 5-6 GB en 4 bits), pero estos valores no están confirmados por el autor.
- GPU recomendadas: no especificadas. El entrenamiento se declara "GPUless", pero la inferencia no indica requisitos.
- Cabe en GPU de consumo: no confirmado; dependerá del formato de carga del base Qwen3-8B y de la cuantización elegida.
- Opciones de despliegue: llama.cpp mediante el `adapter.gguf` v3 incluido, y PEFT sobre Qwen3-8B con `adapter_model.safetensors`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-cloud-iam-8b | LoRA sobre Qwen3-8B | No disponible | Cloud IAM y seguridad defensiva | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la informacion | Generalista | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de seguridad defensiva | No disponible | No disponible | Seguridad | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El alcance es estrictamente defensivo; no debe emplearse para generación de contenido ofensivo ni explotación.
- Idioma limitado al inglés: no hay soporte declarado para castellano ni otros idiomas.
- Mejora de rendimiento moderada frente al base en evaluación cerrada (+2.26 puntos de Top-1), por lo que el adaptador no sustituye al base en tareas generales.
- Riesgo de alucinación en detalles de configuración cloud; se recomienda usar el índice FTS5 y validar contra documentación oficial.
- El recuento de parámetros y el tamaño real del repositorio no están verificados (0.0 GB declarados), lo que impide estimar con fiabilidad los requisitos de hardware.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios términos que deben respetarse.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.
- No se declaran capacidades de tool calling, agentes ni visión; no asumir su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-cloud-iam-8b
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Catálogo v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
