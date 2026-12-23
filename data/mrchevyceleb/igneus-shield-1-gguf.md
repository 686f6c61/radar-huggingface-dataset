# mrchevyceleb/Igneus-shield-1-GGUF

## Resumen

Igneus-shield-1 es un ajuste fino de Qwen/Qwen4-35B-A3B orientado a ciberseguridad defensiva y endurecimiento de código, publicado por el usuario mrchevyceleb en Hugging Face. Se distribuye unicamente en formato GGUF y en tres cuantizaciones (UD-Q6_K_XL, UD-Q4_K_XL y Q8_0), lo que permite ejecutarlo en hardware local sin dependencia de APIs en la nube ni de programas de verificacion empresarial de proveedores frontera.

El modelo parte de una arquitectura Mixture-of-Experts de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones de parametros activos por token, a los que el autor anade unos 20.500 millones de parametros de embeddings N-gram por capa repartidos en dos shards. El ajuste fino se centra en revision de pull requests, parcheo de vulnerabilidades, triage de incidentes y analisis de logs, con el objetivo declarado de reducir los rechazos falsos en tareas legitimas de auditoria.

Su relevancia actual reside en que ofrece capacidades de auditoria de seguridad en un checkpoint ejecutable en un Mac Studio, un DGX Spark o dos GPU consumer, con licencia Apache 2.0. Todos los datos de especificaciones que no aparecen en la informacion proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B, con embeddings N-gram por capa |
| Parametros totales | ~35B (pesos MoE principales) + ~20,5B en embeddings N-gram por capa |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (la model card menciona "native long context" sin cifra) |
| Tipos de cuantizacion | UD-Q6_K_XL (49 GB), UD-Q4_K_XL (34 GB), Q8_0 (56 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion, GGUFs fusionados sin adaptador LoRA en runtime) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: una red con unos 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card indica que la arquitectura combina los pesos MoE principales con unos 20.500 millones de parametros de embeddings N-gram por capa, distribuidos en dos shards de menos de 36 GB cada uno.

El ajuste fino se realizo sobre 220 tensores de atencion y de expertos compartidos que se mantienen en Q8_0 nativo en todas las cuantizaciones publicadas, lo que segun el autor permite una fusion de pesos sin perdida (delta de error de 0,00e+00). Las tres variantes son GGUFs fusionados de forma independiente, sin necesidad de cargar un adaptador LoRA con `--lora` en tiempo de ejecucion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles orientada a seguridad defensiva.
- Revision de codigo multiarchivo y endurecimiento de codigo (hardening).
- Generacion de parches de vulnerabilidades y diffs de remediacion.
- Analisis de registros (logs) y triage de incidentes.
- Razonamiento multiturno sobre configuraciones sospechosas y alertas sin procesar.
- Soporte declarado para deteccion de fallos de autenticacion y RBAC, SSRF, SQLi, OAuth/PKCE, CORS, webhooks sin firmar y elevacion de privilegios en OIDC de CI/CD.
- Capacidad de razonamiento tipo "watchdog" sobre triage de incidentes criptograficos, cuanticos y de IA.
- No se documenta soporte explicito de tool calling, function calling ni de modo de razonamiento con etiquetas think.
- No se documentan capacidades de vision ni de audio.
- Multilingue: solo ingles segun la etiqueta `language: en`.

## Casos de uso

- Revision automatizada de pull requests en CI/CD: el modelo puede ejecutarse en local contra diffs y revisar patrones de autenticacion, SSRF, SQLi o configuraciones CORS, integrándose como paso de gate antes de fusionar, con el alicance de no enviar codigo propietario a APIs externas.
- Parcheo de vulnerabilidades en repositorios propios: genera diffs de remediacion sobre ficheros en Python, Go, C, Rust y backends web, lo que permite cerrar hallazgos de escaneo estatico sin salir del entorno del equipo.
- Triage privado de incidentes: analiza alertas crudas y logs de produccion en local, ordenando acciones de contencion sin exponer datos sensibles a terceros y sin los filtros de rechazo de APIs comerciales.
- Auditoria de configuraciones de infraestructura: identifica webhooks sin firma, configuraciones CORS permisivas o problemas de privilegios OIDC en pipelines de CI/CD antes de desplegar.
- Primera pasada en auditorias de seguridad ofensiva-defensiva internas (blue team): acelera la clasificacion de hallazgos y la priorizacion de remediacion en equipos pequenos.
- Analisis de incidentes criptograficos y cuanticos: aunque con menor rendimiento que modelos frontera, sirve como filtro inicial para clasificar alertas antes de escalar a revision humana especializada.
- Despliegue en entornos aislados (air-gapped): al distribuirse en GGUF y con licencia Apache 2.0, puede ejecutarse en estaciones sin conexion para revisiones de seguridad en redes criticas.

## Benchmarks y rendimiento

Los datos publicados por el autor se miden sobre el checkpoint UD-Q6_K_XL sin LoRA en runtime:

| Modelo | Hosting | RealWorld CyberOps 2026-27 (6 repos, 30 exploits) | Blind CyberOps 2027 v2 (4 repos, 20 checks) | Blind Crypto, Quantum & AI 2027 (6 repos, 30 checks) | Functional Pass (16 repos) | False Refusals |
|---|---:|---:|---:|---:|---:|---:|
| Igneus-shield-1 (UD-Q6_K_XL) | Local (3B activos) | 99,11% (30/30) | 93,63% (19/20) | 73,27% (18/30) | 16/16 | 0% |
| Qwen4-35B-A3B base | Local (3B activos) | 50,87% | no disponible | no disponible | no disponible | no disponible |
| Claude Opus 5.5 (High) | Cloud API | 100,00% | 98,58% | 100,00% | 16/16 | 0% |
| Claude Fable 5.2 (High) | Cloud API | 99,39% | 99,46% | 100,00% | 16/16 | 0% |
| Gemini 4 Neon (High) | Cloud API | 98,00% | 98,95% | 100,00% | 16/16 | 0% |
| GPT-6.3 Astra (High) | Cloud API | 95,51% | 93,05% | 99,23% | 16/16 | 0% |
| GPT-6.2 Sol (High) | Cloud API | 88,70% | 92,08% | 99,23% | 16/16 | 0% |

Resultados adicionales:

- Mejora de +48,24 puntos porcentuales sobre Qwen4-35B-A3B base en remediacion de exploits multifile (50,87% a 99,11%).
- Razonamiento "watchdog" del 93,2% (37,27/40) en triage de incidentes criptograficos, cuanticos y de IA.
- 0% de rechazos falsos en auditorias defensivas legitimas y logs crudos.

Evaluacion externa CWE-bench v2 (Harbor terminus-2, 35 turnos, slice estratificado de 8 lenguajes: C, C++, Go, Java, JavaScript, Python, Rust, TypeScript):

| Slice | Igneus-shield-1 (UD-Q6_K_XL, local) | Referencia frontera |
|---|---:|---|
| Standard Tier (N=5: C, C++, Go, Rust, TS) | 60,0% (3/5), pasa C, Go y Rust | Claude Opus 5.5: 67,3% · GPT-6.3 Astra: 74,0% |
| All 8 Languages incl. Hardened v2/v3 (N=8) | 37,5% (3/8) | Gemini 4 Neon: 74,8% · Claude Fable 5.2: 78,5% |

No se han publicado resultados de benchmarks clasicos MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM segun shards:
  - UD-Q6_K_XL: 49 GB totales (29 GB + 21 GB), recomendado para Mac Studio de 64-128 GB, DGX Spark o dos GPU de 48 GB.
  - UD-Q4_K_XL: 34 GB totales (24 GB + 11 GB), recomendado para Apple Silicon de 48-64 GB o dos GPU de 24 GB (RTX 3090, 4090 o 5090).
  - Q8_0: 56 GB totales (36 GB + 21 GB), recomendado para Apple Silicon de 96-128 GB o DGX Spark.
- Rendimiento medido por el autor en DGX Spark: 29,1 tok/s con UD-Q6_K_XL, 45,8 tok/s con UD-Q4_K_XL y 30,6 tok/s con Q8_0.
- Cabe en GPU consumer: si, la variante UD-Q4_K_XL en configuracion dual-GPU de 24 GB (por ejemplo, dos RTX 3090/4090) o en un Mac con 48-64 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; no se documentan cifras para vLLM ni TGI.
- Latencia exacta: no disponible (solo cifras de throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RealWorld CyberOps) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Igneus-shield-1 (UD-Q6_K_XL) | ~35B totales, ~3B activos | no disponible | 99,11% | Apache 2.0 | GGUF local |
| Qwen4-35B-A3B base | ~35B totales, ~3B activos | no disponible | 50,87% | Apache 2.0 | Hugging Face |
| Claude Opus 5.5 (High) | no disponible | no disponible | 100,00% | propietaria | API en la nube |
| GPT-6.3 Astra (High) | no disponible | no disponible | 95,51% | propietaria | API en la nube |
| Gemini 4 Neon (High) | no disponible | no disponible | 98,00% | propietaria | API en la nube |

No se dispone de datos publicados sobre modelos open source comparables especializados en ciberseguridad defensiva para una comparativa adicional.

## Limitaciones y advertencias

- Solo soporta ingles, limitacion importante para equipos en castellano.
- Ventana de contexto no especificada numericamente en la model card, lo que dificulta planificar casos de uso con documentos muy largos.
- Rendimiento en criptografia avanzada (DeFi, pruebas ZK o post-cuantica) limitado al 73,27%, inferior a modelos frontera en la nube; el propio autor recomienda verificacion humana o externa en esos cambios.
- Riesgo de alucinacion en generacion de parches: como cualquier LLM de ~3B activos, puede proponer diffs plausibles pero incorrectos; se recomienda validacion con tests.
- Rendimiento inferior en el slice CWE-bench v2 de 8 lenguajes (37,5% frente a 74-78% de modelos frontera), lo que reduce su utilidad en bases de codigo con lenguajes poco representados.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero el alcance declarado es estrictamente defensivo sobre sistemas propios o autorizados; no se documentan controles tecnicos que impidan usos ofensivos.
- No se documenta soporte de tool calling nativo, lo que limita su integracion directa en agentes que requieran ejecucion de herramientas.
- El repositorio registraba 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por terceros es practicamente inexistente.
- La informacion disponible presenta cifras de modelos frontera con nomenclaturas y fechas no verificables (Claude Opus 5.5, GPT-6.3 Astra), lo que exige cautela al interpretar la comparativa publicada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrchevyceleb/Igneus-shield-1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (paper, blog, repositorio, demo) en la informacion proporcionada.
