# Mihai-LeanZero/Hy4-flash-MLX-6bit-LeanZero

## Resumen

Hy4-flash-MLX-6bit-LeanZero es una conversión a 6 bits en formato MLX del modelo Hy4-flash de Tencent, preparada por LeanZero para su ejecución sobre Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 218.938.886.165 parámetros totales según los safetensors publicados (155.500 millones de parámetros de texto más 63.500 millones en las tablas Engram, según cifras de Tencent), de los que aproximadamente 11.300 millones están activos por token. Esta build ocupa 239,00 GiB en disco y es solo texto: no incluye el codificador de visión.

La relevancia de esta ficha es doble. Por un lado, documenta un proceso de cuantización poco habitual: las tablas Engram se mantienen en BF16 sin cuantizar (118,20 GiB), los expertos enrutados se cuantizan a 6 bits con cuantización afín de MLX y grupo de 64, y las capas de atención, expertos compartidos y proyecciones laterales quedan en 8 bits. Por otro, el autor advierte de que ningún software público carga esta build: mlx-lm 0.32.2 no incluye el modelo `hy_v4_flash` y solo se ha ejecutado con el motor propietario de LeanZero, no publicado.

El resultado es un artefacto pensado para quienes portan Hy4-flash a MLX y como registro de las mediciones realizadas, no como un modelo listo para producción. No cabe en un Mac de 128 GB: se ejecutó dividido en dos Mac Studio M5 Max de 128 GB unidos por Thunderbolt 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tablas Engram; solo texto en esta build |
| Parametros totales | 218.938.886.165 (safetensors); 155.500 millones de texto + 63.500 millones en tablas Engram según Tencent |
| Parametros activos | 11.300 millones de texto por token (cifra de Tencent) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (expertos enrutados), 8 bits (atención, expertos compartidos, proyecciones laterales de expertos, MLP densa, proyección de consulta de índice), BF16 (tablas Engram, embedding de tokens, normas, router, proyecciones de índice restantes), float32 (cabeza de salida y tensores pequeños); grupo de 64 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (layout MLX), 148 archivos de pesos, 239,00 GiB en disco |

## Arquitectura y entrenamiento

Hy4-flash es un modelo de mezcla de expertos de Tencent con una peculiaridad estructural: además de los parámetros de texto, incorpora tablas Engram de 63.500 millones de parámetros que LeanZero conserva en BF16 en esta build. El modelo original incluye un codificador de visión (`vit.*`, 0,87 GiB en BF16) y capas draft integradas (`model.dfly_layers.*`, 1,58 GiB en BF16), ambas excluidas de esta conversión. Tencent publica además un drafter separado, AngelSlim/Hy4-flash-DFly2-B6, que el autor no ha probado con esta build.

No hay fine-tuning, merging ni datos de calibración: los pesos son los de Tencent en BF16, redondeados a menos bits. El conversor descargó el repositorio oficial y verificó los 148 archivos de pesos contra los hashes sha256 publicados por el Hub, con 0 discrepancias. La cuantización es afín de MLX con grupo de 64. La decisión de mantener las tablas Engram en BF16 se justifica con una prueba previa sobre 87 posiciones: cuantizar solo esas tablas a 8 bits, con todo lo demás en BF16, redujo la coincidencia del token superior con BF16 al 83,9% (divergencia KL media 0,146), mientras que cuantizar solo los expertos a 6 bits la mantuvo en el 96,6% (KL 0,023).

Los archivos modificados son todos los `*.safetensors` (nuevos, en layout MLX), `model.safetensors.index.json` (nuevo) y `config.json` (con las claves `quantization`, `quantization_config` y `modification_notice` añadidas). El resto de archivos son de Tencent byte a byte: `LICENSE`, `chat_template.jinja`, `generation_config.json`, `processor_config.json`, `tokenizer.json` y `tokenizer_config.json`.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, aunque el modelo base es un MoE de propósito general.
- Capacidades de visión: el modelo base las tiene, pero esta build no incluye el codificador de visión, por lo que no están disponibles.
- Mode de pensamiento: el autor indica que el "thinking" estaba desactivado en todas las peticiones de sus pruebas; no se documenta su funcionamiento en esta build.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está poblado.
- Decodificación especulativa: las capas draft integradas se excluyeron de esta build y el drafter externo de Tencent no se ha probado con ella.

## Casos de uso

- Portabilidad de Hy4-flash a MLX: esta build sirve como referencia de conversión para desarrolladores que implementen el modelo `hy_v4_flash` en mlx-lm o en motores propios, ya que documenta el layout, la política de cuantización por tipo de tensor y los archivos modificados.
- Investigación sobre cuantización de MoE con tablas Engram: el registro de las pruebas de sensibilidad (tablas Engram a 8 bits frente a expertos a 6 bits) es material útil para estudiar qué componentes toleran cuantización agresiva en arquitecturas con tablas de embedding de gran tamaño.
- Evaluación de divergencia respecto a BF16: los datos de coincidencia de token superior, KL y perplejidad permiten calibrar expectativas sobre el impacto de la cuantización en modelos MoE de este tamaño antes de invertir en infraestructura.
- Despliegue distribuido en Apple Silicon: la experiencia de dividir el modelo en dos Mac Studio M5 Max de 128 GB con Thunderbolt 5 es un caso práctico para quienes plantean inferencia distribuida en hardware de Apple.
- Reproducción de mediciones: los cuatro prompts fijos (36, 51, 549 y 2.638 tokens) y el segundo conjunto de cuatro archivos de texto de 1.024 tokens permiten replicar la comparación con un port BF16 propio.
- Archivo y trazabilidad de licencia: el `NOTICE` y la clave `modification_notice` de `config.json` facilitan el cumplimiento de la Tencent Hy License en proyectos que redistribuyan pesos modificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad respecto a su propio port BF16 en MLX, no respecto al código PyTorch de Tencent.

| Métrica | Port BF16 (referencia) | Esta build 6 bits | Build 4 bits |
|---|---|---|---|
| Coincidencia con BF16 en token superior | 100% | 86,9% | 83,2% |
| Divergencia KL media | 0 | 0,335 | 0,478 |
| KL percentil 99 | 0 | 9,40 | 10,07 |
| Perplejidad | 116,6 | 116,6 | 111,0 |

Medición sobre cuatro prompts fijos (36, 51, 549 y 2.638 tokens; 3.274 posiciones), el 29 de noviembre de 2026. El motor ejecuta el índice de atención dispersa en FP8, con puntuaciones dentro de 0,01 de las cifras de índice plano.

Segundo conjunto de prueba, cuatro archivos de texto recortados a 1.024 tokens cada uno (perplejidad BF16 de 5,97):

| Métrica | Esta build 6 bits |
|---|---|
| Coincidencia con BF16 en token superior | 96,1% |
| Divergencia KL media | 0,014 |
| Perplejidad | 5,99 |

Contexto adicional: el propio port BF16 de LeanZero difiere de una referencia float32 en el 10,3% de tokens superiores en esos prompts (KL media 0,225 a 0,242, medido el 24 de noviembre). La división en dos Macs no se evaluó contra BF16; solo se comprobaron las respuestas.

## Requisitos de hardware

- VRAM/espacio en disco: 239,00 GiB en disco. Según el autor, todos los pesos en memoria necesitarían aproximadamente 1 TB (la información se corta en ese punto; el dato exacto de memoria no está disponible).
- No cabe en un único Mac de 128 GB.
- Configuración probada: dos Mac Studio M5 Max de 128 GB cada uno, unidos por un cable Thunderbolt 5, con el modelo dividido por tensor entre ambos.
- GPU NVIDIA: no se documenta soporte; el formato es MLX y está orientado a Apple Silicon.
- Despliegue: solo con el fork propietario del motor Rapid-MLX de LeanZero (rama `lz/hy4-engram-hub`, commit `1bbc8a911`), no público y no incluido en ninguna release de Elzi. mlx-lm 0.32.2 no reconoce el modelo `hy_v4_flash`.
- Latencia y throughput: no disponibles.
- Existe una build hermana de 4 bits (Mihai-LeanZero/Hy4-flash-MLX-4bit-LeanZero), 34,6 GiB más pequeña y mediblemente más alejada del modelo BF16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones de contexto que permitan una comparación rigurosa con alternativas de la misma categoría. La única comparación documentada es con la build de 4 bits del mismo autor y con su port BF16.

| Modelo | Parámetros | Cuantización | Tamaño en disco | Coincidencia con BF16 (token superior) | Licencia |
|---|---|---|---|---|---|
| Hy4-flash-MLX-6bit-LeanZero | 218,9 mil millones | 6 bits / 8 bits / BF16 | 239,00 GiB | 86,9% (test largo), 96,1% (test corto) | tencent-hy-license |
| Hy4-flash-MLX-4bit-LeanZero | 218,9 mil millones | 4 bits (resto no detallado) | 204,4 GiB (34,6 GiB menos) | 83,2% | tencent-hy-license |
| Port BF16 de LeanZero | 218,9 mil millones | BF16 | no disponible | 100% (referencia) | tencent-hy-license |

## Limitaciones y advertencias

- Ningún software público carga esta build: mlx-lm 0.32.2 carece del modelo `hy_v4_flash` y el único motor probado es propietario y no publicado. No es desplegable sin trabajo de portabilidad previo.
- No incluye el codificador de visión (`vit.*`) ni las capas draft integradas (`model.dfly_layers.*`); las capacidades multimodales y de decodificación especulativa del modelo base no están disponibles.
- No cabe en un solo Mac de 128 GB; requiere configuración distribuida que el autor no ha evaluado contra BF16 (solo comprobó respuestas).
- La fidelidad respecto a BF16 es limitada en texto difícil: 86,9% de coincidencia en token superior y KL media de 0,335 en el test largo. La causa de la diferencia entre el test largo y el corto (texto más difícil frente a posiciones más allá de 2.048 tokens con atención dispersa) no está determinada.
- La referencia de comparación es el port BF16 propio del autor, no el código PyTorch de Tencent, y ese port ya diverge de float32 en el 10,3% de tokens superiores.
- Solo se verificó por re-cuantización la igualdad de las capas 0, 1 y 41; el resto de capas no se comprobó de ese modo.
- Licencia `tencent-hy-license`: impone obligaciones de atribución sobre archivos modificados (recogidas en `NOTICE` y `modification_notice`). Es necesario revisar los términos antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe concreto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables por tratarse de un modelo de lenguaje de gran escala sin evaluación publicada en esta build.
- Solo 112 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido y sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/Hy4-flash-MLX-6bit-LeanZero
- Build de 4 bits: https://huggingface.co/Mihai-LeanZero/Hy4-flash-MLX-4bit-LeanZero
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Drafter de Tencent: https://huggingface.co/AngelSlim/Hy4-flash-DFly2-B6
- Sitio de LeanZero: https://leanzero.net
