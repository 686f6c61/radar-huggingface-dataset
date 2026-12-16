# mavis-ai/Qwen3.6-35B-MoE-Q5T

## Resumen

mavis-ai/Qwen3.6-35B-MoE-Q5T es una derivada cuantizada del modelo multimodal Qwen3.6-35B-A3B de Alibaba (Qwen Team), publicada por mavis-ai para su sistema R.E.V.I.S., un entorno de inferencia local para macOS sobre Apple Silicon. Se trata de un MoE multimodal (texto, imagen y video) de 35.000 millones de parametros totales con 3.000 millones activos por token, 40 capas, tamano oculto 2048 y 256 expertos enrutados de los que se activan 8 mas un experto compartido, con una longitud de contexto de 262.144 tokens.

La cuantizacion Q5T es un esquema propio, sin datos de calibracion, que combina expertos enrutados codificados con trellis de 5 bits (K5) y el resto de matrices lineales en 8 bits afines con grupo de 64 (N8), dejando en BF16 routers, gates, normas y la torre de vision. El paquete pesa 23,81 GB (22,2 GiB) e incluye dos drafters de decodificacion especulativa (MTP y DFlash) que suman 1,60 GB.

Su relevancia es acotada pero clara: es una de las pocas builds de un MoE multimodal de este tamano preparada especificamente para Apple Silicon con decodificacion especulativa integrada. La contrapartida es que los expertos usan tensores trellis propietarios y el modelo solo funciona en R.E.V.I.S. v1.3.4 o superior, no en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe), 40 capas, hidden size 2048, 256 expertos enrutados con top-8 + experto compartido |
| Parametros totales | 35.000 millones (35B-A3B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T (K5 trellis en expertos + N8 affine g64 en lineales); KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un core + 8 ficheros de expertos trellis) + drafters en safetensors |
| Tamano de pesos | 23,81 GB decimales (22,2 GiB) + 1,60 GB de drafters |
| Entradas | texto, imagen y video |
| Libreria | trellis |
| Motor de inferencia | Q.E.L.V.A.R.I. (R.E.V.I.S. v1.3.4+) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen3.5/Qwen3.6 con 40 capas, hidden size 2048, 256 expertos enrutados (top-8 activos) mas un experto compartido, y proyecciones de atencion clasica y atencion lineal. La torre de vision procesa imagenes y video y se mantiene integra en BF16 en esta build.

No hubo entrenamiento ni fine-tuning: la model card indica explicitamente que es una derivada cuantizada "data-free" del checkpoint oficial Qwen3.6-35B-A3B (revision `995ad96eacd98c81ed38be0c5b274b04031597b0`). La receta Q5T aplica un ancho fijo por clase de modulo: los expertos enrutados se codifican en trellis de 5 bits por peso con codebook MCG, rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`), minimizando el MSE de pesos rotados sin conjunto de calibracion, sin redondeo Hessiano y sin QAT. El resto de matrices lineales (proyecciones de atencion, atencion lineal, experto compartido, embeddings y LM head) se cuantizan a 8 bits afines con grupo 64 mediante `mx.quantize`. Routers, gates, `in_proj_a`/`in_proj_b` de atencion lineal, normas y la torre de vision permanecen en BF16 porque la seleccion top-k de expertos es una decision discontinua.

La innovacion practica del paquete es la inclusion de drafters de decodificacion especulativa: un drafter MTP en Q8 con `ProposalHead` (0,91 GB + 0,22 GB) y un drafter por bloques DFlash en Q8 (0,44 GB), ambos de Z-Lab. El core y los ficheros de expertos estan separados para que Q.E.L.V.A.R.I. pueda mapear expertos de forma independiente.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con ventana de 262.144 tokens.
- Procesamiento multimodal de imagen y video (pipeline `image-text-to-text`), con torre de vision en BF16.
- Capacidad de codigo y matematicas heredada del modelo base Qwen3.6-35B-A3B, aunque no se documentan resultados especificos en esta build.
- Decodificacion especulativa integrada mediante drafters MTP y DFlash, orientada a mejorar el throughput en Apple Silicon.
- Soporte de modo de razonamiento del modelo base (etiquetas think en la familia Qwen3), no detallado en la model card de esta derivada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado en esta build.

## Casos de uso

- Asistente local en macOS con R.E.V.I.S.: el modelo encaja como cerebro de un sistema multiagente 100% local en Apple Silicon, con 262.144 tokens de contexto para mantener estado de conversacion y documentos largos.
- Analisis de documentos tecnicos extensos: la ventana de 262k tokens permite cargar informes, manuales o bases de codigo completas sin troceado agresivo, con cuantizacion de 8 bits en KV cache para controlar memoria.
- Procesamiento de imagen y video en local: la torre de vision en BF16 permite describir, resumir o extraer informacion de capturas, diagramas y fotogramas de video sin enviar datos a la nube.
- Generacion asistida de codigo en un IDE local: el modelo puede integrarse en flujos de edicion sobre Apple Silicon, aunque el beneficio de la decodificacion especulativa se limita a entornos R.E.V.I.S.
- Investigacion sobre cuantizacion trellis: la build es un caso de estudio reproducible de cuantizacion data-free con codigos trellis 5 bits y su impacto en la distribucion next-token frente a BF16.
- Evaluacion de decodificacion especulativa: los drafters MTP y DFlash incluidos permiten medir ganancias de throughput en hardware Apple frente a decodificacion autoregresiva estandar.
- Prototipado de agentes multi-paso: el contexto largo y el formato conversacional permiten mantener historiales extensos con llamadas a herramientas, siempre que el motor R.E.V.I.S. exponga esa funcionalidad.

## Benchmarks y rendimiento

La model card incluye una seccion de benchmarks basada en distancia KLD de la distribucion next-token frente a BF16 (teacher forcing sobre 48 documentos, 17.877 posiciones puntuadas en tres estratos: WikiText-2, documentos tecnicos y respuestas del propio modelo, con KV cache emulado a 8 bits). Los valores numericos concretos no estan disponibles en la informacion proporcionada; solo se describe la metodologia y se aclara que las mediciones se hicieron en harnesses de investigacion en GPU que decodifican los codigos trellis exactamente, no a traves de Q.E.L.V.A.R.I.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 22,2 GiB; con KV cache a 8 bits y contexto largo la huella crece de forma proporcional, por lo que conviene al menos 32 GB de memoria unificada y 48-64 GB para contextos muy extensos.
- Hardware objetivo: Apple Silicon (Mac con memoria unificada); no hay soporte documentado para GPU NVIDIA o AMD.
- GPU consumer: no aplica en el sentido habitual; el modelo esta pensado para Mac, no para RTX 4090 ni similares.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior con el motor Q.E.L.V.A.R.I. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Drafters: MTP `Draft-Q8` + `ProposalHead` (1,13 GB) y `DFlash-Q8` (0,44 GB) suman 1,60 GB adicionales de memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.6-35B-MoE-Q5T | 35B totales / 3B activos | 262.144 | Texto, imagen, video | Apache 2.0 | Solo R.E.V.I.S. (Apple Silicon) |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | 262.144 | Texto, imagen, video | Apache 2.0 | Amplia (transformers, vLLM, mlx) |
| Derivadas Q4T/Q3T de la misma familia | 35B totales / 3B activos | 262.144 | Texto, imagen, video | Apache 2.0 | Solo R.E.V.I.S. |
| Otros MoE abiertos de ~30-40B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es frente al modelo base: misma arquitectura y contexto, pero la build Q5T reduce el peso de 35B en BF16 a 22,2 GiB a cambio de perder portabilidad, ya que solo se ejecuta en Q.E.L.V.A.R.I.

## Limitaciones y advertencias

- Compatibilidad restringida: los expertos enrutados usan tensores trellis propietarios (`.trellis`, `.suh`, `.svh`) y no se ejecutan en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo en R.E.V.I.S. v1.3.4 o superior.
- Cuantizacion data-free: sin calibracion, redondeo Hessiano ni QAT; la degradacion frente a BF16 debe medirse por KLD en cada caso de uso, y los numeros concretos no estan publicados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 3B parametros activos; la cuantizacion de expertos a 5 bits puede ampliar la deriva en tareas de razonamiento largo.
- Idiomas soportados no documentados en esta build; no se puede asumir cobertura multilingue sin verificar.
- Tool calling y function calling no documentados en la model card de esta derivada.
- Licencia Apache 2.0 heredada del modelo base, con la advertencia del autor de que no reclama propiedad sobre el modelo subyacente; los derechos quedan en manos de los autores originales.
- El campo de parametros de Hugging Face figura como no verificado y no debe usarse para inferir tamano de pesos o VRAM.
- `runtime_forward_verified: false` en `q4t_manifest.json`: la conversion verifico los pesos efectivos, no una pasada forward completa en Q.E.L.V.A.R.I.
- El modelo esta orientado a un sistema concreto (R.E.V.I.S.) en macOS; su uso en produccion fuera de ese entorno no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Qwen3.6-35B-MoE-Q5T
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags: https://arxiv.org/abs/2602.06036
