# delirious6423/Nanbeige4.3-3B-FITQ2-5bpw

## Resumen
Nanbeige4.3-3B-FITQ2-5bpw es un checkpoint cuantizado del modelo base Nanbeige/Nanbeige4.3-3B, publicado por el usuario delirious6423 en Hugging Face. La cuantización emplea el formato FITQ 2.0 con una tasa efectiva de 4,96 bits por peso, lo que reduce los pesos del modelo a 2,98 GB en disco. Está orientado a generación de texto conversacional y se distribuye bajo licencia Apache 2.0.

El paquete incluye además dos borradores (drafter) DFlash2 para decodificación especulativa: una versión fq6 de 0,76 GB (recomendada) y una versión plain8 de 0,96 GB, lo que permite acelerar la inferencia sin necesidad de un módulo MTP integrado. El repositorio completo ocupa 4,7 GB.

La relevancia de esta ficha radica en que ofrece una alternativa compacta y desplegable en GPU de consumo (12 GB o 16 GB) con contexto ampliable hasta 124K tokens, manteniendo una calidad muy cercana al modelo original según las métricas de divergencia KL publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Nanbeige4.3-3B; no se detalla en la información disponible) |
| Parametros totales | 1.510.345.088 (según metadatos del Hub; el nombre comercial indica 3B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 124K tokens con KV cache Q8 en GPU de 16 GB; 80K en GPU de 12 GB; 49K en 9,5 GB unificada (ampliable con KV asimétrico K=q8/V=q4) |
| Tipos de cuantizacion | FITQ 2.0, 4,96 bpw efectivos; códigos fq4p5 (4,50 bpw, 59,6% de los pesos) y fq6 (6,00 bpw, 26,5%); cuantización de activaciones dinámica Block-128 A8 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, FITQ 2.0 v2, rot_in_max=128) |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna del modelo base Nanbeige4.3-3B en la documentación proporcionada. Los metadatos del Hub indican que se trata de un modelo de generación de texto con código personalizado (custom_code) y que el cuantizado mantiene compatibilidad nativa con tensor parallelism TP=1, TP=2 y TP=4.

El proceso de cuantización FITQ 2.0 incluye una fase de "healing" (fitq heal) de 60 pasos que redujo la KLD de validación de 0,1441 a 0,1190 (−17,45%). La verificación (fitq verify) pasó sobre 290 tensores y 10 archivos fuente. Se incluyen dos borradores DFlash2 externos para decodificación especulativa, pero no hay módulo MTP integrado. No se detallan datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta en dominios evaluados: agéntico, chat, código, contexto largo, multilingüe, STEM y datos estructurados.
- Decodificación especulativa mediante los borradores DFlash2 incluidos (fq6 recomendado, plain8 alternativo).
- Compatibilidad con tensor parallelism (TP=1, TP=2, TP=4).
- Soporte de contexto largo ampliable hasta 124K tokens en GPU de 16 GB.
- Capacidades multilingües: el autor incluye un dominio de evaluación "multilingual" con 19.357 tokens y Top-1 Match del 94,30%, aunque no se listan los idiomas concretos.
- No se mencionan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- Asistente conversacional en GPU de consumo: el modelo cabe en una GPU de 12 GB con 80K tokens de contexto (KV Q8), lo que permite desplegar un chatbot local con historial extenso sin infraestructura de servidor.
- Generación de código en entornos con recursos limitados: el dominio "code" obtiene un Top-1 Match del 93,66% frente al modelo original, adecuado para autocompletado y generación de fragmentos en estaciones de trabajo con RTX 4090 o similar.
- Procesamiento de documentos largos: con 124K tokens de contexto en 16 GB de VRAM, se pueden resumir o analizar contratos, informes o artículos extensos en una sola pasada.
- Despliegue en sistemas con memoria unificada (9,5 GB): el modelo y el drafter fq6 caben en un pool unificado con 49K tokens de contexto, útil para dispositivos tipo Apple Silicon o mini-PC con GPU integrada.
- Evaluación de cuantizaciones en investigación: el repositorio incluye eval_report.json con métricas KLD por dominio y verificaciones SHA-256, lo que facilita reproducir y comparar experimentos de cuantización.
- Servicio de inferencia con aceleración especulativa: integrando el drafter fq6 (0,76 GB) se reduce la latencia de decodificación en despliegues con vLLM o frameworks compatibles con DFlash2.
- Fine-tuning o ajuste posterior sobre el checkpoint cuantizado: al estar bajo Apache 2.0 y con pesos en safetensors, es posible adaptarlo en pipelines que requieran licencia permisiva.

## Benchmarks y rendimiento
Evaluación publicada por el autor con `fitq eval` (Block-128 A8, corpus disjunto de 8 dominios, 84 documentos, 97.536 tokens) frente al modelo sin cuantizar:

| Metrica | Valor |
|---|---|
| Forward KLD (media agrupada) | 0,0809 |
| Forward KLD (media macro) | 0,0829 |
| Forward KLD (p95 / p99) | 0,1918 / 1,6663 |
| Reverse KLD (media agrupada) | 0,0950 |
| Reverse KLD (p95 / p99) | 0,2175 / 1,9750 |
| Top-1 / Top-5 Token Match | 92,74% / 99,24% |
| High-Confidence Flips (p >= 0,90) | 0,54% (272 / 50.158) |
| Perplejidad (original -> cuantizado) | 5,603 -> 5,337 (−4,75%) |

Desglose por dominio (Fwd KLD media / Top-1 Match):

| Dominio | Documentos | Tokens | Fwd KLD | Top-1 Match |
|---|---:|---:|---:|---:|
| agentic | 11 | 8.420 | 0,1083 | 90,70% |
| chat | 11 | 8.018 | 0,0359 | 92,37% |
| code | 10 | 8.645 | 0,0960 | 93,66% |
| long_context | 12 | 12.066 | 0,0554 | 93,21% |
| multilingual | 10 | 19.357 | 0,0422 | 94,30% |
| raw_anchor | 10 | 15.960 | 0,1599 | 86,64% |
| stem | 10 | 19.233 | 0,0824 | 95,19% |
| structured | 10 | 5.837 | 0,0405 | 97,24% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Pesos principales: 2,98 GB en disco (4,96 bpw). Con el drafter fq6 recomendado, unos 3,74 GB; con ambos drafters, 4,70 GB.
- GPU de 9,5 GB de memoria unificada: hasta 49K tokens de contexto con KV Q8 (65K con KV asimétrico K=q8/V=q4); 57K sin drafter.
- GPU dedicada de 12 GB (12,88 GB binarios): hasta 80K tokens de contexto Q8 (105K asimétricos), con 1 agente de 64K; requiere offload de embed_tokens (0,51 GB) a RAM del sistema.
- GPU dedicada de 16 GB (17,18 GB binarios): hasta 124K tokens Q8 (128K asimétricos), con 1 o 2 agentes de 64K; también con offload de embed_tokens.
- Funciona en GPU de consumo (RTX 4090 de 24 GB o modelos de 16 GB como RTX 4080); en 12 GB el margen es ajustado y depende del offload indicado.
- Opciones de despliegue: no se especifican frameworks concretos en la información disponible; el formato safetensors y la compatibilidad con TP=1/2/4 sugieren despliegue con runners compatibles con el código custom del modelo y con DFlash2.
- Latencia y throughput: no disponibles. El uso del drafter fq6 está orientado a decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Aspecto | Nanbeige4.3-3B-FITQ2-5bpw | Nanbeige4.3-3B (original BF16) | Nanbeige4.3-3B-Dflash2 (drafter) |
|---|---|---|---|
| Parametros | 1.510.345.088 (metadatos) | 3B (según nombre) | no disponible |
| Contexto | Hasta 124K con KV Q8 en 16 GB | No disponible | No disponible (borrador auxiliar) |
| Rendimiento | Top-1 Match 92,74% frente al original | Referencia | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible |
| Disponibilidad | HF Hub (56 descargas, 1 like) | HF Hub | HF Hub |
| Tamano | 2,98 GB pesos | BF16 (tamaño no disponible) | BF16 (tamaño no disponible) |

No se dispone de datos de otros modelos de 3B comparables en la información proporcionada.

## Limitaciones y advertencias
- Alucinación: al ser una cuantización a 4,96 bpw, existe divergencia respecto al modelo original (KLD media 0,0809); los dominios "raw_anchor" (0,1599) y "agentic" (0,1083) presentan la mayor degradación.
- Sesgos: no se documentan sesgos conocidos; al no estar disponibles los idiomas soportados, se desconoce el comportamiento fuera de los dominios evaluados.
- Idiomas: el campo de idiomas figura como "no disponible"; aunque se evaluó un dominio multilingüe, no se listan los idiomas cubiertos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del código custom adjunto.
- Producción: requiere código personalizado (custom_code) y el formato FITQ 2.0 puede no ser compatible con todos los motores de inferencia estándar; la disponibilidad limitada de community feedback (56 descargas, 1 like) implica menor validación externa.
- Hardware: en GPU de 12 GB y 16 GB es necesario el offload de embed_tokens a RAM del sistema para alcanzar los contextos máximos indicados.
- El SHA-256 de los pesos aparece vacío en la model card, lo que impide verificar íntegramente los pesos principales con el manifiesto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/delirious6423/Nanbeige4.3-3B-FITQ2-5bpw
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Borrador upstream DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
