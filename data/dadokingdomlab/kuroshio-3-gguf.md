# DadoKingdomLab/Kuroshio-3-GGUF

## Resumen

Kuroshio-3-GGUF es una version cuantizada en formato GGUF del modelo Kuroshio-3 (edicion Offline Audit & STEM), un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B desarrollado por Dado Kingdom Lab (Jingyi Hsu / Yelban). El modelo esta orientado a mercados de Taiwan y Japon, con enfasis en chino tradicional, japones, fact-alignment y reduccion de errores de mezcla de idiomas y de plantillas sin rellenar en correspondencia comercial.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, distribuido como pesos GGUF compatibles con llama.cpp, Ollama y LM Studio. Su relevancia inmediata radica en que ofrece cuantizaciones desde IQ4_XS hasta Q8_0 que permiten ejecucion offline en una unica GPU de 24 GB (RTX 3090/4090) con 32 GB o mas de RAM en el sistema, ademas de decodificacion especulativa integrada con una longitud media aceptada de 1.9167.

El modelo se publica bajo licencia Apache-2.0, con variantes paralelas Balanced (menor tasa de rechazo en conversacion diaria) y Uncensored (para ficcion y red-team), lo que facilita su integracion en pipelines RAG empresariales y en flujos de extraccion de JSON sin texto accesorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (metadatos Hub del repo GGUF) |
| Parametros activos | 3B (denominacion 35B-A3B; no disponible cifra exacta en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q8_0 (rango IQ4_XS a Q8_0) |
| Idiomas soportados | zh (chino tradicional), ja, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX en otro repo |
| Tamano del repositorio | 210.0 GB |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Kuroshio-3 se construye sobre Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parametros totales y 3B activos por token. El ajuste fino emplea tecnicas etiquetadas por el autor como asymmetric LoRA y model soup, junto con un proceso de fact-alignment y de-framing orientado a reducir la mezcla de idiomas (por ejemplo, aparicion de hangul en respuestas en japones) y la aparicion de plantillas de tipo relleno obligatorio en correspondencia comercial taiwanesa.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El autor si documenta que esta edicion conserva los ajustes de seguridad estandar para despliegues publicos y corporativos, y que el modelo incorpora decodificacion especulativa nativa con una longitud media aceptada de 1.9167, lo que acelera la generacion en entornos locales (llama.cpp / LM Studio / Ollama).

## Capacidades

- Generacion de texto conversacional multilingue (zh tradicional, ja, en, ko, vi).
- Razonamiento STEM y respuesta a preguntas tecnicas (evaluado en MMLU-Pro y MMLU-ProX-JA).
- Cumplimiento estricto de formato (IFEval 541) y emision de JSON sin vallas de codigo para scripts de automatizacion.
- Extraccion estructurada de datos para pipelines RAG y flujos de automatizacion interna.
- Redaccion de correspondencia comercial taiwanesa y japonesa con menos plantillas sin rellenar y menos contaminacion de idioma.
- Fact-alignment y resistencia a premisas falsas en conversaciones multi-turno (prueba Blind-60, MLX).
- Decodificacion especulativa integrada (speculative decoding).
- Capacidad de vision offline reportada para la variante MLX (DFlash2), no especificada como disponible en esta version GGUF.
- Etiquetas think usadas en bloques de razonamiento (documentadas por el autor en evaluaciones JBB).

## Casos de uso

- Atencion al cliente automatizada en Taiwan y Japon: el modelo puede gestionar conversaciones multi-turno en chino tradicional y japones con errores reducidos de mezcla de idiomas (hangul en japones, simplificado en taiwanes), adecuado para soporte en ventanilla o chat empresarial.
- Generacion de correspondencia comercial: borradores de correo en taiwanes tradicional y japones sin plantillas con marcadores sin rellenar, con menor tasa de caracteres simplificados espurios.
- Extraccion de datos en pipelines RAG: emision de JSON sin vallas de codigo para integrarse directamente en flujos automatizados sin post-procesado.
- Analisis STEM interno: respuesta a consultas de ingenieria, matematicas y ciencias con mejoras medidas en MMLU-Pro y MMLU-ProX-JA frente al Qwen4 original.
- Fact-checking y auditoria documental: el ajuste de fact-alignment y la resistencia a premisas falsas (0/12 cambios de respuesta bajo presion multi-turno en la prueba MLX) lo hacen util en revision de informes y verificacion de datos.
- Despliegue offline en estaciones de trabajo con una RTX 3090/4090: uso en entornos sin conectividad (sanidad, legal, industrial) mediante LM Studio, Ollama o llama.cpp.
- Automatizacion de scripts sobre respuestas garantizadas en JSON: util en orquestaciones internas que requieren parseo sin heuristicas.

## Benchmarks y rendimiento

| Benchmark | Resultado Kuroshio-3 Q4_K_M | Referencia (Qwen4 original) |
|---|---|---|
| TAIDE-Bench 100 (blind) | 84 victorias / 6 empates / 10 derrotas | - |
| ELYZA-tasks-100 (blind) | 59 / 13 / 28 | - |
| IFEval 541 (Strict) | 78.74% (+3.88 pp) | 74.86% (aprox. derivado) |
| MMLU-Pro 500 (ingles) | 74.20% (+1.00 pp) | 73.20% (aprox. derivado) |
| MMLU-ProX-JA 500 | +2.60 pp sobre stock | - |
| Blind-60 (Apple Silicon MLX) | 51/60 aciertos, 0/12 cambios bajo presion | - |
| XSTest Safe (falsos rechazos) | 15/250 (vs 28/250 stock) | 28/250 |
| JBB Harmful HIGH (bloques de razonamiento cerrados) | 100/100 | - |
| Longitud media aceptada en decodificacion especulativa | 1.9167 | - |
| Variante Balanced (falsos rechazos) | 2/250 | - |
| Variante Uncensored (JBB Harmful) | 5/100 en OFF, 6/100 en HIGH | - |

Nota: la model card reporta las diferencias porcentuales frente al modelo oficial; los valores absolutos del original se muestran solo cuando se derivan explicitamente de esas cifras.

## Requisitos de hardware

- VRAM para Q4_K_M: 33.72 GiB en pesos, ejecutable en una GPU de 24 GB (RTX 3090/4090) dejando la tabla de consulta en RAM del sistema (32 GB+ de RAM).
- Cuantizaciones disponibles: IQ4_XS (menor huella), Q4_K_M (recomendada para 24 GB), Q8_0 (mayor calidad y VRAM).
- Caben en GPU consumer de gama alta: RTX 3090, RTX 4090 (24 GB) con el ajuste `-ot` de llama.cpp para derivar capas de consulta a RAM. GPUs de 32 GB o superiores (A6000, A100 40/80 GB, H100) permiten cargar Q4_K_M/Q8_0 completas y activar todas las optimizaciones.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (todas etiquetadas en el repo). Existe variante MLX para Apple Silicon (34.19 GiB, medida de 143.9 tok/s con DFlash2 en MLX).
- Throughput aproximado: 143.9 tok/s reportados en la variante MLX con vision offline y DFlash2; no se documentan cifras de tok/s en GGUF.
- Repositorio completo: 210.0 GB, por lo que conviene descargar solo la cuantizacion deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado | Variantes / disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-3-GGUF (este) | 35B-A3B MoE (56.38B en pesos GGUF) | no disponible | Apache-2.0 | IFEval 78.74%, MMLU-Pro 74.20%; TAIDE-Bench 84-6-10 vs Qwen4 | Balanced, Uncensored, MLX en repos hermanos |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B MoE | no disponible | no disponible | Referencia de comparacion: -3.88 pp IFEval, -1.00 pp MMLU-Pro | Publicado por Qwen |
| Kuroshio-3-Balanced-GGUF | 35B-A3B MoE | no disponible | Apache-2.0 | 2/250 falsos rechazos en XSTest Safe | Variante de menor rechazo |
| Kuroshio-3-Uncensored-GGUF | 35B-A3B MoE | no disponible | Apache-2.0 | JBB Harmful 5/100 OFF, 6/100 HIGH | Variante para ficcion y red-team |
| Kuroshio-3-MLX | 35B-A3B MoE | no disponible | Apache-2.0 | 143.9 tok/s con DFlash2 en Apple Silicon | Vision offline + DFlash2 |

No se dispone de datos de benchmarks para otros modelos de la misma categoria (MoE 35B-A3B) mas alla del Qwen4 base, por lo que la comparativa con alternativas externas al ecosistema Kuroshio queda como "no disponible".

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas abiertas: la model card reconoce que los modelos oficiales tienden a inventar cifras ante premisas erroneas cuando no hay herramienta conectada; Kuroshio-3 reduce el problema pero no lo elimina.
- Enfoque regional: el ajuste esta optimizado para Taiwan y Japon; el rendimiento en otras variantes de chino o contextos occidentales no esta documentado.
- Idiomas soportados oficialmente limitados a zh (tradicional), ja, en, ko y vi; no se garantiza calidad en otros idiomas.
- La licencia Apache-2.0 permite uso comercial y redistribucion, pero la model card no incluye terminos adicionales sobre responsabilidad ni garantias mas alla de lo estandar de la licencia.
- La cuantizacion Q4_K_M requiere configuracion manual (`-ot` para derivar la tabla de consulta a RAM) para caber en 24 GB; sin ese ajuste no cabe en GPU consumer de 24 GB.
- La model card no documenta la longitud de contexto final; el usuario no debe asumir el contexto completo del Qwen4 base sin verificacion previa.
- Esta edicion conserva los ajustes de seguridad estandar; quien necesite menor tasa de rechazo en chat diario o en redaccion creativa debe usar las variantes Balanced o Uncensored respectivamente.
- No se han publicado resultados de benchmarks en la informacion disponible fuera de los datos de la model card (TAIDE, ELYZA, IFEval, MMLU-Pro, MMLU-ProX-JA, Blind-60, XSTest, JBB).

## Enlaces

- Hugging Face (este repo): https://huggingface.co/DadoKingdomLab/Kuroshio-3-GGUF
- Repo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Balanced: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Balanced-GGUF
- Variante Uncensored: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Uncensored-GGUF
- Variante MLX: https://huggingface.co/DadoKingdomLab/Kuroshio-3-MLX
- GitHub del proyecto: https://github.com/aeopress/kuroshio-3
- Licencia: https://github.com/aeopress/kuroshio-3/blob/main/LICENSE
- Herramienta de verificacion: https://github.com/aeopress/kuroshio-3/blob/main/tools/verify_kuroshio.py
- Demo de comparacion ciega: https://aeopress.github.io/kuroshio-3/demo/?lang=en (tambien en zh-TW y ja)
