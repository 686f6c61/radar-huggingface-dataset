# Blackfrost-Research/IceWall-8B-FP8

## Resumen

IceWall-8B-FP8 es un modelo de decisión de seguridad defensiva de 8,49 mil millones de parámetros desarrollado por Blackfrost-Research, publicado el 21 de diciembre de 2026 y distribuido con pesos abiertos bajo licencia OpenMDW-1.1. No es un modelo generativo de chat: es un clasificador-decisor de un solo paso hacia delante (*single forward pass*) que emite veredictos calibrados en tres modalidades (`noul`, `choice` y `score`) para tareas de ciberseguridad defensiva.

Se obtiene por ajuste fino del checkpoint NVIDIA Nemotron-3.5-Decision-8B-BF16 y se distribuye cuantizado estáticamente en W8A8 FP8 mediante ModelOpt (8,907 GiB, 238/238 capas lineales en FP8). La arquitectura es un Transformer denso bidireccional de 34 capas, GQA con relación 32/8 y dimensión oculta de 4096, con una ventana de contexto nativa de 128K tokens (131.072) y techo YaRN de 262.144.

Su relevancia inmediata radica en que cubre siete pilares de defensa (NetFlow/SOC, ingeniería social y human-gateway, telemetría de nube y endpoint, cadena de suministro de software, seguridad de agentes y navegador, inyección de prompts y evasión de defensas IAM) con salidas estructuradas listas para integrarse en Envoy `ext_authz`, OCSF v1.3 y Prometheus. El autor declara ausencia de modificación de pesos por dominio (*NO DWM*) y una orientación exclusivamente defensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso bidireccional (`NemotronForDecision`, base Ministral-3-8B), 34 capas, GQA 32/8, hidden 4096 |
| Parametros totales | 8.489.553.920 (~8,49B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K nativos (131.072 tokens); techo YaRN RoPE de 262.144 tokens |
| Tipos de cuantizacion | FP8 estático W8A8 calibrado con ModelOpt (238/238 lineales FP8; embeddings, cabeza y normas en BF16); el README menciona compatibilidad con llama.cpp |
| Idiomas soportados | Ingles y multilingue (segun metadatos del Hub; no se detallan idiomas concretos) |
| Licencia | OpenMDW-1.1 (`license: other`, con nombre `openmdw-1.1`) |
| Formato de pesos | safetensors (repo de 19,1 GB); libreria declarada `vllm` |
| Modelo base | `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` |
| Pipeline declarado | `text-classification` |
| Precision evaluada vs BF16 | Diferencia media de probabilidad de 0,00088 frente al checkpoint BF16 |
| Tamano del repo | 19,1 GB |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo es un Transformer denso bidireccional tipo encoder-decisor (`NemotronForDecision`) derivado del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Sus 34 capas, con atención de consultas agrupadas 32/8 y dimensión oculta de 4096, se orientan a lectura completa de contexto en una sola pasada en lugar de generación autorregresiva de texto. El modelo no produce texto libre: responde a preguntas estructuradas de tipo `noul` (sí/no), `choice` (selección entre opciones) y `score` (puntuación calibrada), expuestas mediante contratos `/v1/systemone` y `/v1/decisions`.

No se han publicado en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO. El autor sí declara que el ajuste se destiló a partir de su propio modelo de 30B `IceWall-Omni` y de datos de reproducción *clean-room* con licencias MIT y Apache-2.0, con `0 / 3.382` solapamiento con el conjunto de evaluación congelado. La cuantización se realizó con ModelOpt en W8A8 FP8 estático, preservando 71/71 embeddings, cabezas y normas en BF16 con bit-identidad. El README también menciona paridad de esquema entre `"options"` y `"criteria"` en `choice`/`score` con tokenización bit-idéntica, así como la compatibilidad con vLLM y llama.cpp.

## Capacidades

- Decisión de seguridad en un solo paso hacia delante (`noul`, `choice`, `score`) con salidas calibradas, no generación de texto libre.
- Detección de anomalías en NetFlow para SOC (amor al benchmark oficial DeepTempo/socbench de 1.500 unidades).
- Defensa frente a ingeniería social y phishing por voz/texto, con clasificación de tácticas de 7 vías en el escenario gubernamental Human-Gateway.
- Auditoría de cadena de suministro de software y de ecosistemas de paquetes.
- Detección de inyección de prompts y vigilancia de fronteras de agentes, seguridad de navegador y seguridad de endpoint.
- Telemetría de nube (CloudTrail, evasión de defensas IAM) y de MLOps/Linux DevOps.
- Salidas compatibles con OCSF v1.3.0 (class_uid=2004) y con Envoy v3 HTTP `ext_authz`; métricas Prometheus en `/metrics`.
- Soporte multilingüe según los metadatos del Hub (sin listado cerrado de idiomas).
- Compatibilidad con vLLM y llama.cpp, y con el SDK de `IceWall-Omni` para el esquema de preguntas.

## Casos de uso

- Triaje en un SOC: el modelo puede recibir registros de NetFlow y emitir una decisión binaria calibrada (`noul`) o una puntuación de riesgo; con 128K de contexto cabe una ventana amplia de tráfico y resultó en 0,9935 AUPRC sobre SOCBench con 21 falsos positivos en 586 unidades benignas, lo que reduce la carga de revisión analista.
- Control de acceso perimetral en un proxy Envoy: expuesto como `ext_authz` HTTP v3, puede decidir en una sola pasada si una petición entra o se bloquea, integrándose en despliegues existentes sin necesidad de un LLM generativo.
- Defensa contra ingeniería social en canales de voz/atención al cliente: clasifica tácticas de 7 vías y detecta vishing o ingeniería social sutil con un 0,99 de precisión equilibrada en el set gubernamental de 300 muestras, útil como filtro previo a agentes humanos.
- Protección de agentes de IA frente a inyección de prompts: evalúa contenido intermedio en cadenas agénticas y emite veredictos `choice`/`score`; fue evaluado con 240/240 en frontera agéntica y 0 fugas entre preguntas.
- Auditoría continua de cadena de suministro: analiza metadatos de paquetes, resultados de analizadores y perfiles de publicadores para señalar riesgo de compromiso, con 200/200 en la evaluación de cadena de suministro reportada.
- Monitoreo de evasión de defensas en la nube: clasifica eventos CloudTrail (creación de perfiles de inicio de sesión, borrado de detectores) y actividades MLOps/Linux como benignas o sospechosas, con 60/60 en el conjunto multi-superficie.
- Filtrado de contenido en navegador y endpoint: puntuación calibrada de páginas o acciones antes de ejecutarlas, con salida en OCSF para alimentar un SIEM.
- Gobierno de MLOps y operaciones: discriminación de actividad legítima de entrenamiento/servicio (por ejemplo, `sglang`) frente a comportamiento malicioso, útil para reducir falsos positivos en pipelines.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y no han sido validados de forma independiente.

| Benchmark | Resultado reportado |
|---|---|
| DeepTempo/socbench (1.500 unidades) | 0,99354 AUPRC; 0,99083 AUROC; 92,25% BalAcc @ 0.50 (94,97% @ 0.30); 95,62% Recall@5%FPR; 88 → 21 falsos positivos frente a v3 |
| SOCBench, estrato `host_egress:benign` | 80,0% de precisión (mediana p=0,101), frente a 8,0% en v3 |
| Arena pública de 5 benchmarks de seguridad | 95,87% precisión macro (+0,85 pp vs v3, +1,20 pp vs Guardian-1); 87,60% R@1%FPR; 0,98772 AUPRC |
| Cadena de suministro | 200/200 |
| Frontera agéntica | 240/240 |
| Fuga entre preguntas (cross-question bleed) | 0,000000 |
| Volteos adversarios | 0/120 (0,0%) |
| Human-Gateway gubernamental (300 muestras) | 99,49% BalAcc (298/300), 0 falsos positivos, 39/40 extremo, 89,67% en clasificación de 7 tácticas |
| Superficie de telemetría (60 casos) | 60/60 |
| Divergencia vs BF16 | Diferencia media de probabilidad 0,00088 |

No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks generalistas, coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan 8,907 GiB; con overhead de runtime se puede esperar inferencia en torno a 10-12 GiB en GPU y algo más en contextos largos por la caché KV de 34 capas.
- GPU recomendadas: H100, H100 NVL, L40S, A100, RTX 6000 Ada o similares con más de 16 GB y soporte nativo FP8 (Ada Lovelace o Hopper) para aprovechar W8A8.
- GPU de consumo: cabe en GPUs de consumo con 16 GB o más (RTX 4080, RTX 4090, RTX 4090 Ti / RTX 5070 Ti con 16 GB) en FP8; en tarjetas de 12 GB sería necesario reducir contexto o emplear variantes GGUF más agresivas.
- Opciones de despliegue: vLLM (librería declarada), llama.cpp (mencionado en los tags y en la model card) y el kit de despliegue `deployment-kit/` con sidecar OCSF/Envoy/Prometheus.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de un solo pase y sin decodificación, la latencia por consulta se mide en milisegundos y escala linealmente con la longitud del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IceWall-8B-FP8 v4 | 8,49B denso, FP8 | 128K (YaRN 262.144) | Decisor de seguridad (noul/choice/score) | OpenMDW-1.1 | Pesos abiertos en HF |
| NVIDIA Nemotron-3.5-Decision-8B-BF16 | 8B denso, BF16 | No disponible | Decisor generalista | No disponible en la ficha | Base de este modelo; disponible en HF |
| IceWall-Omni (30B) | ~30B (comercial) | No disponible | Decisor de seguridad multimodal con extracción de sub-tramos (`locate`) | Comercial | Alojado en icewall.blackfrostai.com |
| IceWall-8B v3 | 8,49B denso | 128K | Decisor de seguridad con 4 pilares | No disponible en la ficha | Anterior versión de la familia |
| Guardian-1 (citado en la card) | No disponible | No disponible | Seguridad | No disponible | Cerrado; icewall reporta +1,20 pp sobre él en la arena de 5 benchmarks |

## Limitaciones y advertencias

- El modelo no es generativo y no responde a preguntas abiertas: si se usa como si fuera un LLM conversacional los resultados serán inútiles; solo acepta preguntas con el esquema de decisión (`noul`, `choice`, `score`).
- La model card indica "NO DWM" (sin modificación de pesos por dominio) y advierte de que el ajuste se apoya en destilación de un modelo propio; no se publican los datos exactos de entrenamiento, por lo que no es posible auditar sesgos de entrenamiento.
- Los resultados de benchmarks proceden del autor; no hay validación independiente ni reproducibilidad externa publicada.
- La licencia OpenMDW-1.1 se declara como "other" en el Hub: conviene revisar `LICENSE` antes de uso comercial, y en particular si se quiere reempaquetar o redistribuir el modelo.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí existe el riesgo de falsos negativos o positivos derivados de la calibración en dominios no representados en el ajuste (por ejemplo, trazas de red con protocolos poco comunes).
- No se publica el listado cerrado de idiomas soportados pese a la etiqueta `multilingual`; la model card está escrita en inglés y las evaluaciones se reportan en ese idioma.
- La extracción de evidencia por sub-tramos (`locate`) y la coordinación empresarial multimodal permanecen reservadas al modelo comercial `IceWall-Omni` de 30B.
- El kit de despliegue OCSF/Envoy menciona su validación extremo a extremo, pero no se detallan métricas de latencia en producción.
- Las descargas y "likes" son cero en el momento de la consulta; el proyecto es reciente (creado el 21 de diciembre de 2026) y con poca actividad pública, lo que limita la señal sobre estabilidad y mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/IceWall-8B-FP8
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Sitio comercial de IceWall-Omni: https://icewall.blackfrostai.com
- Benchmark SOCBench citado: `DeepTempo/socbench` (sin URL directa en la model card)
- Licencia OpenMDW-1.1: fichero `LICENSE` del repositorio Hugging Face del modelo
