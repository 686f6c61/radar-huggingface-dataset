# luxfi/zen7-35b-a3b-mlx-8bit

## Resumen
Zen 7 Base 35B-A3B · MLX 8-bit (Lux Network Edition) es un paquete de pesos cuantizados en 8 bits para Apple Silicon, derivado del modelo canónico `zenlm/zen7-35b-a3b-mlx-8bit` mediante un finetune y reempaquetado por luxfi para los nodos L0/L1 de Lux Network. Se trata de un transformer híbrido de tipo Mixture-of-Experts con 40 capas y 8 expertos enrutados por token de un total de 256, empaquetado en formato MLX con safetensors.

El modelo resuelve el despliegue local y verificable de inferencia sobre hardware de Apple, con un enfoque explícito en flujos agénticos de programación (agentic-coding) y en el protocolo MCP. Su relevancia actual radica en la combinación de un contexto declarado de 1.048.576 posiciones, licencia Apache-2.0 y un esquema de atestación post-cuántica orientado a inferencia on-chain verificable.

El repositorio ocupa 59,1 GB repartidos en 13 ficheros, con un índice de 2.271 tensores distribuidos en 12 shards y pesos de recurrencia adicionales. La model card advierte explícitamente de que no acompaña ningún informe de benchmarks a estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mixture-of-Experts (40 capas, 8 expertos enrutados por token de 256, `ple_layer_ids = [2]`) |
| Parametros totales | No disponible de forma verificada en la model card (el sufijo 35B-A3B sugiere ~35B totales, dato no confirmado en el repositorio) |
| Parametros activos | No disponible de forma verificada (el sufijo A3B sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | 1.048.576 posiciones (declaradas en `config.json`) |
| Tipos de cuantizacion | 8-bit (MLX), con 76 tensores cuantizados actualizados y 16 tensores en BF16 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 12 shards, 2.271 tensores, 59.009.432.378 bytes + 24.549.787 bytes de pesos de recurrencia |

## Arquitectura y entrenamiento
El modelo emplea una configuración híbrida de tipo Mixture-of-Experts definida en `config.json`: 40 capas y 8 expertos enrutados por token sobre un total de 256, con una capa de tipo `ple_layer_ids = [2]`. El paquete de MLX añade un fichero independiente de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`), lo que indica un mecanismo de recurrencia sobre la pila de capas; la model card no detalla el número de iteraciones ni el mecanismo exacto. El identificador de release es `v20261218-v2g-enso-v2-hardortho-a085`.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El paquete se describe como un finetune del modelo canónico `zenlm/zen7-35b-a3b-mlx-8bit` y como distribución derivada para nodos de Lux Network, con soporte declarado de atestación post-cuántica e inferencia verificable on-chain, sin que se especifique el procedimiento técnico. No se menciona decodificación especulativa ni atención lineal.

## Capacidades
- Generación de texto conversacional en inglés, chino y multilingüe.
- Programación agéntica (agentic-coding), según las etiquetas del repositorio.
- Soporte de MCP (Model Context Protocol) declarado en las etiquetas.
- Enrutado Mixture-of-Experts con 8 de 256 expertos activos por token.
- Ventana de contexto declarada de 1.048.576 posiciones; la model card advierte que el límite de posiciones no garantiza calidad de recuperación en esa longitud.
- Pesos de recurrencia separados que habilitan ejecución iterativa de la pila.
- Distribución orientada a inferencia verificable con atestación post-cuántica en nodos Lux Network L0/L1.
- No se declaran capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso
- Despliegue de inferencia local en equipos Apple Silicon: el paquete está en formato MLX 8-bit y pensado para Apple Silicon, por lo que se carga directamente con la librería `mlx` sin conversión previa ni GPU dedicada.
- Programación asistida por agentes: las etiquetas de agentic-coding y MCP indican que el modelo está orientado a flujos de edición de código y llamadas a herramientas dentro de entornos de desarrollo integrados.
- Inferencia verificable on-chain: la edición Lux Network está dirigida a nodos L0/L1 con atestación post-cuántica, por lo que encaja en pipelines que necesitan justificar criptográficamente qué modelo generó cada salida.
- Procesamiento de documentos extensos: los 1.048.576 tokens de contexto permiten cargar repositorios completos o corpus largos en una sola pasada, con la cautela de que el rendimiento de recuperación no está certificado.
- Atención y conversación multilingüe inglés-chino: el soporte declarado de en y zh cubre aplicaciones de soporte técnico y traducción bidireccional entre ambos idiomas.
- Reproducibilidad y auditoría de despliegues: el repositorio incluye `SHA256SUMS` y un manifiesto de empaquetado que permiten verificar la integridad de los 59,1 GB de pesos en entornos regulados.
- Investigación sobre modelos MoE de grano fino: 256 expertos con 8 activos por token facilitan estudios de enrutamiento y especialización de expertos con un coste de activación reducido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La propia model card declara explícitamente que no acompaña ningún informe de benchmarks a estos pesos.

## Requisitos de hardware
- VRAM/RAM unificada: el repositorio pesa 59,1 GB (59.009.432.378 bytes en 12 shards más 24.549.787 bytes de pesos de recurrencia). Con cuantización de 8 bits, el peso en memoria es aproximadamente igual al tamaño del repositorio, es decir, del orden de 59 GB, más overhead de contexto y KV cache.
- Memoria KV: con 1.048.576 posiciones de contexto declaradas, la caché de atención domina el consumo; no se dispone de cifras oficiales de memoria por token.
- GPU recomendadas: no disponible. El paquete es específico de Apple Silicon (etiqueta `apple-silicon`, librería `mlx`) y no está dirigido a GPU NVIDIA.
- Consumer GPU: no cabe en GPU de consumo de 24 GB (RTX 4090) por el tamaño de los pesos; en Apple Silicon requiere un equipo con memoria unificada superior a ~64 GB para dejar margen a la KV cache.
- Opciones de despliegue: MLX es la vía nativa. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles. La model card no publica mediciones.

## Comparativa con modelos similares
La información disponible no incluye datos de modelos comparables en la misma categoría (tamaño, arquitectura MoE o empaquetado MLX 8-bit), por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| luxfi/zen7-35b-a3b-mlx-8bit | No verificado (~35B totales por nombre) | 1.048.576 posiciones | Apache-2.0 | Hugging Face, librería MLX | No publicados |
| zenlm/zen7-35b-a3b-mlx-8bit | No verificado | No disponible en la información | Apache-2.0 | Hugging Face | No publicados |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Ausencia total de benchmarks: la model card confirma que ningún informe de evaluación acompaña a estos pesos, por lo que el rendimiento en tareas concretas es desconocido.
- Contexto declarado frente a contexto efectivo: la ventana de 1.048.576 posiciones es un límite de configuración y la propia documentación advierte que no implica calidad de recuperación en esa longitud.
- Tamaño de pesos no verificado: la ficha de Hugging Face indica que el recuento de parámetros no está verificado; no debe inferirse VRAM ni tamaño real de pesos a partir de él.
- Certificación de formato emparejado sin verificar: el repositorio declara que la certificación paired-format permanece sin verificar, lo que afecta a despliegues que exijan paridad entre formatos.
- Ficheros de terceros: la página de modelo enlaza a los ficheros de `zenlm/...` para `SHA256SUMS`, `LICENSE` y `NOTICE`; conviene confirmar que esos enlaces resuelven dentro del repo de luxfi antes de usarlos en una auditoría.
- Idiomas limitados: inglés y chino; no hay declaración de calidad en castellano ni en otras lenguas.
- Riesgo de alucinación: no se publica evaluación de factualidad ni de tasas de alucinación, por lo que no hay evidencia para uso en dominios sensibles sin filtrado posterior.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Dependencia de MLX: el formato está ligado a Apple Silicon; su uso en infraestructura x86 o con GPU NVIDIA no está soportado por este paquete.
- Alcance de la licencia: Apache-2.0 permite uso comercial, pero la vertiente de "verifiable on-chain inference" y la atestación post-cuántica asociadas a Lux Network no se detallan en cuanto a obligaciones de red o de dependencia de nodos.

## Enlaces
- Hugging Face: https://huggingface.co/luxfi/zen7-35b-a3b-mlx-8bit
- Modelo canónico: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Manifiesto de empaquetado: https://huggingface.co/luxfi/zen7-35b-a3b-mlx-8bit/blob/main/zen7_mlx_manifest.json
- Índice de tensores: https://huggingface.co/luxfi/zen7-35b-a3b-mlx-8bit/blob/main/model.safetensors.index.json
- Configuración: https://huggingface.co/luxfi/zen7-35b-a3b-mlx-8bit/blob/main/config.json
- Pesos de recurrencia: https://huggingface.co/luxfi/zen7-35b-a3b-mlx-8bit/blob/main/extras/zen7_loop_weights.safetensors
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/NOTICE
- Lux Network: https://lux.network
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
