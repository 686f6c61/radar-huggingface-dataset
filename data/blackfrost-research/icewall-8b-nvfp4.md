# Blackfrost-Research/IceWall-8B-NVFP4

## Resumen

IceWall-8B-NVFP4 es un modelo de decisión de seguridad defensiva desarrollado por Blackfrost-Research, publicado como open weights bajo licencia OpenMDW-1.1. No es un modelo generativo de chat: es un «security decider» bidireccional de un solo pase que emite veredictos calibrados mediante tres contratos de salida (`noul`, `choice` y `score`), pensado para integrarse en pipelines de defensa (SOC, NetFlow, telemetría cloud/endpoint, cadena de suministro de software y protección de agentes de IA frente a prompt injection).

La arquitectura es `NemotronForDecision`, un transformer denso bidireccional derivado de Ministral-3-8B con 8,49B parámetros, 34 capas, GQA 32/8 y dimensión oculta de 4096. El checkpoint base es `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, afinado por Blackfrost con destilación desde su modelo propietario IceWall-Omni de 30B más datos de replay limpios. La ventana de contexto nativa es de 128K tokens (techo RoPE de 262.144 con YaRN).

Su relevancia actual está en el empaquetado: se distribuye en precisión mixta NVFP4+FP8 (6,603 GiB), con 99 tensores FP8 y 139 en NVFP4 W4A4, más 71 tensores BF16 protegidos byte a byte, y con una diferencia media de probabilidad de 0,00200 frente al BF16. Incluye además un kit de despliegue con sidecar OCSF v1.3.0, Envoy v3 HTTP `ext_authz` y endpoint Prometheus `/metrics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `NemotronForDecision`: transformer denso bidireccional (base Ministral-3-8B), 34 capas, GQA 32/8, hidden=4096 |
| Parametros totales | 8,49B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K nativos (131.072 tokens); techo RoPE de 262.144 con YaRN |
| Tipos de cuantizacion | Mixta NVFP4 + FP8 (99 tensores FP8, 139 NVFP4 W4A4 con `local_hessian`, 71 tensores BF16 protegidos) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | OpenMDW-1.1 (`license: other`) |
| Formato de pesos | safetensors (repo de 14,2 GB; pesos cuantizados de 6,603 GiB), compatible con vLLM y llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, un transformer denso bidireccional de 8,49B parámetros con 34 capas, atención con GQA de 32 cabezas de consulta y 8 de clave/valor, y dimensión oculta 4096. La peculiaridad funcional es que el clasificador/decider está diseñado para una única pasada hacia adelante (single forward pass) que emite un veredicto calibrado, en lugar de generar texto libre; de ahí que el pipeline declarado sea `text-classification`.

El afinado, denominado v4, cubre siete «pilares» de seguridad defensiva: detección NetFlow/SOCBench, defensa de gateway humano (ingeniería social, vishing, raw ASR), telemetría CloudTrail e IAM frente a evasión, telemetría endpoint, auditoría de cadena de suministro de software y protección de agentes de IA frente a prompt injection. Según la model card, los datos provienen de destilación del modelo propietario IceWall-Omni de 30B más replay con licencias MIT/Apache-2.0, con 0 solapamiento sobre un conjunto congelado de 3.382 elementos. La cuantización se realizó con ModelOpt en precisión mixta NVFP4+FP8 y criterio de sensibilidad, escalado deltas de calibración usando `local_hessian` y preservando en BF16 los tensores sensibles. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión de seguridad en una pasada, con tres contratos de salida: `noul`, `choice` y `score`.
- Salida estructurada con paridad de esquema para `options` (lista) y `criteria` (diccionario de descripciones), con tokenización idéntica entre ambos formatos.
- Detección en NetFlow y telemetría SOC, evaluada sobre DeepTempo/socbench (1.500 unidades).
- Detección de ingeniería social y vishing en gateway humano, incluyendo clasificación de tácticas en 7 clases.
- Defensa frente a prompt injection y ataques a agentes de IA en fronteras de agente.
- Auditoría de cadena de suministro de software y análisis de telemetría endpoint.
- Telemetría cloud (CloudTrail) e IAM, incluyendo detección de evasión defensiva y tráfico benigno de MLOps/Linux DevOps.
- Integración con OCSF v1.3.0 (`class_uid=2004`), Envoy v3 HTTP `ext_authz` y métricas Prometheus.
- Soporte multilingüe declarado; idioma principal inglés.
- No es un modelo conversacional: no está orientado a generación de texto libre, razonamiento abierto ni código.

## Casos de uso

- Filtro de tráfico NetFlow en un SOC: el modelo se sitúa como etapa de decisión entre el colector de NetFlow y el SIEM, emitiendo un veredicto `score` calibrado por flujo; su calibración en socbench (0,99354 AUPRC) permite priorizar alertas sin disparar la tasa de falsos positivos.
- Pasarela humana antiingeniería social: integrado como `ext_authz` de Envoy delante de paneles de administración, scorea cada sesión o transcripción y bloquea o escala según el veredicto `choice` sobre tácticas de vishing y fraude de identidad externa.
- Protección de agentes de IA frente a prompt injection: el modelo actúa como decider previo a la ejecución de herramientas, clasificando la instrucción entrante con el contrato `choice` y devolviendo permitir/revisar/bloquear en una sola pasada.
- Auditoría de cadena de suministro de software: en un pipeline CI/CD, cada artefacto o manifiesto de dependencias se evalúa con el contrato `score` para detectar componentes sospechosos antes del despliegue; la model card reporta 200/200 en la categoría de cadena de suministro del arena público.
- Detección de evasión en CloudTrail e IAM: el modelo consume eventos de auditoría de AWS (por ejemplo `DeleteDetector` o `CreateLoginProfile`) y clasifica intentos de desactivación de controles defensivos, con cobertura reportada de 60/60 en superficies de telemetría.
- Triaje de telemetría endpoint y MLOps: distingue tráfico benigno de servidores de inferencia (por ejemplo `sglang`) de actividad maliciosa, reduciendo alertas falsas en entornos de desarrollo e infraestructura.
- Emisión de eventos normalizados OCSF: el sidecar incluido traduce el veredicto del modelo a eventos OCSF v1.3.0 y los publica con métricas Prometheus, lo que permite alimentar plataformas de SIEM que ya hablan OCSF sin desarrollo adicional.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| SOCBench 1500 (DeepTempo/socbench) | AUPRC | 0,99354 |
| SOCBench 1500 | AUROC | 0,99083 |
| SOCBench 1500 | Balanced Accuracy @0,50 | 92,25 % (94,97 % @0,30) |
| SOCBench 1500 | Recall @5 % FPR | 95,62 % |
| SOCBench 1500 | Falsos positivos (586 unidades benignas) | 21 FP (frente a 88 en v3) |
| Audit de 6 estratos (`host_egress:benign`) | Precision | 80,0 % (`med_p=0,101`), frente a 8,0 % en v3 |
| 5-Bench Public Security Arena | Macro Accuracy | 95,87 % (+0,85 pp vs v3, +1,20 pp vs Guardian-1) |
| 5-Bench Public Security Arena | R@1 %FPR | 87,60 % (+0,73 pp vs v3) |
| 5-Bench Public Security Arena | AUPRC | 0,98772 |
| 5-Bench Public Security Arena | Supply Chain | 200/200 |
| 5-Bench Public Security Arena | Agentic Boundary | 240/240 |
| 5-Bench Public Security Arena | Cross-Question Bleed | 0,000000 |
| Gov Human-Gateway (300 casos) | Balanced Accuracy | 99,49 % (298/300, 0 FP) |
| Gov Human-Gateway | Extreme | 39/40 |
| Gov Human-Gateway | Clasificacion 7-way de tactica | 89,67 % |
| Adversarial Flips | Tasa de cambio de veredicto | 0/120 (0,0 %) |
| Multi-surface telemetry | Cobertura | 60/60 |
| Cuantizacion | Diferencia media de probabilidad vs BF16 | 0,00200 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K), lo cual es coherente con que el modelo no esté orientado a generación ni a razonamiento general.

## Requisitos de hardware

- Huella de pesos: 6,603 GiB en el formato cuantizado NVFP4+FP8 publicado; el repositorio completo ocupa 14,2 GB.
- VRAM estimada para inferencia: aproximadamente 7-8 GB para pesos más estado de ejecución en el formato NVFP4; el modelo base en BF16 requeriría del orden de 17 GB solo en pesos.
- GPU recomendadas: las NVFP4 (serie Blackwell, por ejemplo B200) son el objetivo natural para la aceleración nativa W4A4; en generaciones anteriores (H100/A100) la ruta práctica es la FP8 o recurrir a vLLM con kernels compatibles. En consumer, la ejecución requiere GPU de gama alta con soporte FP8/NVFP4 o bien convertir a una cuantización GGUF.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño de pesos permitiría en teoría tarjetas de 16 GB o superiores, pero la ejecución nativa de NVFP4 depende de arquitectura Blackwell, lo que excluye Blackwell-consumer y anteriores para la ruta acelerada completa.
- Opciones de despliegue: vLLM (librería declarada en la model card, endpoint `/v1/systemone`), llama.cpp (etiquetado en los tags del modelo), y el sidecar OCSF + Envoy `ext_authz` + Prometheus incluido en `deployment-kit/`. No se declara soporte de TGI ni de Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de un decider de una sola pasada sobre 8,49B parámetros densos, la latencia por consulta es sensible a la longitud de contexto de entrada, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IceWall-8B-NVFP4 (v4) | 8,49B densos | 128K | Decider de seguridad, salida no generativa | OpenMDW-1.1 | Open weights en Hugging Face |
| IceWall-8B (v3) | 8,49B densos | 128K | Decider de seguridad, 4 pilares | OpenMDW-1.1 | Open weights (predecesor) |
| IceWall-Omni (30B) | No disponible (modelo propietario) | No disponible | Orquestación empresarial multimodal, incluye `locate` | Comercial | Hospedado en icewall.blackfrostai.com |
| Guardian-1 (competidor cerrado citado en la model card) | No disponible | No disponible | Seguridad | Propietaria | Cerrado; no disponible en open weights |
| NVIDIA Nemotron-3.5-Decision-8B-BF16 | Completamente: base | No disponible en la informacion proporcionada | Decider base en BF16 | No disponible en la informacion proporcionada | Open weights en Hugging Face |

Según los datos del autor, IceWall-8B v4 supera a v3 en +0,85 pp de Macro Accuracy y a Guardian-1 en +1,20 pp en el 5-Bench Public Security Arena, y multiplica por 4,2 la reducción de falsos positivos (88 FP a 21 FP) en SOCBench 1500. Frente a Nemotron-3.5-Decision-8B-BF16, la cuantización cuesta 0,00200 de diferencia media de probabilidad a cambio de reducir la huella de pesos de BF16 (del orden de 17 GB) a 6,603 GiB.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para chat, redacción libre, generación de código ni razonamiento abierto. El pipeline declarado es `text-classification` y los contratos de salida son `noul`, `choice` y `score`.
- Extracción de evidencia por subspan (`locate`) y la orquestación empresarial multimodelo de 30B están reservadas al producto comercial IceWall-Omni; no están disponibles en este checkpoint.
- La licencia es OpenMDW-1.1 con `license: other`; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que es necesario revisar el fichero `LICENSE` antes de producción.
- Los benchmarks reportados proceden del propio autor (Blackfrost-Research) y de conjuntos de evaluación propios más socbench; no hay evaluación independiente publicada. El modelo puede mostrar el sesgo de los datos de destilación de IceWall-Omni y del replay MIT/Apache-2.0.
- Riesgo de alucinación reducido frente a modelos generativos por el contrato de decisión, pero la calibración depende del umbral elegido: la model card distingue rendimiento a 0,50 y a 0,30, lo que indica que el umbral debe calibrarse para cada despliegue.
- La ejecución acelerada NVFP4 depende de arquitecturas Blackwell; en GPUs anteriores hay que recurrir a FP8 o a conversiones GGUF vía llama.cpp, con el coste de rendimiento correspondiente.
- El idioma principal es inglés; aunque se declara multilingüe, no hay evaluación publicada por idioma y la precisión fuera del inglés no está cuantificada.
- Repositorios nuevos: 0 descargas y 0 likes en el momento de la consulta, lanzado el 21 de diciembre de 2026. Conviene validar el modelo con datos propios antes de reemplazar reglas o modelos consolidados en producción.
- No hay datos publicados de latencia, throughput ni consumo de VRAM medido, por lo que las estimaciones de capacidad deben medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/IceWall-8B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Sitio del producto Blackfrost / IceWall-Omni: https://icewall.blackfrostai.com
- Benchmark socbench citado: DeepTempo/socbench (sin URL directa en la información disponible)
