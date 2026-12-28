# ambitionmagician/drbrentallenjensen-petrology

## Resumen

`ambitionmagician/drbrentallenjensen-petrology` es un modelo especializado en petrología (rocas ígneas, metamórficas y sedimentarias) publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se construye sobre el modelo base `HuggingFaceTB/SmolLM3-3B` (3.075.098.624 parámetros) mediante un adaptador especializado fusionado en los pesos y cuantizado posteriormente a GGUF Q4_K_M (aproximadamente 1,9 GB). El objetivo declarado es ofrecer explicaciones focalizadas sobre formación de rocas, descripciones de láminas delgadas y comparación de familias de rocas en equipos de consumo sin conexión a internet.

Su relevancia práctica reside en el formato de despliegue: un único archivo GGUF compatible con `llama.cpp` y Ollama, lo que permite ejecutarlo localmente en portátiles modestos y en contextos de campo sin conectividad. El autor lo presenta explícitamente como una demo gratuita, con un kit Pro de pago que añade una biblioteca de referencia offline y ejemplos resueltos. La licencia es Apache-2.0 y el único idioma declarado es inglés (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; no se detalla en la model card) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer decoder-only de 3.075.098.624 parámetros. Sobre esa base se ha aplicado un adaptador especializado en petrología que, segun la model card, se ha fusionado en los pesos del modelo base y posteriormente se ha cuantizado a GGUF Q4_K_M. No se especifican en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineamiento.

El autor reporta un incremento de +0,7335 de F1 medio sobre conjuntos de tokens (mean token-set F1) frente al modelo base en su examen de petrología de validación cruzada, compuesto por ejercicios de tipo plantilla dentro de la distribución de entrenamiento. El propio autor advierte de que una puntuación en ejercicios de entrenamiento no constituye una garantía de rendimiento en campo. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal u otras variantes arquitectónicas.

## Capacidades

- Generación de texto conversacional en inglés sobre temas de petrología: formación de rocas ígneas, metamórficas y sedimentarias.
- Explicación de conceptos geológicos de forma simplificada y comparación entre familias de rocas.
- Interpretación y comentario de descripciones de láminas delgadas.
- Elaboración de ejemplos resueltos paso a paso y generación de preguntas tipo examen.
- Ejecución completamente offline en equipos de consumo mediante GGUF y `llama.cpp`/Ollama.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Estudio de petrología en campo: el modelo se ejecuta localmente en un portátil sin conexión, permitiendo consultar la formación de una roca observada directamente en el afloramiento y comparar familias de rocas sin depender de cobertura móvil.
- Preparación de exámenes universitarios de geología: el modelo genera preguntas tipo test y ejercicios resueltos sobre ciclos de las rocas, clasificación de ígneas y texturas metamórficas, aprovechando su ajuste específico en el dominio.
- Apoyo a la redacción de descripciones de láminas delgadas: como asistente de borrador para estudiantes o técnicos que necesitan estructurar observaciones petrográficas antes de una revisión con un especialista.
- Herramienta de consulta rápida para docentes: generación de explicaciones divulgativas y comparaciones entre tipos de roca para material de clase introductoria.
- Primer filtro en flujos de documentación geológica: borrador de fichas descriptivas de muestras a partir de notas textuales, que luego se validan contra fuentes primarias.
- Demostración de despliegue de modelos especializados en local: caso de referencia para desarrolladores que quieran evaluar el flujo adaptador + fusión + cuantización GGUF sobre un modelo base de 3B parámetros.
- Uso en entornos aislados o con restricciones de privacidad: al no requerir registro ni conexión, puede emplearse en laboratorios con políticas de datos estrictas.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Mean token-set F1 (examen de petrología del autor) | +0,7335 delta frente al modelo base | Ejercicios de tipo plantilla, dentro de la distribución de entrenamiento |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la del examen propio del autor, que no es comparable con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB con la cuantización GGUF Q4_K_M publicada (archivo de 1,9 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; también funciona en CPU. No se requieren A100 ni H100 para esta cuantización.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también en Apple Silicon con memoria unificada.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-petrology`), `llama.cpp` y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-petrology | 3,075B | no disponible | Petrologia (adaptador fusionado) | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3,075B | no disponible en esta ficha | Generalista | Apache-2.0 | HF |
| Otros modelos especializados en geologia de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su propio modelo base, SmolLM3-3B: misma arquitectura y número de parámetros, pero el modelo especializado incorpora el adaptador de petrología fusionado y se distribuye ya cuantizado en GGUF. No se han identificado en la información disponible alternativas especializadas en petrología de tamaño comparable.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un modelo de demostración pequeño y que "puede ser fluido y estar equivocado": riesgo alto de alucinación en contenidos técnicos.
- No sustituye el juicio profesional cualificado, la normativa vigente ni los procedimientos de campo; debe verificarse cualquier dato crítico contra fuentes primarias.
- La métrica de mejora reportada (+0,7335 F1) procede de ejercicios de tipo plantilla dentro de la distribución de entrenamiento y no garantiza rendimiento en situaciones reales.
- Único idioma soportado: inglés. No hay soporte declarado de español.
- No se documenta la longitud de contexto efectiva del modelo.
- No se documentan sesgos específicos más allá de los inherentes al modelo base y al dataset del adaptador, que no se describe.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se ofrece como demo gratuita de un producto Pro de pago; conviene revisar los términos del kit Pro si se pretende integrar en un producto.
- Solo se publica una cuantización (Q4_K_M), lo que puede degradar la precisión respecto al modelo sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-petrology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-petrology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit Pro (Gumroad): https://drbrentallenjensen.gumroad.com/l/zgkaj
