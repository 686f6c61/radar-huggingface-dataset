# mecattaf/Ternary-Bonsai-2.5-27B-Bonaire-Prepared

## Resumen

Ternary Bonsai 2.5 27B Bonaire Prepared es un artefacto de preparación offline publicado por el usuario mecattaf a partir del modelo prism-ml/Ternary-Bonsai-2.5-27B-GGUF. No se trata de un modelo nuevo ni de un reentrenamiento: el repositorio preserva los pesos completos del modelo original en un formato reversible denominado BONAIRE-PREPARED-WEIGHTS-1, pensado para su eventual ejecución sobre la GPU Liverpool de la PlayStation 4 original (2013) y la cadena de herramientas Bonaire gfx704. El checkpoint declara la arquitectura GGUF `qwen35`, aunque su linaje procede de la familia Qwen3.8.

La relevancia de esta publicación es fundamentalmente de investigación: documenta cómo descomponer y reconstruir bit a bit un GGUF cuantizado ternario, verificando cada tensor, metadatos, alineación y byte final. El propio autor advierte que el repositorio contiene pesos (`contains_weights: true`) pero no soporta inferencia (`inference_supported: false`) ni está cualificado para consola (`console_qualified: false`). Se distribuye en dos variantes, PTQ1_0 y PQ2_0, con un tamaño de repositorio de 13,3 GB y licencia Apache-2.0 heredada del modelo upstream.

Por tanto, debe evaluarse como material de referencia para ingeniería de formatos y portabilidad de pesos, no como un modelo listo para producción. No hay pipeline declarado, ni idiomas documentados, ni resultados de benchmarks asociados a esta publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GGUF con arquitectura declarada `qwen35` (linaje Qwen3.8) |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el runtime aplica un suelo de validación de 16K) |
| Tipos de cuantizacion | Ternaria: PTQ1_0 y PQ2_0 (variantes publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos upstream); herramientas de ingeniería GPL-3.0 |
| Formato de pesos | `BONAIRE-PREPARED-WEIGHTS-1` (weights.bin + weights.index.json + source.header.bin + source.padding.bin) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 27B parámetros cuantizado en formato ternario, distribuido originalmente como GGUF con arquitectura declarada `qwen35`. Esta publicación no entrena ni recuantiza: aplica un proceso de preparación reversible que descompone el GGUF original en cuatro cargas útiles (tensores, índice offline `BNR-WEIGHT-IDX-1`, cabecera original y relleno de alineación) y permite reconstruir el fichero completo, incluyendo cada tensor, metadatos, huecos de alineación y byte final. Las matrices PTQ1_0 pueden emplear un layout de preparación verificado de 64 filas, mientras que Maple TQ1_0 dispone de su propio códec e interleave; el resto de códecs conservan los bloques fuente exactos.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO en la información disponible. La innovación técnica destacable es el propio formato de preparación y su verificación criptográfica: cada variante incluye un `verification.json` con el resultado real de reconstrucción y los hashes de las herramientas, y el repositorio raíz incluye `checksums.json` que vincula todos los ficheros subidos. El índice offline no sustituye al índice ejecutable `BNR-MODEL-IDX-1`, que sigue siendo necesario para un grafo ejecutable.

## Capacidades

- Preservación y reconstrucción bit a bit del GGUF original (tensores, metadatos, alineación y byte final).
- Verificación de integridad mediante SHA256 por variante y checksums globales del repositorio.
- Soporte de dos códecs ternarios diferenciados: PTQ1_0 (con layout de 64 filas) y PQ2_0.
- Retención de los bytes del tokenizer original (no constituyen una implementación funcional del tokenizer).
- Integración prevista con la cadena de herramientas Bonaire gfx704 para la GPU Liverpool de PS4.
- No soporta inferencia directa: no hay grafo ejecutable, ni comando de ejecución, ni integración de chat-template.
- No hay capacidades declaradas de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación de formatos de cuantización ternaria: permite estudiar cómo se estructuran los bloques PTQ1_0 y PQ2_0 y comparar sus layouts sin depender del GGUF original.
- Auditoría de integridad de pesos: el flujo `prepare_weights.py verify` sobre una variante descargada permite comprobar la reconstrucción exacta del fichero fuente en un host de preparación.
- Desarrollo de toolchains de ejecución embebida: sirve como entrada controlada para construir el índice ejecutable `BNR-MODEL-IDX-1` y el grafo completo en Bonaire gfx704.
- Estudio de portabilidad a hardware de consola de 2013: documenta los requisitos de residencia (pesos, KV en FP16, estado recurrente en FP32 y reserva del sistema operativo) para la GPU Liverpool.
- Reproducibilidad de publicaciones: los hashes de herramientas y fuentes fijadas en `engine-source.json` permiten replicar el proceso de preparación en otro entorno.
- Formación y docencia sobre serialización de modelos: el desglose en cabecera, relleno, tensores e índice es un caso práctico de ingeniería de formatos binarios.
- Base para experimentos de cuantización extrema: al conservar los bits de escala y los valores originales, permite analizar el impacto del truncamiento ternario sin alterar el artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no existe ninguna afirmación de throughput, comportamiento térmico, ajuste de memoria ni ejecución en consola original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor solo menciona que se requiere un presupuesto de residencia completo para pesos, KV en FP16, estado recurrente en FP32 y reserva del sistema operativo.
- GPU objetivo: GPU Liverpool de la PlayStation 4 original (2013), mediante la cadena Bonaire gfx704.
- GPU consumer: no disponible; no se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU de propósito general.
- Opciones de despliegue: no hay comando de inferencia listo para usar; el flujo documentado es únicamente `python3 packages/prepare_weights.py verify /ruta/a/variante` en el host de preparación.
- Latencia y throughput: no disponibles; el autor declara explícitamente que no realiza afirmaciones al respecto.
- Tamaño en disco: 13,3 GB de repositorio; los GGUF fuente pesan 5.993.834.848 bytes (PTQ1_0) y 7.253.354.848 bytes (PQ2_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Bonaire-Prepared | 27B | no disponible | Ternaria PTQ1_0 / PQ2_0 (formato preparado) | Apache-2.0 | Pesos preparados, sin inferencia |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B | no disponible | Ternaria PTQ1_0 / PQ2_0 (GGUF) | Apache-2.0 | GGUF original |
| Garlic 9B (mencionado en la model card) | 9B | no disponible | no disponible | no disponible | no disponible |

La model card advierte que este checkpoint no debe tratarse como equivalente en grafo al modelo Garlic de 9B, pese a la comparación implícita. No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No soporta inferencia: `inference_supported: false`; no hay grafo ejecutable, tokenizer funcional ni chat-template integrados.
- No está cualificado para consola: `console_qualified: false`; faltan comprobaciones numéricas de extremo a extremo y cualificación por consola.
- El índice offline `BNR-WEIGHT-IDX-1` no sustituye al índice ejecutable `BNR-MODEL-IDX-1`, necesario para un despliegue real.
- Los bytes del tokenizer retenidos no constituyen una implementación del tokenizer.
- La arquitectura declarada (`qwen35`) no coincide con el linaje real (Qwen3.8), lo que puede inducir a error si se asume equivalencia de grafo.
- No hay datos de sesgos, alucinación ni comportamiento multilingüe, ya que no se ha ejecutado el modelo en esta publicación.
- La licencia Apache-2.0 cubre los pesos upstream; las herramientas de ingeniería son GPL-3.0 y se referencian por separado, sin relicenciarse en esta model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-04; no hay evidencia de uso o validación por terceros.
- El runtime mantiene un suelo de validación de 16K de contexto, pero no se documenta la longitud de contexto nativa del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mecattaf/Ternary-Bonsai-2.5-27B-Bonaire-Prepared
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Motor Bonaire: https://github.com/mecattaf/bonaire-engine
