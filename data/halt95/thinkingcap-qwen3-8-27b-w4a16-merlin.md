# halt95/ThinkingCap-Qwen3.8-27B-W4A16-Merlin

## Resumen

ThinkingCap-Qwen3.8-27B-W4A16-Merlin es una cuantización INT4 del modelo bottlecapai/ThinkingCap-Qwen3.8-27B, un fine-tune de Qwen3.8-27B orientado a razonamiento con un consumo de tokens reducido. La publica el usuario halt95 y está empaquetada específicamente para el motor de inferencia Merlin (versión 3.0.2.5), un servidor compatible con la API de OpenAI que el mismo autor mantiene. El checkpoint ocupa unos 16 GiB en disco, lo que permite ejecutar el modelo completo con su ventana de contexto nativa de 262.144 tokens sobre dos o cuatro GPU de 24 GB, en concreto RTX 3090 (arquitectura Ampere, SM86).

La relevancia de esta ficha está en su enfoque de despliegue: no es una cuantización genérica, sino un artefacto ajustado a un motor concreto que combina pesos W4A16 (AWQ para la mayoría de proyecciones, GPTQ para el `lm_head`), caché KV en FP8 E4M3 con escalas estáticas por capa, decodificación especulativa mediante una capa MTP (multi-token prediction) y una arquitectura híbrida que alterna atención completa con capas Gated DeltaNet. El resultado declarado por el autor es de 287 tok/s en decodificación de un solo stream y 997 tok/s agregados con ocho peticiones concurrentes sobre cuatro RTX 3090.

El modelo tiene 27.356.728.560 parámetros totales según los safetensors del repositorio, soporta entrada image-text-to-text (incluye torre de visión en BF16) y se distribuye bajo licencia PolyForm Small Business 1.0.0, no Apache-2.0. Está pensado para inglés y su uso comercial está restringido por esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas, de las cuales 16 de atención completa y 48 con Gated DeltaNet; incluye capa MTP para decodificación especulativa |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | W4A16: INT4 g128 asimétrica (AWQ en feed-forward, atención completa y proyecciones DeltaNet; GPTQ en `lm_head`); embeddings, DeltaNet a/b, conv, norms y torre de visión en BF16; caché KV en FP8 E4M3 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | PolyForm Small Business 1.0.0 (`license: other`) |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM; servido por Merlin 3.0.2.5 |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.8-27B, por lo que hereda una arquitectura híbrida poco habitual: de las 64 capas, 16 usan atención completa y 48 emplean Gated DeltaNet, un mecanismo de estado lineal recurrente que reduce el coste de memoria y cómputo en contextos largos. Esta combinación es la que permite sostener 262K tokens de contexto con una caché KV de 2.012.105 tokens en la configuración de cuatro GPU y de 826.689 tokens en la de dos. El checkpoint incorpora además una capa MTP (multi-token prediction) que actúa como cabeza de borrador para decodificación especulativa; esa capa no tiene cabeza propia y reutiliza el `lm_head`, cuantizado con GPTQ.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune original de BottleCap AI. Lo que sí documenta esta publicación es el esquema de cuantización: INT4 con grupo de 128 y escalas asimétricas para las partes pesadas, BF16 para embeddings, normalizaciones, parámetros de la convolución y la torre de visión, y FP8 E4M3 con escalas estáticas por capa para la caché KV. El motor Merlin añade decodificación especulativa apoyada en la capa MTP y un pool de KV dimensionado para el contexto completo.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable; el autor reporta benchmarks con esfuerzo medio activado.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión mantenida en BF16.
- Razonamiento multi-paso y conversaciones multi-turno gracias a la ventana de 262K tokens.
- Decodificación especulativa mediante capa MTP integrada en el motor Merlin.
- Servidor compatible con la API de OpenAI en `127.0.0.1:8100` mediante el script de arranque de Merlin.
- Capacidades multilingües limitadas: la model card solo declara inglés.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de documentos largos: con 262K tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de código extensas en una sola pasada sin troceado, algo viable en dos RTX 3090 según las pruebas del autor.
- Asistencia sobre repositorios de código: la ventana completa permite cargar varios ficheros y mantener coherencia entre ellos; el despliegue con API compatible con OpenAI facilita integrarlo en herramientas de desarrollo existentes.
- Procesamiento de documentación con imágenes: al aceptar entrada image-text-to-text, sirve para extraer información de capturas, diagramas o páginas escaneadas junto con el texto que las acompaña.
- Razonamiento por lotes en hardware de gama alta de consumo: con 997 tok/s agregados en ocho peticiones concurrentes sobre cuatro RTX 3090, es adecuado para pipelines de clasificación, resumen o extracción que necesiten throughput moderado sin GPU de centro de datos.
- Despliegue en entornos con restricciones de memoria: los 16 GiB de pesos permiten montar el modelo en estaciones con dos GPU de 24 GB, un perfil habitual en laboratorios y equipos de investigación.
- Evaluación de cadenas de razonamiento: el modo thinking con esfuerzo configurable y la decodificación especulativa permiten comparar calidad frente a latencia en tareas de matemáticas o lógica.
- Prototipado de asistentes conversacionales de contexto largo: la caché KV en FP8 y el pool de tokens documentado facilitan mantener sesiones extensas sin reventar la VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son de rendimiento del motor Merlin:

| GPUs | Decodificación, un stream (4K / 262K) | 8 peticiones concurrentes | Prefill (prompt de 100K) | Contexto máximo |
|---|---|---|---|---|
| 4× RTX 3090 | 287 / 274 tok/s | 997 tok/s | 3.025 tok/s | 262K |
| 2× RTX 3090 | 244 / 163 tok/s | 731 tok/s | 1.679 tok/s | 262K |

Las cifras corresponden a modo thinking activado con esfuerzo medio; las ocho peticiones concurrentes son conversaciones de 16K tokens cada una y el valor agregado suma la decodificación de las ocho.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 16 GiB; con caché KV en FP8 la configuración probada usa 2 o 4 GPU de 24 GB para el contexto completo de 262K.
- GPU recomendadas: RTX 3090 (Ampere, SM86) es el objetivo declarado y probado; el autor enlaza una matriz de hardware para otras tarjetas.
- Cabe en GPU de consumo: sí, en RTX 3090; no se documenta su funcionamiento en tarjetas de 16 GB o menos.
- RAM de sistema: no medida por el autor.
- Disco: aproximadamente 16 GiB para el checkpoint, más el motor y las cachés.
- Despliegue: motor Merlin 3.0.2.5 (servidor compatible con OpenAI); la librería declarada es vLLM y el formato es safetensors con compressed-tensors, aunque el arranque documentado es el script `setup.sh --model 27b-thinkingcap` de Merlin.
- Interconexión: las filas probadas usan P2P entre GPU.
- Latencia y throughput: ver tabla de la sección anterior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible. A continuación se comparan los aspectos documentados frente a la referencia más directa, el modelo sin cuantizar:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-W4A16-Merlin | 27,36B | 262K | W4A16 + KV FP8 | PolyForm Small Business 1.0.0 | Hugging Face, motor Merlin |
| bottlecapai/ThinkingCap-Qwen3.8-27B (base) | no disponible en esta ficha | no disponible en esta ficha | BF16 (presumiblemente) | no disponible en esta ficha | Hugging Face |
| Otras alternativas de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia PolyForm Small Business 1.0.0: no es una licencia de código abierto permisiva; el uso comercial está restringido y conviene revisar el fichero LICENSE antes de integrarlo en un producto.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Dependencia del motor: el checkpoint está empaquetado y probado para Merlin 3.0.2.5; no hay garantía de que funcione con otras versiones o con vLLM estándar pese a la etiqueta de librería.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre el proceso de alineación del fine-tune.
- Cuantización INT4: la pérdida de precisión frente al modelo base no está cuantificada en la información disponible; el `lm_head` usa GPTQ mientras el resto usa AWQ, una mezcla que puede introducir diferencias sutiles.
- Hardware: las cifras de rendimiento se han medido exclusivamente en RTX 3090 con P2P; el comportamiento en otras arquitecturas no está documentado.
- Estado del proyecto: 328 descargas y 4 likes en el momento de la consulta, lo que indica una adopción todavía muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/ThinkingCap-Qwen3.8-27B-W4A16-Merlin
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/models/thinkingcap/benchmarks/2026-11-21/BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/ThinkingCap-Qwen3.8-27B-W4A16-Merlin/blob/main/LICENSE
