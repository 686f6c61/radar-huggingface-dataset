# 1bit-MONSTER/granite-4.1-3b-GGUF

## Resumen

`1bit-MONSTER/granite-4.1-3b-GGUF` es un re-host del archivo GGUF Q4_K_M publicado originalmente por el equipo de IBM Granite en el repositorio `ibm-granite/granite-4.1-3b-GGUF`, en la revision `ab4701481089b58a082ef63cc1cee738887293ff`. El autor del reposititorio, `1bit-MONSTER`, no ha cuantizado ni convertido los pesos: redistribuye los bytes originales junto con mediciones de rendimiento propias del motor de inferencia 1bit.

El modelo subyacente es `ibm-granite/granite-4.1-3b`, un modelo de lenguaje conversacional de aproximadamente 3.400 millones de parametros (3.402.836.480 segun los metadatos del Hub), distribuido bajo licencia Apache 2.0. Este repositorio concreto sirve como paquete de cuantizacion de 4 bits optimizado para ejecucion local en hardware de gama media, incluyendo GPU integrada de Strix Halo.

Su relevancia practica es acotada pero especifica: proporciona un punto de entrada medido y reproducible para ejecutar el modelo de 3B de Granite en entornos de memoria limitada, con cifras de rendimiento documentadas (2688 tok/s en prefill y 74,5 tok/s en generacion sobre Ryzen AI MAX+ 395 con backend Vulkan). La model card advierte explicitamente que la cuantizacion Q4_K_M no alcanza el umbral de calidad interno del autor (95 % de coincidencia top-1), situandose en 82,9 % de coincidencia top-1 y una divergencia KL media de 0,1879 frente al bf16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no detallada en la informacion proporcionada; modelo base de la familia IBM Granite formateado en GGUF) |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo incluido en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`granite-4.1-3b-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se trata de un transformer de la familia IBM Granite con aproximadamente 3,4 mil millones de parametros, tal como reflejan los metadatos del Hub y la nomenclatura del identificador `ibm-granite/granite-4.1-3b`. El repositorio consultado no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

En lo que respecta a este repositorio en concreto, no hay proceso de entrenamiento ni de cuantizacion por parte del autor: se re-publican los bytes originales del GGUF de IBM en la revision `ab4701481089b58a082ef63cc1cee738887293ff`. El autor si aporta una evaluacion cuantitativa de la cuantizacion: frente al `granite-4.1-3b-bf16.gguf` de referencia (sha256 `e5fc3d677f42a9cb…`), el archivo Q4_K_M obtiene un 82,9 % de coincidencia top-1 y una KLD media de 0,1879, medidos con `llama-perplexity --kl-divergence` sobre 8 muestras de 512 tokens de wikitext-2 en CPU, con fecha 2026-12-16.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el pipeline asociado en el Hub indican uso orientado a dialogo, aunque el pipeline exacto figura como no disponible.
- Compatibilidad con endpoints: el repositorio esta marcado como `endpoints_compatible`, lo que indica que puede servirse a traves de infraestructura de inferencia compatible con el Hub.
- Ejecucion local en GGUF: soportado por llama.cpp y derivados, con integracion documentada en el motor 1bit (`1bit serve --device hrx`).
- Razonamiento, codigo, matematicas, vision, tool calling y capacidades de agente: no disponibles en la informacion proporcionada. La model card no documenta ninguna de estas capacidades.
- Multilingue: no disponible; no se especifica cobertura de idiomas.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.

## Casos de uso

- Ejecucion local en equipos con GPU integrada: el GGUF Q4_K_M de ~2,1 GB de repositorio permite cargar el modelo de 3,4 B en memoria unificada de plataformas como Ryzen AI MAX+ 395 (Radeon 8060S + XDNA 2 NPU), donde el autor reporta 74,5 tok/s de generacion.
- Prototipado de aplicaciones conversacionales en un portatil o mini PC: el tamano del archivo y su formato GGUF lo hacen adecuado para pruebas de integracion de chat antes de escalar a despliegues mayores con el modelo bf16.
- Inferencia de baja latencia en CPU/GPU hibrida: con 2688 tok/s de prefill medidos en Vulkan sobre Strix Halo, es viable en aplicaciones interactivas con prompts cortos y respuestas moderadas.
- Despliegue mediante endpoints compatibles con el Hub: la etiqueta `endpoints_compatible` facilita montar el modelo detras de APIs estandar de inferencia sin reempaquetado.
- Benchmarking comparativo de cuantizaciones: el repositorio documenta explicitamente metricas de calidad (82,9 % top-1, KLD 0,1879) que permiten a un equipo decidir si Q4_K_M es suficiente o debe subir a Q8_0.
- Reproducibilidad de evaluaciones: al fijar la revision exacta (`ab470148…`) y el sha256 de referencia, sirve como artefacto trazable en pipelines de evaluacion comparativa de cuantizaciones.
- No se recomienda para casos de uso que requieran calidad maxima, tool calling, agentes o cobertura multilingue verificada: la propia model card desaconseja esta cuantizacion para usos de calidad y remite a Q8_0 o superior.

## Benchmarks y rendimiento

La model card publica un unico conjunto de metricas, orientadas a la cuantizacion y al motor de inferencia, no a tareas de lenguaje estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 | 82,9 % | Q4_K_M frente a bf16 de referencia |
| KLD media | 0,1879 | `llama-perplexity --kl-divergence`, wikitext-2 (8 x 512), CPU, 2026-12-16 |
| Umbral de calidad del autor | 95 % | No alcanzado por esta cuantizacion |
| pp512 | 2688 tok/s | Strix Halo, backend Vulkan, medicion de 2026-09 |
| tg128 | 74,5 tok/s | Strix Halo, backend Vulkan, medicion de 2026-09 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras de rendimiento del backend Vulkan corresponden a un backend que el autor indica que ya ha sido retirado del motor 1bit; las mediciones en la ruta HRX estan pendientes de repetir.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,0-2,3 GB para el archivo Q4_K_M de 3,4 B (el repositorio completo ocupa 2,1 GB); con overhead de contexto KV la cifra real dependera de la longitud de contexto configurada, que no se especifica.
- GPU recomendadas: el autor documenta el caso Ryzen AI MAX+ 395 (Radeon 8060S GPU + XDNA 2 NPU) en Linux, que actua como GPU de gama media-alta con memoria unificada. No se indican recomendaciones para A100, H100 ni RTX 4090, aunque por tamano el modelo cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM.
- Consumer GPU: si, cabe en GPU de escritorio y portatil de gama media desde 4 GB de VRAM, siempre que la longitud de contexto no sea excesiva.
- Opciones de despliegue: llama.cpp (formato GGUF), motor 1bit (`1bit serve -m granite-4.1-3b-Q4_K_M.gguf --device hrx`), y cualquier runtime compatible con GGUF. La model card no menciona vLLM, TGI ni Ollama de forma explicita.
- Latencia y throughput: 2688 tok/s de prefill (pp512) y 74,5 tok/s de generacion (tg128) en Strix Halo con backend Vulkan (medicion de 2026-09). No hay mediciones actualizadas en la ruta HRX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-3b-GGUF Q4_K_M (este repo) | ~3,4 B | no disponible | 82,9 % top-1 / KLD 0,1879 frente a bf16; 74,5 tok/s en Strix Halo | Apache 2.0 | Hugging Face, 392 descargas |
| ibm-granite/granite-4.1-3b-GGUF (origen, Q4_K_M) | ~3,4 B | no disponible | Referencia del benchmark anterior | Apache 2.0 | Hugging Face (repositorio oficial) |
| ibm-granite/granite-4.1-3b (bf16) | ~3,4 B | no disponible | Referencia bf16 para la comparacion | Apache 2.0 | Hugging Face |
| Alternativas GGUF Q4_K_M de ~3 B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los dos primeros renglones son el mismo archivo en repositorios distintos; se incluyen para distinguir el re-host del origen. No se proporcionan datos comparativos de modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 82,9 % de coincidencia top-1 frente al minimo interno de 95 %; la propia model card recomienda usar Q8_0 o una cuantizacion mayor para produccion.
- Ausencia de especificaciones clave: no se ha documentado la arquitectura interna, la longitud de contexto, los idiomas soportados ni los tipos de cuantizacion alternativos en este repositorio.
- Rendimiento documentado en un backend retirado: las cifras (2688 / 74,5 tok/s) se midieron con el backend Vulkan del motor 1bit, que el autor declara eliminado; las mediciones en la ruta HRX estan pendientes, por lo que las cifras actuales no son representativas del despliegue actual.
- Riesgo de alucinacion: no se documenta una evaluacion de robustez; como cualquier modelo de 3,4 B de la familia, no hay garantia de exactitud en dominios especificos ni cobertura factual verificada.
- Licencia: Apache 2.0, permisiva para uso comercial; las condiciones concretas hereda los terminos del modelo base `ibm-granite/granite-4.1-3b` y de IBM para la familia Granite, que el re-host no reproduce.
- Trazabilidad del re-host: aunque el autor fija la revision y el sha256 parcial de referencia, se trata de un espejo comunitario con 0 likes y 392 descargas; para uso en produccion debe validarse la integridad frente al repositorio oficial `ibm-granite/granite-4.1-3b-GGUF`.
- Compatibilidad: el paquete esta orientado a GGUF/llama.cpp y al motor 1bit; no se documenta su uso con vLLM o TGI, por lo que no es un artefacto adecuado para despliegues de servidor de alto rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/granite-4.1-3b-GGUF
- Repositorio origen de la cuantizacion: https://huggingface.co/ibm-granite/granite-4.1-3b-GGUF
- Modelo base: ibm-granite/granite-4.1-3b (repositorio en Hugging Face, referenciado en los metadatos)
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas de laboratorio semanales (Hugging Face Spaces): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Codigo del motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
