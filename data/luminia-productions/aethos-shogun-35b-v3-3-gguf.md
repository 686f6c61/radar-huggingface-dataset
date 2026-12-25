# Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF

## Resumen

AETHOS Shogun-35B v3.3 es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 256 expertos sin podar, publicado por Luminia Privacy Labs en formato GGUF cuantizado en Q6_K. Aunque el nombre comercial indica "35B", los metadatos del Hub registran 55.518.065.792 parametros totales en los pesos, y la model card lo describe como un modelo de capacidad completa orientado a GPUs de 48-80 GB y estaciones de trabajo con memoria unificada. Su contexto nativo declarado es de 1.048.576 tokens (1M).

El modelo forma parte de la "AETHOS Sovereign Suite" y esta especializado en razonamiento sobre grafos de ataque y arquitectura defensiva: Active Directory/Kerberos/ADCS, IAM en la nube, pipelines OIDC, RBAC de Kubernetes, respuesta a incidentes en Linux, migracion a criptografia post-cuantica (ML-KEM/ML-DSA) y auditoria de cadena de suministro/SBOM. Se distribuye bajo licencia Apache 2.0 y soporta oficialmente ingles, neerlandes y frances.

Su relevancia reciente se debe a dos factores: por un lado, la model card enfatiza la transparencia de la cadena de suministro publicando la plantilla de chat en texto plano con checksums SHA-256 verificables; por otro, el release coincide con el ecosistema Qwen4, lo que permite ejecutarlo en llama.cpp, Ollama y LM Studio con la plantilla de chat compatible de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Qwen4, 256 expertos sin podar |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub); etiqueta comercial "35B" |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos (1M); el ejemplo oficial de `llama-server` usa 131.072 |
| Tipos de cuantizacion | Q6_K (distribucion principal, 50,6 GB); la model card descarta Q4_0 en KV cache y menciona "0% Q4" |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat Jinja2: `qwen4_chat_template.jinja`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts basada en Qwen4, con 256 expertos y sin poda de expertos, segun la model card. No se especifica el numero de parametros activos por token ni el numero de capas. El repositorio distribuye exclusivamente pesos GGUF en cuantizacion Q6_K, sin versiones BF16 publicadas, y la plantilla de chat se publica como archivo Jinja2 de 66 lineas (3.518 bytes) que solo implementa la seleccion de `reasoning_effort` y el formato OpenAI-compatible de `<tools>`, `<tool_call>` y `<tool_response>`.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La unica informacion operativa relevante es el contrato de arranque para `llama-server`: `-ngl 99`, cache de KV en `q8_0` para claves y valores (`-ctk q8_0 -ctv q8_0`), `flash attention` activado, `--jinja` y dos overrides de tokens especiales (`eos_token_id=248046`, `eot_token_id=248044`). Se advierte de no usar `--reasoning-format deepseek`, no usar Q4_0 como KV cache y mantener `dry_multiplier=0` para tool-calling.

## Capacidades

- Generacion de texto multiturno con contexto nativo de 1M de tokens, disenado para investigaciones multi-repositorio y triaje de telemetria RF/PCAP.
- Razonamiento de nivel macro sobre seguridad: grafos de ataque multi-etapa, Active Directory/Kerberos/ADCS, IAM en la nube, OIDC en CI/CD, RBAC de Kubernetes y respuesta a incidentes en Linux (eBPF, memoria).
- Criptografia post-cuantica: documentado para migracion a ML-KEM y ML-DSA.
- Auditoria de cadena de suministro y SBOM, con soporte para analisis de seguridad de sistemas.
- Tool calling y function calling en cadenas anidadas de JSON, con formato compatible con OpenAI.
- Modo de razonamiento con `reasoning_effort` configurable a traves de la plantilla de chat (etiquetas think).
- Precisicion declarada en prompts cortos (<= 32 tokens) y en auditorias extensas de varios archivos.
- Multilingue limitado a ingles, neerlandes y frances.
- Sin filtrado de prompts por parte de terceros, segun el autor.
- Integracion prevista con otros modelos de la suite: Cerberus-4B-Oracle para compresion de logs y Cerberus-9B-Vision para forense multimodal.

## Casos de uso

- Razonamiento sobre grafos de ataque y red team autorizado: el modelo analiza rutas de movimiento lateral, relaciones de confianza entre dominios y configuraciones de Kerberos/ADCS, aprovechando el contexto de 1M para incluir toda la documentacion de un entorno.
- Auditoria de IAM en la nube y pipelines CI/CD OIDC: se empleaca para revisar politicas de roles, permisos concedidos a identidades federadas y configuraciones de OIDC, generando listados de exposiciones y recomendaciones de endurecimiento.
- Revisión de RBAC de Kubernetes y politicas de red: el modelo puede recibir manifiestos y roles para identificar excesos de permisos y comparar contra politicas de minimo privilegio.
- Respuesta a incidentes en Linux: con contexto largo y telemetria procedente de herramientas como eBPF, el modelo correlaciona eventos de memoria y procesos para reconstruir cronologias de intrusion.
- Planificacion de migracion a criptografia post-cuantica: analisis de inventarios criptograficos y propuesta de transicion a ML-KEM/ML-DSA con fases y compatibilidad intermedia.
- Auditoria de cadena de suministro y SBOM: dado el volumen de componentes y dependencias, el modelo enumera componentes, detecta pratiques de anclaje de dependencias y razona sobre riesgos de proveedor.
- Automatizacion de triaje forense multimodal en combinacion con Cerberus-9B-Vision: el Shogun actua como razonador de nivel superior sobre resultados de modelos pequeños de vision y logs.
- Investigacion sobre codigo y documentacion tecnica en multiples repositorios: aprovecha el contexto de 1M para realizar revisiones cruzadas y responder preguntas de arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 50,6 GB en disco; en GPU cabe en tarjetas de 48-80 GB. No se publica un desglose de VRAM por contexto (excepto la referencia de otro modelo de la suite, no aplicable directamente aqui).
- GPU recomendadas: la model card menciona expresamente GPUs de 48-80 GB (A100 80 GB, H100 80 GB) y estaciones de trabajo con memoria unificada. Para GPUs de 24 GB el autor remite a otra version podada (AETHOS-Shogun-20B-Apex v2.0, 16,05 GiB de VRAM).
- Compatibilidad con consumer GPU: no cabe en GPUs de consumo de 24 GB o inferiores. Requiere GPUs profesionales con 48 GB o memoria unificada de 64 GB o mas.
- Opciones de despliegue: `llama.cpp` (con `llama-server`), Ollama y LM Studio segun los tags, ademas de cualquier runtime GGUF compatible. Existe un SDK Python (`luminia-sdk-python`) y un harness de evaluacion (`aethos-eval-harness`).
- Opciones de cuantizacion: Q6_K es la unica distribuida en este repositorio; no se publica Q4, Q8 ni BF16 en el mismo repositorio. Nota: el numero de parametros real (55,5B) hace inviable un Q8 en 80 GB con contexto largo.
- Latencia y throughput: no disponible.
- Configuracion de contexto recomendada en el ejemplo oficial: `-c 131072` (128K) frente a los 1.048.576 nativos; la memoria de KV cache con saltos largos de contexto tiene coste alto incluso con `q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AETHOS Shogun-35B v3.3 (este modelo) | 55,5B totales (Q6_K 50,6 GB) | 1M nativo | Apache 2.0 | GGUF en HF | Especializado en ciberseguridad y sistemas |
| AETHOS Shogun-20B-Apex v2.0 | 20B aprox. (16,05 GiB en VRAM segun card) | 393K VRAM / 1M en A100 | no disponible en esta ficha | GGUF en HF | Edicion podada para GPU de 24 GB |
| AETHOS Cerberus-4B-Oracle v3.3 | 4B | no disponible | no disponible | GGUF en HF | Modelo auxiliar de compresion de logs |
| AETHOS Cerberus-9B-Vision v3.3 | 9B | no disponible | no disponible | GGUF en HF | Modelo multimodal de forense |

No se dispone en la informacion proporcionada de una comparativa con modelos competidores fuera de la suite AETHOS (por ejemplo, otros MoE de ~50B o modelos especializados en ciberseguridad). Los datos de los modelos de la suite son los que figuran en la model card del Shogun; no se han verificado contra sus fichas propias.

## Limitaciones y advertencias

- La etiqueta comercial "35B" no coincide con los 55.518.065.792 parametros reales registrados en los metadatos del Hub; hay que presupuestar memoria para el tamano real de 50,6 GB en Q6_K.
- No hay informacion sobre datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO), lo que impide evaluar sesgos sistematicos por origen de datos.
- El numero de parametros activos no se publica, lo que dificulta estimar throughput real en cada GPU.
- Riesgo de alucinacion: como modelo de proposito general en dominios tecnicos de seguridad, puede fabricar CVE, hashes, configuraciones o comandos plausibles; la model card advierte de que la verificacion determinista se realiza en la plataforma cerrada, no en la version open-weight.
- Idioma: solo se soportan ingles, neerlandes y frances; no hay soporte oficial de castellano.
- Licencia Apache 2.0 permite uso comercial, pero la model card declara los checkpoints como "Research Preview" y reserva los motores de produccion (PALAMEDES) para su plataforma privada. Conviene leer el aviso completo del autor antes de uso en produccion.
- Seguridad de la cadena de suministro: el propio autor advierte de repositories Qwen4 GGUF de terceros con inyecciones en plantillas de chat. Aunque publica SHA-256 y plantilla en texto plano, es imprescindible verificar los checksums antes de ejecutar en entornos de agente.
- Requisitos duros del arranque: la plantilla de chat y los overrides de tokens especiales son obligatorios; ignorarlos produce comportamiento incorrecto en tool-calling y razonamiento.
- No hay benchmarks publicados, por lo que no es posible validar las afirmaciones de "precisicion" en prompts cortos o en long-context mas alla de la declaracion del autor.
- El contexto nativo de 1M no equivale a contexto efectivo; el ejemplo oficial usa 128K, lo que sugiere que el coste computacional a 1M es muy alto.
- No se distribuyen pesos en formatos alternativos (safetensors) para fine-tuning o evaluacion con frameworks no basados en GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF
- Plantilla de chat Qwen4: https://huggingface.co/Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF/blob/main/qwen4_chat_template.jinja
- Version podada 20B-Apex v2.0: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- AETHOS Cerberus-4B-Oracle v3.3: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- AETHOS Cerberus-9B-Vision v3.3: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- Sitio del autor: https://luminiaproductions.com
- Plataforma del autor: https://platform.luminiaproductions.com
- Contacto: https://luminiaproductions.com/contact/
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Harness de evaluacion: https://github.com/luminiaproductions-ai/aethos-eval-harness
