# HyperionGrayAI/cybermodels-db-secrets-hardening

## Resumen

HyperionGrayAI/cybermodels-db-secrets-hardening (v0.4) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray como parte de su familia "Cybermodels". Se trata de un especialista de conocimiento tecnico orientado a seguridad defensiva, concretamente a endurecimiento de bases de datos (PostgreSQL, MySQL, Redis), Row-Level Security, autenticacion SCRAM-SHA-256/mTLS, cifrado de sobres con KMS, leases dinamicos de HashiCorp Vault y composicion segura de SQL.

El adaptador se ha entrenado con una tecnica propietaria descrita como "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 sobre `lm_head`, y sin fuga de pasajes entre los splits de entrenamiento y evaluacion. El repositorio incluye el adaptador (`adapter_model.safetensors`), su configuracion, un indice offline SQLite FTS5 de referencia (`references.sqlite`), resultados exactos de evaluacion en `eval/scores.json` y metadatos de procedencia en `release.json`.

Su relevancia radica en que demuestra un flujo de especializacion de bajo coste (entrenamiento sin GPU mediante MeZO) sobre un modelo coder de gran tamano, con evaluacion de fuga cero y un patron de uso claramente orientado a RAG con recuperacion FTS5, donde el adaptador mejora ligeramente al base (88,02% frente a 86,92% de Top-1 con recuperacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptacion dispersa de rango 8 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3-Coder-Next, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT acoplado al modelo base Qwen/Qwen3-Coder-Next. Segun la model card, la adaptacion es de rango 8 y dispersa sobre la capa `lm_head`. El entrenamiento se realizo con una tecnica denominada "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion zeroth-order (MeZO) promediada, ejecutada sin GPU y con instrucciones VNNI sobre pTPU. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El repositorio incluye un indice de referencia offline en SQLite FTS5 (`references.sqlite`) y artefactos de evaluacion (`eval/scores.json`, `release.json`). La evaluacion se plantea en dos condiciones: sin recuperacion (`test-closed`) y con recuperacion FTS5 (`test-rag`), con la afirmacion explicita de ausencia de fuga de pasajes entre entrenamiento y held-out. No se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto tecnico en ingles orientada a seguridad defensiva y sistemas.
- Conocimiento especializado en endurecimiento de PostgreSQL, MySQL y Redis.
- Row-Level Security, autenticacion SCRAM-SHA-256 y mTLS.
- Cifrado de sobres con KMS y gestion de secretos con HashiCorp Vault (leases dinamicos).
- Composicion segura de SQL.
- Integracion con un indice FTS5 de referencia para respuestas basadas en recuperacion (RAG).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Auditoria de configuracion de PostgreSQL: el modelo puede revisar parametros de `pg_hba.conf`, roles y politicas de Row-Level Security para senalar configuraciones permisivas, apoyandose en el indice FTS5 de referencia para citar practicas concretas.
- Asistencia en migracion de autenticacion a SCRAM-SHA-256 y mTLS: genera pasos y fragmentos de configuracion para sustituir metodos heredados en MySQL y PostgreSQL.
- Revision de consultas SQL en pipelines de aplicaciones: el adaptador esta entrenado en composicion segura de SQL, por lo que puede proponer reescrituras parametrizadas que eviten concatenacion insegura.
- Diseno de rotacion de secretos con HashiCorp Vault: el modelo conoce leases dinamicos y puede esbozar politicas de emision y revocacion de credenciales para bases de datos.
- Documentacion interna de seguridad: genera guias tecnicas de endurecimiento de Redis (deshabilitar comandos peligrosos, ACLs, TLS) para equipos de plataforma.
- Soporte a analistas en triaje defensivo: como asistente de consulta sobre controles y configuraciones, con recuperacion FTS5 para reducir alucinaciones en respuestas tecnicas.
- Integracion en un asistente RAG interno: el patron `test-rag` con FTS5 muestra una mejora de Top-1 (88,02% frente a 86,92%) y de NLL (0,651 frente a 0,688), adecuado para busquedas sobre documentacion de seguridad propia.

## Benchmarks y rendimiento

Evaluacion held-out publicada en la model card (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2228 | 44,84% | 44,43% | 2,914 | 2,916 |
| Con recuperacion FTS5 (`test-rag`) | 2921 | 86,92% | 88,02% | 0,688 | 0,651 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es de tamano minimo (el repositorio ocupa 0,0 GB), pero la inferencia requiere cargar el modelo base Qwen/Qwen3-Coder-Next, cuyos requisitos de VRAM no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible (depende del modelo base y de la cuantizacion elegida).
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-Coder-Next, debe cargarse con la libreria `peft` junto al modelo base; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- El entrenamiento se realizo sin GPU (GPUless, MeZO + pTPU VNNI), pero la inferencia no se describe en esos terminos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio modelo base Qwen/Qwen3-Coder-Next actua como linea base en la evaluacion publicada (ver tabla de benchmarks), pero no se dispone de especificaciones ni resultados de terceros para construir una comparativa completa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: en la condicion sin recuperacion (`test-closed`) el Top-1 ronda el 44%, lo que indica una fiabilidad limitada sin el indice FTS5; se recomienda usar el patron RAG.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta especificada y depende del modelo base.
- Restricciones de licencia: Apache 2.0 en el adaptador; debe verificarse la licencia del modelo base Qwen/Qwen3-Coder-Next para uso comercial.
- El adaptador esta restringido a seguridad defensiva y sistemas; no debe emplearse como fuente unica en decisiones de produccion sin revision humana.
- El repositorio tiene un numero muy bajo de descargas (7) y likes (0), lo que sugiere un artefacto reciente y poco validado por la comunidad.
- La evaluacion se limita a un conjunto held-out propio (2228 y 2921 tokens); no hay evidencia de rendimiento en benchmarks externos.
- El entrenamiento con MeZO y pTPU VNNI es una tecnica propietaria del autor; no se documentan detalles reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-db-secrets-hardening
- Dataset de equipo y catalogo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
