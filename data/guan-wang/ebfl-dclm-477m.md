# guan-wang/EBFL-DCLM-477M

## Resumen

EBFL-DCLM-477M es un modelo de lenguaje de 477 millones de parámetros (477.437.441 exactamente) desarrollado por guan-wang dentro del proyecto OpenEBFM, que implementa un paradigma de entrenamiento denominado Energy-based Foundation Learning (EBFL). A diferencia de los modelos autorregresivos convencionales, combina un backbone Transformer con una cabeza de energía y una cabeza generativa, y se distribuye con la tarea de rellenado de máscaras (fill-mask) en el pipeline de Transformers.

El modelo se ha preentrenado sobre DCLM-Baseline con 10.000 millones de tokens, una de las mezclas de datos abiertas más utilizadas para evaluar la escalabilidad de arquitecturas de lenguaje. Su configuración interna, etiquetada como `d20`, consta de 20 bloques Transformer, dimensión de embedding de 1280 y 10 cabezas de atención, con una longitud de contexto de 2048 tokens y un vocabulario de 32.768 entradas.

Su relevancia radica en que acompaña al artículo *Evidence for Scalable Energy-based Foundation Learning*, que propone una alternativa basada en energía frente al modelado autorregresivo estándar. Al publicarse bajo licencia MIT y con pesos en safetensors junto a código remoto de arquitectura personalizada, sirve como referencia reproducible para investigadores interesados en paradigmas de aprendizaje no convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Transformer + cabeza de energia + cabeza generativa (`d20`), arquitectura personalizada con `custom_code` |
| Parametros totales | 477.437.441 (477M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |
| Bloques Transformer | 20 |
| Dimension de embedding | 1280 |
| Cabezas de atencion | 10 |
| Tamano de vocabulario | 32768 |
| Tamano del repositorio | 1,9 GB |
| Biblioteca | transformers (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura, denominada EBFL (Energy-based Foundation Learning), utiliza un backbone Transformer de 20 bloques con dimensión de embedding 1280 y 10 cabezas de atención, al que se añaden dos cabezas: una cabeza de energía y una cabeza generativa. El modelo se etiqueta como `fill-mask`, lo que indica que su interfaz principal de inferencia es el rellenado de tokens enmascarados, coherente con un enfoque de modelado basado en energía en lugar de la predicción autorregresiva clásica. La implementación reside en archivos de código remoto (`modeling_ebfm.py` y `configuration_ebfm.py`), por lo que requiere `trust_remote_code=True` para cargarse.

El preentrenamiento se realizó sobre DCLM-Baseline con 10.000 millones de tokens, en una única etapa de pre-training según la model card. No se documentan etapas de ajuste fino supervisado, RLHF ni DPO, ni detalles sobre la composición exacta del dataset más allá de la referencia a DCLM-Baseline. Tampoco se especifican innovaciones concretas como decodificación especulativa o atención lineal; la principal novedad declarada es el propio paradigma de aprendizaje basado en energía, respaldado por el artículo asociado. El repositorio incluye además `token_bytes.pt` para evaluación de bits por byte (BPB) y un tokenizador serializado en `tokenizer.pkl`.

## Capacidades

- Rellenado de máscaras (fill-mask) sobre secuencias de hasta 2048 tokens.
- Modelado de lenguaje mediante un paradigma basado en energía con cabeza generativa.
- Evaluación de bits por byte (BPB) gracias a los recursos de tokenizador incluidos en el repositorio.
- Tokenización compatible con `AutoTokenizer` y `tiktoken` (dependencia declarada en el inicio rápido).
- Ejecución en CPU o GPU con `torch` y `transformers`.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponibles según la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).

## Casos de uso

- Investigación en paradigmas de aprendizaje basados en energía: el modelo sirve como referencia reproducible para comparar EBFL frente a modelos autorregresivos de tamaño similar entrenados sobre DCLM-Baseline con el mismo presupuesto de 10.000 millones de tokens.
- Evaluación de escalabilidad: al ser el modelo `d20` de la familia EBFL, permite medir cómo escala el rendimiento con el tamaño del backbone dentro de la misma línea de trabajo.
- Rellenado de texto enmascarado en tareas de lenguaje: su pipeline `fill-mask` lo hace adecuado para experimentos de recuperación de tokens ocultos en secuencias de hasta 2048 tokens.
- Reproducción de experimentos académicos: los archivos `token_bytes.pt` y el tokenizador permiten recalcular métricas de BPB y comparar con los resultados del artículo.
- Prototipado con código remoto de Transformers: útil para desarrolladores que quieran integrar arquitecturas personalizadas en pipelines existentes usando `AutoModelForMaskedLM` con `trust_remote_code`.
- Línea base para modelos híbridos o basados en energía: sirve como punto de partida para experimentos de ajuste o comparación con arquitecturas MoE o SSM en el mismo rango de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,9 GB de pesos, más overhead de activaciones y el código remoto; se recomienda al menos 3-4 GB de VRAM para uso cómodo.
- En fp16/bf16: alrededor de 1 GB de pesos, por lo que cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores.
- En CPU: viable gracias a los 477M de parámetros, con latencias mayores y sin cifras oficiales.
- GPU recomendadas para experimentación a mayor escala: A100, H100 o L40S; para inferencia individual, cualquier GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el método documentado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura personalizada con código remoto es probable que requiera adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFL-DCLM-477M | 477M | 2048 | Energy-based Foundation Learning | MIT | Hugging Face, código remoto |
| Alternativas comparables en la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma familia EBFL ni de referencias cuantitativas frente a modelos autorregresivos de tamaño similar, por lo que la comparativa queda limitada a los datos del propio modelo.

## Limitaciones y advertencias

- El modelo solo ha pasado por pre-training sobre DCLM-Baseline (10.000 millones de tokens); no consta ajuste por instrucciones, RLHF ni DPO, por lo que su comportamiento en tareas de conversación o instrucciones no está garantizado.
- La arquitectura es personalizada y requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisar `modeling_ebfm.py` y `configuration_ebfm.py` antes de usarlo en producción.
- La longitud de contexto está limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- No hay benchmarks publicados en la información disponible, lo que impide evaluar su calidad frente a alternativas.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero esperables en un modelo de 477M preentrenado solo sobre datos web.
- Aunque la licencia MIT permite uso comercial sin restricciones, la ausencia de documentación sobre sesgos, idiomas y rendimiento limita su idoneidad para producción sin evaluación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/guan-wang/EBFL-DCLM-477M
- Repositorio de código: https://github.com/datamllab/openebfm
- Colección EBFL Models: https://huggingface.co/collections/guan-wang/ebfl-models
- Colección EBFL Data: https://huggingface.co/collections/guan-wang/ebfl-data
