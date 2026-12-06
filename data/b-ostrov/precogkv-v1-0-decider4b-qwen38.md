# B-ostrov/PreCogKV-v1.0-Decider4B-Qwen38

## Resumen

PreCogKV-v1.0-Decider4B-Qwen38 es un adaptador de safetensors de 1,72 GB desarrollado por el usuario B-ostrov que conecta un modelo emisor no causal de 4B parámetros (perplexity-ai/pplx-decider-flash-v1.2) directamente con la caché KV cuantizada y el indexador disperso de Qwen/Qwen3.8-Flash-Next en llama.cpp. No es un modelo generativo autónomo, sino una infraestructura de comunicación latente entre modelos: inyecta representaciones internas del emisor en la caché KV del receptor sin pasar por texto intermedio.

La técnica, denominada PreCogKV 1.0 (Precognitive KV-Cache Injection & Latent Prefill Teleportation), se inspira en los trabajos Swarm Telepathy (arXiv:2610.15095) y Cache-to-Cache / C2C (arXiv:2510.03215). El adaptador incluye un proyector de guiado de 130,8M parámetros que añade 16 slots virtuales de KV e indexador al receptor, un tronco causal de 8 capas que traduce los estados ocultos del Decider a las 12 capas QSA del Main, y cabezas de refinamiento de clave y valor bidireccionales.

El resultado práctico es una reducción del coste computacional del modelo receptor: según los benchmarks del autor, el adaptador logra un 1,53× de aceleración de cómputo (2,58× en escenarios MCP en vivo), un 2,42× menos de uso de GPU y un 11,7× menos de tokens de razonamiento, con un 94,4% de acierto en una batería de 250 tareas. El repo no redistribuye pesos base: el usuario debe extraer los embeddings del GGUF de Qwen3.8 localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de inyección KV latente sobre Qwen3.8-Flash-Next; tronco causal de 8 capas + cabezas de refinamiento K/V; proyector TokenKVBase + OverrideHead |
| Parametros totales | 130,8M (proyector) + tronco de 8 capas y cabezas de refinamiento (tamaño total del repo: 1,72 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en safetensors; modelo base receptor en Q4_K_XL con caché KV q8_0 |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador); GGUF para el modelo base receptor |

## Arquitectura y entrenamiento

PreCogKV 1.0 no es un transformer monolítico sino un conjunto de módulos de adaptación. El componente principal es un proyector de guiado (Steering Projector 1.0, 523 MB, 130,8M parámetros) compuesto por TokenKVBase y OverrideHead, que añade K=16 slots virtuales de KV e indexador al receptor sin tocar texto ni estado GDN (26,9 ms en MPS). Le sigue un tronco causal de 8 capas (Mapper Trunk 1.0, 801 MB) que traduce los estados ocultos del Decider de 4B a las 12 capas QSA del Main y al indexador disperso. Dos cabezas residuales bidireccionales (Key Residual Head y Value Residual Head, 137 MB cada una) refinan claves y valores condicionadas por 8 capas del Decider y los embeddings de tokens del Main. Un fichero de constantes (118 MB) aporta estadísticas de normalización y priors GDN para 36 capas.

El entrenamiento se orienta a la alineación de representaciones latentes entre dos modelos de arquitecturas distintas, no a la generación de texto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La innovación técnica clave es la inyección directa en la caché KV cuantizada del receptor en llama.cpp, con extracción local de embeddings desde el GGUF de Qwen3.8 (unos 2 segundos) para no redistribuir pesos base. El sistema soporta despliegue en nodo único y en clúster con RDMA.

## Capacidades

- Inyección de caché KV latente: transfiere representaciones internas del Decider de 4B al receptor Qwen3.8 sin texto intermedio, actuando como prefill telepático.
- Tool calling y function calling: el benchmark reporta 12/12 herramientas nuevas zero-shot y 12/12 contrafactuales.
- Enrutamiento estructurado: 118/118 dominios estructurados no vistos y 360/361 casos JSON correctos.
- Puerta de formato (Format Gate): clasifica 118/118 entradas estructuradas como MAP y 40/40 prosa como BYPASS, con 0% de falsos mapeos.
- Razonamiento multi-paso en escenarios MCP: 7/7 escenarios con 43 herramientas, con 11,7× menos tokens de razonamiento.
- Comunicación entre modelos en clúster: soporte de RDMA y modo clúster para despliegues distribuidos.
- Capacidades multilingües limitadas a inglés y ruso según la model card.
- Modo de razonamiento configurable mediante el parámetro respect_reasoning.

## Casos de uso

- Enrutamiento de herramientas en agentes: el adaptador decide qué herramienta invocar inyectando la intención del Decider en la caché del Main, lo que elimina la necesidad de que el modelo grande procese el prompt completo y reduce el coste de GPU en un 2,42×.
- Aceleración de pipelines MCP: en escenarios con decenas de herramientas, PreCogKV logra 3,18× menos GPU en el Main (10,2 s frente a 32,6 s) y 1,71× más velocidad total, adecuado para orquestadores de agentes con muchas llamadas a herramientas.
- Prefill de contexto largo en producción: la inyección de slots KV virtuales permite saltarse el prefill textual de contexto, reduciendo la latencia de arranque en aplicaciones de atención al cliente con conversaciones multi-turno.
- Clasificación y formateo de salida: la Format Gate distingue entre entradas estructuradas y prosa con 100% de acierto en 16 dominios OOD, útil para enrutar peticiones a pipelines distintos sin coste adicional.
- Despliegue en clúster con RDMA: el runtime soporta modo clúster, lo que permite distribuir el Decider y el Main en nodos separados y comunicar cachés KV por red de baja latencia, adecuado para infraestructuras de inferencia distribuidas.
- Reducción de tokens de razonamiento: con 11,7× menos tokens de razonamiento en tareas MCP, el adaptador es adecuado para entornos donde el coste por token de pensamiento es alto, como agentes autónomos con presupuesto limitado.
- Integración en llama.cpp existente: al funcionar como parche sobre llama.cpp con proxy compatible con OpenAI, se puede adoptar sin reescribir la capa de inferencia, útil para equipos que ya operan GGUF en producción.

## Benchmarks y rendimiento

| Suite | Puntuación | Resultado clave |
|---|---|---|
| Steering Projector 1.0 (7 categorías OOD) | 342/343 (99,7%) | 12/12 herramientas nuevas zero-shot, 12/12 contrafactuales, 20/20 no_tool_cf, 26,9 ms en MPS |
| Structured Mapper 1.0 (12 dominios EN+RU + JSON) | 478/479 (99,8%) | 118/118 (100%) en 12 dominios estructurados no vistos, 360/361 JSON |
| Format Gate 1.0 (16 dominios OOD) | 158/158 (100%) | 118/118 estructurado → MAP, 40/40 prosa → BYPASS, 0% falsos mapeos |
| Heavy MCP Battle (7 escenarios, 43 herramientas) | 7/7 (100%) | 3,18× menos GPU en Main (10,2 s vs 32,6 s), 11,7× menos tokens think, 1,71× más rápido total |
| 250-Task Live Benchmark (8 pistas, 750 ejecuciones RDMA) | 229/250 (94,4%) | 1,53× speedup de cómputo (2,58× en MCP en vivo), 2,42× menos GPU, 327.778 tokens omitidos, 0 hijacks |
| Transport v2 Micro-Check (contexto persistente + fp16) | 7/7 fix (4/4 map) | ctx_init 10× más rápido (2,3–7,9 ms), 0 ficheros en disco en el proyector, inserción KV 2,12× más rápida (70,8 ms) |

## Requisitos de hardware

- VRAM para el adaptador: 1,72 GB en safetensors, más el modelo base Qwen3.8-Flash-Next en Q4_K_XL con caché KV q8_0, cuyo peso no se redistribuye y debe obtenerse por separado.
- GPU recomendadas: el autor reporta ejecuciones en MPS (Apple Silicon) con 26,9 ms para el proyector; para el modelo base cuantizado se requiere una GPU con suficiente VRAM para Q4_K_XL, aunque la información disponible no especifica el mínimo exacto.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño del modelo base cuantizado y la caché KV determinan el requisito real.
- Opciones de despliegue: llama.cpp con el parche precog-kv-llama (v1.0.0), proxy compatible con OpenAI, modo single y modo cluster con RDMA.
- Latencia y throughput: proyector a 26,9 ms en MPS; ctx_init de 2,3–7,9 ms; inserción KV de 70,8 ms; speedup de cómputo de 1,53× y 2,58× en MCP en vivo según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PreCogKV-v1.0-Decider4B-Qwen38 | 130,8M (proyector) + tronco | No disponible | Inyección KV latente entre modelos | Apache 2.0 | Hugging Face (adaptador) |
| Cache-to-Cache (C2C) | No disponible | No disponible | Comunicación latente cache-to-cache | No disponible | Paper arXiv:2510.03215 |
| Swarm Telepathy | No disponible | No disponible | Comunicación latente en enjambre | No disponible | Paper arXiv:2610.15095 |

No se dispone de datos de benchmarks comparativos directos con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo generativo autónomo: requiere el modelo base Qwen3.8-Flash-Next y el emisor pplx-decider-flash-v1.2 para funcionar.
- Los pesos base no se redistribuyen: el usuario debe extraer los embeddings del GGUF de Qwen3.8 localmente, lo que añade un paso de configuración.
- Idiomas limitados a inglés y ruso según la model card, sin soporte declarado de castellano.
- La longitud de contexto no está especificada en la información disponible.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.
- El repo tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-Flash-Next puede tener sus propias restricciones que deben verificarse por separado.
- El despliegue en clúster requiere RDMA y una configuración de red específica, lo que limita su adopción en infraestructuras convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/B-ostrov/PreCogKV-v1.0-Decider4B-Qwen38
- GitHub runtime: https://github.com/b-ostrov/precog-kv-llama
- Paper Swarm Telepathy: https://arxiv.org/abs/2610.15095
- Paper Cache-to-Cache (C2C): https://arxiv.org/abs/2510.03215
- Modelo base Decider: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Modelo base Main: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
