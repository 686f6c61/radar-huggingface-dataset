# Derpyhue/Qwen3.8-27B-exl3-2.80bpw-SC

## Resumen

Qwen3.8-27B-exl3-2.80bpw-SC es una cuantizacion EXL3 (formato de ExLlamaV3) del modelo Qwen/Qwen3.8-27B, un modelo nativo vision-language de 27.000 millones de parametros construido sobre la arquitectura Qwen3.5. La cuantizacion la publica el usuario Derpyhue y reduce el peso en disco a aproximadamente 12,57 GB manteniendo una tasa media de 2,80 bits por peso (bpw), lo que permite ejecutar un modelo de 27B en GPUs de consumo con VRAM limitada.

La innovacion principal de esta ficha no esta en el modelo base, sino en el metodo de cuantizacion: la asignacion de bits es por tensor mediante optimizacion por atribucion de ruido (sc_optimize), de modo que las capas sensibles reciben mas bits y las tolerantes menos, en lugar de un reparto plano. El modelo base conserva su arquitectura hibrida de 64 capas (Gated DeltaNet + Gated Attention), contexto nativo de 262K tokens extensible a 1M, comprension de imagen y video, y entrenamiento con prediccion de multiples tokens (MTP).

Es relevante ahora porque demuestra que un modelo multimodal de 27B puede caber en tarjetas de 16-24 GB con perdida de calidad medida y documentada (KLD medio de 0,0256 frente al BF16 original), algo que hasta hace poco requeria hardware de datacenter o cuantizaciones de menor calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 64 capas (Gated DeltaNet + Gated Attention) con torre de vision; modelo base Qwen3.5 |
| Parametros totales | 6.270.653.824 (segun safetensors del repo cuantizado); el modelo base se denomina 27B |
| Parametros activos | no disponible |
| Longitud de contexto | 262K nativo, extensible a 1M (segun model card del base) |
| Tipos de cuantizacion | EXL3 a 2,80 bpw media (2,7997 logrado); LM head a 4,0 bpw; capas MTP a 4,0 bpw; torre de vision a 6,0 bpw; codebook mul1 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato de conversion exllamav3 version 1.5.4) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida de 64 capas que combina Gated DeltaNet (atencion lineal con estado recurrente) y Gated Attention (atencion completa clasica), lo que reduce el coste computacional en contextos largos frente a un transformer denso convencional. Incluye una torre de vision para comprension de imagen y video, y se entreno con prediccion de multiples tokens (MTP), una tecnica que permite decodificacion especulativa nativa y mejora el throughput de generacion.

La cuantizacion EXL3 aplicada aqui no reentrena el modelo: optimiza la asignacion de bits por tensor mediante atribucion de ruido. La calibracion uso 250 filas por 2048 columnas con una mezcla de corpus por defecto, y se aplico tensor tying en los pares k_proj+v_proj y gate_proj+up_proj. El resultado es una divergencia KL media de 0,025571, mediana de 0,001298 y p90 de 0,074292 respecto al BF16 original, con perplejidad de 1,3690. La variante SH (scaled-Hessian) del mismo tamano reduce ligeramente la perdida (KLD medio 0,025098).

## Capacidades

- Generacion de texto y razonamiento con control flexible del modo de pensamiento (thinking mode configurable).
- Comprension de imagen y video gracias a la torre de vision cuantizada a 6,0 bpw.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3.5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Decodificacion especulativa nativa mediante capas MTP conservadas a 4,0 bpw.
- Contexto largo de 262K tokens (extensible a 1M) para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: el contexto de 262K tokens permite procesar informes, contratos o papers con figuras en una sola pasada, y la torre de vision a 6,0 bpw preserva la calidad de lectura de graficos y tablas.
- Asistencia sobre capturas y diagramas tecnicos: el modelo puede describir, transcribir y razonar sobre imagenes de arquitectura de software o diagramas de red, util en soporte tecnico interno.
- Procesamiento de video para resumenes: la comprension de video del base permite generar resumenes de reuniones o clips de vigilancia, aunque el coste de VRAM crece con el numero de frames.
- Despliegue en estacion de trabajo con GPU de consumo: con 12,57 GB en disco, cabe en una RTX 4090 (24 GB) o en una RTX 4080 (16 GB) con margen para cache KV, lo que habilita prototipado local sin cloud.
- Generacion de codigo en pipelines de desarrollo: el modelo base soporta tareas de programacion; integrado via tabbyAPI como endpoint compatible con OpenAI, puede servir autocompletado o revision de codigo en un IDE.
- Razonamiento con modo thinking controlado: para tareas de analisis que requieren cadenas de razonamiento largas, se puede activar el modo de pensamiento y desactivarlo en consultas simples para reducir latencia.
- Investigacion en cuantizacion: la serie SC con metricas KLD publicadas por variante sirve como banco de pruebas para estudiar el impacto de la asignacion de bits por tensor en modelos multimodales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Lo que si aporta son metricas de fidelidad de la cuantizacion frente al BF16 original:

| Metrica | Valor (2.80 bpw SC) |
|---|---|
| Tamano en disco | 12,57 GB |
| KLD medio | 0,025571 |
| KLD mediano | 0,001298 |
| KLD p90 | 0,074292 |
| Perplejidad | 1,3690 |
| KLD estimado por sc_optimize | 0,0481 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 12,57 GB; con cache KV para contexto largo se recomienda al menos 16 GB, y 24 GB para contextos de decenas de miles de tokens.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 / 4070 Ti Super (16 GB) para contextos moderados; A100 o H100 para contextos cercanos a 262K o servicio concurrente.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas, con margen limitado para cache KV en contextos largos.
- Opciones de despliegue: ExLlamaV3 es obligatorio; la via recomendada es tabbyAPI (servidor compatible con API de OpenAI). No es compatible con llama.cpp, Ollama ni vLLM, que no soportan el formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-exl3-2.80bpw-SC | 27B (6,27B en safetensors) | 262K (1M extensible) | EXL3 2,80 bpw | apache-2.0 | Hugging Face, 35 descargas |
| Qwen3.8-27B-exl3-2.65bpw-SC | 27B | 262K | EXL3 2,65 bpw, 12,11 GB, KLD 0,0329 | apache-2.0 | Hugging Face |
| Qwen3.8-27B-exl3-2.80bpw-SC-SH | 27B | 262K | EXL3 2,80 bpw con scaled-Hessian, KLD 0,0251 | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (BF16) | 27B | 262K | Sin cuantizar | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision respecto al BF16: KLD medio de 0,0256 y p90 de 0,0743, lo que puede degradar tareas sensibles como matematicas de precision o generacion de codigo complejo.
- El autor advierte explicitamente de que la tasa de bits elegida es un compromiso tamano/calidad y que cada caso de uso puede tolerar mas o menos perdida.
- Requiere ExLlamaV3 y tabbyAPI; no funciona con los runners mas comunes (llama.cpp, Ollama, vLLM), lo que limita su portabilidad.
- Solo 35 descargas y 0 likes: es una cuantizacion de la comunidad, sin validacion externa ni mantenimiento garantizado.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen3.8-27B antes de desplegar en produccion.
- La torre de vision a 6,0 bpw puede degradar la lectura de texto pequeno en imagenes; conviene validar con muestras propias.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Derpyhue/Qwen3.8-27B-exl3-2.80bpw-SC
- Variante SH: https://huggingface.co/Derpyhue/Qwen3.8-27B-exl3-2.80bpw-SC-SH
- Variante 2.65 bpw: https://huggingface.co/Derpyhue/Qwen3.8-27B-exl3-2.65bpw-SC
- Variante 2.70 bpw: https://huggingface.co/Derpyhue/Qwen3.8-27B-exl3-2.70bpw-SC
- Variante 2.75 bpw: https://huggingface.co/Derpyhue/Qwen3.8-27B-exl3-2.75bpw-SC
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- ExLlamaV3: https://github.com/turboderp/exllamav3
- tabbyAPI: https://github.com/theroyallab/tabbyAPI
