# Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF

## Resumen

AETHOS Shogun-35B v3.3 es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 256 expertos sin poda, publicado por Luminia Privacy Labs bajo licencia Apache 2.0. La entrega analizada es la cuantizacion GGUF en Q6_K (50,6 GB), que preserva la capacidad completa del modelo original y declara una ventana de contexto nativa de 1.048.576 tokens. Los metadatos del Hub indican 55.518.065.792 parametros totales, aunque el nombre comercial del modelo haga referencia a "35B"; no se especifica el numero de parametros activos por token.

El modelo esta orientado a razonamiento de sistemas complejos y seguridad empresarial: grafos de ataque multi-etapa, Active Directory/Kerberos/ADCS, IAM en cloud, pipelines OIDC, RBAC de Kubernetes, respuesta a incidentes en Linux (eBPF y memoria), migracion a criptografia post-cuantica (ML-KEM/ML-DSA) y auditoria de cadena de suministro/SBOM. Su relevancia actual radica en combinar un contexto de 1M tokens con cadenas de tool calling en JSON anidado, pensado para investigaciones sobre multiples repositorios y triaje de telemetria RF/PCAP.

El autor lo presenta como parte de la suite "AETHOS Sovereign": se integra con AETHOS-Cerberus-4B-Oracle v3.3 (compresion de logs y enrutado de trazas) y AETHOS-Cerberus-9B-Vision v3.3 (forense multimodal). El repositorio incluye plantilla de chat en texto plano con sumas SHA-256 verificables, en respuesta a informes de repositorios GGUF de terceros con inyecciones de prompt ocultas en plantillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 256 expertos, sin poda; presume de ascendencia "Qwen4" segun etiquetas del autor |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica "35B" |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens nativos (1M); ejemplo oficial con `-c 131072` |
| Tipos de cuantizacion | Q6_K (esta entrega; "0% Q4"); se menciona una edicion pruned de 20B separada |
| Idiomas soportados | Ingles, neerlandes, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); compatible con Ollama y LM Studio |
| Tamano del repositorio | 50,6 GB |
| Fecha de creacion / actualizacion | 2026-12-19 / 2026-12-27 |
| Descargas / likes | 3.143 / 2 |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 256 expertos, presentado como "full unpruned", es decir, sin eliminacion de expertos para maximizar amplitud de dominio. El autor lo etiqueta como derivado de "qwen4" y distribuye una plantilla de chat propia (`qwen4_chat_template.jinja`) con un contrato de arranque especifico para `llama-server` que incluye la sobrescritura de los identificadores de tokens EOS y EOT (`248046` y `248044`) y un tratamiento especial de `per_layer_token_embd.weight` en CPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO o tecnicas de post-entrenamiento. Tampoco se detallan innovaciones tecnicas internas mas alla del contexto de 1M nativo y la mencion a "per-layer token embeddings". La model card publica sumas SHA-256 del GGUF y de la plantilla de chat como medida de transparencia de cadena de suministro.

## Capacidades

- Generacion de texto en ingles, neerlandes y frances, con enfasis declarado en consultas tecnicas ultracortas (32 tokens o menos) y auditorias extensas.
- Razonamiento de seguridad: grafos de ataque multi-etapa, AD/Kerberos/ADCS, IAM de cloud, OIDC en CI/CD, RBAC de Kubernetes, eBPF y memoria en Linux, respuesta a incidentes.
- Criptografia post-cuantica: planificacion de migracion a ML-KEM y ML-DSA.
- Auditoria de cadena de suministro y SBOM, y forense de sistemas endurecidos (TEE, movil).
- Tool calling complejo con cadenas anidadas de JSON; la model card advierte de configurar `dry_multiplier=0` para tool calling.
- Autonomia multi-paso sobre investigaciones de multiples repositorios y triaje de telemetria RF/PCAP gracias al contexto de 1M tokens.
- Integracion en pipelines multimodelo con AETHOS-Cerberus-4B-Oracle (compresion de logs) y AETHOS-Cerberus-9B-Vision (forense multimodal).
- Endpoints compatibles con la API de OpenAI (etiqueta `endpoints_compatible`) y CLI/SDK propios.

## Casos de uso

- Auditoria de Active Directory: analizar volcados de BloodHound, registros de Kerberos y configuraciones de ADCS para reconstruir rutas de escalada de privilegios en una sola pasada, aprovechando el contexto de 1M tokens para no perder relaciones entre dominios.
- Revision de infraestructura como codigo en pipelines CI/CD: consumir manifiestos de Kubernetes, configuraciones OIDC y politicas IAM de decenas de repositorios y señalar riesgos de RBAC y confianza federada.
- Respuesta a incidentes en Linux: correlacionar trazas de eBPF, volcados de memoria y logs del sistema con tool calling para consultar aptitudes adicionales (por ejemplo, un motor de busqueda) durante el triaje.
- Auditoria de cadena de suministro: analizar SBOM, ficheros de dependencias y scripts de build para detectar componentes sospechosos; el modelo opera sin filtrado de prompts de terceros, si bien esto no elimina el riesgo de alucinacion.
- Planificacion de migracion post-cuantica: comparar algoritmos actuales contra ML-KEM/ML-DSA y generar un plan por fases sobre un inventario criptografico extenso que supera la ventana de modelos de 128K.
- Triaje de telemetria de red: ingerir capturas PCAP y registros RF para resumir anomalias en cadenas largas de analisis, combinado con el modelo Oracle de 4B que comprime y enruta las trazas.
- Asistente de codigo para agentes autonomos: generar parches y comandos de shell en investigaciones multi-paso, usando cadenas de tool calling JSON anidadas, siempre con validacion humana en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una pagina externa de "Empirical Benchmarks (24/24 Gauntlet)" del autor, pero no se incluyen cifras en la informacion proporcionada, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q6_K ocupa 50,6 GB; con KV cache en `q8_0` y contexto de 128K el consumo total supera holgadamente los 48 GB. Para el contexto completo de 1M el requisito crece de forma apreciable y no se especifica cifra oficial en la informacion disponible.
- GPU recomendadas segun el autor: 48-80 GB (A100 80GB, H100) o estaciones con memoria unificada de gran tamano. La model card menciona explicitamente el rango 48-80 GB.
- Compatibilidad con GPU de consumo: no cabe en una GPU de 24 GB. El autor remite a una edicion pruned separada, AETHOS-Shogun-20B-Apex v2.0, de 16,05 GiB de VRAM para tarjetas de 24 GB.
- Opciones de despliegue: `llama-server` de llama.cpp (con opciones concretas en la model card: `-ngl 99 -c 131072 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`, plantilla de chat propia y sobrescritura de tokens EOS/EOT), Ollama y LM Studio. Tambien hay acceso gestionado via API compatible con OpenAI en `api.luminiaproductions.com/v1`.
- Latencia y throughput: no disponible. La model card recomienda no usar Q4_0 en la KV cache y fijar `dry_multiplier=0` para tool calling.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo, por lo que la comparacion se limita a caracteristicas publicadas y a las alternativas mencionadas por el propio autor.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| AETHOS Shogun-35B v3.3 (GGUF) | 55,5B totales (256 expertos) | 1.048.576 nativos | Apache 2.0 | GGUF, 50,6 GB |
| AETHOS-Shogun-20B-Apex v2.0 | 20B nominales (edicion pruned) | 1M nativos (393K puro en VRAM) | no disponible en la informacion proporcionada | GGUF, 16,05 GiB de VRAM |
| AETHOS-Cerberus-4B-Oracle v3.3 | 4B | no disponible | no disponible en la informacion proporcionada | GGUF |
| AETHOS-Cerberus-9B-Vision v3.3 | 9B, multimodal | no disponible | no disponible en la informacion proporcionada | GGUF |

No se dispone de comparaciones verificadas frente a modelos MoE de referencia (por ejemplo, de las familias Qwen o DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks verificables de forma independiente; las afirmaciones de capacidad provienen de la model card del autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente relevante en un dominio de seguridad donde las trazas de ataque y las rutas de escalada falsas pueden tener impacto operativo. Requiere verificacion humana.
- Vocabulario multilingue limitado a ingles, neerlandes y frances; no se declara soporte de espanol ni de otros idiomas major.
- La configuracion de despliegue es fragil: requiere plantilla de chat propia, sobrescritura de tokens EOS/EOT, y evitar `--reasoning-format deepseek` y KV cache Q4_0. Una mala configuracion degrada la calidad o rompe el tool calling.
- La model card advierte de repositorios GGUF de terceros con inyecciones ocultas en plantillas; conviene verificar las sumas SHA-256 publicadas del GGUF y de la plantilla.
- Licencia Apache 2.0 (permisiva para uso comercial), pero el autor oferece tambien servicios gestionados (enclave "zero-retention" en EU-West) cuyo comportamiento de datos debe evaluarse por separado.
- El nombre comercial "35B" no coincide con los 55,5B parametros totales reportados por el Hub; conviene no usarlo como estimacion de la memoria necesaria.
- La informacion sobre datos de entrenamiento, composicion del dataset y post-entrenamiento no esta disponible, lo que impide evaluar sesgos y cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF
- Edicion pruned de 20B: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- AETHOS-Cerberus-4B-Oracle v3.3: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- AETHOS-Cerberus-9B-Vision v3.3: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- Plataforma de inferencia gestionada: https://platform.luminiaproductions.com/
- Benchmarks del autor: https://platform.luminiaproductions.com/benchmarks/
- Sitio y tienda del desarrollador: https://luminiaproductions.com/ y https://luminiaproductions.com/store/
- SDK de Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Harness de evaluacion: https://github.com/luminiaproductions-ai/aethos-eval-harness
