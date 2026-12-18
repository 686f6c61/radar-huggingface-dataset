# kindlingai/kimi-k3.1-pro-exlr8

## Resumen

`kindlingai/kimi-k3.1-pro-exlr8` es una cuantización en formato trellis EXLR8 v4 del modelo `moonshotai/Kimi-K3.1-Pro`, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Moonshot AI. El trabajo lo firma el usuario kindlingai y se apoya en la librería de inferencia Trellis, con codificación distribuida en la plataforma Campfire por 29 contribuyentes de la comunidad. El objetivo es reducir el peso del modelo para que pueda servirse en hardware de menor capacidad, manteniendo una fidelidad razonable respecto al modelo original.

La rama principal (`main`, manifiesto `k1`) ocupa 372,156 GiB y está verificada en vivo sobre 4x DGX Spark. Existe una segunda rama (`k1p25`, manifiesto `k1p25`) de 452,825 GiB pensada para topologías de 512 GB o más de RAM o multi-nodo, aunque no está verificada en servicio. El repositorio completo pesa 885,8 GB e incluye 748 archivos y 399.599.695.371 bytes en la rama principal.

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran escala (92 capas de expertos enrutados y compartidos) con cuantización híbrida: expertos en formato trellis EXLR8 y matrices densas en int8 simétrico por grupo de 32, manteniendo embeddings, LM head, normas y routers en BF16 para preservar la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con expertos enrutados y expertos compartidos, 92 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con ventanas de hasta 4.096 tokens) |
| Tipos de cuantizacion | EXLR8 v4 trellis (expertos enrutados K1.0, compartidos K3 con codebook `mul1`); densas en int8 simétrico grupo 32 (`int8_g32`); embeddings, LM head, normas y routers en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (heredada de `moonshotai/Kimi-K3.1-Pro`, categoría `other`) |
| Formato de pesos | safetensors (trellis EXLR8) con manifiesto JSON y sidecars SHA-256 |

## Arquitectura y entrenamiento

El modelo subyacente es `moonshotai/Kimi-K3.1-Pro`, una arquitectura MoE con expertos enrutados y expertos compartidos distribuidos en 92 capas. Esta cuantización no reentrena el modelo: transforma los pesos del checkpoint original (revisión `80aff651e9b2d2f5b9f70f92a0a7a77054418e16`) a un formato trellis EXLR8 v4. Los expertos enrutados se codifican en anchura K1.0 y los compartidos en K3 con codebook `mul1`; las matrices densas usan int8 simétrico por grupo de 32 (`int8_g32`), mientras que los tensores sensibles (embeddings, LM head, normas y routers) permanecen en BF16.

La cuantización se realizó de forma distribuida en Campfire con 29 contribuyentes, lo que sugiere un proceso colaborativo de codificación por slots de expertos. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable es el formato EXLR8 v4 con soporte de tensor-parallel y dos anchuras alternativas (K1.0+K3 y K1.25+K4) que permiten ajustar el equilibrio entre tamaño y fidelidad.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y conversación multi-turno, sujeto a la longitud de contexto del modelo base (no especificada en la información disponible).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido: no disponible.
- Ejecución en paralelo de tensores (tensor-parallel) para repartir el modelo entre varios nodos o GPUs.

## Casos de uso

- Servicio de inferencia de un MoE de gran escala en clústeres pequeños: la rama `main` (372,156 GiB) está verificada en 4x DGX Spark, por lo que permite desplegar un modelo de categoría frontera en un nodo compacto sin recurrir a un clúster de muchas GPUs.
- Evaluación comparativa de cuantizaciones: los datos de KL y acuerdo top-1 permiten medir la degradación frente al modelo original y decidir si la pérdida es aceptable para una tarea concreta.
- Investigación sobre formatos trellis: el repositorio sirve como referencia reproducible (manifiesto, sidecars SHA-256, código de formato) para estudiar codificación EXLR8 y su impacto en la coherencia de servicio.
- Despliegue en topologías multi-nodo: la rama `k1p25` (452,825 GiB) está pensada para entornos de 512 GB o más de RAM o multi-nodo, útil cuando se prioriza fidelidad sobre huella de memoria.
- Reproducción de experimentos con versiones fijadas: el autor recomienda fijar un commit completo en lugar de una rama, lo que facilita la trazabilidad en pipelines de evaluación.
- Integración en pipelines de generación de texto con la librería Trellis o el runtime Kindling, aprovechando el soporte de tensor-parallel para escalar la inferencia.
- Auditoría de integridad de pesos: los sidecars SHA-256 en `hashes/` permiten verificar la integridad de cada archivo de pesos en un entorno de producción.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad (KL forward respecto al modelo original `moonshotai/Kimi-K3.1-Pro`, con pesos MXFP4/FP8 dequantizados a BF16; menor es mejor):

| Conjunto | KL medio | Acuerdo top-1 |
|---|---:|---:|
| Held-out, 40 x 2.048 tokens | 0,2078 | 88,24% |
| Contexto largo, 16 x 4.096 tokens | 0,1066 | 90,64% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para la rama `main`: aproximadamente 372,156 GiB de pesos, más overhead de runtime y KV cache; verificada en vivo sobre 4x DGX Spark.
- VRAM estimada para la rama `k1p25`: aproximadamente 452,825 GiB de pesos; requiere 512 GB o más de RAM o topología multi-nodo, no verificada en servicio.
- GPU recomendadas: DGX Spark (verificado en 4 unidades); para la rama `k1p25` se requiere un entorno de 512 GB o más o multi-nodo.
- GPU de consumo (RTX 4090, etc.): no cabe en una GPU consumer por el tamaño del modelo (cientos de GiB).
- Opciones de despliegue: runtime Kindling (kindlingai.dev), librería Tessera (github.com/kindlingai/tessera) y la librería Trellis; soporte de tensor-parallel para repartir el modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kindlingai/kimi-k3.1-pro-exlr8` (este) | no disponible (MoE, 92 capas) | no disponible | KL 0,2078 / top-1 88,24% (held-out) | `kimi-k3.1-pro` (other) | Hugging Face, ramas `main` y `k1p25` |
| `moonshotai/Kimi-K3.1-Pro` (original) | no disponible | no disponible | referencia | `kimi-k3.1-pro` (other) | Hugging Face |
| Otras cuantizaciones de Kimi-K3.1-Pro | no disponible | no disponible | no disponible | heredada | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: KL medio de 0,2078 y acuerdo top-1 de 88,24% en held-out, lo que implica que aproximadamente un 11,76% de las predicciones top-1 difieren del modelo original.
- La rama `k1p25` no está verificada en vivo y su coherencia en servicio no ha sido comprobada; no debe usarse en producción sin validación previa.
- El autor recomienda fijar un commit completo en lugar de un nombre de rama, ya que las ramas pueden cambiar.
- Licencia `kimi-k3.1-pro` (categoría `other`): es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial, que no se detallan en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no especificada; las evaluaciones se hicieron con ventanas de hasta 4.096 tokens, por lo que el comportamiento en contextos más largos no está documentado.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; deben evaluarse empíricamente antes de usar en producción.
- El repositorio completo pesa 885,8 GB, lo que exige infraestructura de almacenamiento y descarga considerable.
- El formato trellis EXLR8 requiere runtimes específicos (Kindling, Tessera o Trellis); no es compatible directamente con vLLM, llama.cpp u Ollama según la información disponible.
- La cuantización se realizó de forma comunitaria y distribuida; aunque hay sidecars SHA-256 para verificar integridad, conviene auditar los pesos antes de un despliegue crítico.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/kimi-k3.1-pro-exlr8
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Runtime Kindling: https://kindlingai.dev
- Librería Tessera: https://github.com/kindlingai/tessera
- Plataforma Campfire: https://campfire.kindlingai.dev
