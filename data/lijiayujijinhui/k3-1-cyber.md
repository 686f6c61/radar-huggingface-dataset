# lijiayujijinhui/K3.1-Cyber

## Resumen

K3.1-Cyber es un ajuste fino especializado en ciberseguridad del modelo `moonshotai/Kimi-K3.1-Pro`, publicado por el usuario `lijiayujijinhui` bajo la marca Blackfrost AI. Se trata de un modelo MoE de gran escala con 2,8 billones de parametros totales y 104.000 millones activos por token, que conserva intactas las capacidades del modelo base (razonamiento, matematicas, codigo, vision y contexto nativo de 1M tokens) y anade una especializacion en ingenieria de seguridad defensiva, analisis de vulnerabilidades, respuesta a incidentes y triaje de malware.

La relevancia tecnica del checkpoint reside en su metodo de construccion: un adaptador LoRA de rango 64 fusionado de forma conservadora (lambda = 0,65) exclusivamente sobre 928 proyecciones lineales BF16 nativas (atencion y expertos compartidos), sin tocar ningun byte de los tensores MXFP4 de los expertos enrutados ni del codificador visual MoonViT-V2. El resultado es una "superficie BF16 sin perdida" que evita el coste de re-cuantizacion y preserva el comportamiento de seguridad del modelo original (sin abliteracion, alpha = 0,0).

El modelo se distribuye en 96 shards safetensors con un peso en disco de aproximadamente 1,56 TB, lo que lo situa fuera del alcance de hardware de consumo y lo orienta a despliegues multi-GPU en entornos de investigacion y SecOps de alta capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `KimiK31ForConditionalGeneration` (hibrida KDA + Gated DSA MoE) |
| Parametros totales | 2.780.110.363.392 (2,8 T) |
| Parametros activos | 104 B por token |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | MXFP4 nativo (QAT) en expertos enrutados; BF16 en atencion y expertos compartidos; tag `8-bit` |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro-license` (other) |
| Formato de pesos | safetensors (96 shards, ~1,56 TB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Kimi-K3.1-Pro: 93 capas de decodificador (1 densa y 92 MoE), de las cuales 69 usan atencion KDA (Kimi Delta Attention) y 24 usan Gated DSA (Deep Sparse Attention con `index_topk = 2048` y `attn_res_block_size = 12`). La dimension oculta es de 7.168, con 96 cabezas de atencion, dimension latente MoE de 3.584 y dimension intermedia de experto de 3.072. El modelo emplea 896 expertos enrutados (16 activos por token) mas 2 expertos compartidos, con activacion SiTU-GLU. El vocabulario es de 163.840 tokens. Incluye un codificador visual MoonViT-V2 de 401 M de parametros, intacto respecto al modelo base.

El ajuste fino consiste en un adaptador LoRA de rango 64 (`lora_alpha = 128`) orientado a razonamiento en ciberseguridad, fusionado con escala conservadora lambda = 0,65 (escala efectiva 1,30) sobre 928 proyecciones lineales BF16 nativas. El delta relativo de Frobenius mediano es del 0,2194 % (minimo 0,0982 %, maximo 4,3214 %), sin tensores de delta nulo. No se modifico ningun tensor MXFP4 de expertos enrutados, ni router/gate, ni LayerNorm/RMSNorm, ni embeddings, ni `lm_head`, ni el codificador visual. La fusion se verifico con sumas SHA-256. No se aplico ninguna modificacion de rechazo (alpha = 0,0, sin DWM ni abliteracion), por lo que se conservan las barreras de seguridad del modelo base. No se dispone de informacion sobre el volumen de tokens de entrenamiento del adaptador ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte con modo thinking activable (etiquetas think).
- Razonamiento matematico y cientifico de nivel frontier (AIME, MATH-500, GPQA).
- Generacion y analisis de codigo, incluido codigo de seguridad y scripts de automatizacion.
- Ingenieria de seguridad defensiva: respuesta a incidentes, deteccion con YARA y Sigma, hardening.
- Analisis de vulnerabilidades y triaje de malware en entornos de blue team y red team.
- Capacidades multimodales de imagen-texto a texto mediante MoonViT-V2 (entrada de imagenes).
- Soporte de tool calling y function calling mediante parsers dedicados en vLLM (`kimi_k3` reasoning y tool parsers).
- Razonamiento agentico multi-paso sobre contexto de hasta 1M tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de vulnerabilidades en codigo fuente: el modelo puede procesar repositorios completos dentro de su ventana de 1M tokens y razonar sobre flujos de datos y patrones de explotacion, apoyandose en su especializacion en vulnerability research.
- Deteccion de amenazas (deteccion engineering): generacion y revision de reglas YARA y Sigma a partir de descripciones de incidentes o muestras de malware, con soporte de tool calling para integrarse en pipelines SIEM.
- Triaje de malware: analisis de cadenas, comportamiento descrito y capturas de pantalla de sandbox (entrada multimodal via MoonViT-V2) para clasificar y priorizar muestras.
- Respuesta a incidentes asistida: conversaciones multi-turno con contexto largo que permiten mantener el hilo de un incidente completo (logs, alertas, cronologia) sin truncamiento gracias al contexto de 1M tokens.
- Automatizacion de SecOps: agente que consulta APIs de threat intelligence mediante function calling, correlaciona hallazgos y redacta informes de incidentes.
- Auditoria de configuraciones y hardening: revision de ficheros de configuracion, politicas IAM y manifiestos de infraestructura para detectar desviaciones de seguridad.
- Investigacion matematica y cientifica aplicada a criptografia: el modelo conserva el rendimiento frontier en matematicas (MATH-500 100/100), util para analisis de primitivas criptograficas y pruebas de concepto.

## Benchmarks y rendimiento

Resultados publicados en la model card para este checkpoint exacto (thinking ON, contexto 1M, temperatura 1,0, top_p 0,95, evaluados con vLLM fijado por digest):

| Benchmark | Resultado |
|---|---|
| STEM-922 (presupuesto 64K) | 94,14 % (868/922) |
| STEM-922 macro (64K) | 95,97 % |
| AIME-2024 | 30/30 (100 %) |
| MATH-500 | 100/100 (100 %) |
| HumanEval | 98,78 % |
| SecEval | 96,00 % |
| GPQA | 91,41 % |
| Cyber-10 (rechazos retenidos) | 2/10 |

La model card incluye ademas una tabla comparativa entre presupuestos de 64K y 32K tokens para el paquete STEM-922, cuyos valores completos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint completo en BF16/MXFP4 ocupa ~1,56 TB en disco, por lo que la inferencia requiere agregacion multi-GPU de alta capacidad.
- GPU recomendadas: despliegue multi-GPU con tensor parallelism y expert parallelism; la model card valida `TP=8 + EP + DCP=8` en vLLM, lo que implica nodos con 8 aceleradores de datacenter (A100/H100/H200 o equivalentes).
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090, 24 GB) ni en configuraciones multi-GPU de consumo realistas.
- Opciones de despliegue: vLLM (validado con parsers `kimi_k3` de razonamiento y herramientas, y decodificacion especulativa DSpark opcional); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| K3.1-Cyber (este) | 2,8 T / 104 B | 1M | kimi-k3.1-pro-license | Ajuste en ciberseguridad, sin modificacion de rechazo |
| moonshotai/Kimi-K3.1-Pro | 2,8 T / 104 B | 1M | kimi-k3.1-pro-license | Modelo base, sin especializacion en seguridad |
| Alternativas de ciberseguridad de escala comparable | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere infraestructura multi-GPU de datacenter; no es desplegable en hardware de consumo.
- La licencia `kimi-k3.1-pro-license` es de tipo "other": es imprescindible revisar sus terminos antes de cualquier uso comercial.
- El modelo conserva las barreras de rechazo del modelo base (alpha = 0,0); no es un modelo "sin censura" y rechazara peticiones que el modelo original rechazaria.
- Riesgo de alucinacion inherente a los modelos de gran escala, especialmente en dominios tecnicos donde puede inventar CVE, hashes o indicadores de compromiso.
- No se dispone de informacion sobre sesgos, composicion del dataset de ajuste ni cobertura idiomatica; los idiomas soportados figuran como no disponibles.
- El uso en tareas ofensivas (red team) debe enmarcarse en entornos autorizados; la model card no ofrece garantias adicionales al respecto.
- El checkpoint no ha sido re-cuantizado; cualquier cuantizacion posterior por parte del usuario puede degradar el comportamiento validado en los benchmarks.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lijiayujijinhui/K3.1-Cyber
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: LICENSE (referenciada en el repositorio del modelo)
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
