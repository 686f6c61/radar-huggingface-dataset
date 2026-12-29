# CompactAI/Shard2

## Resumen

Shard-2 es un modelo de lenguaje compacto de 49,4 millones de parámetros desarrollado por CompactAI que incorpora un mecanismo de auto-corrección durante la generación. El modelo dispone de un token especial de borrado (`<bs>`, id 4096) que emite para eliminar el token anterior; el texto retractado permanece en el contexto que el modelo lee, pero el usuario solo ve el texto superviviente, lo que permite al modelo revisar un intento abandonado y probar otra cosa.

El modelo parte de una base de 49,4M entrenada con 50.000 millones de tokens de RedPajama v2 (publicada en el mismo repositorio como `Base50M`) y añade la capacidad de borrado mediante tres rondas de entrenamiento de reparación. La arquitectura es un transformer de 20 capas con 8 cabezas de 64 dimensiones, atención de ventana deslizante de 256 tokens y cada sexta capa con atención global sin posición. Su vocabulario es de 4097 tokens (4096 BPE más el token de borrado).

Es relevante como caso de estudio de investigación sobre auto-corrección en modelos pequeños: el autor publica una evaluación rigurosa del efecto de los borrados usando el modelo base como juez, y documenta el coste en capacidad que supone la habilidad de borrado. No obstante, se trata de un reupload de preservación con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 20 capas, 8 cabezas de 64 dimensiones; atención de ventana deslizante de 256 tokens, cada sexta capa global y sin posición |
| Parametros totales | 49.409.537 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (entrenado a 4096) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Modelo en archivo propio de 198 MB (repo de 0,2 GB); no se indica safetensors ni GGUF |
| Vocabulario | 4097 tokens (4096 BPE + token de borrado `<bs>`, id 4096) |
| Tasa de borrado | 5,4% de tokens emitidos a temperatura 0,9; 12,5% a temperatura 1,0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 20 capas con 8 cabezas de 64 dimensiones. La atención usa ventana deslizante de 256 tokens, con cada sexta capa configurada como global y sin codificación posicional. El contexto declarado es de 8192 tokens, aunque el modelo fue entrenado a 4096. El vocabulario consta de 4096 tokens BPE más un token adicional de borrado (`<bs>`) en el id 4096.

El entrenamiento parte de `Base50M`, un modelo de 49,4M entrenado con 50.000 millones de tokens de RedPajama v2. Sobre esa base se añade la habilidad de borrado mediante tres rondas de entrenamiento de reparación: el corpus se reescribe contra los propios errores del modelo, tomando en cada posición la muestra de siguiente token con teacher forcing y, cuando difiere del token del corpus, insertando la muestra errónea seguida de `<bs>` y después el token real. La evaluación del efecto de los borrados la realiza el modelo base (sin token de borrado) puntuando dos versiones del mismo flujo: el texto visible con borrados aplicados y el mismo flujo con los tokens borrados intactos, restringiendo la comparación a los tokens presentes en ambas versiones. Los resultados muestran una ganancia media por token de +0,5447 a temperatura 1,0 (14 de 14 generaciones ayudadas) y +0,3854 a temperatura 0,9 con top-k 100 (10 de 12 ayudadas); las rondas anteriores de la misma receta puntuaron +0,2002 y +0,3048.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de hasta 8192 tokens.
- Auto-corrección mediante token de borrado `<bs>`: elimina el token anterior, manteniendo el texto retractado en el contexto interno.
- Generación con muestreo configurable (temperatura, top-k); el comportamiento de borrado depende de estos parámetros (a top-k 40 y temperatura 0,8 apenas se activa).
- Modo de inspección del flujo: `writer.visible()` (texto final), `writer.raw()` (flujo con borrados marcados) y `writer.deletions()` (recuento de borrados).
- Protección del prompt frente a borrados al inicio de turno mediante el argumento `protected`.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible (no se menciona).

## Casos de uso

- Investigación sobre auto-corrección en modelos pequeños: el modelo permite estudiar empíricamente si los borrados mejoran la calidad de la generación, usando `Base50M` como juez independiente y comparando flujos con y sin borrados aplicados.
- Experimentos de decodificación controlada: ajustando temperatura y top-k se puede activar o desactivar la tasa de borrado (de prácticamente nula a top-k 40, temperatura 0,8 hasta 12,5% a temperatura 1,0), lo que lo hace útil para estudiar el impacto de los parámetros de muestreo en el comportamiento de retractación.
- Prototipado educativo de arquitecturas transformer compactas: con 49,4M de parámetros y un archivo de 198 MB, cabe en memoria de cualquier GPU consumer y permite ejecutar inferencia con un único script (`infer.py`) que incluye su propia copia de la arquitectura y lee la forma desde `config.json`.
- Evaluación de benchmarks de lenguaje en modelos pequeños: el repositorio incluye `bench_one.py` (procedente del repositorio MythosMini) para medir perplejidad de bytes en wiki, BLiMP, ARC-Easy, ARC-Challenge, HellaSwag y PIQA, útil como referencia base para comparar técnicas de entrenamiento.
- Generación de texto con trazabilidad de intentos: el modo `--raw` muestra en corchetes el texto retractado y marca cada borrado, lo que permite auditar qué intentos descartó el modelo en un flujo de generación concreto.
- Estudio de la relación entre capacidad base y habilidades añadidas: el modelo documenta el coste de la habilidad de borrado (72,37 de media en Base50M frente a 70,74 en Shard-2), sirviendo como caso de análisis de compromisos en el ajuste de modelos pequeños.
- Inferencia desde línea de comandos o desde Python: `python infer.py "The capital of France is"` o la clase `Writer` con `generate(prompt, tokens, seed)` permiten integrar el modelo en scripts de experimentación sin dependencias de proyecto adicionales.

## Benchmarks y rendimiento

Resultados publicados por el autor con `bench_one.py` (repositorio MythosMini), batch 64, comparando con el modelo base `Base50M`:

| Benchmark | Base50M | Shard-2 |
|---|---|---|
| Perplejidad de bytes en wiki | 2,182 | 2,403 |
| BLiMP | 80,37 | 79,19 |
| ARC-Easy | 39,60 / 41,40 | 37,60 / 39,00 |
| ARC-Challenge | 18,80 / 21,00 | 18,40 / 22,80 |
| HellaSwag (acc_norm) | 39,40 | 38,40 |
| PIQA (acc_norm) | 57,40 | 56,20 |
| Overall | 72,37 | 70,74 |

Notas del autor sobre la lectura de la tabla: los benchmarks de verosimilitud puntúan texto fijado de antemano, por lo que el modelo no genera durante ellos y el token de borrado nunca puede ayudar, mientras que la probabilidad reservada a ese token sí penaliza. Al puntuar el mismo texto de wiki con la columna de borrado enmascarada se obtiene 2,318 en lugar de 2,403, lo que recupera aproximadamente un tercio de la diferencia; el resto se atribuye a deriva real en los pesos. Añadir una fila de borrado sin entrenar no tiene coste: la base con una fila inicializada a la media añadida puntúa 2,182, 80,37 y 39,60, idéntico a la base.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo del modelo ocupa 198 MB; con 49,4M de parámetros en precisión completa (fp32) serían aproximadamente 200 MB de pesos, y en fp16 unos 100 MB, más las cachés de atención para contexto de hasta 8192 tokens.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: el repositorio proporciona `infer.py`, que importa `torch` y `tokenizers`, incluye su propia copia de la arquitectura y lee la forma desde `config.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se proporcionan comparativas con modelos de terceros en la información disponible. La única comparación documentada es con el modelo base del que deriva, `Base50M`, del mismo autor y publicado en el mismo repositorio:

| Modelo | Parámetros | Contexto | Overall (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base50M | 49,4M | 4096 (entrenado) | 72,37 | MIT | Mismo repositorio |
| Shard-2 | 49,4M | 8192 (entrenado a 4096) | 70,74 | MIT | Mismo repositorio |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Coste en capacidad base: la habilidad de borrado reduce el rendimiento medio de 72,37 a 70,74 y empeora la perplejidad de bytes en wiki de 2,182 a 2,403; el autor lo atribuye al entrenamiento de reparación, no al token adicional.
- Sesgos conocidos: no documentados; el modelo se entrenó con RedPajama v2 y no se detalla la composición del dataset ni sesgos asociados.
- Riesgo de alucinación: los ejemplos de la model card muestran generaciones factualmente incorrectas (por ejemplo, "The capital of France is Nice" o "the village of Kochi"); el mecanismo de borrado no garantiza corrección factual.
- Dependencia de los parámetros de decodificación: a top-k 40 y temperatura 0,8 el modelo rara vez borra; el comportamiento solo se activa en configuraciones de muestreo más permisivas (los valores por defecto de `infer.py` están elegidos para que el borrado esté activo).
- Limitaciones de contexto e idioma: contexto declarado de 8192 tokens pero entrenado a 4096; no se documentan idiomas soportados.
- Licencia: MIT, sin restricciones conocidas para uso comercial, aunque el modelo es un reupload de preservación sin mantenimiento declarado.
- Caveats para producción: es un modelo de 49,4M de parámetros con rendimiento bajo en benchmarks (overall 70,74), sin pipeline declarado, sin descargas ni likes en Hugging Face, y con un formato de pesos propio que requiere el código del repositorio; no se recomienda para aplicaciones en producción sin evaluación adicional.
- El contenido de la model card incluye ejemplos de generaciones con lenguaje soez en el modo raw; conviene filtrar la salida si se expone a usuarios.

## Enlaces

- Hugging Face: https://huggingface.co/CompactAI/Shard2
- Repositorio MythosMini (origen de `bench_one.py`): no disponible como enlace en la información proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles
