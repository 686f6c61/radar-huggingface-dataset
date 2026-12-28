# Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF

## Resumen

AETHOS-Cerberus-35B-Shogun-v3.3-GGUF es la distribucion cuantizada en Q6_K de AETHOS Shogun-35B v3.3, un modelo de lenguaje de tipo mixture-of-experts (MoE) de 256 expertos desarrollado por Luminia Privacy Labs (Luminia-productions) como parte de su suite AETHOS Sovereign. Los pesos publicados en el Hub suman 55.518.065.792 parametros, y el repositorio ocupa 50,6 GB en formato GGUF, lo que refleja que se distribuye sin poda de expertos y con cuantizacion Q6_K (el autor indica "0% Q4").

El modelo esta orientado a tareas de ciberseguridad de nivel arquitectonico: razonamiento sobre grafos de ataque, Active Directory/Kerberos/ADCS, IAM en cloud y pipelines OIDC de CI/CD, RBAC de Kubernetes, respuesta a incidentes en Linux (eBPF y memoria), migracion a criptografia post-cuantica (ML-KEM / ML-DSA), seguridad de sistemas moviles con TEE y auditoria de cadena de suministro/SBOM. Declara una ventana de contexto nativa de 1.048.576 tokens y esta etiquetado para uso con llama.cpp, Ollama y LM Studio.

Es relevante ahora porque combina contexto de 1M tokens con cadenas de tool calling anidadas en JSON, un patron habitual en agentes de analisis de seguridad, y porque el autor publica la plantilla de chat en texto plano con checksums SHA-256 verificables tras informes de repositorios GGUF de terceros con inyecciones de prompt ocultas en plantillas. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos (sin poda), segun la model card |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos (1M); el ejemplo de arranque usa -c 131072 |
| Tipos de cuantizacion | Q6_K (0% Q4 segun el autor); cache KV recomendada q8_0 |
| Idiomas soportados | en, nl, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La model card describe un MoE de 256 expertos "full unpruned", es decir, sin eliminar expertos, pensado para GPUs de 48-80 GB o estaciones con memoria unificada grande. Los tags del repositorio incluyen "qwen4", "moe" y "aethos", lo que sugiere una base derivada de la familia Qwen4 y una adaptacion propia de la suite AETHOS, aunque no se detalla el procedimiento de destilacion, fine-tuning o fusion empleado. El numero de parametros activos por token no se publica.

No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Si se documentan detalles operativos: requiere una plantilla de chat especifica (`qwen4_chat_template.jinja`) con overrides de tokens EOS/EOT (248046 y 248044), soporte de `--jinja`, `-fa on` (flash attention) y una restriccion concreta sobre `per_layer_token_embd.weight` en CPU (`-ot '^per_layer_token_embd\.weight$=CPU'`), lo que apunta a un diseño con embeddings por capa. El autor advierte de no usar `--reasoning-format deepseek`, de mantener la cache KV distinta de Q4_0 y de fijar `dry_multiplier=0` para tool calling. El repositorio incluye checksums SHA-256 del GGUF (`95859500...1a889`) y de la plantilla de chat (`51a7ceeb...783cb0`) para auditoria.

## Capacidades

- Generacion de texto tecnico y razonamiento multi-paso sobre dominios de seguridad: Active Directory, Kerberos, ADCS, IAM cloud, Kubernetes RBAC, eBPF, criptografia post-cuantica y SBOM.
- Tool calling y function calling, incluido encadenamiento de llamadas anidadas en JSON; el autor menciona "complex nested JSON tool-calling chains".
- Operacion agentica con contexto de 1M tokens: investigaciones sobre multiples repositorios, triaje de telemetria RF/PCAP y auditorias de muchos ficheros sin perder vision global.
- Multilingue limitado a ingles, neerlandes y frances segun los metadatos del Hub.
- Respuestas precisas en consultas tecnicas muy cortas (<= 32 tokens segun el autor).
- Integracion con la pipeline de la propia suite: AETHOS-Cerberus-4B-Oracle v3.3 para compresion de logs y enrutado de trazas, y AETHOS-Cerberus-9B-Vision v3.3 para analisis multimodal y verificacion empirica.
- Modo razonamiento: la model card menciona la opcion `--reasoning-format` y las restricciones de configuracion asociadas, pero no documenta un modo thinking explicito con etiquetas think.

## Casos de uso

- Auditoria de Active Directory y ADCS: el modelo puede procesar volcados extensos de politicas, configuraciones de Kerberos y objetos de directorio gracias a la ventana de 1M tokens, y razonar sobre rutas de escalada de privilegios a nivel de arquitectura.
- Revision de seguridad en pipelines CI/CD: con soporte de tool calling puede integrarse en un flujo automatizado que lea manifiestos, workflows y configuraciones de OIDC y devuelva hallazgos estructurados en JSON.
- Analisis de incidentes en Linux con trazas eBPF y volcados de memoria: la combinacion de contexto largo y cadena de llamadas a herramientas permite correlacionar telemetria de multiples nodos y procesos.
- Planificacion de migracion a criptografia post-cuantica: evaluar inventarios de algoritmos (ML-KEM, ML-DSA) y proponer fases de migracion sobre bases de codigo completas.
- Triaje de telemetria de red (PCAP/RF): resumir y clasificar grandes volumenes de eventos combinando este modelo con el modelo Oracle de 4B para compresion previa de logs.
- Revision de seguridad de sistemas moviles endurecidos y TEE: analisis de configuraciones, politicas y supuestos de confianza en documentos tecnicos extensos.
- Auditoria de cadena de suministro y SBOM: lectura de arboles de dependencias, ficheros de bloqueo y manifiestos para identificar componentes vulnerables o comprometidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card enlaza a una pagina de "24/24 Blind Security Gauntlet & Benchmarks" en el sitio del autor, pero los valores concretos no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF Q6_K ocupa 50,6 GB, de modo que la inferencia completa requiere al menos ~48-52 GB de memoria entre GPU y RAM. El autor dirige explicitamente a GPUs de 48-80 GB o estaciones con memoria unificada grande.
- GPUs recomendadas: A100 80 GB, H100 80 GB y GPUs de estacion de trabajo con 48 GB o mas. No cabe en GPUs de consumo de 24 GB; para ese caso el autor remite a AETHOS-Shogun-20B-Apex v2.0 (16,05 GiB de VRAM).
- Opciones de despliegue: llama.cpp (`llama-server` con la linea de comandos documentada: `-ngl 99 -c 131072 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`), Ollama y LM Studio (ambos en los tags). La cache KV en q8_0 reduce el coste de un contexto muy largo.
- Offload parcial: el autor indica enviar `per_layer_token_embd.weight` a CPU con `-ot '^per_layer_token_embd\.weight$=CPU'`, util para liberar memoria de GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AETHOS-Cerberus-35B-Shogun-v3.3-GGUF | 55.518 M totales (MoE, 256 expertos) | 1.048.576 | apache-2.0 | GGUF en Hugging Face | 50,6 GB, Q6_K, sin poda de expertos |
| AETHOS-Shogun-20B-Apex v2.0 | no disponible | 393K en VRAM pura, 1M en A100 | no disponible en la informacion | GGUF en Hugging Face | Edicion podada para 24 GB (16,05 GiB) |
| AETHOS-Cerberus-4B-Oracle v3.3 | 4B | no disponible | no disponible en la informacion | GGUF en Hugging Face | Especializado en compresion de logs y enrutado de trazas |
| AETHOS-Cerberus-9B-Vision v3.3 | 9B | no disponible | no disponible en la informacion | GGUF en Hugging Face | Multimodal, forense de imagen |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos MoE de terceros de tamano similar.

## Limitaciones y advertencias

- No se publican datos de evaluacion cuantitativos en la model card: el rendimiento declarado es cualitativo ("excels at..."), por lo que cualquier cifra de mejora respecto a otros modelos no esta verificada.
- Riesgo de alucinacion no evaluado: en tareas de seguridad, una recomendacion erronea sobre configuracion de ADCS, IAM o crypto puede tener impacto operativo directo.
- Idiomas: solo se declaran en, nl y fr; no hay soporte español documentado.
- Contexto: aunque declara 1M tokens nativos, el ejemplo de arranque usa `-c 131072`, y la calidad efectiva en ventanas de un millon de tokens no esta validada con benchmarks publicos.
- Configuracion fragil: requiere una plantilla de chat concreta, overrides de tokens EOS/EOT y restricciones explicitas (no usar Q4_0 en cache KV, no usar `--reasoning-format deepseek`, `dry_multiplier=0` para tool calling). Una configuracion incorrecta degrada el tool calling.
- Licencia Apache 2.0 para los pesos, pero el ecosistema depende de plantillas y utilidades publicadas por el autor: verificar los SHA-256 antes de desplegar en entornos sensibles.
- La model card incluye promocion comercial de servicios de pago del autor (enclave alojado, CLI, hardware); conviene separar esas afirmaciones de las especificaciones tecnicas verificables.
- No se documenta el procedimiento de entrenamiento ni el origen de los datos, lo que dificulta evaluar sesgos, contaminacion de benchmarks o cumplimiento en contextos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF
- Edicion podada: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo Oracle 4B: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- Modelo Vision 9B: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- Plataforma AETHOS: https://platform.luminiaproductions.com/
- Benchmarks del autor: https://platform.luminiaproductions.com/benchmarks/
- Sitio del desarrollador: https://luminiaproductions.com
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Eval harness: https://github.com/luminiaproductions-ai/aethos-eval-harness
- Plantilla de chat: https://huggingface.co/Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF/blob/main/qwen4_chat_template.jinja
