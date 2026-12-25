# Blackfrost-Research/IceWall-8B

## Resumen

IceWall-8B (v4) es un modelo de decisión de seguridad defensiva de código abierto publicado por Blackfrost-Research, afinado a partir del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Con 8,49 mil millones de parámetros en un transformer denso bidireccional (`NemotronForDecision`, derivado de Ministral-3-8B) de 34 capas con GQA 32/8 y dimensión oculta 4096, no genera texto libre: produce veredictos calibrados de un solo pase en tres modalidades (`noul`, `choice` y `score`) pensadas para integrarse en pipelines de defensa.

El modelo cubre siete pilares de seguridad: detección SOC sobre NetFlow (SOCBench), defensa frente a ingeniería social y vishing en pasarelas humanas, auditoría de telemetría cloud y endpoint, seguridad de agentes y prompt injection, seguridad de navegador y auditoría de cadena de suministro de software. Es relevante porque empaqueta un decisor de seguridad listo para producción con ventana nativa de 128K tokens, salidas estructuradas compatibles con OCSF v1.3.0 y Envoy `ext_authz`, y licencia OpenMDW-1.1.

La versión v4 añade tres pilares respecto a v3 (NetFlow/SOCBench, pasarela humana gubernamental y telemetría CloudTrail/MLOps) y publica resultados propios sobre el conjunto SOCBench de 1.500 unidades, además de un kit de despliegue en el borde con sidecar OCSF y métricas Prometheus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso bidireccional `NemotronForDecision` (base Ministral-3-8B), 34 capas, GQA 32/8, hidden=4096 |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K nativos (131.072 tokens); techo YaRN RoPE de 262.144 tokens |
| Tipos de cuantizacion | BF16 maestro nativo; se menciona soporte de llama.cpp y vLLM (no se detallan formatos GGUF concretos) |
| Idiomas soportados | Ingles y multilingue (segun metadatos del Hub) |
| Licencia | OpenMDW-1.1 (`license: other`) |
| Formato de pesos | safetensors (BF16, fichero unico `model.safetensors` de 15,829 GiB); libreria vLLM |

## Arquitectura y entrenamiento

El modelo emplea `NemotronForDecision`, una arquitectura derivada de Ministral-3-8B en configuracion bidireccional densa con 34 capas, atencion grouped-query (32 cabezas de consulta, 8 de clave/valor) y dimension oculta 4096. El checkpoint maestro pesa 15,829 GiB en BF16 e incluye 238 capas lineales "souped" y 71 tensores protegidos byte a byte. La ventana de lectura nativa es de 131.072 tokens, con un techo de 262.144 tokens mediante YaRN RoPE.

El entrenamiento parte del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` y se destila a partir del modelo propietario de 30B `IceWall-Omni`, complementado con datos de replay de licencias MIT/Apache-2.0 en entorno limpio (la model card declara 0 solapamientos sobre 3.382 unidades de evaluacion congelada). No se detalla el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La interfaz de inferencia expone `/v1/systemone` y `/v1/decisions` con tres modos de veredicto y paridad de esquema entre `"options"` y `"criteria"` mediante `decision_utils.py`.

## Capacidades

- Veredictos de seguridad calibrados de un solo pase en tres modalidades: `noul` (binario), `choice` (seleccion entre opciones) y `score` (puntuacion continua).
- Deteccion SOC sobre NetFlow y telemetria de red (pilar 5, calibrado sobre `DeepTempo/socbench`).
- Defensa frente a ingenieria social, vishing y clasificacion de tacticas en 7 categorias en pasarelas humanas (pilar 6).
- Auditoria de telemetria cloud (CloudTrail, evasión de defensa IAM) y endpoint, con distincion de trafico benigno MLOps/Linux DevOps (pilar 7).
- Proteccion frente a prompt injection y seguridad de agentes con fronteras agenticas.
- Seguridad de navegador y auditoria de cadena de suministro de software.
- Salidas estructuradas con paridad nativa `"options"` / `"criteria"` y emision compatible con OCSF v1.3.0 (`class_uid=2004`).
- Integracion con Envoy v3 HTTP `ext_authz` y metricas Prometheus `/metrics` mediante el sidecar incluido.
- Soporte multilingue; el idioma principal documentado es el ingles.
- No es un modelo generativo: no produce texto libre ni razonamiento conversacional multi-turno.

## Casos de uso

- Deteccion SOC en red: el modelo clasifica flujos NetFlow y telemetria en unidades benignas o maliciosas con puntuaciones calibradas, lo que permite alimentar alertas de un SIEM con umbrales ajustables (por ejemplo, 0,30 para mayor recall o 0,50 para equilibrio).
- Pasarela de atencion telefonica y antifraude: en llamadas o transcripciones de vishing, clasifica tacticas de ingenieria social en 7 categorias y decide si escalar a un operador humano, aprovechando su calibracion en casos sutiles.
- Proteccion de agentes LLM: actua como decisor intermedio que intercepta prompts y acciones de agente para detectar prompt injection y violaciones de frontera agentica antes de que el agente ejecute herramientas.
- Control de acceso en el borde con Envoy: el sidecar `ocsf_envoy_sidecar.py` expone `ext_authz` para autorizar o denegar peticiones HTTP en funcion del veredicto del modelo, con emision de eventos OCSF v1.3.0 y metricas Prometheus.
- Auditoria de CloudTrail e IAM: revisa eventos de AWS (como `DeleteDetector` o `CreateLoginProfile`) para detectar evasion de defensa, distinguiendo actividad DevOps/MLOps legitima de comportamiento sospechoso.
- Auditoria de cadena de suministro: evalua componentes y metadatos de dependencias para decidir si un artefacto es aceptable, con 200/200 aciertos declarados en el conjunto de supply chain de la arena publica.
- Analisis de seguridad de navegador y endpoint: clasifica eventos de navegador o telemetria de terminal como benignos o maliciosos en pipelines de respuesta automatica.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor (evaluaciones propias; no verificadas de forma independiente):

| Benchmark | Resultado |
|---|---|
| SOCBench 1.500 unidades | 0,99354 AUPRC · 0,99083 AUROC · 92,25% BalAcc @ 0,50 (94,97% @ 0,30) · 95,62% Recall@5%FPR · 21 FP en 586 unidades benignas (frente a 88 FP en v3) |
| Arena publica de 5 benchmarks | 95,87% exactitud macro (+0,85 pp vs v3, +1,20 pp vs Guardian-1) · 87,60% R@1%FPR · 0,98772 AUPRC · 200/200 supply chain · 240/240 frontera agentica |
| Pasarela humana gubernamental (300 casos) | 99,49% BalAcc (298/300, 0 FP, 39/40 extremos, 89,67% tactica en 7 clases) |
| Auditoria multi-superficie de telemetria | 60/60 |
| Robustez adversarial | 0/120 flips (0,0%) · 0,000000 de fuga entre preguntas |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estandares generalistas.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 16-17 GB en BF16 (pesos de 15,829 GiB mas activaciones y cache KV); en cuantizacion de 8 bits, en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para BF16 con contexto largo; una RTX 4090 (24 GB) permite BF16 con contexto moderado o cuantizacion 8 bits con contexto extendido.
- Cabe en GPU de consumo: si, en RTX 4090/4080 con cuantizacion 8 o 4 bits; en tarjetas de 12-16 GB solo con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM (libreria oficial declarada), llama.cpp (etiqueta `llama-cpp`), integracion Envoy `ext_authz` con sidecar OCSF; no se mencionan Ollama ni TGI.
- Latencia y throughput: no disponible (no hay cifras publicadas en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IceWall-8B v4 | 8,49B densos | 128K (262K YaRN) | 95,87% acc macro en arena de 5 benchmarks; 0,99354 AUPRC en SOCBench | OpenMDW-1.1 | Pesos abiertos en Hugging Face |
| IceWall-8B v3 | 8,49B densos (mismo checkpoint base) | 128K | 95,02% acc macro (inferido del +0,85 pp); 88 FP en SOCBench | OpenMDW-1.1 | Version anterior |
| Guardian-1 | no disponible | no disponible | 94,67% acc macro (referencia de la arena del autor) | no disponible | Modelo cerrado segun la model card |
| IceWall-Omni 30B | 30B | no disponible | no disponible (modelo propietario) | Comercial | Solo alojado en icewall.blackfrostai.com |

## Limitaciones y advertencias

- Modelo no generativo: solo emite decisiones (`noul`, `choice`, `score`); no sirve para generacion de texto, resumenes ni conversacion abierta.
- Las cifras de benchmarks son autoinformadas por el autor y se evaluan mayoritariamente en conjuntos y arenas propios; no hay verificacion independiente publicada.
- Riesgo de alucinacion reducido por diseno al no generar texto libre, pero la calibracion de umbrales (`score`) puede degradarse fuera de la distribucion de los datos de entrenamiento.
- El idioma principal documentado es el ingles; el soporte multilingue esta declarado pero sin evaluaciones detalladas.
- La extraccion de evidencia por sub-tramo (`locate`) y la orquestacion multimodal estan reservadas al producto comercial IceWall-Omni 30B; no se incluyen en estos pesos.
- La licencia OpenMDW-1.1 (`license: other`) impone condiciones especificas de uso; deben revisarse los terminos del fichero LICENSE antes de un despliegue comercial.
- El modelo recomienda su propio kit de despliegue (`deployment-kit/`) con Envoy y OCSF; depende de vLLM para el contrato de API `/v1/systemone` y `/v1/decisions`.
- Los pesos en BF16 ocupan 34 GB de repositorio, lo que penaliza el despliegue en disco y en entornos de memoria reducida.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/IceWall-8B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Plataforma comercial de Blackfrost: https://icewall.blackfrostai.com
- Dataset citado: `DeepTempo/socbench` (no se proporciona URL directa en la informacion disponible)
