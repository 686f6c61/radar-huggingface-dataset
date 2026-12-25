# chanind-goodfire/bsf-olmo-2-1124-7b

## Resumen

`chanind-goodfire/bsf-olmo-2-1124-7b` no es un modelo de lenguaje generativo, sino un conjunto de dos block-sparse featurizers (BSF) de tipo JumpReLU entrenados sobre el stream residual del modelo base `allenai/OLMo-2-1124-7B`. Los publica el usuario `chanind-goodfire` bajo la librería `saelens` y su propósito es la interpretabilidad mecanicista: descomponer las activaciones internas del transformer en características dispersas y bloque-estructuradas que puedan analizarse de forma aislada.

Cada featurizer opera en la capa 2 del modelo (`blocks.2.hook_resid_post`) y descompone el vector residual en 16.384 bloques de tamaño 4, lo que da un total de 65.536 latentes. Se ofrecen dos variantes con distinto nivel de dispersión: una con L0 de 7,99 bloques (32,0 latentes activos) y otra con L0 de 31,82 bloques (127,3 latentes activos). El repositorio ocupa 4,3 GB y se publica sin licencia ni idiomas declarados.

Su relevancia es acotada pero técnica: permite estudiar qué características aprende OLMo-2-7B en una capa temprana, con métricas de calidad publicadas (FVU y dCE), y requiere una versión de SAELens con soporte de block-sparse featurizers que, según la model card, todavía está en un pull request abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) con activación JumpReLU sobre el stream residual de un transformer |
| Parametros totales | No disponible (el repo ocupa 4,3 GB; no se declara el número de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo base `allenai/OLMo-2-1124-7B`, no declarada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos cargables con `sae_lens` (`SAE.from_pretrained`); formato de fichero no declarado |
| Modelo base | `allenai/OLMo-2-1124-7B` |
| Capa y hook point | Capa 2, `blocks.2.hook_resid_post` |
| Bloques y tamano de bloque | 16.384 bloques de tamano 4 |
| Latentes totales | 65.536 |
| Variantes | `layer_2/blocks_16k_size_4/l0_8` y `layer_2/blocks_16k_size_4/l0_32` |
| L0 (bloques / latentes) | 7,99 / 32,0 (l0_8); 31,82 / 127,3 (l0_32) |
| FVU | 0,209 (l0_8); 0,180 (l0_32) |
| dCE (nats/token) | 0,070 (l0_8); 0,033 (l0_32) |
| Bloques muertos / inertes | 5 / 42 (l0_8); 10 / 47 (l0_32) |
| Tokenizacion | Sin token de inicio (`prepend_bos: false`); la posición 0 se entrenó y evaluó |

## Arquitectura y entrenamiento

Los BSF son sparse autoencoders con activación JumpReLU y estructura de bloques: en lugar de activar latentes individuales de forma independiente, agrupan los latentes en bloques de 4 unidades y fuerzan la dispersión a nivel de bloque, de modo que un bloque se activa o no como conjunto. Sobre el stream residual de la capa 2 de OLMo-2-7B (un vector de dimensión igual al `d_model` del modelo base), el featurizer reconstruye la activación mediante una combinación dispersa de 16.384 bloques, dando 65.536 latentes en total.

El entrenamiento se realizó sobre tokens no-BOS en posición de evaluación, con `prepend_bos: false` en la configuración de SAELens; la model card advierte que herramientas como TransformerLens añaden un token de inicio por defecto en OLMo-2 y que debe pasarse `prepend_bos=False` para reproducir el entrenamiento. La calidad de reconstrucción se mide con FVU (varianza residual sobre varianza total) y dCE (incremento de entropía cruzada de siguiente token en nats por token al empalmar la reconstrucción), ambos sobre tokens no-BOS de held-out. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo técnicas de regularización adicionales más allá de la dispersión L0 objetivo.

## Capacidades

- Extracción de características interpretables del stream residual de OLMo-2-7B en la capa 2.
- Descomposición dispersa a nivel de bloque (16.384 bloques de 4 latentes, 65.536 latentes totales).
- Dos niveles de dispersión configurables: L0 de 7,99 bloques (32,0 latentes) y L0 de 31,82 bloques (127,3 latentes).
- Evaluación cuantitativa de fidelidad de reconstrucción mediante FVU y dCE.
- Carga programática mediante `sae_lens.SAE.from_pretrained`, requiriendo una versión de SAELens con soporte de BSF (pull request abierto en `decoderesearch/SAELens#844`).
- Soporte de análisis de bloques muertos (5 y 10) e inertes (42 y 47) para filtrar características no útiles.
- No es un modelo de generación de texto, código, visión ni tool calling; no tiene capacidades de agente.

## Casos de uso

- Análisis de características en capas tempranas de OLMo-2-7B: cargar el featurizer `layer_2/blocks_16k_size_4/l0_8` y estudiar qué bloques se activan ante tokens o frases concretas, aprovechando que el L0 bajo (7,99 bloques) facilita la inspección manual de las características activas.
- Interpretabilidad comparada entre niveles de dispersión: ejecutar ambas variantes (`l0_8` y `l0_32`) sobre el mismo corpus y comparar FVU (0,209 frente a 0,180) y dCE (0,070 frente a 0,033) para decidir el compromiso entre fidelidad y legibilidad de las características.
- Detección de características muertas o inertes: usar los recuentos publicados (5 muertos y 42 inertes en `l0_8`; 10 muertos y 47 inertes en `l0_32`) para excluir bloques no informativos en pipelines de análisis posteriores.
- Estudio de sesgos y representaciones en modelos abiertos: al estar entrenado sobre OLMo-2-7B, permite auditar qué características del stream residual se asocian a dominios o sesgos concretos en un modelo base de pesos abiertos.
- Investigación en mecánica de transformers: servir como componente de experimentos de circuitos o atribución de características en la capa 2, donde la estructura de bloques de tamaño 4 reduce la interferencia entre latentes frente a SAEs estándar.
- Validación de reconstrucción en producción de pipelines de interpretabilidad: medir dCE al empalmar la reconstrucción del featurizer en el forward pass de OLMo-2-7B para verificar que la descomposición no degrada significativamente la predicción de siguiente token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo generativo. Las métricas publicadas son específicas de la calidad del featurizer:

| Variante | Capa | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,209 | 0,070 | 5 | 42 |
| `layer_2/blocks_16k_size_4/l0_32` | 2 | 16.384 | 4 | 65.536 | 31,82 | 127,3 | 0,180 | 0,033 | 10 | 47 |

FVU = varianza residual sobre varianza total; dCE = incremento de entropía cruzada de siguiente token (nats/token) con la reconstrucción empalmada; ambos medidos sobre tokens no-BOS de held-out. Muertos = bloques que nunca se activan; inertes = bloques que se activan en menos de 1e-5 de los tokens (incluye los muertos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,3 GB, por lo que el featurizer completo cabe holgadamente en una GPU consumer de 8 GB o más junto con el modelo base OLMo-2-7B.
- El cuello de botella real es el modelo base `allenai/OLMo-2-1124-7B`, sobre el que se ejecuta el forward pass para obtener las activaciones de la capa 2; su huella en VRAM no se detalla en la model card.
- GPU recomendadas: no disponibles en la información proporcionada; cualquier GPU capaz de ejecutar OLMo-2-7B (por ejemplo, RTX 4090, A100, H100) sirve para el análisis.
- Cabe en GPU consumer: sí, siempre que el modelo base quepa; el featurizer en sí (4,3 GB) es ligero.
- Opciones de despliegue: carga mediante `sae_lens` (`SAE.from_pretrained("chanind-goodfire/bsf-olmo-2-1124-7b", "layer_2/blocks_16k_size_4/l0_8")`), requiriendo SAELens con soporte de block-sparse featurizers (PR `decoderesearch/SAELens#844`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el artefacto se compara con otros sparse autoencoders para OLMo-2-7B, pero la model card no incluye una comparativa con alternativas concretas ni cifras de terceros.

| Aspecto | Este BSF (l0_8 / l0_32) | Alternativas comparables |
|---|---|---|
| Tipo | Block-sparse featurizer JumpReLU | No disponible |
| Capa | 2 (`blocks.2.hook_resid_post`) | No disponible |
| Latentes | 65.536 (16.384 bloques de 4) | No disponible |
| L0 | 7,99 / 31,82 bloques | No disponible |
| FVU | 0,209 / 0,180 | No disponible |
| dCE | 0,070 / 0,033 nats | No disponible |
| Licencia | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling; usarlo como tal es un error de categoría.
- Licencia no declarada: no se especifican términos de uso comercial ni restricciones, lo que impide asumir su reutilización en producción sin consultar al autor.
- Dependencia de una versión no publicada de SAELens: la carga requiere el pull request `decoderesearch/SAELens#844`, que puede cambiar o no integrarse; el código de ejemplo puede fallar en versiones estables.
- Tokenización sensible al token de inicio: si la herramienta añade BOS por defecto (TransformerLens lo hace en OLMo-2), hay que pasar `prepend_bos=False`; de lo contrario las activaciones no coinciden con las de entrenamiento.
- Cobertura limitada a una sola capa y un solo hook point (capa 2, `blocks.2.hook_resid_post`); no hay featurizers para capas intermedias o finales en este repositorio.
- Presencia de bloques muertos (5 en `l0_8`, 10 en `l0_32`) e inertes (42 y 47 respectivamente): parte del diccionario no aporta señal útil.
- La variante `l0_32` tiene mejor fidelidad (FVU 0,180 y dCE 0,033) pero activa 127,3 latentes por token, lo que dificulta la interpretación manual frente a los 32,0 de `l0_8`.
- Riesgo de sobreinterpretación: un FVU de 0,209 implica que aproximadamente un 21 % de la varianza del stream residual no se reconstruye; las características extraídas no capturan toda la información de la capa.
- Sin datos de sesgos, idiomas ni evaluación de robustez; cualquier conclusión sobre el comportamiento del modelo base a partir de estas características debe validarse de forma independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-2-1124-7b
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B
- Pull request de SAELens con soporte de block-sparse featurizers: https://github.com/decoderesearch/SAELens/pull/844
- Repositorio SAELens: https://github.com/decoderesearch/SAELens
