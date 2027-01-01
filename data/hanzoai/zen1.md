# hanzoai/zen1

## Resumen

Zen 1 (7B) es un modelo de fundación denso de 7.000 millones de parámetros, primera generación de la familia Zen, desarrollado por Hanzo AI, Inc. (San Francisco) junto con la Zoo Labs Foundation. Se publica como cuantización MLX de 4 bits generada a partir de su checkpoint canónico de 16 bits en BF16, pensada para inferencia en Apple Silicon.

Emplea una arquitectura transformer densa con atención de query agrupada (GQA) de 28 capas y dimensión oculta de 3.584, con una ventana de contexto de 32.768 tokens. El repositorio ocupa 5,9 GB repartidos en 4 shards de `.safetensors`, y se licencia bajo Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las obligatorias.

Su relevancia radica en ofrecer un modelo de contexto medio-alto (32K) ejecutable localmente en hardware de Apple mediante `mlx-lm` o `hanzo-engine`, con cuantización de 4 bits (`group_size=64`) y un ecosistema de herramientas propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (Zen 1 Dense GQA Transformer) |
| Parametros totales | 7B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4 shards, 5,85 GB) |
| Libreria | mlx |
| Capas / tamano oculto | 28 capas / 3.584 |

## Arquitectura y entrenamiento

Zen 1 es un transformer denso con atención de query agrupada (GQA), 28 capas y una dimensión oculta de 3.584. La model card no especifica el número de cabezas de atención, la dimensión de la cabeza ni el vocabulario. El modelo original se distribuye en BF16 (16 bits) y la versión de este repositorio es una cuantización affine de 4 bits mediante MLX con `group_size=64`, que reduce el peso a 5,85 GB en 4 shards de safetensors.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Tampoco se detalla el proceso de cuantización más allá de los parámetros de grupo indicados.

## Capacidades

- Generación de texto en inglés y chino, con soporte declarado multilingüe.
- Conversación multi-turno, dado que el pipeline es `conversational` y la etiqueta de pipeline es `text-generation`.
- Ventana de contexto de 32.768 tokens, adecuada para documentos largos y diálogos extensos.
- Ejecución local en Apple Silicon mediante `mlx-lm` y `hanzo-engine`.
- No se declaran capacidades de visión, audio, tool calling, function calling, agentes o modo de razonamiento en la información disponible.

## Casos de uso

- Generación de texto local en Apple Silicon: ejecutando `mlx_lm.generate` o `hanzo-engine serve`, el modelo permite prototipar aplicaciones de generación sin depender de GPU NVIDIA ni de servicios en la nube, gracias a su cuantización MLX de 4 bits.
- Resumen de documentos técnicos: con 32.768 tokens de contexto, puede resumir informes extensos (por ejemplo, especificaciones o documentación de más de 20.000 palabras) en una sola pasada sin trocear el texto.
- Asistentes conversacionales bilingües inglés-chino: el soporte declarado de `en` y `zh` lo hace útil para aplicaciones de atención al cliente en mercados con esos dos idiomas, manteniendo el historial de conversación dentro de la ventana de contexto.
- Procesamiento por lotes offline en un Mac: la cuantización de 4 bits y el formato MLX facilitan ejecutar tareas de generación nocturnas o de backoffice en estaciones de trabajo Apple sin infraestructura adicional.
- Experimentación e investigación sobre cuantización: al publicarse tanto el tamaño (7B) como la configuración exacta de cuantización (`group_size=64`, 4 shards), sirve como caso de estudio reproducible para comparar la calidad de MLX 4-bit frente al checkpoint BF16 original.
- Generación de borradores y texto de relleno en pipelines de edición: puede emplearse como primer generador en un flujo de dos etapas, dejando la revisión final a un segundo modelo o a un revisor humano.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales internos sin las limitaciones de licencias de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM equivalente para inferencia: el repositorio tiene un peso de 5,85 GB en 4 bits; con caché KV y overhead de ejecución, se puede estimar un consumo de memoria de aproximadamente 6-8 GB, aunque no se han publicado cifras oficiales.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; el modelo no está pensado para GPU NVIDIA o AMD en este formato.
- Cabe en GPUs de consumo: sí, en Mac con al menos 8 GB de memoria unificada (no confirmado por el autor; el tamaño de pesos de 5,85 GB es el dato verificable).
- Opciones de despliegue: `hanzo-engine serve --model zenlm/zen1`, `mlx_lm.generate --model zenlm/zen1`, y descarga mediante `hf download`.
- Latencia y throughput: no se han publicado datos.
- Verificación de integridad: el autor recomienda verificar los hashes con `shasum -a 256 -c SHA256SUMS` tras la descarga.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. La model card no referencia modelos alternativos ni benchmarks que permitan una comparación numérica con otros modelos de 7B de contexto 32K. Indicando los datos disponibles:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 1 (7B) | 7B | 32.768 | MLX 4-bit | Apache 2.0 | Hugging Face (hanzoai/zen1) |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado; al ser un modelo entrenado presumiblemente con datos mayoritariamente en inglés y chino, es razonable esperar sesgos de dominio en esos idiomas, pero el autor no lo especifica.
- Riesgo de alucinación: no se ha publicado información ni evaluación al respecto.
- Limitaciones de contexto o idioma: la ventana de 32.768 tokens está declarada, pero no se indica si la longitud efectiva es menor por efectos de atención en los extremos. Solo se declaran inglés, chino y multilingüe, sin desglose de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de licencia y el archivo NOTICE con las atribuciones de terceros.
- Caveat importante para producción: el formato es específicamente MLX 4-bit para Apple Silicon; no hay versión GGUF, AWQ ni GPTQ en la información disponible, lo que impide desplegarlo sin conversión previa en entornos NVIDIA o AMD.
- El modelo tiene 0 descargas y 0 likes en el momento de crear la ficha, y la actualización se realizó el mismo día de su creación; no hay todavía evidencia pública de uso en producción.
- La cuantización de 4 bits con `group_size=64` introduce pérdida de precisión frente al checkpoint BF16 original; el autor no publica métricas de degradación de calidad.
- El recuento de parámetros de la plataforma no está verificado; el tamaño de 7B procede de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen1
- Discord de la organización: no disponible
- Blog comercial: https://hanzo.ai
- Web del modelo: https://zenlm.io
- Fundación: https://zoo.ngo
- Red: https://zoo.network
- Licencia: https://huggingface.co/zenlm/zen1/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen1/raw/main/NOTICE
- LinkedIn CEO: https://www.linkedin.com/in/antje-worring/
- LinkedIn CTO: https://www.linkedin.com/in/zeekay/
