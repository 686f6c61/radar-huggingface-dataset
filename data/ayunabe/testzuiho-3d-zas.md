# ayunabe/testZuiho-3D-zas

## Resumen

ZUIHO-3D (`ZUIHO_3D_ZeroAttn`) es un modelo de lenguaje experimental para generacion de texto en japones desarrollado por el usuario ayunabe, que se presenta como una arquitectura 100% libre de transformers: sin self-attention y sin KV cache. El modelo parte de `ayunabe/ZUIHO-0.5B-base-1.2B` y descompone el calculo en tres ejes: un eje temporal (SSM causal hiperbolico multi-escala), un plano base 2D hiperbolico (disco de Poincare desplegado en 32x40 posiciones) y cuatro estratos verticales (Z=4) que suman 24 capas en total. Se distribuye en un contenedor de pesos propio con extension `.zuipo` de 691,88 MB.

El interes tecnico reside en su propuesta de estado recurrente de tamano constante (0,82 MB independientemente de la longitud de contexto), lo que eliminaria el crecimiento del KV cache, y en un mecanismo de RAG parametrico volumetrico (`Zuiho3DRAG`) integrado en las capas 6, 12 y 18. No obstante, se trata de un checkpoint alpha (v0.1) alineado durante solo 450 pasos sobre una unica GTX 1080, con metricas de calidad muy bajas (perplejidad de 199,50 en Wikipedia no vista y 39,68% de macro exactitud en tareas de sentido comun), por lo que debe considerarse material de investigacion y no un modelo listo para produccion.

La relevancia actual es la exploracion de alternativas a la atencion cuadratica mediante SSM hiperbolicos y representaciones geometricas no euclidianas, un area activa de investigacion. El modelo esta publicado bajo licencia AGPL-3.0 y solo declara soporte para japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida no-transformer: SSM causal hiperbolico multi-escala (eje tiempo) + plano 2D hiperbolico de Poincare (32x40) + 4 estratos verticales Z (24 capas), con RAG parametrico 3D integrado |
| Parametros totales | no disponible (el autor referencia el modelo base `ZUIHO-0.5B-base-1.2B`; el contenedor `.zuipo` pesa 691,88 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se mencionan pruebas con T=64 y T=512; el estado recurrente es constante) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en super-celdas `16-in-1 int64 GaussBell + SH4` dentro del contenedor `.zuipo`) |
| Idiomas soportados | japones (ja) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.zuipo` (contenedor binario propio, zero-pickle, verificado con SHA-256); carga via `transformers` con `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura sustituye por completo la self-attention (0 de 24 capas) y el KV cache por tres componentes acoplados. El eje X implementa un SSM causal hiperbolico multi-escala de 20 cabezas con una convolucion causal (`FastCausalCanonConv4`), que permite un escaneo vectorizado en prefill y una actualizacion de un solo paso en decodificacion. El eje Y despliega un disco hiperbolico suave de 32x40 posiciones (1.280 en total) con metrica radial de Poincare `tanh(beta r)/(beta r)`, convolucion planar 3x3 y pooling grueso. El eje Z apila cuatro planos hiperbolicos (6 capas por plano) con acoplamiento vertical mediante geodesicas de Poincare (`z_gate`). Sobre esta base se integra `Zuiho3DRAG`, un RAG parametrico de 1.024x1.024 ranuras (1.048.576 posiciones, 63,13B descritas como "imprinted") distribuido en tres estratos verticales en las capas 6, 12 y 18, sin base de datos externa.

El entrenamiento declarado es minimo: el checkpoint v0.1 se obtuvo a partir de `ZUIHO v4.1` eliminando el 100% de la self-attention y alineando unicamente los nuevos mezcladores hiperbolicos 3D y las compuertas verticales del RAG durante 450 pasos, con 128K tokens de Wikipedia en cache y aproximadamente 22 minutos en una sola GTX 1080, sin solapamiento con benchmarks. Los datasets citados son `wikimedia/wikipedia` y `llm-jp/llm-jp-corpus-v4`. El autor planifica destilar sobre mas de 20M de tokens en streaming no repetidos para la v0.2. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto causal en japones, con decodificacion autoregresiva y estado recurrente de tamano constante.
- Razonamiento multi-paso limitado: la arquitectura incluye recuperacion multi-hop vertical en el RAG parametrico integrado, aunque las metricas publicadas no demuestran ganancias de calidad.
- Recuperacion parametrica integrada (sin base de datos externa) mediante `Zuiho3DRAG` en tres estratos.
- Eficiencia de memoria en contextos largos: el estado recurrente se mantiene en 0,82 MB tanto con T=64 como con T=512, sin crecimiento de cache.
- Prefill paralelo vectorizado y decodificacion de paso O(1).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidad multilingue no disponible: solo japones declarado.

## Casos de uso

- Investigacion en arquitecturas sin attention: el modelo sirve como banco de pruebas reproducible para medir el efecto de eliminar self-attention y KV cache en un LM japones, comparando perplejidad y exactitud frente al modelo base `ZUIHO-0.5B-base-1.2B`.
- Experimentos de inferencia con memoria acotada: util para validar pipelines donde el estado recurrente constante (0,82 MB) simplifica la gestion de memoria en decodificacion de secuencias largas, aunque la calidad actual no sea apta para usuario final.
- Estudio de representaciones hiperbolicas: permite analizar como se comporta un plano de Poincare desplegado con convoluciones planares en tareas de modelado de lenguaje, midiendo la contribucion de cada eje (X, Y, Z) mediante ablaciones.
- Evaluacion de RAG parametrico: el mecanismo `Zuiho3DRAG` con 1.048.576 ranuras y tres estratos verticales puede estudiarse como alternativa a RAG basado en base de datos vectorial externa, midiendo recuperacion multi-hop en corpus japoneses.
- Pruebas de formatos de pesos alternativos: el contenedor `.zuipo` (zero-pickle, SHA-256, super-celdas int64) es un caso de estudio para serializacion segura y verificable de pesos, integrable en pipelines de `transformers` con `trust_remote_code`.
- Docencia y divulgacion: ejemplo didactico de arquitectura hibrida SSM + geometria hiperbolica + RAG integrado, con telemetria de validacion publicada (diferencia maxima prefill vs paso a paso de 0,000005).

## Benchmarks y rendimiento

| Metrica | Resultado (v0.1 alpha) |
|---|---|
| Capas con self-attention | 0 / 24 (100% transformer-free) |
| Tamano del estado recurrente (T=64 vs T=512) | 0,82 MB constante (0,00 MB de crecimiento de KV) |
| Diferencia maxima prefill vs cache paso a paso | 0,000005 |
| Perplejidad en Wikipedia-40 no vista | 199,50 |
| XWinograd-JA (959 items, byte_norm) | 50,05% |
| JCommonsenseQA (1.119 items, byte_norm / raw) | 29,31% (29,04% raw; +9,3 pt sobre el 20% aleatorio) |
| Macro byte_norm | 39,68% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor de pesos ocupa 691,88 MB; con overhead de activaciones y estado recurrente (0,82 MB), la inferencia cabe holgadamente en GPUs consumer de 4-8 GB.
- El autor valido el alineamiento en una unica GTX 1080, lo que confirma viabilidad en hardware de gama consumer antigua.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas para inferencia, aunque el modelo no aprovecha su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: carga nativa via `transformers` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato `.zuipo` propio probablemente requiere adaptadores.
- Latencia y throughput estimados: no disponible; el autor solo reporta que el alineamiento de 450 pasos con 128K tokens tardo aproximadamente 22 minutos en una GTX 1080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Calidad publicada |
|---|---|---|---|---|---|
| ZUIHO-3D (este modelo) | no disponible (~0,7 GB en disco) | no disponible | SSM hiperbolico + 3D + RAG integrado, sin attention | AGPL-3.0 | PPL 199,50; macro 39,68% |
| ZUIHO-0.5B-base-1.2B (modelo base) | ~0,5B-1,2B (segun nombre) | no disponible | no disponible en la informacion | no disponible | no disponible |
| Modelos japoneses tipo Llama/Swallow de ~0,5B-1B | ~0,5B-1B | 2K-8K tipico | Transformer denso con attention | variable (MIT, Apache-2.0, Llama) | no comparable directamente por falta de datos en esta ficha |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible; el propio autor reconoce que el checkpoint es alpha y no se ha evaluado contra modelos de referencia.

## Limitaciones y advertencias

- Checkpoint alpha (v0.1) alineado solo 450 pasos: la calidad es muy baja (perplejidad de 199,50 en Wikipedia no vista) y no es apto para uso en produccion ni para usuario final.
- Las metricas de sentido comun son debiles: JCommonsenseQA en 29,31% (solo +9,3 pt sobre el azar) y macro byte_norm de 39,68%.
- Solo soporta japones; no hay capacidades multilingues declaradas.
- Riesgo elevado de alucinacion y de generacion incoherente por el entrenamiento minimo.
- No se documentan evaluaciones de sesgo; al entrenar sobre Wikipedia y `llm-jp-corpus-v4` puede heredar sesgos de esas fuentes.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red, lo que puede restringir su integracion en productos comerciales cerrados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el repositorio antes de desplegarlo.
- El formato `.zuipo` es propietario y no es compatible con ecosistemas estandar (llama.cpp, vLLM, GGUF), lo que limita el despliegue.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento explicito.
- La longitud de contexto efectiva no esta especificada; las pruebas publicadas solo llegan a T=512.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayunabe/testZuiho-3D-zas
- Modelo base: https://huggingface.co/ayunabe/ZUIHO-0.5B-base-1.2B
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset LLM-jp corpus v4: https://huggingface.co/datasets/llm-jp/llm-jp-corpus-v4
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
