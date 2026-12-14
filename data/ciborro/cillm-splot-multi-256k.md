# ciborro/CILLM-Splot-Multi-256K

## Resumen

CILLM-Splot-Multi-256K es un tokenizador multilingüe independiente, no un modelo de lenguaje. Lo desarrolla el usuario ciborro y se publica bajo licencia Apache 2.0 en Hugging Face. Su función es convertir texto UTF-8 en secuencias de identificadores para entrenar y servir modelos de lenguaje, con especial énfasis en polaco, inglés, código, datos de uso de herramientas y matemáticas, además de alemán, francés, español, italiano y latín.

La versión v2 (R8) introduce un vocabulario nuevo de 262.144 identificadores, frente a los 128K de la v1, y no es un reemplazo directo de esta. Emplea el contenedor Unigram de Hugging Face, pero implementa una ruta de mínimo número de tokens en lugar de un modelo Unigram entrenado probabilísticamente: las piezas ordinarias tienen todas puntuación −1 y la segmentación se resuelve por camino más corto. Incluye un alfabeto de bytes reversible que cubre todo UTF-8, sin normalización Unicode ni plegado de mayúsculas.

El tokenizador resulta relevante para quienes entrenan modelos multilingües desde cero y necesitan control explícito sobre la segmentación de dígitos, la indentación, los identificadores de código y los prefijos de llamadas a herramientas. Su diseño prioriza la compresión en bytes por token en diez dominios y la reversibilidad exacta, con validación sobre 1.061 textos de desarrollo y 3.941 textos locales de comparación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level con contenedor Unigram de Hugging Face y segmentación por camino más corto |
| Parámetros totales | No aplica (no es un modelo de lenguaje) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador independiente) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | pl, en, de, es, fr, it, la (más código, matemáticas y datos de tool use) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (librería tokenizers) |

## Arquitectura y entrenamiento

El tokenizador parte de una semilla BPE byte-level de 384K entradas que incluye ranuras reservadas; esa segmentación inicial cubre indentación, identificadores, campos estructurados y prefijos de llamadas. El último 35% del presupuesto de texto permite frases de hasta ocho palabras. Sobre esa semilla se aplica un proceso iterativo de ocho pasadas: cada documento se codifica por separado con el codificador de camino más corto, se cuentan pares adyacentes con un tope de cuatro votos por documento, se añaden 16.384 piezas nuevas por pasada y se vuelve a codificar, hasta alcanzar un vocabulario candidato de 512K. Los pares nunca cruzan límites de documento ni de dígitos.

La poda final reduce el vocabulario a 256K. El coste de eliminar una pieza se estima como su uso con tope por documento multiplicado por las piezas extra necesarias para deletrearla de forma aislada; el uso se recalcula tras cada lote y se protegen los bytes y los grupos decimales. El tope de cuatro votos solo afecta al entrenamiento. Los 262.144 identificadores se descomponen en 256 bytes, 260.784 piezas aprendidas, 100 pares decimales, 1.000 triples y cuatro identificadores reservados (`<pad>`, `<bos>`, `<eos>`, `<unk>`, en ese orden, a partir de 262140), que no funcionan como matchers de tokens añadidos. Los datos de entrenamiento suman 668.461 documentos completos y 2.498.897.770 bytes antes de separadores, con una semilla de selección 51 y una composición aproximada de 40% polaco, 20% inglés, 15% código, 8% tool use, 4% cada uno de alemán, francés y español, 3% matemáticas y 1% cada uno de italiano y latín.

## Capacidades

- Codificación y decodificación reversible de texto UTF-8 en siete idiomas (pl, en, de, es, fr, it, la).
- Segmentación específica de código: indentación, identificadores y campos estructurados.
- Manejo de prefijos de llamadas a herramientas (tool use) gracias a la inclusión de datos Toucan y Hermes en el entrenamiento.
- División de secuencias de dígitos ASCII en triples desde la derecha, conservando ceros iniciales: `0000123` se divide en `0 | 000 | 123`.
- Alfabeto de bytes reversible sin normalización Unicode ni plegado de mayúsculas.
- Sin espacio de prefijo automático ni inserción de tokens especiales; el consumidor debe gestionar BOS/EOS de forma explícita.
- Piezas capaces de cruzar límites de palabra, puntuación y línea.
- Validación de decodificación exacta en 1.061 textos de desarrollo y 3.941 textos locales de comparación con HF Tokenizers 0.23.3.

## Casos de uso

- Entrenamiento de modelos multilingües desde cero: el tokenizador ofrece un vocabulario de 256K con cobertura equilibrada de polaco, inglés y lenguas romances, adecuado para modelos que necesitan compresión alta en bytes por token sin depender de un vocabulario preentrenado.
- Modelos especializados en código: la semilla BPE y la composición del corpus (15% código) permiten segmentar indentación, identificadores y estructuras de control de forma más eficiente que un tokenizador genérico.
- Sistemas con tool calling: la inclusión de datos Toucan y Hermes y el tratamiento de prefijos de llamadas facilitan la representación de invocaciones de funciones dentro de la secuencia.
- Procesamiento de matemáticas y razonamiento numérico: la división de dígitos en triples y la protección de grupos decimales durante la poda reducen la fragmentación de cantidades y expresiones.
- Investigación en tokenización comparada: al publicar mediciones de bytes/token por dominio y comparaciones locales, sirve para estudiar el efecto de la segmentación en la calidad del modelo.
- Despliegue de pipelines de evaluación multilingüe: la reversibilidad exacta y la ausencia de tokens especiales insertados permiten codificar cada documento de forma independiente para evaluaciones reproducibles.
- Corpus jurídicos o históricos con latín e italiano: la inclusión de estas lenguas en el entrenamiento cubre casos de digitalización de textos clásicos o administrativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la selección se hizo con la media de bytes UTF-8 por token en un panel exploratorio de diez dominios, no por posición oficial en leaderboards, y que no se reclama ningún resultado oficial de SlayerLab. Las mediciones disponibles son de decodificación exacta y coincidencia de recuentos de tokens en 1.061 textos de desarrollo y 3.941 textos locales, no de calidad de modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el tokenizador es una estructura de datos en CPU.
- GPU recomendadas: no aplica; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y el vocabulario de 262.144 piezas se carga en memoria principal.
- Opciones de despliegue: librería `tokenizers` de Hugging Face (versión 0.23.3 validada), implementación nativa de referencia en C++20 con OpenMP e ICU, y exportación mediante `splot_unigram.py`.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la implementación y del tamaño del lote.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CILLM-Splot-Multi-256K | 262.144 | pl, en, de, es, fr, it, la | Apache 2.0 | tokenizer.json | Segmentación por camino más corto, sin normalización Unicode |
| CILLM-Splot-Multi-128K (v1) | 131.072 (implícito) | pl, en, de, es, fr, it, la | Apache 2.0 | tokenizer.json | Versión anterior; la v2 no es reemplazo directo |
| Tokenizadores BPE multilingües genéricos | Variable | Variable | Variable | Variable | No disponibles en la información proporcionada |

No se dispone de datos de comparación con otros tokenizadores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo segmenta y reconstruye cadenas.
- La v2 no es un reemplazo directo de la v1 de 128K; los identificadores no coinciden entre versiones.
- HF y la implementación nativa de referencia pueden elegir identificadores distintos en rutas de igual longitud; debe usarse la misma implementación para entrenar y servir.
- Los identificadores reservados `<pad>`, `<bos>`, `<eos>` y `<unk>` no son matchers de tokens añadidos: sus deletreos literales en el texto se codifican de forma normal, y el consumidor debe gestionar BOS/EOS explícitamente.
- Sin normalización Unicode ni plegado de mayúsculas, lo que puede producir diferencias frente a tokenizadores que sí normalizan.
- Las piezas aprendidas pueden incluir fragmentos verbatim, especialmente plantillas repetidas, con el consiguiente riesgo de memorización de cadenas.
- Existe solapamiento a nivel de fuente con benchmarks de SlayerLab (Wikipedia y contenido Wikimedia en DynaWord); el cribado no puede excluir todo solapamiento, especialmente en cadenas cortas, plantillas comunes o material copiado.
- El panel de desarrollo se usó repetidamente y el test final retenido no se puntuó; la compresión por sí sola no garantiza calidad de modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el paquete no distribuye los corpus de entrenamiento ni incluye la selección y adquisición de fuentes.
- No se debe usar el codificador BPE rankeado sobre el vocabulario podado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciborro/CILLM-Splot-Multi-256K
- Tokenizador v1 de 128K: https://huggingface.co/ciborro/CILLM-Splot-Multi-128K
- Inventario de fuentes, revisiones, checksums y términos: sources.json (referenciado en la model card)
- Mediciones de validación: measurements.json (referenciado en la model card)
