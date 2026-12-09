# kindlingai/amazon-ergo-exlr8-k2-k3-k4

## Resumen

Amazon Ergo en formato exlr8 es una cuantización multi-ancho del modelo base Amazon-FMR/Ergo-bf16, publicada por el usuario kindlingai bajo el identificador `amazon-ergo-exlr8-k2-k3-k4`. Se trata de una versión pre-release de pesos cuantizados en el formato trellis exlr8 con el codebook `mul1`, que permite seleccionar el ancho de cuantización (K2, K3 o K4) de los expertos enrutados en tiempo de carga mediante un manifiesto. El modelo base es un transformer híbrido de 64 capas con atención GQA de ventana deslizante RoPE y capas globales NoPE, combinado con una arquitectura MoE de 256 expertos enrutados por capa con enrutamiento top-8 sigmoide y un experto compartido adicional.

La relevancia de esta ficha radica en que demuestra un enfoque poco habitual de cuantización selectiva por tipo de experto: los expertos enrutados se almacenan simultáneamente en tres anchos (K2, K3, K4) y el experto compartido en dos (K3, K4), lo que permite ajustar el compromiso entre calidad y tamaño en el momento del despliegue sin reentrenar. El repositorio ocupa 1,26 TB en safetensors, con los pesos no-expertos conservados en BF16/F32 exactos.

La rama `k2.5` se presenta como la cuantización optimizada, con un manifiesto `exlr8-2p5` (`pmul1x-f16`, 2,5 bits por peso de media para expertos enrutados) más un drafter DFlash para decodificación especulativa. La model card advierte de que se trata de pesos pre-release sin ajuste posterior a la cuantización y que el rendimiento aún se está evaluando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas, GQA con sliding-window RoPE y capas globales NoPE, MoE no-gated ReLU² con 2 proyecciones (up/down) |
| Parametros totales | no disponible (el modelo base es MoE de 256 expertos enrutados por capa; el recuento exacto no se indica) |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados por capa, más 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis exlr8 con codebook `mul1` (0x83DCD12D, FP8 E4M3): expertos enrutados en K2/K3/K4, experto compartido en K3/K4; rama `k2.5` con manifiesto `exlr8-2p5` (`pmul1x-f16`, 2,5 bpw medios) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (trellis), alineados a 64 KiB, con sidecars SHA-256 |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 implementa `ErgoForCausalLM` (`model_type: "ergo"`), una arquitectura de 64 capas que combina atención GQA con ventana deslizante RoPE y capas globales sin RoPE (NoPE). La capa L0 es una MLP densa con `first_dense_intermediate_size = 32.768`; las capas L1 a L63 son MoE con 256 expertos enrutados, enrutamiento top-8 sigmoide y un experto compartido por capa. Los expertos son no-gated y de dos proyecciones (up/down, sin gate), con `hidden_size = 8192` y `moe_intermediate_size = 4096` para los enrutados, y `shared_intermediate_size = 8192` para el compartido.

La cuantización exlr8 almacena cada experto enrutado (16.128 slots en total, 256 por capa en 63 capas) en tres anchos trellis (K2, K3, K4) y cada experto compartido (63 slots) en dos (K3, K4). Los pesos no-expertos se mantienen en BF16/F32 exactos del modelo base, en 31,78 GiB repartidos entre `exlr8-vocab.safetensors` y `exlr8-dense-000..063.safetensors`. Los pesos de expertos suman 1.141,79 GiB en 252 archivos, con un total de 1.173,57 GiB (1,260 TB). Cada archivo va acompañado de sidecars SHA-256 y la verificación `check_v2files.py --no-decode` confirma coincidencia bit-exacta de tiles y side-vectors, además de checksums `xxh64` al 100% en las 49.408 mitades por capa. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés (pipeline `text-generation`, `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base, no documentadas de forma específica en la información disponible.
- Enrutamiento MoE top-8 sobre 256 expertos por capa, con experto compartido para conocimiento general.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo `language: en`.
- Decodificación especulativa mediante el drafter DFlash incluido en la rama `k2.5`.
- Selección de ancho de cuantización en tiempo de carga mediante manifiestos K2, K3 y K4.

## Casos de uso

- Despliegue con presupuesto de VRAM ajustable: el mismo repositorio permite cargar los expertos enrutados en K2 (menor huella), K3 (equilibrio) o K4 (mayor fidelidad) seleccionando el manifiesto correspondiente, lo que facilita adaptar el modelo a distintas GPUs sin disponer de varias publicaciones.
- Servicio de conversación en inglés: el modelo está etiquetado como `conversational` y `text-generation`, por lo que puede emplearse en asistentes de chat multi-turno en inglés, aunque la longitud de contexto no está documentada y debe verificarse antes de producción.
- Investigación en cuantización de MoE: la estructura multi-ancho con codebook `mul1` y verificación bit-exacta por capa lo convierte en un banco de pruebas para estudiar el impacto de K2/K3/K4 en la calidad de expertos enrutados frente a expertos compartidos.
- Despliegue con decodificación especulativa: la rama `k2.5` incluye un drafter DFlash que puede integrarse en pipelines de inferencia para reducir la latencia de generación, siempre que el servidor soporte decodificación especulativa.
- Inferencia tensor-parallel: la etiqueta `tensor-parallel` sugiere que el modelo está pensado para repartirse entre varias GPUs, adecuado para clústeres con nodos multi-GPU donde un solo dispositivo no puede albergar el 1,26 TB de safetensors.
- Evaluación comparativa frente a Amazon Bedrock: la model card menciona que testers externos afirman que la rama `k2.5` superó a Amazon Bedrock en sus evaluaciones, por lo que puede usarse como referencia en estudios internos de calidad, tratando esa afirmación como no verificada.
- Reproducibilidad y auditoría de pesos: los sidecars SHA-256 y el manifiesto `hashes/SHA256SUMS` permiten verificar la integridad de cada archivo en pipelines de CI, útil en entornos que exigen trazabilidad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una afirmación de terceros de que la rama `k2.5` superó a Amazon Bedrock en sus evaluaciones, sin cifras ni metodología.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 1.173,57 GiB en safetensors (1,26 TB), por lo que la inferencia requiere repartir los pesos entre varios dispositivos. La rama `k2.5` reduce los expertos enrutados a 2,5 bpw de media, pero no se indica la huella total resultante.
- GPU recomendadas: no disponible de forma explícita; la etiqueta `tensor-parallel` y el tamaño del repositorio apuntan a clústeres multi-GPU (A100, H100 u equivalentes) con agregación de memoria muy superior a la de una sola GPU.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) en su configuración completa; se desconoce si algún subconjunto o la rama `k2.5` permite despliegues parciales.
- Opciones de despliegue: la librería indicada es `trellis`; los loaders deben decodificar los estados trellis con el codebook `mul1` (0x83DCD12D) y redondear a FP8 E4M3 (round-to-nearest-even, saturating finite) antes de aplicar la transformada de Hadamard y los side vectors. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| kindlingai/amazon-ergo-exlr8-k2-k3-k4 | no disponible (MoE 256 expertos/capa) | no disponible | Trellis exlr8 K2/K3/K4, `mul1` | no disponible | Multi-ancho seleccionable en carga; rama `k2.5` con drafter DFlash |
| Amazon-FMR/Ergo-bf16 | mismo modelo base | no disponible | BF16 | no disponible | Modelo original sin cuantizar; referencia de calidad |
| Amazon Bedrock (servicio) | no disponible | no disponible | no disponible | servicio propietario | La model card cita una comparación de terceros favorable a `k2.5`, sin datos verificables |

No se dispone de información suficiente para comparar con otras alternativas de la misma categoría (mismo tamaño o misma tarea) más allá del modelo base y la referencia a Amazon Bedrock.

## Limitaciones y advertencias

- Pesos pre-release: la model card advierte de que no han recibido ajuste posterior a la cuantización y que el rendimiento aún se está evaluando; pueden publicarse actualizaciones en los próximos días.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Amazon-FMR/Ergo-bf16 antes de cualquier despliegue en producción.
- Idioma: solo inglés según el campo `language: en`; no se documenta soporte multilingüe.
- Contexto: la longitud de contexto no se indica en la información disponible, lo que impide planificar cargas de trabajo de contexto largo.
- Riesgo de alucinación: no cuantificado; al ser una cuantización agresiva (K2 en la variante más ligera), la fidelidad puede degradarse respecto al BF16 original, especialmente en los expertos enrutados.
- Requisito de formato estricto: los loaders deben implementar el codebook `mul1`, el redondeo FP8 E4M3 y la transformada de Hadamard; un loader genérico de safetensors no podrá interpretar los tensores trellis.
- Tamaño de despliegue: 1,26 TB de safetensors exigen infraestructura multi-GPU y almacenamiento considerable; no es viable en hardware de consumo.
- Afirmaciones no verificadas: la comparación favorable frente a Amazon Bedrock procede de testers externos y la propia model card la califica como afirmación de terceros.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/amazon-ergo-exlr8-k2-k3-k4
- Rama `k2.5`: https://huggingface.co/kindlingai/amazon-ergo-exlr8-k2-k3-k4/tree/k2.5
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
