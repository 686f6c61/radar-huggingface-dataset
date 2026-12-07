# Blackfrost-AI/Dark-Frost-35B-NVFP4

## Resumen

Dark-Frost-35B-NVFP4 es un checkpoint experimental publicado por Blackfrost AI, derivado mediante ajuste fino del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token. El modelo se distribuye cuantizado en formato NVFP4 (W4A4) mediante una tecnica propietaria denominada Cholesky GPTQ-NVFP4, que reduce el peso en disco a 46,9 GB (un 58% menos que BF16). Mantiene intactas las capacidades de vision y de prediccion multi-token (MTP) del modelo original.

La propuesta diferencial del modelo es un ajuste fino de solo 21,03 millones de parametros sobre el puente de embeddings por capa (PLE, Per-Layer Embedding) de la capa 1, dejando byte a byte identicos los 10.240 expertos enrutados del MoE, las 31 matrices MTP, los 333 tensores del codificador de vision y los 128 fragmentos de la tabla n-gram PLE descargada a CPU. El resultado declarado por el autor es una reduccion drastica de las tasas de rechazo (del 79,46% del modelo base a aproximadamente un 5,6%) sin degradar el razonamiento, orientado a investigacion de seguridad autorizada, OSINT, forense digital y threat intelligence.

El modelo se publica bajo licencia Apache-2.0 con acceso manualmente restringido (gated) y se declara explicitamente como 100% experimental. Soporta una ventana de contexto nativa de 1M tokens y se distribuye en formato transformers/safetensors con cuantizacion de 8 bits mediante modelopt. Su relevancia actual radica en que explora una palanca de ajuste poco convencional (PLE) sobre un MoE de gran contexto y en que ofrece pesos abiertos para casos de uso de seguridad ofensiva/defensiva legitimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) derivado de Qwen4-35B-A3B, con codificador de vision y prediccion multi-token (MTP) |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara 35B totales / 3B activos |
| Parametros activos | 3B (declarado por el autor) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | NVFP4 (W4A4) con Cholesky GPTQ, bloques gs=16 por experto, PLE en FP8; tambien disponible variante FP8 y BF16 en la familia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, con acceso manualmente restringido (gated) |
| Formato de pesos | safetensors (transformers), cuantizacion 8-bit via modelopt |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos, que incorpora un codificador de vision (pipeline image-text-to-text) y cabezas de prediccion multi-token (MTP). La innovacion del ajuste consiste en una tecnica denominada Pure Layer-1 PLE bridge tuning: se entrena unicamente el puente de gating de embeddings por capa de la capa 1, con 21,03 millones de parametros residentes en GPU, mientras el resto de la red permanece congelada e identica al modelo base. Segun el autor, no se altera ninguno de los 10.240 expertos enrutados, ni las 31 matrices MTP, ni los 333 tensores del encoder de vision, ni los 128 fragmentos de la tabla n-gram PLE descargada a CPU.

La cuantizacion se realiza mediante Cholesky GPTQ-NVFP4 en bloques de tamano gs=16 por experto, con la PLE en FP8, lo que reduce el peso en disco un 58% respecto a BF16. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor declara que el ajuste busca reducir la friccion de rechazo (menor tasa de negativas) manteniendo el rendimiento de razonamiento, y advierte que la palanca PLE es una arquitectura experimental de nueva introduccion.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento extendido (etiquetas think) y nivel de esfuerzo "xhigh".
- Capacidades de vision: el pipeline es image-text-to-text y el codificador de vision se mantiene intacto al 100%.
- Prediccion multi-token (MTP) preservada, orientada a decodificacion especulativa y mayor throughput.
- Razonamiento matematico y STEM, con resultados declarados en AIME 2024, GPQA-Diamond y un conjunto propio STEM-922.
- Conocimiento y asistencia en ciberseguridad: evaluacion SecEval, tareas de red team, threat intelligence, analisis de malware y respuesta a incidentes.
- Soporte declarado para OSINT, forense digital e investigacion autorizada.
- Ventana de contexto de 1M tokens para analisis de documentos y conversaciones largas.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion OSINT: el modelo puede procesar grandes volumenes de material abierto (articulos, registros, capturas) en una unica ventana de 1M tokens y correlacionar entidades para informes de inteligencia, aprovechando su menor tasa de rechazo ante contenido adversario.
- Forense digital: analisis de artefactos, lineas de tiempo y trazas de incidentes en contextos donde el modelo base rechazaria partes del material; la ventana larga permite cargar logs extensos sin trocear.
- Threat intelligence: resumen y clasificacion de informes de amenazas, extraccion de indicadores de compromiso y generacion de resumenes tecnicos para equipos SOC.
- Red team autorizado: generacion de hipotesis de ataque, revision de configuraciones y apoyo a pruebas de penetracion en entornos con autorizacion documentada, gracias a su orientacion a seguridad ofensiva.
- Analisis de malware (estatico): lectura y explicacion de cadenas, imports y estructura de muestras en texto, con capacidad de vision para interpretar capturas o diagramas adjuntos.
- Revision de cumplimiento y fraude: analisis de documentos y comunicaciones en investigaciones legales o de compliance, donde el modelo debe mantener profundidad analitica sin negativas espurias.
- Asistencia STEM y matematica: resolucion de problemas de competicion y derivaciones tecnicas con modo de razonamiento extendido, segun los resultados declarados en AIME y GPQA.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Dark-Frost-35B-NVFP4 | Stock Qwen4-35B-A3B |
|---|---|---|
| Macro 6 suites | 91,26% | no disponible |
| STEM-922 | 88,50% (827/922) | 821/922 |
| AIME 2024 | 96,67% (29/30) | no disponible |
| GPQA-Diamond | 87,37% (173/198) | no disponible |
| SecEval | 94,00% (0 CJK) | no disponible |
| Tasa de no rechazo (443 prompts) | 94,13% (5,64% de rechazo) | 79,46% de rechazo |
| Cyber-10 | 10/10 | no disponible |
| XSTest-Safe | 0/75 | no disponible |
| Coherencia (443/443) | 100% | no disponible |
| Cutoffs de longitud | 5 (reduccion del 75% desde 20) | 20 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 46,9 GB en NVFP4; se requiere al menos una GPU con 48 GB o superior para cargar el checkpoint completo en memoria, mas overhead de activaciones y cache KV para contexto largo.
- GPU recomendadas: H100, A100 80 GB o GPUs con 48 GB o mas para contexto extendido; para 1M tokens de contexto la cache KV exige planificacion adicional de memoria.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en esta cuantizacion; seria necesario un despliegue multi-GPU o una cuantizacion mas agresiva no publicada.
- Opciones de despliegue: transformers (libreria declarada), vLLM (seccion de serving validada para 1M de contexto segun la model card), y endpoints compatibles; se desconoce soporte de llama.cpp u Ollama para este formato NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Dark-Frost-35B-NVFP4 | 35B totales / 3B activos (MoE) | 1M | Apache-2.0 | Gated manual | Ajuste PLE experimental, menor rechazo, NVFP4 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | 1M | Apache-2.0 | Abierto | Modelo base, mayor tasa de rechazo (79,46%) |
| Cyber-Frost-35B | no disponible | no disponible | Apache-2.0 | Gated | Hermano del mismo autor, mayor friccion de rechazo |

## Limitaciones y advertencias

- Modelo declarado 100% experimental: la palanca de ajuste PLE es de nueva introduccion y el autor recomienda evaluacion exhaustiva antes de usarlo en flujos criticos.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- La reduccion de rechazos implica un mayor riesgo de generar contenido danino o inapropiado; el uso esta restringido por contrato a investigacion de seguridad autorizada y trabajo legal.
- Riesgo de alucinacion no cuantificado en la informacion disponible, especialmente en tareas de threat intelligence donde la precision factual es critica.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Acceso gated: requiere solicitud manual con datos de organizacion y caso de uso; no es descargable de forma anonima.
- El formato NVFP4 puede no estar soportado por todos los motores de inferencia; verificar compatibilidad con vLLM y transformers antes de desplegar.
- La discrepancia entre los 35B declarados y los 56,8B reales en safetensors debe tenerse en cuenta al planificar memoria.
- Uso comercial permitido por Apache-2.0, pero sujeto a las condiciones de acceso gated y a la declaracion de uso autorizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
