# ayunabe/ZUIHO_3D_ZeroAttn

## Resumen

ZUIHO-3D (`ZUIHO_3D_ZeroAttn`) es un modelo de lenguaje experimental en japones desarrollado por el usuario ayunabe, distribuido bajo licencia AGPL-3.0. Su propuesta principal es radical: elimina por completo el mecanismo de self-attention y la KV cache, sustituyendolos por una arquitectura que el autor denomina "3D Hyperbolic Ground-Plane", compuesta por un SSM causal hiperbolico multiescala en el eje temporal, un plano bidimensional de disco hiperbolico de Poincare y cuatro estratos verticales apilados. El modelo se serializa en un contenedor binario propio con extension `.zuipo` de 691,88 MB, sin uso de pickle y verificado por SHA-256.

El modelo parte de `ZUIHO-0.5B-base-1.2B` y se ha alineado durante solo 450 pasos sobre una unica GTX 1080 con 128K tokens cacheados de Wikipedia, lo que lo situa en una fase alfa muy temprana. Incorpora ademas un sistema de retrieval parametrico (3D-RAG) integrado en las capas 6, 12 y 18, con una rejilla de 1.024 x 1.024 posiciones y tres estratos verticales, sin base de datos externa.

Es relevante como pieza de investigacion por su intento de conseguir estado recurrente constante (0,82 MB independientemente de la longitud de contexto) y por explorar alternativas geometricas al transformer clasico. No obstante, sus resultados actuales de benchmarks son muy limitados y el propio autor los presenta como telemetria de una version alfa, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-free: SSM causal hiperbolico multiescala (eje X) + disco hiperbolico de Poincare 2D (eje Y) + 4 estratos verticales Z; 24 capas totales, 0 capas de self-attention |
| Parametros totales | no disponible (el nombre del modelo base sugiere ~0,5B, sin confirmacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (estado recurrente constante de 0,82 MB a T=64 y T=512) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en Super-Cells `16-in-1 int64 GaussBell + SH4`) |
| Idiomas soportados | japones (ja) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.zuipo` (contenedor binario propio, zero-pickle, SHA-256 verificado); compatible con `transformers` via `trust_remote_code` |

## Arquitectura y entrenamiento

La arquitectura sustituye la atencion por tres ejes acoplados. En el eje X (tiempo 1D) emplea un SSM causal hiperbolico multiescala de 20 cabezas con un modulo `FastCausalCanonConv4`, que permite un scan vectorizado en prefill y una actualizacion de un solo paso en decode. En el eje Y despliega un disco hiperbolico suave de 32 x 40 posiciones (1.280 en total) con metrica radial de Poincare `tanh(βr)/(βr)`, convolucion planar 3x3 y pooling grueso. En el eje Z apila cuatro planos hiperbolicos de seis capas cada uno (24 capas en total), con acoplamiento vertical mediante geodesicas de Poincare y una compuerta `z_gate`. El resultado es un estado recurrente constante de 0,82 MB sin crecimiento de KV cache a ninguna longitud de contexto.

El entrenamiento de esta version alfa consistio en la conversion desde `ZUIHO v4.1` eliminando el 100% de la self-attention y alineando unicamente los nuevos mixers hiperbolicos 3D y las compuertas verticales del 3D-RAG durante 450 pasos, con 128K tokens cacheados de Wikipedia, aproximadamente 22 minutos en una GTX 1080 y sin solapamiento con benchmarks. Los datasets declarados son `wikimedia/wikipedia` y `llm-jp/llm-jp-corpus-v4`. El autor planifica escalar la destilacion a mas de 20M de tokens en streaming sin repeticion para la v0.2. El sistema 3D-RAG integra 1.048.576 ranuras (1.024 x 1.024) con 63,13B de patrones impresos y ocupacion valida del 100,00%.

## Capacidades

- Generacion de texto causal en japones, con pipeline `text-generation` y clase `Zuiho3DForCausalLM`.
- Razonamiento de sentido comun basico en japones (medido en JCommonsenseQA y XWinograd-JA).
- Retrieval parametrico multihop integrado en el propio modelo (3D-RAG en capas 6, 12 y 18) sin base de datos externa.
- Estado recurrente constante: inferencia con memoria fija independientemente de la longitud de contexto.
- Compatibilidad con `transformers` mediante `trust_remote_code` y carga nativa del contenedor `.zuipo`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso

- Investigacion en arquitecturas sin attention: el modelo sirve como banco de pruebas para estudiar SSM hiperbolicos y geometrias de Poincare en lugar de self-attention, gracias a su implementacion completa y su contenedor reproducible.
- Experimentos de memoria constante en contextos largos: su estado recurrente fijo de 0,82 MB permite probar escenarios de streaming o conversacion extendida sin crecimiento de KV cache, util para validar teoricas de eficiencia.
- Estudio de retrieval parametrico integrado: el 3D-RAG con 1.048.576 ranuras permite investigar recuperacion multihop sin infraestructura vectorial externa, comparando con enfoques RAG clasicos.
- Prototipado de generacion de texto en japones en entornos con GPU muy limitada: al caber en una GTX 1080 y usar un contenedor de 691,88 MB, es viable para demos academicas de bajo presupuesto.
- Reproduccion de resultados de investigacion: la telemetria publicada (PPL, XWinograd-JA, JCommonsenseQA) permite replicar el setup y verificar la integridad SHA-256 del contenedor.
- Docencia sobre alternativas al transformer: su documentacion detallada de ejes X/Y/Z y del formato `.zuipo` lo hace util como material didactico sobre arquitecturas no convencionales.
- No se recomienda para produccion, atencion al cliente ni generacion de codigo, dado su estado alfa y sus resultados limitados.

## Benchmarks y rendimiento

| Benchmark | Resultado (v0.1 alpha) |
|---|---|
| Perplejidad en Wikipedia-40 no vista | 199,50 |
| XWinograd-JA (959 items, byte_norm) | 50,05% |
| JCommonsenseQA (1.119 items, byte_norm) | 29,31% |
| JCommonsenseQA (raw) | 29,04% (+9,3 pt sobre el 20% aleatorio) |
| Macro byte_norm | 39,68% |
| Diferencia maxima prefill vs. cache paso a paso | 0,000005 |
| Crecimiento de KV cache (T=64 vs. T=512) | 0,00 MB (estado constante 0,82 MB) |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el contenedor pesa 691,88 MB y el estado recurrente es de 0,82 MB, por lo que la huella deberia ser reducida, pero no se confirma.
- GPU recomendadas: el autor valido el alineamiento en una unica GTX 1080; el quickstart usa `.cuda()` sin especificar modelo.
- Cabe en GPU consumer: si, al menos en GTX 1080 segun la telemetria del autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y carga nativa de `.zuipo`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que el scan es vectorizado en prefill y de coste O(1) por paso en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Attention | Licencia | Estado |
|---|---|---|---|---|---|
| ZUIHO-3D (`ZUIHO_3D_ZeroAttn`) | no disponible (~0,5B segun nombre base) | no disponible (estado constante) | 0% self-attention | AGPL-3.0 | Alfa experimental |
| ZUIHO v4.1 (modelo base del que deriva) | no disponible | no disponible | con self-attention | no disponible | Predecesor |
| ZUIHO-0.5B-base-1.2B | ~0,5B (segun nombre) | no disponible | no disponible | no disponible | Base declarado |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Version alfa muy temprana: solo 450 pasos de alineamiento sobre 128K tokens; el autor reconoce que la destilacion a gran escala queda para v0.2.
- Perplejidad muy alta (199,50 en Wikipedia-40 no vista), lo que indica calidad de generacion limitada.
- Resultados de razonamiento por debajo de lo esperable en produccion (29,31% en JCommonsenseQA, 50,05% en XWinograd-JA).
- Solo soporta japones; no hay capacidades multilingues documentadas.
- No se documentan tool calling, agentes, vision ni modo thinking.
- Riesgo elevado de alucinacion y de generacion incoherente dado el estado de entrenamiento.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes para uso en red y comercial; revisar antes de integrar.
- Requiere `trust_remote_code=True` y un contenedor propietario `.zuipo`, lo que limita la portabilidad y la auditoria por parte de terceros.
- No hay soporte confirmado en frameworks de serving estandar (vLLM, TGI, llama.cpp, Ollama).
- La model card incluye el repositorio `ayunabe/ZUIHO-3D-ZeroAttn` en el quickstart, distinto del ID publicado `ayunabe/ZUIHO_3D_ZeroAttn`; verificar la ruta correcta al cargar.

## Enlaces

- Hugging Face: https://huggingface.co/ayunabe/ZUIHO_3D_ZeroAttn
- Modelo base declarado: https://huggingface.co/ayunabe/ZUIHO-0.5B-base-1.2B
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset LLM-JP Corpus v4: https://huggingface.co/datasets/llm-jp/llm-jp-corpus-v4
- Repositorio alternativo citado en el quickstart: https://huggingface.co/ayunabe/ZUIHO-3D-ZeroAttn
