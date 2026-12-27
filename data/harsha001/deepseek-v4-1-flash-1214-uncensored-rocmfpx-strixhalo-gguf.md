# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF es una cuantización GGUF de bajo bit del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Harsha001. No es un modelo nuevo, sino un derivado cuantizado y modificado para ejecutarse en equipos con 128 GB de memoria unificada, en particular la APU AMD Strix Halo. El paquete aplica expert pruning (conserva 312 de los 384 expertos por capa), cuantización mixta IQ1_S/IQ2 y kernels específicos de ROCmFPX, además de un proceso de abliteration para eliminar rechazos.

La relevancia actual reside en que demuestra la viabilidad de ejecutar un MoE de 646.558.342.704 parámetros totales en una única máquina consumer de gama alta (Minisforum MS-S1 MAX, 128 GB) a 28-30 tokens por segundo, con un consumo de memoria de 93,5 GiB sin contexto. El autor reporta 59.564 descargas y actualizaciones frecuentes de pesos y kernels. El modelo base, DeepSeek-V4.1-Flash-1214, es un transformer MoE de DeepSeek con capacidad multimodal (visión incluida según la model card) y una ventana de contexto recomendada de al menos 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), cuantizado y con expert pruning; kernels ROCmFPX/ROCMIQ para AMD |
| Parametros totales | 646.558.342.704 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; DeepSeek recomienda al menos 256K tokens para el modelo base |
| Tipos de cuantizacion | GGUF de bajo bit: IQ1_S (Q5) y Q4_K + router F16 (Strix Fast Q4); expertos a 1-2 bits; imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards; repo de 446,1 GB) |

## Arquitectura y entrenamiento
El modelo base es un DeepSeek-V4.1-Flash-1214 con arquitectura MoE, del que se han cuantizado los pesos y podado expertos: 312 de los 384 expertos por capa se conservan a 1 o 2 bits. Las capas que lee cada token se mantienen a 4 bits en la build Strix Fast y a 5 bits en la build IQ1_S. El router se mantiene en F16 para reducir la degradación de selección de expertos. Las cuantizaciones emplean imatrix y presets `ROCMIQ_STRIX_FAST` y `ROCMIQ_STRIX` del repositorio ROCmFPX.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no se proporciona información en la model card. El derivado incluye abliteration para eliminar rechazos y conserva la capacidad de visión según el autor. La divergencia KL en CPU respecto al modelo completo es de 0,545 para Q4 y 0,530 para Q5, lo que indica una degradación cuantificable aunque acotada.

## Capacidades
- Generación de texto conversacional en modo multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento (etiquetas think), con niveles configurables: `low`, `high` (por defecto) y `max` según las pruebas del autor.
- Capacidad multimodal de visión incluida en el build ("Vision included").
- Comportamiento sin rechazos (uncensored) por abliteration.
- Generación de código y páginas web HTML animadas (con resultados irregulares a 40K tokens; véase Benchmarks).
- Compatible con endpoints estándar (`endpoints_compatible`), lo que permite servir mediante APIs compatibles con OpenAI.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local privada en hardware AMD Strix Halo: ejecutar un MoE de 646B en un equipo de 128 GB sin GPU dedicada, útil para desarrolladores que quieren capacidades cercanas a modelos frontera en local.
- Generación de texto y chat conversacional en producción con requisitos de privacidad: el modelo corre íntegramente en la máquina, sin envío de datos a terceros, gracias al formato GGUF y al stacking en llama.cpp/ROCmFPX.
- Prototipado de agentes con razonamiento extendido: el modo thinking con niveles `low`/`high`/`max` permite ajustar el presupuesto de tokens de razonamiento según la latencia aceptable.
- Evaluación de cuantizaciones de bajo bit: útil para investigadores que estudian el impacto de expert pruning y cuantización IQ1_S/IQ2 en la calidad y velocidad de modelos MoE.
- Generación de contenido con visión: la capacidad de imagen permite descripción de capturas o documentos en flujos locales, siempre que el entorno ROCmFPX soporte procesamiento de imagen en este paquete.
- Benchmarking de kernels ROCm/Vulkan en AMD: las builds ROCMIQ permiten medir throughput en Vulkan RADV y ROCm sobre Strix Halo, con métricas publicadas (28-30 tok/s).

## Benchmarks y rendimiento
| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad (Strix Fast Q4) | 28-30 tok/s | Minisforum MS-S1 MAX 128 GB, Linux, Vulkan RADV, sin drafter |
| Velocidad (Q5) | 22,9 tok/s | File de 20 de diciembre, kernels antiguos |
| Velocidad code (Strix Fast) | 27,8 tok/s; 28,6 tok/s tras optimizaciones | Medido por blueandhack |
| Velocidad prose (Strix Fast) | 28,1 tok/s; 28,7 tok/s tras optimizaciones | Medido por blueandhack |
| Velocidad con prompt de 5.187 tokens | 24,4-26,1 tok/s | Medido por blueandhack |
| Carga del modelo | 45 s | Strix Halo |
| KL divergence CPU Q4 vs completo | 0,545 | Frente a 0,530 en Q5 |
| Test página web HTML animada | 0 de 7 intentos completados a 40K tokens | Thinking agotado sin empezar la página |
| Test página web con thinking limitado a 16K tokens | 1 de 5 páginas funcionales | El autor lo describe como menor calidad que el modelo original |

## Requisitos de hardware
- VRAM/memoria unificada: 93,5 GiB sin contexto en la build Strix Fast Q4; 94,9 GiB en la build IQ1_S Q5. El tamaño descargado del repo es de 446,1 GB.
- Hardware objetivo principal: APU AMD Strix Halo en configuración de 128 GB de memoria unificada (Minisforum MS-S1 MAX).
- Cabe en GPU consumer: no en GPUs de 24 GB (RTX 4090, etc.) ni en 48 GB; requiere sistema con 128 GB de memoria unificada o múltiples GPUs de alta capacidad(no disponible para GPU discretas).
- Opciones de despliegue: llama.cpp/ROCmFPX con las builds `ROCMIQ_STRIX_FAST` y `IQ1_S_ROCMIQ-E312`; backend Vulkan RADV o ROCm; servidor compatible con endpoints OpenAI (tag `endpoints_compatible`).
- Latencia y throughput: 28-30 tok/s en Strix Fast; 22,9 tok/s en Q5; carga en 45 s. Reduce a 25 tok/s aproximadamente en respuestas largas de 40.000 tokens.
- Nota: Windows y ROCm aún no tienen mediciones oficiales publicadas para este archivo a fecha de actualización.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (Strix Fast Q4) | 646,6B totales | no disponible (pesos GGUF) | 28-30 tok/s en Strix Halo | MIT | Hugging Face, ROCmFPX |
| IQ1_S_ROCMIQ-E312 (Q5) | 646,6B totales | no disponible | 22,9 tok/s, menor divergencia KL (0,530) | MIT | Hugging Face, ROCmFPX |
| DeepSeek-V4.1-Flash-1214 original | 646,6B totales | ≥256K recomendado | No medido en Strix Halo | no disponible | DeepSeek / Hugging Face |

No se han identificado en la información otras cuantizaciones o derivados comparables de este modelo ni resultados comparativos de benchmarks con modelos de tamaño equivalente.

## Limitaciones y advertencias
- Calidad degradada por cuantización muy agresiva (expertos a 1-2 bits y pruning de 72/384 expertos): el propio autor reporta divergencia KL de 0,545/0,530 y resultados pobres en tareas complejas (0/7 en generación de página web a 40K tokens).
- Riesgo de alucinación incrementado por el bajo bit y por la abliteration, que puede afectar a la coherencia y al cumplimiento de instrucciones.
- Thinking mode puede consumir budgets completos sin llegar a producir contenido final si el contexto o el límite de tokens son insuficientes; se recomienda ≥256K según DeepSeek o límites cercanos en thinking `low`.
- Idiomas soportados no declarados; no se garantiza calidad multilingüe más allá de la del modelo base.
- Comportamiento "uncensored" por abliteration: pueden generarse contenidos sensibles o no seguros en producción; requiere filtros aguas abajo.
- Requisitos de hardware muy específicos: rendimiento medido solo en Strix Halo; Windows y ROCm sin validar. En GPUs discretas no se han publicado resultados.
- Necesita kernels ROCmFPX actualizados (commit ≥23 de diciembre) para aprovechar las mejoras; builds anteriores pueden tener menor velocidad.
- Restricción de licencia: MIT heredada, sin restricciones comerciales añadidas; el modelo base podría tener términos propios no detallados aquí (no disponible).

## Enlaces
- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- Recetas de cuantización: https://github.com/HV3002/ROCmFPX/blob/main/tools/strix-bed/RECIPES.md
- Discusión con mediciones de rendimiento: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/2
- Archivos de salida del test del pelícano: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/tree/main/pelican
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Papers referenciados en tags: arxiv:2604.18556 y arxiv:2605.00649
