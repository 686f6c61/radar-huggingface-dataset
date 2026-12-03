# kamahara/Qwen3-VL-PK-MiniMax-H3

## Resumen

Qwen3-VL-PK-MiniMax-H3 es un conjunto de matrices de proyección (un "text encoder sustituto") publicado por el usuario kamahara en Hugging Face. No es un modelo generativo en sí: son pesos auxiliares que permiten que un Qwen3-VL-2B-Instruct o Qwen3-VL-4B-Instruct sin modificar reproduzca los estados ocultos de la capa 50 de Qwen3-VL-32B-Instruct, que es el text encoder que MiniMax H3 utiliza para condicionar su modelo de vídeo. La técnica se denomina "Plato's Key" y se basa en una regresión ridge ajustada en forma cerrada.

El problema que resuelve es de coste computacional: MiniMax H3 espera como condicionamiento un tensor de 5120 dimensiones producido por un modelo de 32B parámetros. Con estas claves, un donante de 2B o 4B (mucho más ligero de ejecutar) puede generar filas compatibles con el DiT de H3, siempre que comparta vocabulario y tokenizer con el text encoder original. Qwen3-VL-2B, 4B y 32B tienen ficheros de tokenizer idénticos byte a byte, lo que hace viable la sustitución.

El repositorio ocupa 0,3 GB e incluye tres claves (una para 4B de una capa, una para 2B de una capa y una multicapa para 4B), un script de referencia con transformers y un `tokenizer_config.json` adaptado con los siete tokens especiales de MiniMax H3. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de proyección lineal (regresión ridge) sobre hidden states de Qwen3-VL; no es un transformer completo |
| Parametros totales | No disponible (el repo pesa 0,3 GB; las claves individuales pesan 42 MB, 52 MB y 210 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del donante Qwen3-VL, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (los ficheros son safetensors en float; el donante puede cargarse en BF16 o GGUF según la implementación) |
| Idiomas soportados | Inglés y japonés en el conjunto de ajuste; el tokenizer del donante es multilingüe pero no se documenta cobertura adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (más `tokenizer_config.json` y `examples/encode_prompt.py`) |

## Arquitectura y entrenamiento

Cada clave es un conjunto de tensores: `R` de forma [capas × d_donor, 5120], `donor_mean` [capas × d_donor], `target_mean` [5120], `scale` [1] y `sink_out` [5120]. La transformación aplicada a los hidden states del donante es `rows = (h - donor_mean) @ R * scale + target_mean`, con la primera fila sobrescrita por `sink_out`, que es la fila medida del 32B correspondiente al attention sink. En las claves multicapa, `h` concatena los hidden states de varias capas del donante (por ejemplo, embedding, salida de capa 16, salida de capa 24 y salida tras la norm final para la clave de 4 capas del 4B), y `R` contiene un bloque por capa.

El ajuste se realizó con 1.996 prompts escritos específicamente en inglés y japonés (kanji y kana, con y sin líneas `<d>`), que suman 276.368 filas de tokens. El objetivo eran los hidden states tras la capa 50 de Qwen3-VL-32B-Instruct (sin norm final), calculados por el motor de H3cApp a partir de un GGUF Q4_K_M del 32B, verificado contra la release BF16 con coseno mediano por fila de 0,9988. Los hidden states del donante se obtuvieron con transformers en BF16. La regresión ridge se resolvió en forma cerrada con estandarización por canal (absorbida en `R`). Los tokens `<d>` y `</d>` de H3 (IDs 151669 y 151670) se alimentaron al donante como esos mismos IDs durante el ajuste, y el prompt se lee en crudo, sin chat template ni tokens especiales añadidos.

## Capacidades

- Sustitución de text encoder: genera condicionamiento de 5120 dimensiones compatible con el DiT de MiniMax H3 a partir de un Qwen3-VL-2B o 4B sin modificar.
- Preservación de tokens de diálogo: los tags `<d>…</d>` de H3 llegan al donante con los mismos IDs que usa H3.
- Soporte multilingüe limitado a inglés y japonés en el ajuste, con prompts que incluyen kanji y kana.
- Compatibilidad con prompts en el formato de la guía de escritura de MiniMax H3 y con frases planas.
- Modo multicapa: la clave de 4 capas para el 4B permite repartir el cálculo por capas durante el forward en lugar de retener todos los hidden states.
- Integración verificada en H3cApp (app para macOS en Apple silicon) y, parcialmente, en ComfyUI mediante ComfyUI-H3-Text-Encoders.
- No es un modelo de chat, razonamiento, código ni tool calling: no hereda esas capacidades como funcionalidad expuesta, solo como hidden states internos del donante.

## Casos de uso

- Generación de vídeo con MiniMax H3 en equipos sin capacidad para un 32B: se carga un Qwen3-VL-4B con la clave y se obtiene el condicionamiento que el DiT espera, reduciendo el coste de memoria y cómputo del text encoder.
- Prototipado rápido en Apple silicon: H3cApp permite probar prompts de vídeo con el donante de 2B, útil para iterar sobre guiones y descripciones antes de lanzar una ejecución completa.
- Investigación sobre sustitución de encoders: el repo documenta la fórmula, los metadatos y un script de referencia, lo que sirve como base para replicar la técnica sobre otros pares de modelos con tokenizer compartido.
- Evaluación de fidelidad de condicionamiento: comparar las filas generadas por el donante contra las del 32B (coseno mediano por fila de 0,99996 reportado) para medir la degradación introducida por la proyección.
- Despliegue en pipelines de ComfyUI con CUDA: usando el nodo "Plato's Key Load Any HF Text Encoder (H3)" y el `tokenizer_config.json` adaptado, se puede integrar el condicionamiento en flujos de generación de vídeo existentes.
- Ahorro de VRAM en servidores con varias instancias: al sustituir un 32B por un 2B o 4B, se libera memoria para otros componentes del pipeline (VAE, DiT, upscalers) o para ejecutar más workers en paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta métricas de fidelidad de la proyección, no de calidad generativa:

| Metrica | Valor reportado |
|---|---|
| Coseno mediano por fila (clave 1 capa y 4 capas, 4B) frente a H3cApp | 0,99996 |
| Coseno mediano por fila del objetivo Q4_K_M frente a BF16 del 32B | 0,9988 |
| Prompts de ajuste | 1.996 (inglés y japonés) |
| Filas de tokens de ajuste | 276.368 |

## Requisitos de hardware

- VRAM del donante: un Qwen3-VL-2B-Instruct en BF16 requiere aproximadamente 4-5 GB; el 4B en BF16, en torno a 8-9 GB. Cifras estimadas a partir del número de parámetros, no publicadas en la model card.
- Las claves en sí son ligeras: 42 MB (2B, 1 capa), 52 MB (4B, 1 capa) y 210 MB (4B, 4 capas), y se cargan en memoria junto al donante.
- GPU recomendadas: cualquier GPU con VRAM suficiente para el donante elegido; el 2B cabe en GPUs de consumo con 8 GB o más, y el 4B en GPUs de 12-16 GB o más. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, con el donante de 2B o 4B; el 32B original no es necesario.
- Opciones de despliegue: H3cApp (macOS, Apple silicon, motor propio) para vídeo; ComfyUI con ComfyUI-H3-Text-Encoders para condicionamiento de texto en CUDA; transformers con `examples/encode_prompt.py` como referencia.
- Latencia y throughput: no disponibles. La model card solo indica que el 4B multicapa permite sumar la contribución de cada capa conforme avanza el forward, evitando retener todos los hidden states.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-PK-MiniMax-H3 (este repo) | Claves de 42-210 MB sobre donante de 2B/4B | No disponible | Sustituto de text encoder para MiniMax H3 | Apache 2.0 | Hugging Face, 172 descargas |
| Qwen3-VL-32B-Instruct (original) | 32B | No disponible en esta ficha | Text encoder real de MiniMax H3 | No disponible en esta ficha | Hugging Face |
| Qwen3-VL-2B-Instruct / 4B-Instruct (donantes) | 2B / 4B | No disponible en esta ficha | Modelos base sin proyección | No disponible en esta ficha | Hugging Face |

No se dispone de información sobre otras claves "Plato's Key" comparables ni sobre alternativas de sustitución de text encoder con las que contrastar rendimiento.

## Limitaciones y advertencias

- Validación incompleta: los vídeos solo se generaron y comprobaron en H3cApp (macOS, Apple silicon). En ComfyUI sobre CUDA solo se verificó el condicionamiento de texto, no la generación de vídeo, y la primera fila difiere de la de H3cApp.
- Dependencia estricta del tokenizer: la sustitución solo funciona con donantes que compartan vocabulario y tokenizer con el text encoder de H3. Cualquier cambio de tokenizer o de versión rompe la equivalencia.
- Cobertura lingüística limitada: el ajuste se hizo con prompts en inglés y japonés; no hay evidencia de fidelidad en otros idiomas.
- No es un modelo autónomo: no genera texto, razona ni responde a instrucciones por sí mismo; su utilidad depende por completo de MiniMax H3 y del donante.
- Riesgo de degradación fuera de distribución: la proyección se ajustó sobre 1.996 prompts con una forma concreta; prompts muy distintos pueden alejarse del objetivo del 32B.
- Requiere reemplazar `tokenizer_config.json` en el donante para ciertos cargadores (ComfyUI), lo que puede afectar a otros usos del mismo modelo.
- Sin datos de benchmarks generativos: no hay métricas publicadas de calidad de vídeo ni comparación con el 32B original.
- Licencia Apache 2.0 en este repo, pero el uso comercial debe verificar además las licencias de MiniMax H3 y de los modelos Qwen3-VL subyacentes, no detalladas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kamahara/Qwen3-VL-PK-MiniMax-H3
- H3cApp: https://junzokamahara.github.io/H3cApp/
- ComfyUI-H3-Text-Encoders: no disponible como URL directa en la información proporcionada
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Modelo base Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
