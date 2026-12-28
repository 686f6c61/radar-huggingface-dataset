# blackboxai-org/BLACKBOX-LogGuard-Inkling-26B

## Resumen

BLACKBOX-LogGuard-Inkling-26B es un modelo de lenguaje de pesos abiertos especializado en ciberseguridad, desarrollado por BLACKBOX AI sobre la arquitectura Looped-MoE de thinkingmachines/Inkling-2-Mini. Está diseñado como un agente autónomo de detección de amenazas para centros de operaciones de seguridad (SOC), capaz de analizar registros, telemetría de red (netflow) y atribuir anomalías a nivel de flujo y de host mediante investigaciones multi-turno con uso de herramientas.

El modelo cuenta con 26,4 mil millones de parámetros totales y aproximadamente 5,4 mil millones de parámetros activos por token, distribuidos en 48 capas recurrentes efectivas, con una ventana de contexto de 1 millón de tokens. Su relevancia actual radica en que ofrece rendimiento competitivo frente a modelos propietarios y de pesos abiertos de mayor tamaño en la tarea de triaje de alertas SOC, con un coste de inferencia autoalojado muy inferior.

La ficha se basa en la información publicada en Hugging Face por el autor; los resultados de benchmarks declarados no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE (mezcla de expertos con capas recurrentes) |
| Parametros totales | 26,4B |
| Parametros activos | ~5,4B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8-bit (modelopt); soporte nativo NVFP4 y MXFP8 en vLLM |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Looped-MoE de thinkingmachines/Inkling-2-Mini, con 26,4B parámetros totales y ~5,4B activos por token a lo largo de 48 capas recurrentes efectivas. Incorpora aceleración hardware nativa mediante NVFP4 para expertos MoE enrutados, MXFP8 para expertos compartidos, parsers nativos de tool-call y razonamiento de Inkling, y decodificación especulativa multi-token DSpark.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es thinkingmachines/Inkling-2-Mini, y esta variante está especializada en dominios de ciberseguridad (SOC, análisis de logs, netflow, respuesta a incidentes).

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a investigaciones de seguridad.
- Uso de herramientas (tool calling / function calling) con parsers nativos de Inkling.
- Soporte de agentes autónomos y razonamiento multi-paso para trayectorias de investigación largas.
- Detección de amenazas sobre registros y telemetría de red (netflow).
- Atribución a nivel de flujo y de host.
- Triaje de alertas SOC y respuesta a incidentes.
- Capacidades multilingües: solo inglés.
- Modo de razonamiento mediante etiquetas think.
- Aceleración nativa NVFP4, MXFP8 y decodificación especulativa DSpark.

## Casos de uso

- Triaje automatizado de alertas SOC: el modelo gestiona investigaciones multi-turno con contexto de hasta 1M tokens, permitiendo correlacionar eventos dispersos en registros y telemetría sin truncar el historial.
- Caza de beacons de baja intensidad ("low-and-slow"): analiza patrones de netflow a lo largo de ventanas largas para identificar comunicaciones periódicas sospechosas.
- Investigación de fan-out de salida por host: atribuye conexiones salientes anómalas a hosts concretos mediante razonamiento multi-paso sobre índices de telemetría de solo lectura.
- Respuesta a incidentes asistida: integrado como agente con tool calling en flujos de investigación, reduce el tiempo de primera respuesta al automatizar la recolección y correlación de evidencia.
- Análisis de registros a escala: con 98,28% de tasa de finalización válida en primera pasada sobre 6.000 investigaciones, es adecuado para pipelines de procesamiento por lotes donde la robustez estructural es crítica.
- Despliegue autoalojado con coste controlado: su coste de inferencia autoalojado ($6,22 para 4.820 investigaciones) frente a modelos propietarios ($272,33–$724,82) lo hace viable para organizaciones con requisitos de soberanía de datos.
- Evaluación de trayectorias de agentes: aunque el modelo principal se centra en detección, el autor referencia una variante Guard para auditoría de seguridad de trayectorias de agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en SOCBench Detection Lane (dataset DeepTempo/socbench, split benchmark-v0, 1.205 unidades compartidas / 6.000 renderizaciones completas, media de 4 personas). Todos los valores están marcados como no verificados.

| Metrica | Valor |
|---|---|
| 4-Persona Mean Verdict F1 | 80,63 |
| 4-Persona Mean Verdict Accuracy | 75,62 |
| 4-Persona Mean False Positive Rate (menor es mejor) | 35,54 |
| 4-Persona Mean First-Pass Valid Rate | 98,28 |
| 4-Persona Mean Per-Flow F1 | 40,34 |
| 4-Persona Mean Per-Host F1 | 60,61 |
| SOC Analyst Verdict F1 | 82,52 |

Comparación declarada por el autor (4-Persona Mean):

| Modelo | Tipo | Verdict F1 (%) | FPR (%) | Valid (%) |
|---|---|---|---|---|
| Anthropic Claude Opus 4.7 | Propietario | 88,12 | 36,97 | 89,66 |
| Google Gemini 2.5 Pro | Propietario | 84,29 | 49,28 | 93,86 |
| BLACKBOX-LogGuard-Inkling-26B | Pesos abiertos | 80,63 | 35,54 | 98,28 |
| OpenAI GPT-5.4 | Propietario | 80,25 | 51,68 | no disponible |
| openai/gpt-oss-120b | Pesos abiertos | 80,47 | 42,04 | 87,14 |
| Qwen4-35B-A3B | Pesos abiertos | 79,36 | 53,84 | 60,81 |
| Nemotron-3.5-Lightning-30B | Pesos abiertos | 76,94 | 38,19 | 81,64 |
| Cisco Foundation-Sec-8B | Pesos abiertos | 75,35 | 75,61 | 72,68 |

El autor declara además 85,70% en ATBench-Pro para la variante Guard, y un coste de inferencia autoalojado de $6,22 para 4.820 investigaciones frente a $272,33 (GPT-5.4) y $724,82 (Claude Opus 4.7).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 20,2 GB, lo que orienta a un despliegue en GPU con al menos ~24 GB en cuantización 8-bit, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; el modelo soporta aceleración nativa NVFP4/MXFP8 en vLLM, orientada a GPUs con soporte para estos formatos.
- Cabe en GPU consumer: no confirmado; el tamaño de 20,2 GB sugiere que podría requerir GPUs de gama alta o profesional.
- Opciones de despliegue: vLLM (librería declarada), con parsers nativos de tool-call y razonamiento y decodificación especulativa DSpark.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params activos / totales | Contexto | Verdict F1 (%) | FPR (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BLACKBOX-LogGuard-Inkling-26B | ~5,4B / 26,4B | 1M | 80,63 | 35,54 | Apache 2.0 | Pesos abiertos |
| Cisco Foundation-Sec-8B | no disponible | no disponible | 75,35 | 75,61 | no disponible | Pesos abiertos |
| Qwen4-35B-A3B | no disponible | no disponible | 79,36 | 53,84 | no disponible | Pesos abiertos |
| Nemotron-3.5-Lightning-30B | no disponible | no disponible | 76,94 | 38,19 | no disponible | Pesos abiertos |
| openai/gpt-oss-120b | no disponible | no disponible | 80,47 | 42,04 | no disponible | Pesos abiertos |

Los datos de comparativa proceden de la model card del autor; no se dispone de verificación independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no deben tratarse como cifras auditadas.
- El modelo solo soporta inglés; no hay capacidades multilingües declaradas.
- La tasa de falsos positivos del 35,54% es la más baja del conjunto evaluado, pero sigue siendo elevada para producción sin revisión humana.
- El F1 por flujo (40,34%) es sustancialmente inferior al F1 de veredicto (80,63%), lo que limita la atribución fina a nivel de flujo.
- El recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está especializado en un dominio concreto y no es un modelo de propósito general.
- Riesgo de alucinación en investigaciones de seguridad: no hay datos publicados sobre tasas de alucinación específicas.
- Sesgos conocidos: no disponible.
- El despliegue requiere vLLM y soporte para cuantizaciones NVFP4/MXFP8 para aprovechar la aceleración declarada.

## Enlaces

- Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-LogGuard-Inkling-26B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Guard: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-Inkling-26B
- SOCBench Detection Lane: https://socbench.org/detection/
- Repositorio SOCBench: https://github.com/DeepTempo/socbench
