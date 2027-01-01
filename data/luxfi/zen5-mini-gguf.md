# luxfi/zen5-mini-gguf

## Resumen
`luxfi/zen5-mini-gguf` es un repositorio de documentación y metadatos publicado por el usuario `luxfi`, etiquetado como edición Lux Network ("Lux Edition") del modelo `zenlm/zen5-mini-gguf` de Zen LM (Hanzo AI / Zoo Labs Foundation). Se presenta como una distribución de cómputo de IA "soberana" pensada para nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain. El repositorio declara explícitamente que **no aloja archivos de pesos GGUF** en el momento de su publicación.

La model card indica que la referencia upstream es `MiniMax-M2.5` y que los pesos "vivos" de Zen 5 (9B parámetros, en formato MLX 4 bits) están disponibles en otro repositorio, `zenlm/zen5`. Esto convierte a `luxfi/zen5-mini-gguf` en una ficha fundamentalmente especificativa: útil para conocer atribución, licencia y trazabilidad de digest SHA-256, pero no para ejecutar el modelo directamente.

Su relevancia es limitada en términos prácticos: sin pesos descargables, sin idiomas declarados y con 0 descargas y 0 likes, su interés principal es documental y de gobernanza de cadena (verificación de artefactos y licencia Apache-2.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura; referencia upstream MiniMax-M2.5) |
| Parámetros totales | no disponible en este repositorio (la model card menciona 9B para los pesos de `zenlm/zen5` en MLX 4-bit) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF según el nombre y las etiquetas del repositorio; no se publican archivos de pesos en este repo |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | sin archivos de pesos en este repositorio; se declara GGUF como formato del upstream y MLX 4-bit para `zenlm/zen5` |

## Arquitectura y entrenamiento
No se proporciona información sobre la arquitectura interna (tipo de transformer, atención, capas, mecanismos de mezcla de expertos o estado recurrente) en la model card de este repositorio. Tampoco se detallan datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otra etapa de alineamiento.

La única indicación estructural relevante es la relación de linaje: el repositorio se declara un finetune derivado de `zenlm/zen5-mini-gguf`, y la referencia upstream se identifica como `MiniMax-M2.5` en el archivo NOTICE. Los pesos descargables de Zen 5 en MLX 4-bit se redirigen a `zenlm/zen5`, que es donde habría que consultar detalles de arquitectura y entrenamiento.

## Capacidades
- El repositorio no documenta capacidades funcionales del modelo: no se describen generación de texto, razonamiento, código, matemáticas ni visión.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se especifican capacidades multilingües; el campo de idiomas figura como no disponible.
- No se documentan capacidades especiales (modo de razonamiento, visión, audio u otras).
- Lo único verificable es su función como artefacto de gobernanza: metadatos de especificación, atribución y verificación de integridad mediante SHA-256.

## Casos de uso
- Verificación de integridad de artefactos: el repositorio publica un archivo `SHA256SUMS` que permite comprobar digests de ficheros antes de desplegarlos en nodos de infraestructura, evitando artefactos manipulados en una cadena de suministro de modelos.
- Trazabilidad de linaje de modelos: equipos de cumplimiento pueden auditar la cadena `MiniMax-M2.5` → `zenlm/zen5-mini-gguf` → `luxfi/zen5-mini-gguf` usando el NOTICE y la relación `base_model_relation: finetune`.
- Registro de licencias en pipelines de MLOps: al declarar Apache-2.0 de forma explícita, permite que un escáner de licencias automatice la aprobación o el bloqueo de un modelo en un catálogo interno.
- Documentación de nodos L0/L1 de Lux Network: sirve como referencia de especificación para operadores que despliegan nodos con atestación post-cuántica e inferencia verificable on-chain.
- Base para un catálogo de modelos "soberanos": organizaciones que quieran inventariar distribuciones regionales o de red propia pueden usar esta ficha como plantilla de metadatos (tags de edición, red, autoría).
- Punto de entrada a los pesos reales: dado que redirige a `zenlm/zen5` para los pesos MLX 4-bit, funciona como documentación de descubrimiento para desarrolladores que busquen la variante ejecutable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. No hay pesos en este repositorio, por lo que no se puede calcular el consumo de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible. La model card solo menciona formato MLX 4-bit para el modelo hermano `zenlm/zen5`, lo que sugiere ejecución en hardware Apple Silicon, pero no se aportan requisitos de memoria.
- Opciones de despliegue: no disponible para este repositorio. El formato declarado (GGUF) sería compatible con llama.cpp u Ollama si existieran los ficheros, pero no se alojan aquí.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `luxfi/zen5-mini-gguf` | no disponible | no disponible | sin benchmarks publicados | Apache-2.0 | no (solo documentación) |
| `zenlm/zen5-mini-gguf` (upstream) | no disponible | no disponible | sin benchmarks publicados | Apache-2.0 | no confirmada en la información disponible |
| `zenlm/zen5` | 9B (según la model card) | no disponible | sin benchmarks publicados | no disponible | sí, MLX 4-bit |
| `MiniMax-M2.5` (referencia upstream) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias
- El repositorio no contiene pesos: no es ejecutable por sí mismo. Cualquier intento de descargarlo esperando un GGUF funcional fracasará.
- Sin benchmarks ni métricas publicadas, no hay evidencia de calidad, razonamiento o competencia en código.
- No se declaran idiomas soportados, por lo que no se puede asumir un buen rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles; al desconocerse el dataset de entrenamiento, no se puede evaluar el riesgo de sesgo.
- Riesgo de alucinación: no evaluable sin pesos ni benchmarks; debe asumirse el riesgo habitual de un modelo de lenguaje sin alineamiento documentado.
- Restricción de licencia: Apache-2.0 permite uso comercial y modificación con atribución, pero la cadena upstream (`MiniMax-M2.5`) podría imponer condiciones adicionales que deben revisarse en el NOTICE antes de producción.
- La referencia a "atestación post-cuántica" e "inferencia verificable on-chain" es una afirmación del autor sin detalles técnicos ni verificación independiente en la información disponible.
- Repositorio con 0 descargas y 0 likes y creado el mismo día de su actualización: madurez y mantenimiento no contrastados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen5-mini-gguf
- Repositorio upstream: https://huggingface.co/zenlm/zen5-mini-gguf
- Pesos Zen 5 (MLX 4-bit): https://huggingface.co/zenlm/zen5
- NOTICE: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/LICENSE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
- Perfil de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- Perfil de Zach Kelling (Founding CTO): https://www.linkedin.com/in/zeekay/
