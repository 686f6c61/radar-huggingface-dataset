# Gorilla4X/Gemma-4-12B-DFIR-Vision-APEX

## Resumen

Gemma-4-12B-DFIR-Vision-APEX es un ajuste fino multimodal de google/gemma-4-12b-it orientado a forense digital, respuesta a incidentes (DFIR), ingenieria de deteccion y triaje visual en centros de operaciones de seguridad (SOC). Lo desarrolla el usuario Gorilla4X y se publica en Hugging Face con 11.959.730.224 parametros y un repositorio de 24,0 GB en formato safetensors.

El modelo resuelve la necesidad de un asistente especializado capaz de correlacionar telemetria de seguridad, generar reglas de deteccion validas (Sigma, YARA, KQL) y leer capturas de pantalla de consolas EDR/SIEM para extraer indicadores. Su relevancia radica en combinar vision y contexto largo (128K) en un tamano de 12B desplegable en una sola GPU profesional.

La arquitectura es Gemma4UnifiedForConditionalGeneration (image-text-to-text), con ajuste completo en BF16 sobre las 48 capas del decodificador y el embedder de vision unificado, mas una etapa de DPO/RPO de texto y vision y una consolidacion final mediante model soup 50/50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma4UnifiedForConditionalGeneration (image-text-to-text) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (evaluado nativamente) |
| Tipos de cuantizacion | OCP FP8 E4M3fn (evaluado); safetensors en BF16 como base |
| Idiomas soportados | No disponible |
| Licencia | gemma (Gemma License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12b-it y mantiene la arquitectura Gemma4UnifiedForConditionalGeneration, que unifica un codificador de vision con el decodificador de texto. El ajuste fino se realizo de extremo a extremo sobre las 48 capas del decodificador y el embedder de parches de vision unificado, con 181,06M de parametros entrenables (r=32, alpha=64) en BF16 sobre una AMD Radeon AI PRO R9700 (32 GiB, gfx1201, ROCm 10.2.0).

El entrenamiento tuvo dos etapas: una primera fase de SFT con corpus DFIR reales (SigmaHQ, YARA de Neo23x0 y comunidad, MITRE ATT&CK v16 STIX 2.1, Atomic Red Team, LOLBAS, KQL, MITRE CAR, lineas temporales UTC de kill-chain y OCR de capturas SOC/EDR de alta DPI), seguida de una segunda etapa de RPO/DPO de 48 capas con datos de texto y vision. La consolidacion final se hizo mediante model soup 50/50. No se emplearon datos propietarios ni incidentes sensibles; todo el material proviene de fuentes publicas y telemetria sintetica.

## Capacidades

- Mapeo de tecnicas y subtcnicas MITRE ATT&CK v16 (por ejemplo DCSync T1003.006, Pass-the-Hash T1550.002, Kerberoasting T1558.003, Process Hollowing T1055.012, escape de contenedor K8s T1611, eBPF + memfd_create T1014/T1620, timestomping T1070.006, AWS CloudTrail T1562.008, robo de tokens Entra ID T1528).
- Generacion de reglas Sigma YAML, YARA sobre PE y consultas KQL de Microsoft Defender para hunting.
- Correlacion de agujas en contexto largo sobre volcados SIEM (verificado con 3 agujas en 46K tokens y 4 agujas en 105K tokens dentro de 128K de contexto).
- Triaje visual multimodal de consolas EDR/SIEM: extrae hostnames, arboles de procesos de 6 niveles, PIDs, lineas de comando comsvcs.dll MiniDump, direcciones C2 IPv4, puertos y mapeos MITRE desde capturas.
- Deobfuscacion de PowerShell multicapa (hasta 3 capas de stagers ofuscados) con etiquetas think activadas mediante enable_thinking=True.
- Soporte de conversacion multi-turno y plantilla de chat de la familia Gemma.
- Capacidad de razonamiento opcional con etiquetas think.

## Casos de uso

- Triaje visual de alertas SOC: el modelo lee capturas de consola EDR/SIEM y extrae hostnames, PIDs, arboles de proceso y direcciones C2 sin necesidad de exportar telemetria estructurada, acelerando la clasificacion inicial de alertas.
- Ingenieria de deteccion: genera reglas Sigma YAML, YARA sobre PE y consultas KQL de Defender listas para revision, lo que reduce el tiempo de redaccion y estandariza la cobertura frente a MITRE ATT&CK.
- Respuesta a incidentes asistida: ante eventos Windows como 4662, identifica la tecnica MITRE (por ejemplo DCSync T1003.006) y propone pasos de contencion concretos.
- Correlacion en volcados SIEM extensos: con 128K de contexto y 4 agujas verificadas en 105K tokens, permite localizar indicadores dispersos a lo largo de logs de varios hosts sin necesidad de un pipeline de indexado adicional.
- Analisis de PowerShell malicioso: deobfusca stagers de 3 capas con enable_thinking=True, util en analisis de malware basado en scripts.
- Threat hunting automatizado: a partir de telemetria AWS CloudTrail o Entra ID, identifica tecnicas como T1562.008 o T1528 y sugiere consultas de busqueda.
- Analisis forense de artefactos Windows: interpreta eventos sobre $MFT, ShimCache y Amcache para detectar timestomping (T1070.006) y cronologias de kill-chain en UTC.

## Benchmarks y rendimiento

Resultados del conjunto de 32 tareas DFIR + Vision (Enterprise 20 tareas + Tier-3 Hardcore 12, con vision EDR) reportados por el autor:

| Modelo | Parametros | Enterprise DFIR (20) | Tier-3 Hardcore (11 + vision) | Combinado /32 |
|---|---:|---:|---|---:|
| Gemma-4-12B-DFIR-Vision-APEX | 12B | 18/20 | 10/12 (con enable_thinking=True en PowerShell de 3 capas) | 28/32 |
| Qwen3.8-Flash-Next-176B | 176B | 17/20 | 8/12 | 25/32 |
| gemma-4-31b-it (Q4) | 31B | 17/20 | No disponible | No disponible |
| Gemma-4-26B-A4B-it MoE | 26B | 14/20 | 8/11 | 22/31 |
| google/gemma-4-12b-it (baseline) | 12B | 13/20 | 7/11 (sin evaluacion de vision) | 20/31 |

Estos datos proceden exclusivamente de la model card del autor; no son resultados verificados por terceros.

## Requisitos de hardware

- VRAM en OCP FP8 E4M3fn: 13,82 GiB, con 105+ tok/s de decodificacion y 3,3K-5,6K tok/s de prefill segun el autor.
- VRAM en BF16: aproximadamente 24 GB solo para pesos, mas activaciones; requiere GPU de 32 GB o mas.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GiB, entorno de entrenamiento y evaluacion); por tamano, A100/H100 o equivalentes de 32-80 GB para BF16 a 128K de contexto.
- Consumidoras: cabe en FP8 en GPUs de 16 GB de gama alta (por ejemplo RTX 4090/5080 con cuantizacion adecuada) con margen reducido para activaciones a contexto largo; a 128K completos se recomienda 24 GB o mas.
- Opciones de despliegue: transformers con AutoProcessor y AutoModelForImageTextToText (soporte nativo de la plantilla de chat); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- No se han publicado cifras de latencia para cuantizaciones inferiores a FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque DFIR/vision | Licencia |
|---|---:|---|---|---|
| Gemma-4-12B-DFIR-Vision-APEX | 12B | 128K | Si (vision + DFIR verificado) | gemma |
| google/gemma-4-12b-it (base) | 12B | 128K | No especifico (sin evaluacion de vision) | gemma |
| Gemma-4-26B-A4B-it MoE | 26B (MoE) | No disponible | No especifico | gemma |
| gemma-4-31b-it | 31B | No disponible | No especifico | gemma |
| Qwen3.8-Flash-Next-176B | 176B | No disponible | No especifico | No disponible |

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor; no hay evaluacion independiente en la informacion disponible.
- El modelo esta ajustado a un dominio muy concreto (DFIR y seguridad); su rendimiento en tareas generales no ha sido medido frente al base.
- Riesgo de alucinacion en identificadores MITRE, reglas Sigma/YARA/KQL y pasos de contencion: deben revisarse por un analista antes de aplicarse en produccion.
- Idiomas soportados no disponibles en los metadatos; no se garantiza cobertura multilingue.
- La licencia gemma impone restricciones de uso comercial y requiere aceptar los terminos de Google; es necesario revisar las condiciones antes de desplegar en productos.
- El entrenamiento se realizo con datos publicos y telemetria sintetica: el rendimiento en telemetria real de una organizacion concreta puede diferir.
- Capacidades de vision verificadas en capturas EDR/SIEM; no hay evidencia de generalizacion a otros tipos de imagen.
- El uso de etiquetas think debe activarse explicitamente (enable_thinking=True) para ciertas tareas de deobfuscacion.
- Tamano del repositorio de 24,0 GB: requiere espacio en disco y ancho de banda considerables para descarga e inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Gorilla4X/Gemma-4-12B-DFIR-Vision-APEX
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- SigmaHQ: https://github.com/SigmaHQ/sigma
- YARA de Neo23x0: https://github.com/Neo23x0/signature-base
- MITRE ATT&CK: https://attack.mitre.org/
- Atomic Red Team: https://github.com/redcanaryco/atomic-red-team
- LOLBAS: https://lolbas-project.github.io/
- MITRE CAR: https://github.com/mitre-attack/car
