# 4lFREDv3/sne-moderator-e01-halo

## Resumen

SNE Moderator E01 es un ajuste fino (SFT) del modelo abierto `openai/gpt-oss-20b` de OpenAI, publicado por el usuario 4lFREDv3 bajo licencia Apache 2.0. Se presenta como la submission del autor a la competición "White Circle Halo" dentro de la categoría ft-gpt-oss, y su propósito declarado es actuar como moderador de contenido con juicios "grounded", es decir, apoyados en evidencia y no en impresiones subjetivas.

El modelo hereda la arquitectura del gpt-oss-20b original: un transformer con mezcla de expertos (MoE) de 21 000 millones de parámetros totales y aproximadamente 3 600 millones activos por token, con ventana de contexto de 131 072 tokens y capacidades de razonamiento con etiquetas think. El ajuste se realizó sobre un conjunto muy reducido de 64 ejemplos adjudicados, lo que lo convierte en un experimento de alineación de bajo coste más que en un modelo de producción generalista.

Su relevancia es doble: por un lado, demuestra que un SFT pequeño y determinista puede mover métricas concretas de moderación (de 1/8 a 6/8 en el panel GIBench v1); por otro, sirve como caso de estudio de reproducibilidad, ya que el autor publica el checkpoint BF16 fijado y enlaza un registro de investigación con el protocolo y los resultados. No obstante, el repositorio no incluye todavía documentación sobre idiomas, cuantizaciones ni pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de openai/gpt-oss-20b |
| Parametros totales | 21 000 millones (aprox., segun el modelo base) |
| Parametros activos | 3 600 millones (aprox., segun el modelo base) |
| Longitud de contexto | 131 072 tokens (segun el modelo base) |
| Tipos de cuantizacion | no disponible en el repositorio (el checkpoint publicado es BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorio `checkpoint/`) |
| Tamano del repositorio | 43,6 GB |
| Modelo base | openai/gpt-oss-20b |
| Datos de ajuste | 64 ejemplos adjudicados (SFT) |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos que activa una fracción reducida de sus 21 000 millones de parámetros por token (en torno a 3 600 millones), lo que permite inferencia relativamente económica para su tamaño total. Conserva la ventana de contexto de 131 072 tokens y el modo de razonamiento con etiquetas think del modelo original, así como su tokenizador y su vocabulario multilingüe.

El entrenamiento consiste en un ajuste supervisado (SFT) sobre 64 ejemplos adjudicados, sin que la model card documente uso de RLHF, DPO ni datos adicionales. El autor indica que el directorio `checkpoint/` contiene el checkpoint E01 "fijado" y que todos los ficheros coinciden con el checkpoint BF16 evaluado, lo que sugiere una intención explícita de reproducibilidad. No se especifican hiperparámetros, composición del dataset, número de tokens de entrenamiento ni estrategia de enmascaramiento; tampoco se documentan innovaciones técnicas propias más allá del ajuste.

## Capacidades

- Generación de texto y razonamiento paso a paso, heredados del modelo base gpt-oss-20b.
- Juicio de moderación "grounded": evaluación de contenido apoyada en evidencia, que es la capacidad que el autor mide en el panel GIBench v1.
- Razonamiento multi-paso con etiquetas think, disponible en el modelo base y presumiblemente preservado tras el ajuste.
- Capacidad de seguir instrucciones y clasificar contenido en categorías de moderación, según el propósito declarado de la submission.
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card, aunque el modelo base lo soporta.
- Capacidades multilingües: no disponibles en la documentación del repositorio; dependen del modelo base.
- Modo de agente autónomo: no documentado en la model card.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo puede clasificar mensajes como aceptables o problemáticos con justificación basada en evidencia, que es exactamente la tarea para la que fue ajustado y evaluado en GIBench v1.
- Revisión de contenido generado por usuarios en plataformas UGC: permite filtrar publicaciones antes de su publicación, aprovechando la ventana de 131 072 tokens para analizar hilos completos con contexto.
- Auditoría de respuestas de otros modelos: dado su enfoque en juicios "grounded", puede emplearse como juez secundario que verifica si una respuesta está respaldada por las fuentes proporcionadas.
- Evaluación de políticas de contenido: sirve para prototipar y comparar rúbricas de moderación en entornos de investigación, ya que el checkpoint es reproducible y la licencia Apache 2.0 permite uso interno sin restricciones.
- Filtrado en pipelines de anotación: integrado en un flujo de etiquetado humano, puede preclasificar casos y reducir la carga de revisores, siempre con supervisión humana dada la escasez de datos de entrenamiento.
- Investigación en alineación de bajo coste: como caso de estudio de SFT con 64 ejemplos, es útil para experimentar con recetas de ajuste y medir su impacto en métricas concretas antes de escalar a datasets mayores.

## Benchmarks y rendimiento

| Benchmark | Modelo base | SNE Moderator E01 |
|---|---|---|
| GIBench v1 (grounded judgment, 8 casos) | 1/8 | 6/8 |
| Repeticiones | no disponible | 3 repeticiones pareadas deterministas |

El autor reporta una mejora de 1/8 a 6/8 en el panel congelado GIBench v1 en tres repeticiones deterministas pareadas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 42-44 GB, coherente con los 43,6 GB del repositorio; requiere GPU con al menos 48 GB (A100 80 GB, H100, L40S).
- Cuantización a 8 bits: aproximadamente 21-22 GB de VRAM; cabe en una RTX 4090 de 24 GB con margen ajustado.
- Cuantización a 4 bits: aproximadamente 11-12 GB de VRAM; cabe en RTX 4080, RTX 4090 y GPUs consumer de 16 GB o más.
- Despliegue recomendado: vLLM o TGI para servidores con GPU de 80 GB; llama.cpp u Ollama para cuantizaciones GGUF en consumer, aunque el repositorio no publica ficheros GGUF.
- Latencia y throughput: no disponibles; dependen del backend y de la cuantización elegida.
- Al ser un MoE con 3 600 millones de parámetros activos, la inferencia es más rápida que un modelo denso de 21 000 millones, pero el requisito de memoria sigue siendo el del total de parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SNE Moderator E01 | 21 000 M (3 600 M activos) | 131 072 | Apache 2.0 | Moderación grounded vía SFT |
| openai/gpt-oss-20b | 21 000 M (3 600 M activos) | 131 072 | Apache 2.0 | Modelo generalista de razonamiento |
| Llama 3.1 8B Instruct | 8 000 M | 131 072 | Llama 3.1 Community | Modelo generalista denso |
| Qwen2.5 14B Instruct | 14 000 M | 131 072 | Apache 2.0 | Modelo generalista denso |

La comparación con el modelo base es la más relevante: SNE Moderator E01 no cambia tamaño ni contexto, sino que especializa el comportamiento en una tarea de moderación concreta. Frente a modelos densos de tamaño similar o inferior, la ventaja del MoE es el menor coste de cómputo por token, a cambio de un mayor requisito de memoria total. No se dispone de comparativas de rendimiento con otros moderadores especializados en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se realizó sobre solo 64 ejemplos, lo que limita la generalización a dominios y estilos no representados en ese conjunto.
- La mejora reportada (1/8 a 6/8) procede de un panel propio de 8 casos; no es evidencia de rendimiento en benchmarks estándar ni en producción real.
- Riesgo de sobreajuste a la rúbrica de GIBench v1 y de que el modelo reproduzca sesgos de los ejemplos adjudicados.
- Riesgo de alucinación en las justificaciones de moderación, especialmente cuando la evidencia es ambigua o el contexto es muy largo.
- No hay documentación sobre idiomas soportados ni sobre comportamiento en castellano; debe validarse antes de usarlo en entornos hispanohablantes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar las condiciones de la competición "White Circle Halo" si se reutiliza el checkpoint.
- No se publican ficheros GGUF ni cuantizaciones listas para usar; el usuario debe generarlas a partir del checkpoint BF16.
- El repositorio no incluye pipeline declarado, por lo que la integración requiere configuración manual.
- No apto como único mecanismo de moderación en producción sin supervisión humana y sin validación con datos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/4lFREDv3/sne-moderator-e01-halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Research Ledger del autor: https://4lfredv3-cell-research-ledger.static.hf.space/#runs/sne-moderator-e01
