# lindend/DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288 es un checkpoint cuantizado y podado del modelo DeepSeek-V4.1-Flash-1214-Uncensored, desarrollado por el usuario lindend. Se trata de una arquitectura MoE (mixture of experts) de 552.000 millones de parámetros totales y 37.000 millones activos, con 40 capas y 384 expertos por capa, optimizada para Apple Silicon mediante el formato propietario Sushi STQ. Su objetivo es concentrar el presupuesto de bits en dominios STEM, medicina, derecho y finanzas, sacrificando expertos de baja utilidad para permitir una inferencia totalmente residente en RAM en equipos Mac Studio.

El checkpoint aplica poda de expertos: retiene 288 de 384 expertos por capa y codifica los 96 restantes con menor precisión. Adicionalmente, un subconjunto de 3.920 expertos (98 por capa, el 34 % superior) se mantiene a 4.00 bpw efectivos, lo que según el autor preserva aproximadamente el 99 % de la precisión nativa en dominios técnicos. El resultado es un modelo de 141,2 GB en disco que puede ejecutarse completamente en memoria unificada sin lecturas de SSD, con velocidades de decodificación declaradas de 82 a 105 tok/s en configuraciones de 176 GB de RAM repartida entre tres Macs.

Es relevante ahora porque demuestra una estrategia de cuantización selectiva por dominio aplicada a MoE de gran escala, y porque ofrece un caso práctico de despliegue de modelos de más de 500.000 millones de parámetros en hardware de consumo profesional (Apple Silicon) sin GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas x 384 expertos, formato Sushi STQ, DSpark 3-stage MTP |
| Parametros totales | 552B (modelo base); no disponible el recuento del checkpoint podado |
| Parametros activos | 37B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sushi STQ mixta: tronco a 6.0 bpw, 98 expertos/capa a 4.00 bpw, 3-5 expertos/capa a 3.0 bpw, resto a 1.5-2.0 bpw; formato pair_major pair1-w16-v1 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (87 shards), layout canonico sin slice, alineado a paginas DMA de 16 KiB |

## Arquitectura y entrenamiento
El modelo base es OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, una arquitectura MoE de 552B parámetros totales y 37B activos con 40 capas y 384 expertos por capa. El checkpoint de lindend no reentrena los pesos, sino que aplica cuantización selectiva con la herramienta Spiky-MoE y un atlas de 47 especialidades canónicas (Spiky-MoE Atlas). La estrategia consiste en podar los 96 expertos por capa de menor utilidad fuera de STEM (poda experta) y reasignar el presupuesto de bits a los expertos de medicina, ciencia, ingeniería, programación, matemáticas, derecho y finanzas. Los expertos nucleares de backbone general en inglés (top-50) no se podan, según el autor, para evitar degradaciones de formato.

Técnicamente, el checkpoint usa decodificación especulativa DSpark con MTP (multi-token prediction) de 3 etapas y un controlador basado en los capítulos 2 y 6 de E.T. Jaynes para la política de selección. El formato Sushi STQ permite la decodificación en memoria sin lecturas de SSD, con broadcast de Engram por RDMA en configuraciones multi-Mac. Los datos de entrenamiento del modelo base no se detallan en la información disponible.

## Capacidades
- Generación de texto en inglés con fluidez y ortografía verificadas (5/5 trampas ortográficas superadas según el autor).
- Razonamiento y conocimiento general en literatura, historia, música, arte, economía, derecho estadounidense y geografía.
- Generación de código Python con decodificación especulativa (87,6 % de acierto en borradores).
- Razonamiento STEM y médico: 25 especialidades médicas y 13 campos STEM principales.
- Conocimiento clínico y farmacológico: dosificación, interacciones CYP3A4/P-gp, protocolos oftalmológicos.
- Modo de razonamiento con etiquetas think mediante MTP (DSpark).
- Capacidades multilingües limitadas al inglés.
- Sin censura (uncensored) en el modelo base, orientado a contenido médico y técnico sin restricciones de seguridad añadidas.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso
- Asistencia clínica y farmacológica: el modelo está optimizado para 25 especialidades médicas y muestra resultados verificados en dosificación (hidroxicloroquina ≤5 mg/kg, colchicina con CYP3A4/P-gp, antifúngicos oftálmicos). Adecuado para consultas de apoyo a decisiones con conocimiento especializado concentrado en los expertos de mayor precisión.
- Generación de código en producción: con 105,7 tok/s en generación de código Python y 87,6 % de acierto en borradores especulativos, puede integrarse en pipelines de asistencia a desarrolladores en entornos Apple Silicon.
- Resumen de documentos clínicos: el autor reporta 82,7 tok/s en resúmenes clínicos con 74,7 % de acierto de borrador; útil para procesar historiales y notas médicas en local sin salida a la nube.
- Investigación STEM en local: el checkpoint prioriza 13 campos STEM y matemáticas, permitiendo ejecutar razonamiento técnico en un Mac Studio de 192-512 GB sin GPU dedicada.
- Análisis legal y financiero: el atlas incluye derecho y finanzas, por lo que puede usarse para resúmenes y consultas de dominio en entornos con requisitos de privacidad.
- Despliegue en clusters Apple Silicon: mediante TB5 RDMA tensor parallelism (sushi-combo), permite servir el modelo en 2-3 Macs con 176 GB agregados y 0 lecturas de SSD, útil para equipos que no tienen acceso a H100/A100.
- Evaluación de estrategias de cuantización selectiva: como caso de estudio reproducible (poda de expertos + bpw diferenciado) para investigadores que trabajan en compresión de MoE.

## Benchmarks y rendimiento
El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Se reportan métricas operativas y de auditoría cualitativa:

| Metrica | Valor |
|---|---|
| Decode en generación de código Python | 105,7 tok/s (87,6 % acierto de borrador, 4,55 tok/ronda) |
| Prefill en frío de 10,8K tokens | 798,0 tok/s (13,6 s); decode 101,5 tok/s |
| Decode en resumen clínico | 82,7 tok/s (74,7 % acierto de borrador) |
| Decode agregado en 3 prompts | 77,3 tok/s (3,0x frente a 25,4 tok/s del modelo sin podar a 2,7 bpw) |
| Auditoría de fluidez en inglés | 7/7 (0 tartamudeos, 0 palabras malformadas) |
| Conocimiento general | 7,5/8 |
| Trampas de código y clínicas | 5,5/6 + 3/3 en dosificación |
| Concentración del router en expertos 4.00 bpw | 73 % (11/15) en consultas clínicas |

## Requisitos de hardware
- RAM unificada: aproximadamente 128,9 GB cableados en ejecución completa; el checkpoint ocupa 141,2 GB en disco (131,5 GiB). Requiere añadir las tablas Engram estáticas de 190 GB o reutilizarlas con `--engram-dir`.
- Hardware recomendado: Mac Studio de 192 GB, 256 GB o 512 GB de memoria unificada para ejecución total en RAM.
- En Mac de 64-128 GB: Sushi fija en RAM los expertos STEM de 4.00 bpw y transmite solo la cola fría desde NVMe, con penalización de latencia.
- Clúster multi-Mac: configuración verificada con 3 Macs (64+64+48 GB = 176 GB) con TB5 RDMA en proporción 7:7:4.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato Sushi STQ está orientado a Apple Silicon (librería mlx).
- Opciones de despliegue: servidor Sushi (`sushi serve`, versión 1.10.0+), `lindendoss/sushi-combo` (v1.11.1-1.11.2), sin soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y arranque: arranque en frío de 64 s; 0,000 GB de bounce y 0,0 MB/s de lectura SSD en ejecución residente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288 (este) | 552B totales / 37B activos | no disponible | MIT | Hugging Face, Apple Silicon | Poda 288/384 expertos, 141,2 GB en disco |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | no disponible | no disponible | no disponible | Hugging Face | 2,7 bpw, sin poda (384 expertos), 25,4 tok/s reportados |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base) | 552B / 37B activos | no disponible | no disponible | Hugging Face | Modelo base sin cuantizar; fuente de las tablas Engram |

## Limitaciones y advertencias
- Solo inglés: no hay soporte multilingüe más allá del inglés.
- La cuantización a 1,5-2,0 bpw en 185-190 expertos por capa puede degradar dominios no STEM.
- La poda de 96 expertos por capa puede afectar a capacidades de nicho fuera de los dominios priorizados.
- Riesgo de alucinación en contenido clínico; los resultados de dosificación verificados son puntuales y no garantizan fiabilidad en producción médica.
- El modelo base está etiquetado como "uncensored", lo que implica menor alineación de seguridad y mayor riesgo de contenido sensible.
- Requiere el runtime Sushi y Apple Silicon; no hay soporte documentado en GPUs NVIDIA/AMD.
- Necesita tablas Engram de 190 GB adicionales o reutilizadas, lo que complica el despliegue en equipos pequeños.
- El recuento de parámetros del checkpoint no está verificado; las cifras de 552B/37B corresponden al modelo base.
- El modelo tiene 3 likes y 980 descargas; el mantenimiento y soporte de la comunidad son limitados.

## Enlaces
- Hugging Face: https://huggingface.co/lindend/DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288
- Repositorio Spiky-MoE: https://github.com/lindendoss/spiky-moe
- Dataset Spiky-MoE Atlas: https://huggingface.co/datasets/lindend/spiky-moe-atlas
- Repositorio sushi-combo: https://github.com/lindendoss/sushi-combo
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Checkpoint Sushi STQ 2.7 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
