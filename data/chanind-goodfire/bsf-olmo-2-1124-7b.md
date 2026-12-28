# chanind-goodfire/bsf-olmo-2-1124-7b

## Resumen

Los block-sparse featurizers (BSF) `chanind-goodfire/bsf-olmo-2-1124-7b` son un conjunto de sparse autoencoders de tipo JumpReLU con estructura de bloques, entrenados sobre el residual stream del modelo `allenai/OLMo-2-1124-7B`. No son un modelo de lenguaje generativo, sino un artefacto de interpretabilidad: permiten descomponer las activaciones internas de OLMo-2-1124-7B en características dispersas y reconstruirlas con un error de varianza no explicada (FVU) medido entre 0,087 y 0,370 según la capa y la configuración.

El repositorio cubre cuatro capas de OLMo-2 (2, 8, 16 y 23), con checkpoints en el punto de gancho `blocks.N.hook_resid_post`, y barre configuraciones de 16 384, 32 768 y 65 536 bloques, tamaños de bloque de 4, 8 y 12, y valores objetivo de L0 de 8 y 32 bloques activos. Completan la ficha métricas de L0 de latentes, latentes muertos e inertes y el dCE en nats, lo que permite elegir el checkpoint según el compromiso fidelidad-dispersión deseado.

Su relevancia radica en que ofrece interpretabilidad mecanística reproducible sobre un modelo abierto. El tamaño total del repositorio es de 390,9 GB y el uso requiere SAELens con soporte de block-sparse featurizers, disponible actualmente en el pull request 844 de decoderesearch/SAELens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (autoencoder disperso con bloques, activación JumpReLU) entrenado sobre `allenai/OLMo-2-1124-7B` |
| Parámetros totales | No disponible en la información proporcionada (depende de cada checkpoint; número de latentes entre 65 536 y 393 216 en las configuraciones listadas) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los BSF operan a nivel de activación, no de secuencia) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (depende del modelo base OLMo-2) |
| Licencia | No disponible |
| Formato de pesos | Pesos cargables con SAELens (`SAE.from_pretrained`); formato concreto de fichero no disponible |
| Capas cubiertas | 2, 8, 16, 23 (`blocks.N.hook_resid_post`) |
| Tamaños de bloque | 4, 8, 12 |
| Número de bloques | 16 384, 32 768, 65 536 |
| Latentes por checkpoint | 65 536 a 393 216 |
| Fine-tuning | No disponible |

## Arquitectura y entrenamiento

Cada checkpoint es un block-sparse featurizer con activación JumpReLU que proyecta activaciones del residual stream de OLMo-2-1124-7B a un espacio latente organizado en bloques y disperso a nivel de bloque: la métrica L0 de bloques controla cuántos bloques se activan por token. Al ser de tipo bloque, la estructura de compresión es entrenable y más fiel al flujo residual que un SAE clásico, aunque a costa de reconstruir activaciones correlacionadas a la vez.

El entrenamiento se realizó en cuatro puntos de gancho (`blocks.2`, `blocks.8`, `blocks.16` y `blocks.23`, todos tras la salida del bloque). No se especifican en la información proporcionada el dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; estos detalles corresponden al modelo base OLMo-2, no a los featurizers.

## Capacidades

- Extracción de características dispersas y monitoreables en el residual stream de OLMo-2-1124-7B.
- Reconstrucción de activaciones con FVU y dCE medidos por checkpoint; error de reconstrucción entre 0,087 y 0,370 de FVU según capa y configuración.
- Control explícito de la dispersión a nivel de bloque (L0 objetivo de 8 y 32 bloques) con L0 de latentes resultante (32,0 a 381 latentes activos).
- Diagnóstico de salud del diccionario mediante métricas de latentes muertos e inertes por checkpoint.
- Compatibilidad con hooks de `sae_lens` para interrogar la capa 2, 8, 16 o 23 de OLMo-2-1124-7B.
- Interoperabilidad con el ecosistema de interpretabilidad de TransformerLens/SAELens.
- No dispone de generación de texto, tool calling, razonamiento conversacional ni capacidades multimodales: es un artefacto de análisis, no un modelo de lenguaje.

## Casos de uso

- Análisis de representaciones en la capa 2: los checkpoints de capa 2 alcanzan el FVU más bajo del repositorio (0,087–0,121 en las configuraciones grandes), por lo que son adecuados para estudiar cómo OLMo-2 codifica características superficiales del flujo residual.
- Interpretabilidad de capas intermedias con equilibro fidelidad-coste: la capa 16 con 32 768 bloques de tamaño 8 y L0 32 logra FVU 0,219 y dCE 0,066, una opción razonable para trazar conceptos en medio del transformer.
- Estudio de mecanismos profundos en la capa 23: los BSF en capa 23 muestran dCE más alto (0,167–0,431), útil para analizar representaciones más abstractas y su relación con la salida.
- Extracción de características para monitorización de seguridad: al usar SAELens, los latentes activos pueden rastrearse por token para construir clasificadores de características y observar el comportamiento de OLMo-2 sobre entradas concretas.
- Selección de diccionarios por presupuesto de dispersión: para análisis que requieran frases de activación cortas se usaría el L0_8 (8 bloques, ~32–96 latentes activos); para cubrir más rasgos por token, el L0_32.
- Auditoría de diccionarios fallidos: los checkpoints con más latentes muertos (por ejemplo, capa 8 con 65 536 bloques tamaño 4 y L0 8) sirven para estudiar regímenes de colapso del diccionario y validar metodologías de pruning o reentrenamiento.
- Reproducción de estudios de interpretabilidad: el repositorio fija el modelo base y expone métricas por carpeta, lo que permite comparar nuevos featurizers frente a esta referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas propias de los featurizers: FVU, dCE (nats), L0 de bloques, L0 de latentes y recuento de latentes muertos e inertes, distribuidos por carpeta:

| Carpeta | Capa | Bloques | Tamaño bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| layer_2/blocks_16k_size_4/l0_8 | 2 | 16 384 | 4 | 65 536 | 7,99 | 32,0 | 0,209 | 0,070 | 5 | 42 |
| layer_2/blocks_32k_size_12/l0_32 | 2 | 32 768 | 12 | 393 216 | 31,74 | 380,9 | 0,087 | 0,010 | 72 | 109 |
| layer_8/blocks_32k_size_12/l0_32 | 8 | 32 768 | 12 | 393 216 | 32,01 | 384,1 | 0,200 | 0,023 | 18 | 82 |
| layer_16/blocks_32k_size_12/l0_32 | 16 | 32 768 | 12 | 393 216 | 31,92 | 383,1 | 0,197 | 0,051 | 44 | 80 |
| layer_16/blocks_65k_size_4/l0_8 | 16 | 65 536 | 4 | 262 144 | 8,00 | 32,0 | 0,330 | 0,232 | 354 | 4 555 |
| layer_23/blocks_16k_size_4/l0_8 | 23 | 16 384 | 4 | 65 536 | 7,99 | 32,0 | 0,332 | 0,431 | 18 | 30 |

No se proporcionan tablas de comparación frente a otros featurizers ni frente a los SAE estándar de SAELens sobre OLMo-2 en la información disponible.

## Requisitos de hardware

- Los BSF se aplican sobre OLMo-2-1124-7B, por lo que la inferencia del modelo base exige la huella de un transformer de 7 000 millones de parámetros: en FP16/BF16, aproximadamente 16 GB de VRAM solo en pesos, más memoria KV según longitud de contexto.
- Los checkpoints de BSF añaden memoria adicional; el repositorio completo ocupa 390,9 GB, por lo que se recomienda descargar solo la carpeta o carpetas concretas que se vayan a usar.
- GPU recomendadas: A100 40/80 GB, H100 80 GB y GPU de consumo con 24 GB (RTX 3090, RTX 4090) son viables para el modelo base en BF16 si se controla la longitud de contexto; las GPU con 16 GB o menos solo son adecuadas con cuantización del modelo base.
- El checkpoint adicional de SAE (con decenas o cientos de miles de latentes, p. ej. 393 216) requiere memoria extra para activaciones y matrices de decodificación; la cuantificación de los pesos del featurizer no está documentada.
- Opciones de despliegue: para el modelo base, vLLM, TGI, llama.cpp u Ollama son posibles; para el featurizer, SAELens (con el PR 844 de decoderesearch/SAELens antes de su release), integrado sobre TransformerLens.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se ha proporcionado información sobre alternativas comparables (otros BSF o SAE para OLMo-2 o modelos de la misma categoría). Los elementos comparables serían otros featurizers publicados para OLMo-2 en SAELens, pero no aparecen datos de los mismos en la información disponible.

| Criterio | bsf-olmo-2-1124-7b | Alternativas |
|---|---|---|
| Modelo base | OLMo-2-1124-7B | no disponible |
| Capas cubiertas | 2, 8, 16, 23 | no disponible |
| Número de checkpoints | 40 carpetas listadas | no disponible |
| FVU mínimo | 0,087 (capa 2, 32k bloques, tamaño 12, L0 32) | no disponible |
| Licencia | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo descompone activaciones de OLMo-2-1124-7B.
- Requiere la versión de SAELens con soporte de block-sparse featurizers; la funcionalidad está en el PR 844 de decoderesearch/SAELens y no en un release estable.
- La licencia no está declarada en la información proporcionada; el uso comercial depende de la licencia de OLMo-2-1124-7B y de la que el autor aplique al repositorio, que debe comprobarse antes de reutilizar.
- El tamaño del repositorio (390,9 GB) impide descargarlo completo en muchos entornos; conviene descargar solo las carpetas necesarias.
- La reconstrucción no es perfecta: incluso los mejores checkpoints tienen FVU entre 0,087 y 0,121, y en capas profundas (16, 23) el FVU y el dCE son notablemente peores, lo que limita la fidelidad de las explicaciones derivadas.
- Varios checkpoints contienen cientos o miles de latentes muertos o inertes (por ejemplo, 354 y 4 555 en capa 16 con 65k bloques tamaño 4 L0 8), lo que reduce el diccionario útil disponible.
- Algunas configuraciones con L0 de 8 no alcanzan exactamente ese objetivo de activación en todas las capas, aunque en general están cerca (7,97–8,00 bloques).
- Las métricas dependen de los datos de evaluación empleados, que no se especifican; la comparación con featurizers de terceros debe hacerse con cautela.
- El flujo de trabajo exige hooks e instrumentación en el modelo base; no es un componente de producción listo para servir peticiones.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-2-1124-7b
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B
- Pull request de SAELens con soporte de block-sparse featurizers: https://github.com/decoderesearch/SAELens/pull/844
- Repositorio SAELens: https://github.com/decoderesearch/SAELens
