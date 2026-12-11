# Hoedhud/GNNM_bumblecore_300m

## Resumen
GNNM-BumbleCore-300M es un modelo de lenguaje de tipo decoder-only desarrollado por Hoedhud dentro del ecosistema GajahMada AI, un proyecto de "IA soberana" y computacion distribuida de origen indonesio. Se presenta como un transformer nativo implementado desde cero, no como un modelo compatible con la libreria estandar `transformers` de Hugging Face, sino con la implementacion propia `gajahmada-gnnm`. Su tamano es contenido: 303,35 millones de parametros entrenables segun la model card, con 336.118.784 parametros reales en los pesos safetensors publicados.

El modelo resuelve el problema de disponer de un modelo base ligero y multilingue centrado en lenguas de Indonesia (indonesio, malayo, javanes, sundanés) junto con ingles, pensado para integrarse en una arquitectura de control propia con enrutado de modelos, memoria persistente, RAG hibrido y validacion de fuentes. Su relevancia actual es mas experimental y de ecosistema que de rendimiento puro: se publica como un checkpoint de preentrenamiento parcial, con solo el 7,77% del presupuesto de tokens objetivo consumido y sin benchmarks de produccion.

Arquitectonicamente es un transformer decoder-only de 24 capas, dimension oculta de 1.024, atencion con Grouped-Query Attention (16 cabezas de consulta y 4 de clave-valor), RMSNorm pre-norm, RoPE, SwiGLU y un vocabulario de 32.000 tokens BPE. La longitud de contexto es de 2.048 tokens, una ventana corta para los estandares de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (GNNM nativo) |
| Parametros totales | 303.350.784 entrenables (336.118.784 en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id), ingles (en), malayo (ms), javanes (jv), sundanés (su) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y PyTorch nativo (`model.pt`) |

Otros datos tecnicos: 24 capas, dimension oculta 1.024, dimension feed-forward 2.816, 16 cabezas de consulta y 4 de clave-valor, vocabulario de 32.000 tokens (`gnnm-bpe-v1`, BPE byte-level sin perdida), normalizacion RMSNorm pre-norm, RoPE y SwiGLU. Tamano del repositorio: 820,6 GB (cifra anomala para un modelo de este tamano, probablemente por artefactos adicionales del ecosistema).

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 24 bloques con pre-norm RMSNorm, atencion con Grouped-Query Attention (ratio 4:1 entre cabezas de consulta y de clave-valor), codificacion posicional rotatoria (RoPE) y capa feed-forward SwiGLU de dimension 2.816. Usa un tokenizador BPE byte-level propio de 32.000 entradas. No es compatible con `AutoModel` de `transformers`; requiere la implementacion nativa `gajahmada-gnnm` y su tokenizador y configuracion correspondientes.

El entrenamiento se encuentra en fase de preentrenamiento y esta incompleto: la model card declara un estado `TRAINED_WITH_PROVENANCE`, paso global 7.710 (2.114 pasos en la ultima sesion), 254.607.360 tokens procesados sobre un presupuesto objetivo de 3.276.800.000 (7,77%), y una perdida de validacion de 4,17239. No se documentan datos sobre composicion del dataset, uso de RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal. La model card menciona componentes de ecosistema (GUNE, GDPACS, Unified Survival Core, red cerebral 3D) que no forman parte de los pesos del modelo.

## Capacidades
- Generacion de texto autoregresiva basica (next-token prediction).
- Cobertura multilingue limitada a indonesio, ingles, malayo, javanes y sundanés.
- Capacidad de razonamiento y codigo: no documentada ni evaluada.
- Soporte de tool calling / function calling: no disponible en el modelo; el ecosistema GajahMada lo aporta a nivel de plataforma (enrutado, RAG, AWI).
- Soporte de agentes y razonamiento multi-paso: no integrado en los pesos; depende de la capa de control externa.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Integracion prevista con servicios externos del ecosistema: busqueda web y validacion de fuentes (AWI), RAG hibrido (SQLite/BM25/FAISS opcional) y memoria persistente de cinco niveles, todos fuera del modelo.

## Casos de uso
- Prototipado de asistentes en indonesio y lenguas regionales: el modelo puede generar texto en id, ms, jv y su para experimentar con interfaces conversacionales locales, aunque su calidad sera limitada por el preentrenamiento parcial.
- Investigacion sobre arquitecturas nativas: util para estudiar implementaciones decoder-only desde cero con GQA, RoPE y SwiGLU en un tamano manejable (300M) y comparar con alternativas estandar.
- Base para fine-tuning ligero: con 303M parametros y licencia Apache-2.0, sirve como punto de partida para ajuste supervisado en tareas concretas de dominio indonesio.
- Educacion y divulgacion: su implementacion propia y su model card detallada permiten usarlo como ejemplo didactico de pipeline completo (tokenizador, configuracion, inferencia nativa).
- Integracion en el ecosistema GajahMada: nodo de inferencia dentro de la arquitectura de control con enrutado, RAG y memoria, para experimentar con IA distribuida y "soberana".
- Generacion de texto de bajo coste en entornos con recursos limitados: al ser un modelo de 300M, puede ejecutarse en CPU o GPU modestas para tareas de completado simple, siempre que se acepte su calidad actual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "No production benchmark results attached yet" y solo reporta perdida de validacion de 4,17239 en el paso 7.710.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp16, aproximadamente 0,6-0,7 GB solo para pesos (336M parametros); en fp32, alrededor de 1,3 GB. El overhead de activaciones y cache KV es reducido por el contexto de 2.048 tokens.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para entrenamiento o fine-tuning, una RTX 4090 o A100 acelera el proceso, aunque no es necesario para inferencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa, ya que requiere la implementacion `gajahmada-gnnm` y su tokenizador propio. El despliegue se realiza mediante el servidor de inferencia BumbleCore del ecosistema GajahMada o la implementacion nativa en PyTorch.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad | Estado |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303M (336M en safetensors) | 2.048 | Apache-2.0 | Solo `gajahmada-gnnm` | Preentrenamiento parcial (7,77%) |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | `transformers`, GGUF, vLLM | Entrenado y evaluado |
| SmolLM2-360M | 362M | 8.192 | Apache-2.0 | `transformers`, GGUF, vLLM | Entrenado y evaluado |
| Gemma-2-2B | 2.600M | 8.192 | Gemma license | `transformers`, GGUF | Entrenado y evaluado |

La comparacion es desfavorable en madurez: los modelos alternativos estan completamente entrenados, tienen contextos mayores y soporte amplio de herramientas. BumbleCore-300M se distingue por su enfoque en lenguas de Indonesia y su integracion en un ecosistema propio, no por rendimiento medido.

## Limitaciones y advertencias
- Entrenamiento incompleto: solo se ha procesado el 7,77% del presupuesto de tokens (254,6M de 3.276,8M) y la perdida de validacion es alta (4,17), lo que anticipa generaciones de baja calidad y coherencia limitada.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas multilingues.
- Contexto corto: 2.048 tokens limita conversaciones largas, RAG con muchos documentos y razonamiento multi-paso.
- Compatibilidad restringida: no funciona con el ecosistema estandar de Hugging Face (`transformers`, vLLM, llama.cpp, Ollama), lo que dificulta su adopcion y despliegue.
- Riesgo de alucinacion elevado por el preentrenamiento parcial y la ausencia de alineacion (RLHF/DPO no documentados).
- Sesgos desconocidos: no se documenta la composicion del dataset ni sesgos de genero, etnicos o culturales.
- Cobertura limitada a cinco idiomas; el rendimiento fuera de ellos sera marginal.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental y la falta de evaluacion desaconsejan su uso en produccion sin validacion previa.
- El tamano del repositorio (820,6 GB) es desproporcionado para el modelo y puede indicar artefactos adicionales o problemas de empaquetado.

## Enlaces
- Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- GajahMada Control Plane: https://gajahmada.vercel.app
