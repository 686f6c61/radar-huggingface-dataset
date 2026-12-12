# morel-ai/sporepiece-v1-32k

## Resumen

SporePiece v1 32K es un tokenizador byte-level BPE desarrollado por MoreL AI para modelos de lenguaje bilingües chino-inglés. No se trata de un modelo de lenguaje completo, sino del componente de tokenización que acompaña a la familia de modelos MoreL Flash, orientada a arquitecturas de tiempo lineal. Su vocabulario es deliberadamente compacto (32.768 tokens) y está entrenado sobre una mezcla declarada de documentos en inglés y chino.

El tokenizador emplea BPE a nivel de byte, lo que garantiza que no existan tokens desconocidos (OOV): cualquier secuencia de bytes puede representarse. Esta propiedad es relevante para robustez en producción con texto ruidoso, código o caracteres poco frecuentes. El vocabulario de 32.768 entradas es pequeño en comparación con los 100.000-256.000 tokens habituales en modelos frontera, lo que reduce el tamaño de la matriz de embeddings y puede acelerar ciertas fases del entrenamiento.

La relevancia de esta ficha es acotada: al ser un tokenizador y no un modelo generativo, no dispone de benchmarks, capacidades de razonamiento ni requisitos de VRAM en el sentido habitual. Los datos publicados por el autor son mínimos (sin métricas de compresión, sin comparativas y con cero descargas en el momento de la consulta), por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica; el vocabulario es de 32.768 tokens) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que lo use; el nombre sugiere 32K) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | tokenizer.json (compatible con transformers y tokenizers) |

## Arquitectura y entrenamiento

SporePiece v1 32K es un tokenizador BPE a nivel de byte con un vocabulario de 32.768 tokens y sin tokens desconocidos. El token especial es `<|endoftext|>` con id 0. El formato de salida es `tokenizer.json`, consumible directamente por las librerías `transformers` y `tokenizers` de Hugging Face.

El entrenamiento se realizó sobre 200.000 documentos con una mezcla declarada de 80% inglés (FineWeb-Edu) y 20% chino (Ultra-FineWeb zh). El autor presenta esta proporción como "honesta", en contraste con tokenizadores que sobrerrepresentan ciertos idiomas en el vocabulario. No se han publicado detalles sobre el algoritmo de fusión, la estrategia de normalización Unicode, el tamaño del corpus en tokens ni métricas de compresión (fertility) por idioma. El tokenizador se enmarca en la investigación de MoreL Flash, un modelo de lenguaje de tiempo lineal del mismo autor, pero no se aportan especificaciones de dicho modelo.

## Capacidades

- Tokenización byte-level BPE sin tokens desconocidos: cualquier entrada de bytes se puede codificar.
- Cobertura bilingüe inglés-chino según la mezcla de entrenamiento declarada (80/20).
- Compatibilidad con `transformers` y `tokenizers` mediante `tokenizer.json`.
- Token especial de fin de texto `<|endoftext|>` (id 0).
- No incluye capacidades de generación, razonamiento, código, matemáticas, visión ni tool calling: es exclusivamente un componente de tokenización.
- No se documentan tokens especiales adicionales (chat, relleno, máscara) ni plantillas de conversación.

## Casos de uso

- Preprocesado de corpus bilingües chino-inglés: usar el tokenizador para convertir texto en secuencias de ids antes del entrenamiento de un modelo propio, aprovechando la mezcla 80/20 declarada.
- Investigación en arquitecturas de tiempo lineal: emplearlo como tokenizador de referencia al reproducir o comparar con MoreL Flash.
- Sustitución de tokenizadores de vocabulario grande: en entornos con restricciones de memoria, un vocabulario de 32.768 tokens reduce la matriz de embeddings frente a alternativas de 100K o más.
- Procesamiento de texto ruidoso o multiformato: al ser byte-level, tolera caracteres poco frecuentes, emojis y código sin producir tokens desconocidos.
- Pipeline de evaluación de tokenizadores: usarlo como línea base bilingüe para medir fertilidad y compresión frente a otros tokenizadores.
- Prototipado rápido en Hugging Face: cargarlo con `transformers` o `tokenizers` sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta métricas de compresión (tokens por palabra o por carácter en inglés y chino), comparativas con otros tokenizadores ni datos de velocidad de tokenización.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador se ejecuta en CPU y su huella en memoria es del orden de unos pocos megabytes (vocabulario de 32.768 entradas más tablas de fusión).
- GPU recomendadas: no aplica. El coste relevante es el del modelo que consuma el tokenizador.
- Cabe en cualquier consumer GPU y en CPU: el tokenizador en sí no requiere acelerador.
- Opciones de despliegue: `transformers` y `tokenizers` (Hugging Face); puede integrarse en servidores de inferencia (vLLM, TGI) siempre que el modelo asociado lo soporte.
- Latencia y throughput: no disponibles; dependen de la implementación y del hardware, no se han publicado cifras.

## Comparativa con modelos similares

No se dispone de información sobre tokenizadores comparables en la documentación proporcionada (ni cifras de fertilidad ni de vocabulario de alternativas). Se indica "no disponible".

| Criterio | SporePiece v1 32K | Alternativas |
|---|---|---|
| Tipo | Tokenizador BPE byte-level | no disponible |
| Vocabulario | 32.768 tokens | no disponible |
| Idiomas | en, zh | no disponible |
| Licencia | MIT | no disponible |
| Métricas de compresión | no disponibles | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo tokeniza.
- Cobertura lingüística limitada a inglés y chino; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente en términos de compresión.
- Ausencia de métricas publicadas: no hay datos de fertilidad, compresión ni comparativas que permitan validar la calidad del vocabulario.
- Cero descargas y cero likes en el momento de la consulta: proyecto sin adopción ni validación externa conocida.
- No se documentan tokens especiales de chat, relleno o máscara, lo que puede complicar su uso directo en pipelines de instrucción sin añadirlos manualmente.
- El nombre "32k" puede referirse tanto al tamaño del vocabulario como a una ventana de contexto de 32K; la model card solo confirma el vocabulario, por lo que la longitud de contexto no está verificada.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento (FineWeb-Edu y Ultra-FineWeb zh) si se redistribuye el tokenizador.
- Riesgo de sesgos derivado de la composición del corpus (80% inglés, 20% chino): el vocabulario puede sobrerrepresentar dominios educativos y subrepresentar otros registros.

## Enlaces

- Hugging Face: https://huggingface.co/morel-ai/sporepiece-v1-32k
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este tokenizador.
