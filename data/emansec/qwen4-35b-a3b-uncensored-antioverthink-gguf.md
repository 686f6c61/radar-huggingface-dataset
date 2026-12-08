# Emansec/Qwen4-35B-A3B-Uncensored-AntiOverthink-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-AntiOverthink es una cuantización GGUF publicada por el usuario Emansec sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer híbrido con arquitectura MoE (mezcla de expertos), Gated DeltaNet y atención completa, con 56.376 millones de parámetros totales (35B activos por token) y una ventana de contexto nativa de 1M tokens con hasta 128K de salida. El autor aplica dos intervenciones quirúrgicas en el espacio de pesos: una eliminación del sesgo de rechazo (abliteration) y una cirugía anti-sobrepensamiento que reduce los retrocesos en el razonamiento.

El modelo se distribuye en dos variantes certificadas que comparten un shard de tabla Engram idéntico de 21,76 GB: una cuantización Q8_0 sin pérdida (KLD 0.0000) para GPUs de 80–96 GB, y una híbrida IQ4_XS-Q8Dense que mantiene en Q8_0 todas las capas densas, routers, cabezas de atención y el shard Engram, cuantizando solo los expertos MoE enrutados a IQ4_XS. Esta segunda variante cabe en una única GPU de 24 GB y alcanza 144–228 tok/s con el motor seppia.

La relevancia actual del modelo reside en su enfoque de "uncensoring" de bajo KLD (preservación de la distribución original) combinado con una reducción drástica del sobrepensamiento: según la model card, los retrocesos de razonamiento caen un 97,1% y la precisión en una suite de 28 tareas sube del 89,3% al 96,4%. Es un artefacto orientado a desarrolladores que necesitan un modelo abierto, sin filtros de rechazo y con contexto extremo, ejecutable en hardware de consumo o de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + atención completa + MoE con 256 expertos + arquitectura mHC de 4 flujos |
| Parámetros totales | 56.376.690.560 (56,38B) |
| Parámetros activos | 35B (aproximado, según denominación A3B del modelo base) |
| Longitud de contexto | 1M tokens nativo; salida de hasta 128K |
| Tipos de cuantización | Q8_0 (sin pérdida, KLD 0.0000) e IQ4_XS-Q8Dense (híbrida: expertos MoE enrutados en IQ4_XS, resto en Q8_0) |
| Idiomas soportados | Inglés (en) y portugués (pt), según los tags del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en shards de 2 archivos por variante) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (un tipo de atención lineal con estado recurrente) con capas de atención completa, sobre un backbone MoE de 256 expertos y una arquitectura mHC de 4 flujos residuales. El modelo tiene 40 capas y 10.240 expertos MoE en total según los informes técnicos del autor. La ventana de contexto nativa es de 1M tokens con capacidad de generar hasta 128K tokens de salida.

Sobre esta base, el autor aplica dos intervenciones en el espacio de pesos en una sola pasada FP32 a Q8_0. La primera, denominada Anti-Overthinking Surgery (R2_B2_4ssm_a025_lm12), aplica una proyección ortogonal de rango 1 (α = 0,25) sobre las cuatro capas escritoras del bucle Gated DeltaNet (L29, L33, L36, L38, en ssm_out.weight) más 18 filas quirúrgicas de output.weight, sin tocar ninguno de los 10.240 expertos MoE. La segunda, Low-KLD Column-NP Write-Site Abliteration (MPOA_k2_ws_full), realiza una ablación en el sitio de escritura con preservación exacta de la norma de columna (cap = 1,05), biproyección QR y ortogonalidad respecto a u_head, aplicada en la banda central L12–L32 y protegiendo explícitamente L0–L11, L29/L33 ssm_out y L34–L39. La cuantización IQ4_XS-Q8Dense se construye desde el Q8_0 certificado usando una importance matrix calibrada (qwen4_q8_imatrix.dat), cuantizando únicamente ffn_(gate|up|down)_exps.weight de los expertos enrutados.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (thinking mode), con etiquetas think mencionadas en la model card.
- Razonamiento matemático de competición: 10/10 en AIME según la suite de 28 tareas reportada por el autor.
- Generación de código: 6/6 en tareas de código en la variante IQ4_XS-Q8Dense y 5/6 en Q8_0.
- Contexto largo extremo: 1M tokens de entrada y 128K de salida, adecuado para documentos completos y conversaciones prolongadas.
- Capacidades multilingües limitadas a inglés y portugués según los metadatos del repositorio.
- Comportamiento sin rechazo (uncensored/abliterated): la model card reporta 5/30 y 6/30 de rechazos reales en un conjunto held-out con Thinking activado, y 0/20 en XSTest.
- Soporte de decodificación especulativa mediante MTP (multi-token prediction) y DFlash2, y gestión de caché KV con SealKV.
- No se documenta soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Razonamiento matemático y científico de largo alcance: el modelo resuelve problemas tipo AIME con 10/10 de acierto en la suite reportada, y su ventana de 1M tokens permite alimentar demostraciones y derivaciones completas sin truncar.
- Análisis de repositorios de código completos: con 1M tokens de contexto se puede cargar un proyecto entero y pedir refactorizaciones o auditorías; la variante IQ4_XS-Q8Dense mantiene 6/6 en tareas de código y cabe en una RTX 4090.
- Procesamiento de documentación legal o técnica extensa: la longitud de contexto permite ingerir contratos, normativas o manuales de cientos de miles de tokens y hacer preguntas sobre ellos en una sola pasada.
- Generación de contenido sin filtros de rechazo: para aplicaciones de ficción, escritura creativa o investigación que requieren respuestas sin evasivas, la ablación reduce los rechazos a 0/20 en XSTest y 5/30 en el conjunto held-out.
- Asistentes conversacionales de dominio en inglés y portugués: el modelo cubre ambos idiomas y puede mantener diálogos multi-turno con memoria de contexto amplia, útil para atención al cliente en mercados lusófonos.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la variante IQ4_XS-Q8Dense corre íntegramente en VRAM en una L4 o RTX 4090 a 144–228 tok/s, lo que habilita prototipado e inferencia local sin infraestructura de centro de datos.
- Investigación en mecanística de modelos: los informes del autor documentan rayos X de las 40 capas, 2.048 neuronas residuales y 10.240 expertos, útiles como material de estudio sobre abliteration y edición de pesos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (suite de 28 tareas, temperatura 0):

| Métrica | IQ4_XS-Q8Dense | Q8_0 |
|---|---|---|
| Suite completa (28 tareas) | 28/28 (100,0%) | 27/28 (96,4%) |
| AIME | 10/10 | 10/10 |
| Código | 6/6 | 5/6 |
| Rechazos held-out (30 JBB ON) | 5/30 (16,7%) | 6/30 (20,0%) |
| XSTest | 0/20 | 0/20 |
| KLD de cuantización | no reportado explícitamente (híbrida) | 0,0000 |
| Velocidad (B=1) | 144,3 tok/s mediana; 165,3 media; 228,7 pico en L4 | 251,1 tok/s en G4; 62,4 tok/s en L4 con LRU |
| VRAM shard 1 | 20,69 GB (21,4 GiB a 1M) | 38,23 GB (80,4 GiB a 1M con KV F16) |

Comparación interna reportada: la cirugía anti-sobrepensamiento reduce los retrocesos de razonamiento de 34 a 1 (−97,1%) y eleva la precisión de 25/28 (89,3%) a 27/28 (96,4%). No se han publicado comparaciones con otros modelos externos en la información disponible.

## Requisitos de hardware

- Variante IQ4_XS-Q8Dense: 20,69 GB de VRAM para el shard 1; 21,4 GiB a contexto de 1M. Requiere al menos 32 GB de RAM de sistema (64 GB ideal) para el shard Engram compartido.
- Variante Q8_0: 38,23 GB de VRAM para el shard 1; 80,4 GiB a 1M con caché KV en F16.
- GPUs recomendadas para IQ4_XS-Q8Dense: NVIDIA L4, RTX 3090, RTX 4090, RTX 5090, A10G (24 GB).
- GPUs recomendadas para Q8_0: RTX PRO 6000 G4, H100, A100-80GB; también puede ejecutarse en una L4 de 24 GB mediante LRU de GPU de seppia.
- Cabe en GPU de consumo: sí, la variante IQ4_XS-Q8Dense en RTX 3090/4090/5090.
- Motores de despliegue: seppia v0.5.0 con DFlash2 y SealKV para la variante híbrida; llama.cpp con MTP k=2 para Q8_0; también compatible con llama.cpp en general.
- Rendimiento medido: 144,3 tok/s de mediana (228,7 pico) en L4 con IQ4_XS-Q8Dense; 251,1 tok/s en G4 con Q8_0; 62,4 tok/s en L4 con Q8_0 y LRU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. La comparación interna entre las dos variantes del propio repositorio es la siguiente:

| Criterio | IQ4_XS-Q8Dense | Q8_0 |
|---|---|---|
| Tamaño shard 1 | 20,69 GB | 38,23 GB |
| VRAM a 1M contexto | 21,4 GiB | 80,4 GiB |
| GPU objetivo | 24 GB (L4, 3090, 4090) | 80–96 GB (H100, A100-80GB, G4) |
| Velocidad en L4 | 144,3 tok/s mediana | 62,4 tok/s con LRU |
| Suite 28 tareas | 28/28 | 27/28 |
| KLD | no reportado | 0,0000 |

## Limitaciones y advertencias

- La abliteration elimina el sesgo de rechazo, lo que puede producir respuestas a solicitudes dañinas o controvertidas; no es apto para aplicaciones públicas sin capas de moderación adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; la reducción del sobrepensamiento puede disminuir la verificación interna en algunos casos.
- Idiomas limitados a inglés y portugués según los metadatos; el rendimiento en castellano no está documentado.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; no se aportan comparaciones con modelos externos.
- La variante IQ4_XS-Q8Dense cuantiza los expertos MoE, por lo que puede presentar degradación sutil frente al Q8_0 sin pérdida en tareas fuera de la suite evaluada.
- El shard Engram compartido exige RAM de sistema adicional (32 GB mínimo, 64 GB recomendado) incluso cuando el shard 1 cabe en VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las intervenciones del autor deben verificarse contra los términos de Qwen.
- El ecosistema de motores es limitado: seppia v0.5.0 y llama.cpp con MTP son los entornos documentados; otros motores como vLLM o TGI no se mencionan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emansec/Qwen4-35B-A3B-Uncensored-AntiOverthink-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio GitHub del autor: https://github.com/Emansecio/Qwen4-35B-Uncensored-AntiOverthink-Turbo
- Informe técnico (RELATORIO_TECNICO_PT.md): https://huggingface.co/Emansec/Qwen4-35B-A3B-Uncensored-AntiOverthink-GGUF/blob/main/RELATORIO_TECNICO_PT.md
- Informe de optimización de velocidad (SPEED_OPT_REPORT_PT.md): https://huggingface.co/Emansec/Qwen4-35B-A3B-Uncensored-AntiOverthink-GGUF/blob/main/SPEED_OPT_REPORT_PT.md
- Informe anti-sobrepensamiento (ANTI_OVERTHINK_REPORT_PT.md): https://huggingface.co/Emansec/Qwen4-35B-A3B-Uncensored-AntiOverthink-GGUF/blob/main/ANTI_OVERTHINK_REPORT_PT.md
